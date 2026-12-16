"""CPU stress with duplicated fixture tiles, NOT a distinct-animal density validation.
Fixed design: 12 correlated source frame pairs, fixed grids, 960x540,
unchanged v0.1 detector with v2 strict guards. No fitting to this stress set. Ground truth is source tile;
a correct apparent ID is NOT proof of unique identity when its duplicates exist.
"""
from collections import Counter
from pathlib import Path
import csv, json, platform, time
import numpy as np
from vision import ROOT, Detector, frames, match_frame, center, cv2, MIN_CONF, MAX_DIST, MIN_MARGIN, STRICT_DIST, STRICT_MARGIN
from benchmark import enroll

DESIGNS={2:(2,1),4:(2,2),6:(3,2),10:(5,2),15:(5,3),20:(5,4)}
WIDTH,HEIGHT=960,540
N=12

def compose(a,b,n):
    cols,rows=DESIGNS[n]
    canvas=np.full((HEIGHT,WIDTH,3),28,np.uint8)
    tiles=[]
    for k in range(n):
        r,c=divmod(k,cols)
        x,y=c*WIDTH//cols,r*HEIGHT//rows
        X,Y=(c+1)*WIDTH//cols,(r+1)*HEIGHT//rows
        f=a if k%2==0 else b
        h,w=f.shape[:2]
        scale=min((X-x)/w,(Y-y)/h)
        w,h=max(1,round(w*scale)),max(1,round(h*scale))
        u,v=x+(X-x-w)//2,y+(Y-y-h)//2
        canvas[v:v+h,u:u+w]=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)
        tiles.append((x,y,X,Y,str(1+k%2)))
    return canvas,tiles

def truth_for(b,tiles):
    x,y=center(b)
    return next(((i,ident) for i,(X,Y,XX,YY,ident) in enumerate(tiles)
                 if X<=x<XX and Y<=y<YY),(None,None))

def evaluate_density():
    d=Detector();refs=enroll(d)
    source=[[(t,f) for t,f in frames(ROOT/'assets'/name,limit=8) if t>=3][:N]
            for name in ('black.mp4','groom.mp4')]
    assert all(len(s)==N for s in source),'Need all 12 source frame pairs'
    data=[];result=[]
    for n in DESIGNS:
        rows=[];prev={}
        for j,((ta,a),(tb,b)) in enumerate(zip(*source)):
            f,tiles=compose(a,b,n)
            start=time.perf_counter()
            det=d.detect(f)
            mid=time.perf_counter()
            matches=match_frame(f,det,refs,prev)
            # Same continuity update as analyze().
            prev={m['id']:m['box'] for m in matches if m['status']=='accepted'}
            end=time.perf_counter()
            counts=Counter(m['status'] for m in matches)
            detected=set();correct=wrong=ambiguous=0
            for m in matches:
                tile,ident=truth_for(m['box'],tiles)
                if tile is not None:detected.add(tile)
                if m['status']=='accepted':
                    correct+=int(m['id']==ident)
                    wrong+=int(m['id']!=ident)
                    ambiguous+=int(sum(t[4]==m['id'] for t in tiles)>1)
            rec={'tiles':n,'frame':j,'source_a_s':ta,'source_b_s':tb,
                 'animal_candidates':len(matches),'detected_source_tiles_proxy':len(detected),
                 'accepted':counts['accepted'],'held':len(matches)-counts['accepted'],
                 'accepted_source_id_correct':correct,'accepted_source_id_wrong':wrong,
                 'accepted_with_duplicated_id_in_scene':ambiguous,
                 'duplicate_holds':counts['duplicate identity candidate'],
                 'detect_ms':round((mid-start)*1000,3),'detect_guard_ms':round((end-start)*1000,3),
                 'status_counts':dict(counts),'detections':matches}
            rows.append(rec);data.append(rec)
            if j==0:
                for m in matches:
                    x,y,X,Y=m['box']
                    cv2.rectangle(f,(x,y),(X,Y),(0,200,0) if m['status']=='accepted' else (0,100,255),2)
                cv2.imwrite(str(ROOT/'results'/f'density_{n}_annotated.jpg'),f)
        total=lambda k:sum(r[k] for r in rows)
        timing=[r['detect_guard_ms'] for r in rows]
        result.append({'tiles':n,'distinct_source_ids':2,'frames':N,
                       'expected_tile_frames':n*N,'animal_candidates':total('animal_candidates'),
                       'detected_source_tiles_proxy':total('detected_source_tiles_proxy'),
                       'accepted':total('accepted'),'held':total('held'),
                       'accepted_source_id_correct':total('accepted_source_id_correct'),
                       'accepted_source_id_wrong':total('accepted_source_id_wrong'),
                       'accepted_with_duplicated_id_in_scene':total('accepted_with_duplicated_id_in_scene'),
                       'duplicate_holds':total('duplicate_holds'),
                       'detect_guard_fps':round(N*1000/sum(timing),2),
                       'p95_detect_guard_ms':round(float(np.percentile(timing,95)),2)})
    out={'scope':'Synthetic tiled copies of two original source streams, no new unique identities, correlated frames; 2-20 tiles, not 2-20 distinct pets. Detection proxy is tile centers, no independent localization/privacy truth. Time excludes decode, composition, highlight selection/encoding, reviews and network.',
         'environment':{'python':platform.python_version(),'opencv':cv2.__version__,'numpy':np.__version__,'cpu_threads':cv2.getNumThreads(),'confidence':MIN_CONF,'legacy_distance':MAX_DIST,'legacy_margin':MIN_MARGIN,'strict_distance':STRICT_DIST,'strict_margin':STRICT_MARGIN,'architecture':platform.machine()},
         'rows':result}
    (ROOT/'results/density.json').write_text(json.dumps(out,indent=2))
    (ROOT/'results/density_events.json').write_text(json.dumps(data,indent=2))
    fields=[k for k in data[0] if k not in ('status_counts','detections')]
    with (ROOT/'results/density_frames.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(data)
    return out

if __name__=='__main__': print(json.dumps(evaluate_density(),indent=2))
