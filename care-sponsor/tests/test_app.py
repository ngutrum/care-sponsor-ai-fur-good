"""Run from any directory. Actual CPU inference and sandbox state invariants."""
import time,uuid,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from fastapi.testclient import TestClient
from app import app
c=TestClient(app);other=TestClient(app);checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
def act(kind,**kw):
    return c.post('/api/action',json={'kind':kind,'nonce':kw.pop('nonce',uuid.uuid4().hex),**kw})
def wait():
    for _ in range(300):
        x=c.get('/api/progress').json()
        if not x['running']:return x['state']
        time.sleep(.2)
    raise AssertionError('timed out')
def main():
    check('sessions open',c.get('/').status_code==200 and other.get('/').status_code==200)
    check('failed payment no entitlement',act('sponsor',pet='2',confirm=20,fail=True).json()['subs']['A']==[])
    n=uuid.uuid4().hex
    check('sponsor Luna',act('sponsor',nonce=n,pet='2',confirm=20).json()['subs']['A']==['2'])
    check('idempotency',len(act('sponsor',nonce=n,pet='2',confirm=20).json()['ledger'])==2)
    check('multi-pet price',act('sponsor',pet='1',confirm=36).json()['total']==36)
    check('analysis accepted',c.post('/api/analyze',json={'sample':'room'}).status_code==200)
    r=wait()['results'];check('real room inference',r['status']=='complete' and r['frames']==39 and '2' in r['highlights'])
    check('Noor held under species guard','1' not in r['highlights'])
    run=r['run'];u='/api/clip/'+run+'/2';review='/api/reviewclip/'+run+'/2'
    check('pending clip denied',c.get(u).status_code==403)
    check('sponsor cannot review',act('review',run=run,pet='2',decision='approved',identity_confirmed=True,privacy_confirmed=True).status_code==403)
    check('sponsor cannot access staff candidate',c.get(review).status_code==403)
    check('sponsor cannot adopt',act('adopt',pet='2').status_code==403)
    check('staff role',act('actor',value='staff').status_code==200)
    check('staff preview',c.get(review).status_code==200)
    check('staff gets no sponsor playback',c.get(u).status_code==403)
    check('attestation required',act('review',run=run,pet='2',decision='approved',identity_confirmed=True).status_code==409)
    check('approve candidate',act('review',run=run,pet='2',decision='approved',identity_confirmed=True,privacy_confirmed=True).status_code==200)
    check('no clip for held pet',act('review',run=run,pet='1',decision='approved',identity_confirmed=True,privacy_confirmed=True).status_code==409)
    check('staff logs care',act('care',pet='2',value='recorded').json()['care_log']['12:00:2']=='recorded')
    check('staff unsuitable alternative',act('care',pet='1',value='not_applicable').json()['care_log']['12:00:1']=='not_applicable')
    act('actor',value='A')
    check('approved and subscribed',c.get(u).status_code==200)
    check('other session denied',other.get(u).status_code==403)
    check('sponsor cannot record care',act('care',pet='2',value='recorded').status_code==403)
    act('actor',value='B')
    check('unsubscribed denied',c.get(u).status_code==403)
    act('sponsor',pet='2',confirm=20)
    check('same pet shared clip',c.get(u).status_code==200)
    act('actor',value='staff')
    check('staff revoke',act('review',run=run,pet='2',decision='held').status_code==200)
    act('actor',value='B')
    check('hold revokes both',c.get(u).status_code==403)
    act('actor',value='staff')
    act('review',run=run,pet='2',decision='approved',identity_confirmed=True,privacy_confirmed=True)
    check('staff adopts',act('adopt',pet='2').status_code==200)
    check('stale approval denied',act('review',run=run,pet='2',decision='approved',identity_confirmed=True,privacy_confirmed=True).status_code==409)
    act('actor',value='A');s=c.get('/api/state').json()
    check('remaining price preserved',s['total']==18 and s['pets']['2']['status']=='adopted' and s['pets']['3']['tag']==2)
    check('old clip revoked',c.get(u).status_code==403)
    act('actor',value='B');check('all subscriptions ended',c.get('/api/state').json()['total']==0)
    act('sponsor',pet='3',confirm=20);check('new arrival cannot inherit old clip',c.get('/api/clip/'+run+'/3').status_code==403)
    check('cancel support',act('cancel',pet='3').json()['total']==0)
    act('reset')
    with (ROOT/'assets/holdout.mp4').open('rb') as f:
        response=c.post('/api/upload',files={'file':('new-room.mp4',f,'video/mp4')})
    check('valid fresh file inspected',response.status_code==200)
    up=response.json();check('fresh input analysis starts',c.post('/api/analyze',json={'sample':'upload','upload':up['upload'],'indices':list(range(min(2,len(up['pets']))))}).status_code==200)
    ss=wait();fresh=ss['results'];check('actual fresh diagnostics',fresh['status']=='complete' and fresh['frames']>0 and fresh['source']=='upload' and ss['room_result'] is None)
    check('fresh not sponsor playback',c.get('/api/clip/'+fresh['run']+'/1').status_code==403)
    act('actor',value='staff')
    check('fresh cannot be approved for sponsor',act('review',run=fresh['run'],pet='1',decision='approved',identity_confirmed=True,privacy_confirmed=True).status_code==409)
    bad=c.post('/api/upload',files={'file':('invalid.mp4',b'not an mp4','video/mp4')})
    check('invalid video rejected',bad.status_code==422)
    result={'status':'PASS','scope':'local sandbox; role simulation, not production auth','checks':checks,'count':len(checks),'room_frames':r['frames'],'room_candidates':list(r['highlights']),'fresh_frames':fresh['frames'],'fresh_diagnostic_highlights':len(fresh['highlights'])}
    (ROOT/'results/api_test.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
