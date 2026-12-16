"""Frozen external-source photo challenge; explicitly not independent ID registry.
One image per separately published source, not correlated video frames.
Thresholds selected on old G0/G1 clips before these images were evaluated.
No manual labels from competition datasets, no fitting on these images.
"""
import hashlib,json
from collections import Counter
from benchmark import enroll
from vision import ROOT, Detector, match_frame, cv2, STRICT_DIST, STRICT_MARGIN

def evaluate_fresh():
    d=Detector();refs=enroll(d)
    sources=json.loads((ROOT/'assets/fresh/PROVENANCE.json').read_text())
    rows=[]
    for p in sources:
        if p['status']!='PASS':continue
        path=ROOT/p['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==p['sha256']
        im=cv2.imread(str(path));assert im is not None
        ds=d.detect(im)
        a=match_frame(im,ds,refs,{},policy='legacy')
        b=match_frame(im,ds,refs,{},policy='guarded')
        rows.append({'source':p['key'],'sha256':p['sha256'],'candidates':len(a),'legacy_unexpected_matches':sum(r['status']=='accepted' for r in a),'strict_unexpected_matches':sum(r['status']=='accepted' for r in b),'guard_status':dict(Counter(r['status'] for r in b)),'legacy_rows':a,'strict_rows':b})
    out={'scope':'Separately published new images presumed unfamiliar to fixture cats; source-level challenge, no identity registry or video temporal test. No post-test threshold change. Detector misses are not successful rejections. All candidate matches are diagnostic, never released.',
        'strict_distance':STRICT_DIST,'strict_margin':STRICT_MARGIN,'sources':len(rows),'sources_with_candidates':sum(x['candidates']>0 for x in rows),
        'candidates':sum(x['candidates'] for x in rows),'legacy_unexpected_matches':sum(x['legacy_unexpected_matches'] for x in rows),'strict_unexpected_matches':sum(x['strict_unexpected_matches'] for x in rows),'rows':rows}
    (ROOT/'results/fresh_sources.json').write_text(json.dumps(out,indent=2))
    return out
if __name__=='__main__':print(json.dumps(evaluate_fresh(),indent=2))
