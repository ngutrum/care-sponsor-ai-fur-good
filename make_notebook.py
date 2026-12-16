"""Build notebook with executable cells and exact locally captured outputs."""
import json, pathlib, os, io, contextlib, traceback
root=pathlib.Path(__file__).resolve().parent
cells=[]
def md(t):cells.append({'cell_type':'markdown','metadata':{},'source':t.splitlines(True)})
def code(t):cells.append({'cell_type':'code','metadata':{},'source':t.splitlines(True),'outputs':[],'execution_count':None})
md("""# Care Sponsor — personal rescue moments
**AI Fur Good | competition candidate, 15 Dec 2026.** A local proof of a digital monthly sponsorship flow. Real video inference, fictional case/payments; two public source streams composited with generated tray tags. The demonstration uses a single CPU detector for a sampled scene, a visual appearance classifier with rejection and continuity checks, and motion-ranked clips. This notebook reuses the identical implementation shipped with the app. It has no credentials or real donors.""")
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
""")
md("""## Operating cost (scenario, not measured deployment)
Owner sets price; RM20/share and 3–4 sponsors per pet are examples. USD1/pet/month technology and gross funds at least 10× technology are targets. Processing throughput above is measured locally, not a 20-pet validation. Over a 14-hour day and 30 days a 4-fps camera generates 6,048,000 frames. Device power and network are assumed. No commercial claims from a sandbox. Reference payment fee: https://main.billplz.com/pricing (Basic Auto-Deduct 2.3% + RM1.25). Hosting price reference: https://developers.cloudflare.com/workers/platform/pricing/ . FX is an assumed RM4.18/USD. Applicability and fee quote require actual provider approval.""")
code("""fps=4
frames_month=14*3600*30*fps
measured=results['room']['processing_fps']
print('Monthly frames at 4 fps/camera:',frames_month)
print('Equivalent sequential processing hours at this run throughput:',round(frames_month/measured/3600,1))
# Hypothetical one computer and camera per stream (not a hardware recommendation).
camera=50; compute=300; useful_months=36
power=25*14*30/1000*0.15
hosting_storage_network=1.0
cost=(camera+compute)/useful_months+power+hosting_storage_network
for pets in [10,20]:
    print('Camera /',pets,'pets: modeled USD',round(cost,2),'per pet USD',round(cost/pets,2))
for avg in [0,1,2,3,3.5,4]:
    gross=avg*20;fee=avg*(.023*20+1.25);tech=4.18
    print(f'{avg:3} shares/pet: gross RM{gross:6.2f}, fees RM{fee:5.2f}, tech RM{tech:.2f}, remainder RM{gross-fee-tech:6.2f}, gross/tech {gross/tech:.2f}x')
""")
md("""## Limitations and follow-up
- No real shelter footage, enrollment from different days, 10–20 animal simultaneous load, energy measurement, semantic yawn/play labels, frame-level privacy ground truth or causal funding results. Image background can contribute to matching. Do not claim a safety guarantee from zero observed wrong IDs.
- Review real joint footage, collect independently documented labels, test unknown animals and occlusion, then time employee review. Recheck real donor/share economics across all pets, including zero-support pets, cost and allocation.
- No real payments, live production feed or actual deployment. Instructions in README.md. Full submission requires a working public demo, public notebook, public repo, media attachments and video <=3 minutes. Owner approval and official rules acceptance are outstanding.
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
