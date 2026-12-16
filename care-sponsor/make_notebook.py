"""Build notebook with executable cells and exact locally captured outputs."""
import json, pathlib, os, io, contextlib, traceback
root=pathlib.Path(__file__).resolve().parent
cells=[]
def md(t):cells.append({'cell_type':'markdown','metadata':{},'source':t.splitlines(True)})
def code(t):cells.append({'cell_type':'code','metadata':{},'source':t.splitlines(True),'outputs':[],'execution_count':None})
md("""# Care Sponsor — personal rescue moments
**AI Fur Good | internal v0.2 candidate, 16 Dec 2026; not submitted or published.** A local proof of a digital monthly sponsorship flow. Strict species/appearance gate proposes candidates, staff review is required for any sponsor replay. Fresh uploads stay isolated. Real video inference, fictional case/payments; two public source streams composited with generated tray tags. The demonstration uses a single CPU detector for a sampled scene, a visual appearance classifier with rejection and continuity checks, and motion-ranked clips. This notebook reuses the identical implementation shipped with the app. It has no credentials or real donors.""")
code("""# In Kaggle attach the public reproducibility bundle (extracted folder, not a private dataset).
# Kaggle input mounts are read-only; copy the required source/assets to a writable directory.
from pathlib import Path
import sys, shutil, hashlib, json
candidates=[Path.cwd(),Path('/kaggle/working/care-sponsor')]
if Path('/kaggle/input').is_dir():
    candidates+= [p.parent for p in Path('/kaggle/input').rglob('vision.py')]
root=next((p for p in candidates if (p/'vision.py').exists() and (p/'models/nanodet.onnx').exists()),None)
assert root is not None, 'Attach the extracted Care Sponsor bundle containing vision.py, benchmark.py, models and assets.'
if str(root).startswith('/kaggle/input/'):
    dst=Path('/kaggle/working/care-sponsor')
    shutil.copytree(root,dst,dirs_exist_ok=True);root=dst
sys.path.insert(0,str(root))
sha=hashlib.sha256((root/'models/nanodet.onnx').read_bytes()).hexdigest()
assert sha=='4b82da9944b88577175ee23a459dce2e26e6e4be573def65b1055dc2d9720186'
print('Verified model SHA-256',sha)
print((root/'MEDIA.md').read_text())""")
md("""## Method and honest split
The first 0–2 seconds of the composite room provide labeled enrollment examples from known source tiles. The later development query begins at 2.25 s; the separate five-second later slice uses the same two individuals and backgrounds. Virtual markers stay at fixed tray positions as the animal source tiles swap. A baseline assigns the nearest marker; the checked pipeline uses visual descriptors plus spatial continuity, holds overlaps, low confidence, and uncertain identity. For diagnostic comparison only, the two natural overlap videos contain different individuals. Counts describe correlated sampled frames, not independent events, and slot-derived truth does not verify localization or privacy. Creative highlights are motion scores, not a trained semantic behavior classifier.""")
code("""from benchmark import evaluate
results=evaluate(write_clips=True)
print(json.dumps(results, indent=2))""")
code("""for key in ['room','holdout']:
    a=results[key]
    print(key, ': tray-only wrong', a['tray_wrong'], '/', a['tray_predictions'],
          '| guarded wrong', a['accepted_wrong'], '/', a['accepted'],
          '| covered', a['accepted_correct'], '/', a['expected_pet_frames'])
# Held-out slice still shares individuals and backgrounds; no confidence bound or real release guarantee.
print('Unknown-source stress:', results['unknown_challenges'])
# No-candidate frames are misses, not successful rejection; report conditional outcomes separately.
""")
md("""## Synthetic duplicate-source density stress
Fixed 2/4/6/10/15/20 tile grids from the same two licensed sources. This is a detector-plus-guard stress test on correlated copied imagery, not a validation of distinct pet identities. Accepted IDs with duplicate source presence are flagged as a risk even when source attribution agrees. Timing excludes decoding, composition, encoding and staff review.""")
code("""from benchmark_density import evaluate_density
density=evaluate_density()
print(json.dumps(density,indent=2))""")
md("""## Previously inspected unfamiliar-source development challenge
Four G0/G1 clips produced 26/185 unexpected accepted candidates under the previous policy. They are now development inputs; the v2 threshold was selected on prior results and species consistency added. No claim of untouched generalized performance.""")
code("""from benchmark_sources import evaluate_sources
sources=evaluate_sources()
print(json.dumps(sources,indent=2))""")
md("""## Fresh independent-source photographs
Ten separately published CC BY 4.0 source photos, locked before first evaluation, compare legacy and strict policies on identical detector proposals. Presumed unfamiliar sources, not a verified registry or temporal identity test. No post-test tuning. Missing detections do not demonstrate successful rejection.""")
code("""from benchmark_fresh import evaluate_fresh
fresh=evaluate_fresh()
print(json.dumps({k:v for k,v in fresh.items() if k!='rows'},indent=2))
for row in fresh['rows']:
    print(row['source'],row['candidates'],row['legacy_unexpected_matches'],row['strict_unexpected_matches'],row['guard_status'])
""")
md("""## Operating costs per 1,000 MAU: scenarios, not forecasts
All amounts hypothetical except local CPU elapsed times. Real occupancy, conversion, energy, staff pay/time, connectivity and payment approval are unmeasured. A $1 per pet-month technology target may fail at low occupancy. The strict policy trades coverage for fewer false accepts; staff reviews every released candidate.""")
code("""from economics import evaluate_economics
economics=evaluate_economics()
print(json.dumps(economics,indent=2))""")
md("""## Limitations and follow-up
- No real shelter footage, enrollment from different days, real 10–20 distinct-animal simultaneous load, energy measurement, semantic yawn/play labels, frame-level privacy ground truth or causal funding results. Image background can contribute to matching. Do not claim a safety guarantee from zero observed wrong IDs.
- Review real joint footage, collect independently documented labels, test unknown animals and occlusion, then time employee review. Recheck real donor/share economics across all pets, including zero-support pets, cost and allocation.
- No real payments, live production feed or actual deployment. Sponsor release is a sandbox-only staff-reviewed gate, not a production authentication claim. Instructions in README.md. Full submission requires a working public demo, public notebook, public repo, media attachments and video <=3 minutes. Owner confirms rules acceptance; formal submission and publication of this revision remain unauthorized.
""")
# Execute same cells using the local environment and capture reproducible outputs.
os.chdir(root);env={'__name__':'__notebook__'}
n=0
for c in cells:
 if c['cell_type']!='code':continue
 n+=1;buf=io.StringIO()
 with contextlib.redirect_stdout(buf):exec(''.join(c['source']),env)
 c['execution_count']=n;c['outputs']=[{'output_type':'stream','name':'stdout','text':buf.getvalue().splitlines(True)}]
nb={'cells':cells,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python','version':'3.12'}},'nbformat':4,'nbformat_minor':5}
for i,c in enumerate(cells):c['id']=f'care-{i:03}'
(root/'Care-Sponsor-Kaggle.ipynb').write_text(json.dumps(nb,indent=1));print('Notebook executed:',n,'code cells')
