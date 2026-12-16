# Care Sponsor — v0.2 local competition candidate

**HOLD — internal G2–G4 candidate, not submitted or published.** The Owner joined and accepted the competition rules. The public v0.1 Pages, Kaggle notebook, draft and 92-second video are unchanged. This version is a working prototype, not production software, and is not affiliated with PetFinder.my or any shelter.

## Run and reproduce
Python 3.10–3.12 and FFmpeg on PATH. From this directory:
```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 7860
```
Open http://127.0.0.1:7860. Windows: activate .venv\Scripts\activate. The included ONNX model and licensed inputs require no GPU or paid API.
```sh
python benchmark.py
PYTHONPATH=. python tests/test_app.py
python benchmark_density.py
python benchmark_sources.py
python benchmark_fresh.py
python economics.py
python make_notebook.py
```
Each command writes machine-readable results. The notebook reuses the same code, executes locally, and is supplied with outputs; attach this source/asset folder when publishing to Kaggle. See MEDIA.md, results, and WELFARE-AND-STAFF.md. For the separate static WASM implementation see ../browser/README.md in the audit bundle.

## Acceptance walk
1. Select Sponsor A, choose Luna and simulate monthly payment success (RM20 example); failed payment must not grant access.
2. Run the two-pet recorded composite through real inference. Luna can obtain a motion-highlight candidate; Noor is held. Sponsor A sees no unapproved replay.
3. Switch Staff demo role. Review the candidate, inspect the replay, check identity and absence of other pets/people, then approve. Switch back to Sponsor A: Luna can be viewed. Sponsor B has no replay until independently supporting Luna. Staff HOLD/revoke removes both access paths in this sandbox.
4. Staff records one of the two Malaysia-time (12:00 / 17:30) care windows. Basic care is unconditional, extra enrichment is welfare-approved, with no repeated purchase or voice.
5. Mark Luna adopted as Staff. Her old subscriptions end, her old replay cannot be requested, and the reusable marker may be associated with a new fictional waiting pet. The sponsor may choose another pet, or stop; no silent transfer. Remaining discounted subscriptions preserve their price.
6. Upload a short, non-private test file (max 30MB; analyze at most 30 seconds), inspect its first frame and choose detected animals. Fresh results stay isolated from sponsor profiles. Invalid input or no confident subject must not deliver a clip.
7. Funding scenario: select 100 eligible pets / 1,000 MAU, occupancy, conversion, hours, and review incidence. These are assumptions, not real costs or funds.

## Evidence and limits
CPU benchmark: room 20/78 covered, later same-source slice 11/40; all accepted IDs agree with source-slot proxy. Four known development negative sources: 0/185 unexpected accepted candidates under strict vs 26/185 previously. Ten fresh source photos: 0/13 vs 4/13 under legacy; one source had no detection. Unknown cats 0 detections/48 frames (rejection untested); puppies 22/22 detected candidates held. Not independent event estimates, identity registry, or privacy guarantees. Species mismatch held many Noor frames. 10–20 tile stress duplicates only two source identities and releases zero candidates at 4+ tiles; not deployment validation. See raw logs and density metrics.
No live camera, semantic yawn/laughter detection, guaranteed daily clip, actual staff action or payment, secure authentication, server entitlement, privacy guarantee, production delivery, staff/field/energy/WTP measurements, or legally approved payment rail. Mock role changes are intentional. Do not upload sensitive footage. Staff can still err, and previously viewed or saved footage cannot be recalled. Browser public assets are downloadable; client gating is demonstration only. No real pet welfare, money or adoption claims. No claim that $1/pet/month has been reached in real shelters.

## Licenses
Original code Apache-2.0, original documentation CC BY 4.0. Model, adapter, runtime and source media retain their original licenses; MEDIA.md and third-party notices identify all sources. The working source is public-ready only after Owner approval and final checks.
