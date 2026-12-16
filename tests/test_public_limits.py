"""Local regression of deploy-mode bounds; public host and actual traffic remain unverified."""
import os
os.environ['CARE_PUBLIC_DEMO']='1'
from fastapi.testclient import TestClient
from app import app, SESSIONS, WORK, limits
import json,time,uuid,resource
with TestClient(app,base_url='https://testserver') as c:
    assert c.get('/health').json()['status']=='ok'
    r=c.get('/')
    assert 'secure' in r.headers['set-cookie'].lower()
    assert c.post('/api/action',content=b'x'*8193).status_code==413
    assert c.post('/api/upload',files={'file':('x.txt',b'bad','text/plain')}).status_code==415
    assert c.post('/api/upload',files={'file':('x.mp4',b'bad','video/mp4')}).status_code==422
    with open('assets/holdout.mp4','rb') as f:
        r=c.post('/api/upload',files={'file':('new.mp4',f,'video/mp4')})
    assert r.status_code==200,r.text
    u=r.json()
    assert c.post('/api/analyze',json={'sample':'upload','upload':u['upload'],'indices':[0,1]}).status_code==200
    assert c.post('/api/analyze',json={'sample':'room'}).status_code==409
    for _ in range(600):
        state=c.get('/api/progress').json()
        if not state['running']:break
        time.sleep(.15)
    assert state['state']['results']['status']=='complete',state
    sid=c.cookies.get('care_session')
    assert not list((WORK/sid).glob('*/input.mp4'))
    assert state['state']['room_result'] is None
    assert c.post('/api/action',json={'kind':'reset','nonce':uuid.uuid4().hex}).status_code==200
    assert SESSIONS[sid]['attempts']==1 and SESSIONS[sid]['upload_attempts']==2
    SESSIONS[sid]['last_seen']=time.time()-limits.SESSION_TTL-1
    assert c.get('/api/state').status_code==401
    assert not (WORK/sid).exists()
    report={'status':'PASS','scope':'local deployment-mode regression only; security not certified','checks':['health','secure cookie','oversize body rejected','non-MP4 refused','invalid MP4 refused','valid upload and fresh inference','parallel analysis blocked','input file deleted after analysis','diagnostic clip isolated','reset preserves abuse counters','expired session removed with storage'],'max_rss_mib':round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,2)}
    from pathlib import Path
    Path('results/public_limits_test.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
