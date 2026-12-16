"""Care Sponsor demonstration server. Local sandbox only; no real billing or account data."""
import json,secrets,tempfile,time,threading,uuid,base64,copy,os,atexit,shutil
from pathlib import Path
import numpy as np,cv2
from fastapi import FastAPI,Request,Response,HTTPException,UploadFile,File,Form
from fastapi.responses import FileResponse,JSONResponse
from fastapi.staticfiles import StaticFiles
from vision import Detector,make_ref,analyze,inspect,descriptor,ROOT,MIN_CONF,ReferenceBank

app=FastAPI(title='Care Sponsor • sandbox')
app.mount('/ui',StaticFiles(directory=ROOT/'web'),name='ui')
app.mount('/samples',StaticFiles(directory=ROOT/'public'),name='sample')
SAMPLES={'room':'room.mp4','cats':'cats.mp4','puppies':'puppies.mp4'}
SESSIONS={};LOCK=threading.RLock();VISION_LOCK=threading.Lock()
# Only one expensive inference request is allowed at a time.
VARIANT='nano'
WORK=Path(tempfile.mkdtemp(prefix='care-demo-'))
atexit.register(shutil.rmtree,WORK,ignore_errors=True)
MODEL=None
def model():
    global MODEL
    if MODEL is None:MODEL=Detector(VARIANT)
    return MODEL
def new_state():
    return {'created':time.time(),'actor':'A','pets':{'1':{'name':'Noor','status':'waiting','tag':1,'version':1},'2':{'name':'Luna','status':'waiting','tag':2,'version':1}},'subs':{'A':[],'B':[]},'rates':{'A':20,'B':20},'ledger':[],'seen':{},'price':20,'discount':10,'clock':'12:00','room_result':None,'results':None,'runs':{},'job':None,'care_log':{},'reviews':{}}
def session(req):
    tok=req.cookies.get('care_session')
    if tok is None or tok not in SESSIONS:raise HTTPException(401,'Open the home page first')
    return tok,SESSIONS[tok]
def charge(s,actor):
    if actor=='staff':return 0
    n=len(s['subs'][actor]);return round(n*s['rates'][actor],2)
def view(s):
    r=s['results']
    room=s['room_result']
    room_view=None
    if room:
        room_view={k:v for k,v in room.items() if k not in ('events','highlights')}
        room_view['highlights']={k:v for k,v in room['highlights'].items()
            if s['actor']=='staff' or (k in s['subs'].get(s['actor'],[]) and s['reviews'].get(room['run']+':'+k)=='approved')}
    return {**{k:s[k] for k in ['actor','pets','subs','ledger','price','discount','clock','reviews','care_log']},'rates':s['rates'],'total':charge(s,s['actor']),'room_result':room_view,'results':None if r is None else {k:v for k,v in r.items() if k not in ('events',)},'sandbox':True}
@app.get('/')
def index(req:Request):
    with LOCK:
        sid=req.cookies.get('care_session')
        if sid not in SESSIONS:
            # Local prototype cap avoids unbounded anonymous state.
            if len(SESSIONS)>=50:raise HTTPException(503,'Sandbox session limit. Restart locally to reset.')
            sid=secrets.token_urlsafe(24);SESSIONS[sid]=new_state()
        r=FileResponse(ROOT/'web/index.html');r.set_cookie('care_session',sid,httponly=True,samesite='strict');return r
@app.get('/api/state')
def state(req:Request):
    with LOCK:return view(session(req)[1])
@app.post('/api/action')
async def action(req:Request):
    v=await req.json()
    with LOCK:
        sid,s=session(req);kind=v.get('kind');pet=str(v.get('pet',''));actor=s['actor'];nonce=str(v.get('nonce',''))
        if not nonce or len(nonce)>100:raise HTTPException(400,'Request ID required')
        if nonce in s['seen']:return view(s)
        if len(s['seen'])>=300:raise HTTPException(429,'Session action limit')
        if kind=='actor':
            if v.get('value') not in ('A','B','staff'):raise HTTPException(400,'Unknown sandbox viewer')
            s['actor']=v['value']
        elif kind=='price':
            if actor!='staff':raise HTTPException(403,'Staff mode required')
            p=float(v.get('price',0));d=float(v.get('discount',0))
            if not np.isfinite(p) or not (1<=p<=100) or not 0<=d<=50:raise HTTPException(400,'Invalid demo price')
            if any(s['subs'].values()):raise HTTPException(409,'Cancel test subscriptions before resetting the example price')
            s['price']=round(p,2);s['discount']=round(d,1)
        elif kind in ('sponsor','switch'):
            if actor not in ('A','B'):raise HTTPException(403,'Sponsor mode required')
            if pet not in s['pets'] or s['pets'][pet]['status']!='waiting':raise HTTPException(409,'Pet unavailable')
            current=s['subs'][actor][:]
            old=str(v.get('old',''))
            if kind=='switch' and old in current:current.remove(old)
            if pet not in current:current.append(pet)
            if len(current)>4:raise HTTPException(400,'Demo limit')
            n=len(current);quote=round(n*s['price']*(1-s['discount']/100 if n>1 else 1),2)
            if v.get('confirm')!=quote:raise HTTPException(409,f'Confirm monthly quote RM{quote:.2f}')
            if v.get('fail'):
                s['ledger'].append({'id':nonce,'actor':actor,'type':'simulated failed charge','rm':0})
            else:
                s['subs'][actor]=current;s['rates'][actor]=round(quote/n,2)
                s['ledger'].append({'id':nonce,'actor':actor,'type':'simulated monthly authorization','rm':quote})
        elif kind=='cancel':
            if actor not in ('A','B'):raise HTTPException(403,'Sponsor mode required')
            if pet in s['subs'][actor]:
                s['subs'][actor].remove(pet)
                s['ledger'].append({'id':nonce,'actor':actor,'type':'cancel at demo clock','rm':0})
        elif kind=='review':
            if actor!='staff':raise HTTPException(403,'Staff mode required')
            room=s['room_result'];run=str(v.get('run',''));decision=v.get('decision')
            if not room or room['run']!=run or pet not in room['highlights'] or s['pets'].get(pet,{}).get('status')!='waiting' or room['versions'].get(pet)!=s['pets'][pet]['version']:raise HTTPException(409,'Stale or missing candidate')
            if decision not in ('approved','held'):raise HTTPException(400,'Invalid decision')
            if decision=='approved' and (v.get('identity_confirmed') is not True or v.get('privacy_confirmed') is not True):raise HTTPException(409,'Both confirmations required')
            s['reviews'][run+':'+pet]=decision
            s['ledger'].append({'id':nonce,'actor':'staff','type':f'clip {decision} for {pet}','rm':0})
        elif kind=='care':
            if actor!='staff':raise HTTPException(403,'Staff mode required')
            if s['pets'].get(pet,{}).get('status')!='waiting':raise HTTPException(409,'Pet unavailable')
            if v.get('value') not in ('recorded','not_applicable'):raise HTTPException(400,'Invalid care status')
            s['care_log'][s['clock']+':'+pet]=v['value']
        elif kind=='adopt':
            if actor!='staff':raise HTTPException(403,'Staff mode required')
            if pet not in s['pets'] or s['pets'][pet]['status']!='waiting':raise HTTPException(409,'Pet unavailable')
            old=s['pets'][pet];old['status']='adopted';old['version']+=1
            tag=old['tag'];old['tag']=None
            for a in s['subs']:s['subs'][a]=[k for k in s['subs'][a] if k!=pet]
            kid=str(max(map(int,s['pets']))+1);s['pets'][kid]={'name':'New arrival '+kid,'status':'waiting','tag':tag,'version':1}
            s['ledger'].append({'id':nonce,'actor':'staff','type':f'adopted {pet}; tag {tag} reassigned to {kid}','rm':0})
        elif kind=='clock':
            if v.get('value') not in ('12:00','17:30'):raise HTTPException(400,'Unknown care window')
            s['clock']=v['value']
        elif kind=='reset':
            SESSIONS[sid]=new_state();return view(SESSIONS[sid])
        else:raise HTTPException(400,'Unknown action')
        s['seen'][nonce]=True
        return view(s)

@app.post('/api/upload')
async def upload(req:Request,file:UploadFile=File(...)):
    sid,s=session(req)
    if s['job']:raise HTTPException(409,'Wait for current analysis')
    content=await file.read(30*1024*1024+1)
    if not content or len(content)>30*1024*1024:raise HTTPException(413,'Maximum 30 MB')
    job=uuid.uuid4().hex;d=WORK/sid/job;d.mkdir(parents=True)
    p=d/'input.mp4';p.write_bytes(content)
    try:
        with VISION_LOCK:
            f,ds=inspect(p,model(),0)
        pets=sorted([x for x in ds if x['class']!='person' and x['score']>=MIN_CONF],key=lambda x:x['box'][0])
        if not pets:raise ValueError('No confident pet detected in the first frame. Choose a clip beginning with visible pets.')
        for i,a in enumerate(pets):
            x,y,X,Y=a['box'];cv2.rectangle(f,(x,y),(X,Y),(40,200,90),2);cv2.putText(f,str(i+1),(x,y+24),cv2.FONT_HERSHEY_SIMPLEX,.8,(40,200,90),2)
        ok,jpg=cv2.imencode('.jpg',f)
        with LOCK:s['uploads']={job:str(p)}
        return {'upload':job,'pets':pets,'preview':'data:image/jpeg;base64,'+base64.b64encode(jpg).decode()}
    except Exception as e:
        p.unlink(missing_ok=True);raise HTTPException(422,str(e))

@app.post('/api/analyze')
async def run(req:Request):
    v=await req.json();sid,s=session(req)
    # Prevent concurrent mutations during work; snapshot immutable assignment.
    with LOCK:
        if s['job']:raise HTTPException(409,'Already analyzing')
        if len(s['runs'])>=10:raise HTTPException(429,'10 analyses per local session')
        source=v.get('sample','room')
        if source=='upload':
            path=s.get('uploads',{}).get(v.get('upload'))
            if path is None:raise HTTPException(404,'Upload not found')
            ids=v.get('indices',[0,1]);skip=0.25
            if not isinstance(ids,list) or not (1<=len(ids)<=2) or any(type(i) is not int or i<0 for i in ids) or len(set(ids))!=len(ids):raise HTTPException(400,'Select one or two distinct candidate IDs')
        elif source in SAMPLES:
            path=ROOT/'assets'/SAMPLES[source];ids=None;skip=.25
        else:raise HTTPException(400,'Unknown sample')
        if any(s['pets'][k]['status']!='waiting' for k in ['1','2']):raise HTTPException(409,'Reset the demonstration before enrolling again')
        token=uuid.uuid4().hex;out=WORK/sid/token;out.mkdir(parents=True)
        s['job']=token;versions={k:s['pets'][k]['version'] for k in ['1','2']}
    def do():
        try:
            skip_before=skip
            with VISION_LOCK:
                if source=='room':
                    # Enrollment: confirmed source positions in first 0–2s of composite fixture.
                    # No reference from query frames following 2.25s.
                    refs=ReferenceBank(species={'1':'cat','2':'cat'})
                    for t in [0,1,2]:
                        f,d=inspect(path,model(),t)
                        for z in d:
                            if z['class']=='person' or z['score']<MIN_CONF:continue
                            x=(z['box'][0]+z['box'][2])/2
                            k='1' if x<f.shape[1]/2 else '2'
                            refs.setdefault(k,[]).append(descriptor(f,z['box']))
                    if len(refs)<2:raise ValueError('Two reference animals could not be enrolled')
                    skip_before=2.25
                else:refs,_,_=make_ref(path,model(),ids,0)
                result=analyze(path,model(),refs,out,limit=30,skip_before=skip_before)
            with LOCK:
                if SESSIONS.get(sid) is not s or any(s['pets'][k]['version']!=versions[k] for k in versions):
                    return # stale result never published
                result.update({'run':token,'source':source,'versions':versions,'model_name':VARIANT,'status':'complete'})
                s['results']=result;s['runs'][token]=result
                if source=='room':s['room_result']=result
        except Exception as e:
            with LOCK:s['results']={'status':'error','error':str(e)}
        finally:
            if source=='upload':Path(path).unlink(missing_ok=True)
            with LOCK:s['job']=None
    threading.Thread(target=do,daemon=True).start()
    return {'job':token}
@app.get('/api/progress')
def progress(req:Request):
    with LOCK:
        s=session(req)[1];return {'running':s['job'] is not None,'state':view(s)}
@app.get('/api/clip/{run}/{pet}')
def clip(run:str,pet:str,req:Request):
    with LOCK:
        sid,s=session(req);r=s['runs'].get(run)
        if not r or r.get('source')!='room' or not s['room_result'] or s['room_result']['run']!=run or s['reviews'].get(run+':'+pet)!='approved' or pet not in s['subs'].get(s['actor'],[]) or s['pets'].get(pet,{}).get('status')!='waiting' or r['versions'].get(pet)!=s['pets'][pet]['version'] or pet not in r['highlights']:raise HTTPException(403,'No current sponsor entitlement for this pet')
        f=WORK/sid/run/(pet+'.mp4')
        if time.time()-f.stat().st_mtime>7*86400:raise HTTPException(410,'Expired clip')
        return FileResponse(f,media_type='video/mp4',headers={'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'})

@app.get('/api/labclip/{run}/{pet}')
def labclip(run:str,pet:str,req:Request):
    # Diagnostic output for fresh media stays in its own local sandbox session.
    with LOCK:
        sid,s=session(req);r=s['runs'].get(run)
        if not r or r.get('source')=='room' or pet not in r['highlights']:
            raise HTTPException(403,'No diagnostic clip')
        return FileResponse(WORK/sid/run/(pet+'.mp4'),media_type='video/mp4',headers={'Cache-Control':'no-store'})

@app.get('/api/reviewclip/{run}/{pet}')
def reviewclip(run:str,pet:str,req:Request):
    with LOCK:
        sid,s=session(req);r=s['room_result']
        if s['actor']!='staff' or not r or r['run']!=run or pet not in r['highlights'] or s['pets'].get(pet,{}).get('status')!='waiting' or r['versions'].get(pet)!=s['pets'][pet]['version']:raise HTTPException(403,'No staff candidate')
        return FileResponse(WORK/sid/run/(pet+'.mp4'),media_type='video/mp4',headers={'Cache-Control':'no-store'})
