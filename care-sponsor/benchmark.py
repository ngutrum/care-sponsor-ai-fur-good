"""Development + separate later slice of a simulated room. No shelter claims."""
from vision import *
import json,platform
from collections import Counter
def enroll(detector):
    refs=ReferenceBank(species={"1":"cat","2":"cat"})
    for t in [0,1,2]:
        f,ds=inspect(ROOT/'assets/room.mp4',detector,t)
        for z in ds:
            if z['class']=='person' or z['score']<MIN_CONF:continue
            k='1' if center(z['box'])[0]<f.shape[1]/2 else '2'
            refs.setdefault(k,[]).append(descriptor(f,z['box']))
    if len(refs)!=2:raise RuntimeError('Enrollment incomplete')
    return refs

def score(r,swap):
    base=correct=wrong=abstain=wrongbase=appearance=appearance_wrong=0;frame_targets=2*r['frames'];kept=0
    for e in r['events']:
        true_left='1' if e['time']<swap else '2'
        for z in e['detections']:
            truth=true_left if center(z['box'])[0]<480 else ('2' if true_left=='1' else '1')
            if z['baseline']:
                base+=1;wrongbase+=int(z['baseline']!=truth)
            if z['id'] is not None:
                appearance+=1;appearance_wrong+=int(z['id']!=truth)
            if z['status']=='accepted':
                kept+=1;correct+=int(z['id']==truth);wrong+=int(z['id']!=truth)
            else:abstain+=1
    return {'frames':r['frames'],'expected_pet_frames':frame_targets,'tray_predictions':base,'tray_wrong':wrongbase,'appearance_candidates':appearance,'appearance_wrong':appearance_wrong,'accepted':kept,'accepted_correct':correct,'accepted_wrong':wrong,'held_detections':abstain,'coverage_proxy':round(correct/frame_targets,3) if frame_targets else None,'processing_fps':r['fps_processed'],'elapsed_s':r['seconds'],'highlights':r['highlights']}

def evaluate(write_clips=True):
    detector=Detector('nano');refs=enroll(detector)
    out={}
    for name,swap,skip,dur in [('room',6,2.25,12),('holdout',2.5,0,5)]:
        r=analyze(ROOT/'assets'/f'{name}.mp4',detector,refs,ROOT/'results'/name,limit=dur,skip_before=skip,write_clips=write_clips)
        out[name]=score(r,swap)
        (ROOT/'results'/f'{name}_events.json').write_text(json.dumps(r,indent=2))
    # Negative stress: two different source videos, no registered identity should match.
    out['unknown_challenges']={}
    for name in ['cats','puppies']:
        r=analyze(ROOT/'assets'/f'{name}.mp4',detector,refs,ROOT/'results'/('unknown_'+name),limit=12,write_clips=False)
        counts=Counter(z['status'] for e in r['events'] for z in e['detections'])
        candidates=sum(counts.values())
        frames_detected=sum(bool(e['detections']) for e in r['events'])
        out['unknown_challenges'][name]={
            'sampled_frames':r['frames'],'frames_with_animal_candidates':frames_detected,
            'frames_without_animal_candidates':r['frames']-frames_detected,
            'animal_candidates':candidates,'held_candidates':candidates-counts['accepted'],
            'false_accepted_candidates':counts['accepted'],'candidate_statuses':dict(counts),
            'selected_highlights':len(r['highlights']),
            'interpretation':'No detected animal candidates; rejection not tested.' if not candidates else
                             'Guard outcomes conditional on detected candidates; not an independent event estimate.'}
        (ROOT/'results'/f'unknown_{name}.json').write_text(json.dumps(r,indent=2))
    out['environment']={'python':platform.python_version(),'opencv':cv2.__version__,'cpu_threads':2,'numpy':np.__version__,'output_fps':FPS,'thresholds':{'confidence':MIN_CONF,'legacy_distance':MAX_DIST,'legacy_margin':MIN_MARGIN,'strict_distance':STRICT_DIST,'strict_margin':STRICT_MARGIN}}
    out['limitations']='Position-derived truth on synthetic side-by-side room only. Counts are correlated frame-level proxies, not independent real animal events. Detector misses and background bias remain. No behavioral class labels.'
    (ROOT/'results/benchmark.json').write_text(json.dumps(out,indent=2));return out
if __name__=='__main__':print(json.dumps(evaluate(),indent=2))
