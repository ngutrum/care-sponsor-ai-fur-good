"""Four extra licensed unfamiliar source clips; no retuning, no manual labels.
Source-level diagnostic only: the titles/authors document separate scenes,
not a verified identity registry. Adjacent frames are correlated.
"""
from collections import Counter
import json
from vision import ROOT, Detector, analyze
from benchmark import enroll

SOURCES=('tuxedo','larry','batumi','tonkinese')
def evaluate_sources():
    d=Detector();refs=enroll(d)
    records=[]
    for name in SOURCES:
        r=analyze(ROOT/'assets/challenges'/f'{name}.mp4',d,refs,
                  ROOT/'results'/('source_'+name),limit=12,write_clips=False)
        counts=Counter(z['status'] for e in r['events'] for z in e['detections'])
        nf=sum(bool(e['detections']) for e in r['events'])
        row={'name':name,'frames':r['frames'],'frames_with_candidates':nf,'frames_without_candidates':r['frames']-nf,
             'animal_candidates':sum(counts.values()),'accepted_to_existing_profiles':counts['accepted'],
             'held_candidates':sum(counts.values())-counts['accepted'],
             'status_counts':dict(counts),'person_proposals':sum(e['persons'] for e in r['events']),
             'diagnostic_highlights':len(r['highlights']),'processing_fps':r['fps_processed']}
        records.append(row)
        (ROOT/'results'/f'source_{name}_events.json').write_text(json.dumps(r,indent=2))
    out={'scope':'Four separately published unfamiliar source clips, assumed unrelated to two enrolled fixture identities. Previously inspected development sources; strict thresholds tuned on G0/G1 diagnostics. Not untouched. Counts are frame-level diagnostics, not independent identity events. No release or export of generated clips. No manual annotations or independent ground truth.',
         'rows':records}
    (ROOT/'results/source_challenges.json').write_text(json.dumps(out,indent=2))
    return out
if __name__=='__main__': print(json.dumps(evaluate_sources(),indent=2))
