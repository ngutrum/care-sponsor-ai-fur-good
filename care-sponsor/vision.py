"""Local CPU vision. No private files are sent to an external service."""
import cv2, numpy as np, os, math, time
from pathlib import Path
from models.upstream_nanodet import NanoDet

ROOT=Path(__file__).resolve().parent
cv2.setNumThreads(2)
MODEL='NanoDet 2022nov ONNX'
FPS=4
SIZE=240
MIN_CONF=.27
MAX_DIST=.52
MIN_MARGIN=.07
STRICT_DIST=.22
STRICT_MARGIN=.20
# Final development threshold after inspecting v0.1/G0G1 development counts.
# New challenge photos are locked before evaluating this policy.
class ReferenceBank(dict):
    def __init__(self,*args, species=None, **kwargs):
        super().__init__(*args,**kwargs)
        self.species=species or {}

MIN_RUN=6  # 1.5 seconds of individually checked output frames

def box_overlap(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))

def center(b): return np.asarray([(b[0]+b[2])/2,(b[1]+b[3])/2])

def crop(f,b):
    x,y,X,Y=map(int,b);return f[max(0,y):min(f.shape[0],Y),max(0,x):min(f.shape[1],X)]

def descriptor(f,b):
    c=crop(f,b)
    if c.size==0: return np.zeros(64,np.float32)
    # Use inner 70% to reduce incidental background; still not segmentation.
    h,w=c.shape[:2];c=c[int(.15*h):max(int(.85*h),1),int(.15*w):max(int(.85*w),1)]
    if c.size==0:return np.zeros(64,np.float32)
    lab=cv2.cvtColor(cv2.resize(c,(32,32)),cv2.COLOR_BGR2LAB)
    hist=np.concatenate([np.histogram(lab[:,:,i],bins=k,range=(0,256))[0]/1024 for i,k in enumerate([16,24,24])])
    return np.sqrt(hist.astype(np.float32)/3)

def dist(a,b):return float(np.linalg.norm(a-b)/np.sqrt(2))

def nearest(q, refs, threshold=MAX_DIST, margin=MIN_MARGIN):
    ranked=sorted((min(dist(q,r) for r in rr),name) for name,rr in refs.items())
    if not ranked:return None,1.,0.
    best,n=ranked[0];gap=ranked[1][0]-best if len(ranked)>1 else 1-best
    return (n if best<=threshold and gap>=margin else None),best,gap

class Detector:
    def __init__(self,variant='nano'):
        if variant!='nano':raise ValueError('Only the bundled NanoDet model is supported.')
        self.variant='nano'
        self.model=NanoDet(str(ROOT/'models/nanodet.onnx'),.18,.45)
    def detect(self,frame):
        h,w=frame.shape[:2];size=416;scale=size/max(h,w)
        nw,nh=round(w*scale),round(h*scale)
        r=cv2.resize(frame,(nw,nh))
        x,y=(416-nw)//2,(416-nh)//2
        p=np.zeros((416,416,3),np.uint8);p[y:y+nh,x:x+nw]=cv2.cvtColor(r,cv2.COLOR_BGR2RGB)
        out=self.model.infer(p)
        result=[]
        for a in out:
            cl=int(a[-1]); conf=float(a[-2])
            if cl not in (0,15,16):continue
            b=[round(np.clip((a[i]-(x if i%2==0 else y))/scale,0,w if i%2==0 else h)) for i in range(4)]
            if b[2]-b[0]<15 or b[3]-b[1]<15:continue
            result.append({'box':b,'score':round(conf,4),'class':{0:'person',15:'cat',16:'dog'}[cl]})
        # A dog/cat double label on the same pixels is one proposal, not two pets.
        result.sort(key=lambda a:a['score'],reverse=True)
        unique=[]
        for a in result:
            b=a['box'];area=(b[2]-b[0])*(b[3]-b[1])
            dup=False
            for z in unique:
                c=z['box'];other=(c[2]-c[0])*(c[3]-c[1]);inter=box_overlap(b,c)
                if (a['class']=='person')==(z['class']=='person') and inter/max(1,area+other-inter)>.65:dup=True
            if not dup:unique.append(a)
        return unique

def frames(path,limit=30,fps=FPS):
    cap=cv2.VideoCapture(str(path))
    try:
        if not cap.isOpened():raise ValueError('Cannot decode video')
        rate=cap.get(cv2.CAP_PROP_FPS)
        if not math.isfinite(rate) or rate<=0: raise ValueError('Missing frame rate')
        step=max(1,round(rate/fps));i=0
        while i<rate*limit:
            ok=cap.grab()
            if not ok:break
            if i%step==0:
                ok,f=cap.retrieve()
                if ok:
                    if max(f.shape[:2])>960:
                        q=960/max(f.shape[:2]);f=cv2.resize(f,(round(f.shape[1]*q),round(f.shape[0]*q)))
                    yield i/rate,f
            i+=1
    finally:cap.release()

def tags(frame):
    ar=cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11))
    corners,ids,_=ar.detectMarkers(frame)
    return {int(n):np.mean(c.reshape(-1,2),axis=0) for n,c in zip([] if ids is None else ids.ravel(),corners)}

def inspect(path,detector,seconds=0):
    cap=cv2.VideoCapture(str(path));cap.set(cv2.CAP_PROP_POS_MSEC,int(seconds*1000));ok,f=cap.read();cap.release()
    if not ok:raise ValueError('Cannot read selected frame')
    if max(f.shape[:2])>960:
        q=960/max(f.shape[:2]);f=cv2.resize(f,(round(f.shape[1]*q),round(f.shape[0]*q)))
    return f,detector.detect(f)

def make_ref(path,detector,indices=None,seconds=0):
    frame,d=inspect(path,detector,seconds)
    pets=sorted([a for a in d if a['class']!='person' and a['score']>=MIN_CONF],key=lambda a:a['box'][0])
    if not pets:raise ValueError('No confident animal in enrollment frame')
    if indices is None:indices=list(range(min(2,len(pets))))
    refs=ReferenceBank()
    for i,j in enumerate(indices):
        if j<0 or j>=len(pets):raise ValueError('Invalid animal selection')
        refs[str(i+1)]=[descriptor(frame,pets[j]['box'])]
        refs.species[str(i+1)]=pets[j]['class']
    return refs,pets,frame

def match_frame(f,det,refs,prev,policy="guarded"):
    ts=tags(f);rows=[]
    pets=[a for a in det if a['class']!='person']
    for a in pets:
        b=a['box'];q=descriptor(f,b)
        name,d,gap=nearest(q,refs)
        # Retain the legacy candidate for audit rather than hiding suppressed rows.
        # Species comes from the enrolled profile, not the nearest tray.
        strict = policy=='guarded'
        species = getattr(refs,'species',{}).get(name)
        # B0 simply nearest marker (no authority to identify animal)
        base=str(min(ts,key=lambda n:np.linalg.norm(center(b)-ts[n]))) if ts else None
        # Reject a low-confidence or overlapping detection; re-detect every output frame.
        overlap=any(z is not a and box_overlap(z['box'],[b[0]-4,b[1]-4,b[2]+4,b[3]+4])>0 for z in det)
        why='accepted'
        if a['score']<MIN_CONF:why='low detector confidence'
        elif overlap:why='another detected subject intersects crop'
        elif name is None:why='appearance uncertain'
        elif strict and (species is None or species!=a['class']):why='species mismatch or unknown'
        elif strict and (d>STRICT_DIST or gap<STRICT_MARGIN):why='strict open-set hold'
        elif name in prev and np.linalg.norm(center(b)-center(prev[name]))>max(f.shape[:2])*.24:why='discontinuous track'
        rows.append({'box':b,'id':name,'baseline':base,'distance':round(d,4),'margin':round(gap,4),'status':why,'score':a['score'],'class':a['class']})
    for row in rows:
        if row['id'] is not None and sum(other['id']==row['id'] for other in rows)>1: row['status']='duplicate identity candidate'
    return rows

def normalize_crop(f,b):
    q=crop(f,b);h,w=q.shape[:2];s=min(SIZE/h,SIZE/w)
    q=cv2.resize(q,(max(1,round(w*s)),max(1,round(h*s))))
    out=np.zeros((SIZE,SIZE,3),np.uint8)+28
    y=(SIZE-q.shape[0])//2;x=(SIZE-q.shape[1])//2
    out[y:y+q.shape[0],x:x+q.shape[1]]=q
    return out

def select_highlights(rows_by_id):
    # Score motion in the checked crop; no semantic claim (yawn, play, happiness).
    choices={}
    for ident,arr in rows_by_id.items():
        runs=[];run=[]
        for item in arr:
            if run and item['idx']!=run[-1]['idx']+1:
                runs.append(run);run=[]
            run.append(item)
        if run:runs.append(run)
        scored=[]
        for run in runs:
            if len(run)<MIN_RUN:continue
            for start in range(max(1,len(run)-12+1)):
                w=run[start:start+12]
                if len(w)<MIN_RUN:continue
                motion=np.mean([abs(w[j]['gray'].astype(float)-w[j-1]['gray']).mean()/255 for j in range(1,len(w))])
                scored.append((float(motion)*min(1,len(w)/12),w))
        if scored:choices[ident]=max(scored,key=lambda x:x[0])
    return choices

def encode_clip(output,images,fps=FPS):
    import subprocess
    output=Path(output)
    cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{SIZE}x{SIZE}','-r',str(fps),'-i','-','-an','-map_metadata','-1','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(output)]
    subprocess.run(cmd,input=b''.join(f.tobytes() for f in images),check=True,timeout=30)

def analyze(path,detector,refs,outdir,limit=30,skip_before=0,write_clips=True,policy='guarded'):
    t0=time.perf_counter();outdir=Path(outdir);outdir.mkdir(parents=True,exist_ok=True)
    history={k:[] for k in refs};events=[];prev={};count=0
    for t,f in frames(path,limit):
        if t<skip_before:continue
        d=detector.detect(f);rows=match_frame(f,d,refs,prev,policy=policy);prev={}
        for row in rows:
            if row['status']!='accepted':continue
            ident=row['id'];prev[ident]=row['box']
            img=normalize_crop(f,row['box']);gray=cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(32,32))
            history[ident].append({'idx':count,'t':t,'img':img,'gray':gray})
        events.append({'time':round(t,3),'detections':rows,'persons':sum(a['class']=='person' for a in d),'tags':[int(i) for i in tags(f)]})
        count+=1
    best=select_highlights(history);highlights={}
    for ident,(motion,seq) in best.items():
        if write_clips:encode_clip(outdir/f'{ident}.mp4',[i['img'] for i in seq])
        highlights[ident]={'start':round(seq[0]['t'],2),'end':round(seq[-1]['t']+1/FPS,2),'frames':len(seq),'motion':round(motion,4),'file':f'{ident}.mp4'}
    dt=time.perf_counter()-t0
    return {'model':detector.variant,'policy':policy,'frames':count,'seconds':round(dt,3),'fps_processed':round(count/max(dt,.001),2),'accepted':{k:len(v) for k,v in history.items()},'highlights':highlights,'events':events}
