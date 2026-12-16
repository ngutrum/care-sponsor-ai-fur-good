# Care Sponsor — runnable local competition candidate

**Status**: Local prototype, research demonstration only. No Kaggle entry, external deployment, real payments, partner agreement or hardware purchase. This candidate is not yet a valid submitted entry. Competition participation and formal submission are separate from this public source release. Built for the AI Fur Good challenge, 15 December 2026.

## Download the reproducibility bundle

The Git repository exposes the original source code, notebook, notices and textual evaluation evidence. To run the prototype or notebook, download and extract the complete licensed asset bundle from the [v0.1 release](https://github.com/ngutrum/care-sponsor-ai-fur-good/releases/tag/v0.1). It contains the exact model, short media excerpts, derived videos and the source. The SHA256SUMS file describes that extracted bundle.

## Run it
Requires Python 3.10–3.12, FFmpeg on PATH, ~100 MB free disk plus Python packages. Install dependencies in a fresh virtual environment. The model and short compressed licensed videos are included; no API keys, GPU or external model downloads.
    python -m venv .venv
    # macOS/Linux
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m uvicorn app:app --host 127.0.0.1 --port 7860
Open http://127.0.0.1:7860 on the same machine. On Windows activate .venv\Scripts\activate and install FFmpeg separately. Do not expose this process to the internet without the public deployment work below. A sample source is a recorded simulation, never a live feed.

## Judge walk
1. Sponsor Noor (RM20 simulated), add Luna for RM36 if desired.
2. In the lab select the two-pet composite and click Run AI analysis. Wait for actual CPU execution. The result includes two silent cropped candidate clips if enough frames pass checks.
3. View the selected pet's clip; switch to Sponsor B and confirm access is denied until B supports that same pet.
4. Test adoption in Staff controls; both mock renewals stop, subsequent clip requests fail, and the reusable marker becomes linked to a third waiting pet. An existing discounted pet remains at its approved rate.
5. Change 12:00/17:30 to simulate the care windows; the schedule is a UI simulation, not an all-day recorder.
6. For fresh data, upload a video up to 30 MB starting with a visible animal, inspect the detected first frame and choose up to two candidates. The pipeline processes at most 30 seconds, with independently rechecked sampled output frames. Fresh diagnostic results never attach to the fictional sponsored pet profiles. If no confident subject is found, the system refuses.
7. In Funding calculator adjust 3–4 sponsors per pet and target cost USD1, with shelter-defined price. RM20 is an illustration only. No conversions or actual donations measured.

## Reproduce
Run from the extracted root:
    python benchmark.py
    python tests/test_app.py
The first command produces results/benchmark.json, raw per-frame events, silent selected clips. Local browser acceptance uses Chromium + Playwright (optional test dependency) and a local server; see tests/browser_walk.py. The notebook imports identical vision and benchmark code, using the included assets/models package. See MEDIA.md for attribution and provenance.

## Important limitations
- The main and later challenge clips are composites with real open-source footage and synthetic tag positions, not shared shelter footage. The same two pets and backgrounds are present in both. The evaluation is a frame-level proxy, not an independent event or multi-day generalization study. The other two public videos demonstrate natural difficulties.
- The model is an actual neural object detector and an appearance-matching baseline. It uses bounding boxes, not instance masks, and recognizes candidates by appearance and continuity. It can fail on occlusion, similar animals, background changes, undetected people and unseen animals. Motion scoring is a highlight proxy; it does not detect yawns or reliably classify play or emotions. No audio.
- Public replay / virtual camera only. No true real-time end-to-end deployment, timestamped care log, automated notification service, multi-camera scheduler, production security, or payment integration. The session switch and controls are deliberately fictional, not authentication. Uploaded personal media is inappropriate here. Model-generated candidate clips are not independently human-verified for a real release. Already delivered video cannot be recalled.
- No actual 10–20 pet simultaneous benchmark, all-day energy meter or Malaysian conversion trial. USD1/pet/month and ≥10× gross funding/tech cost are targets. Measured prototype CPU throughput cannot establish device lifetime or production economics.

## Release status

This repository is an experimental open-source prototype for the PetFinder.my AI Fur Good competition. It is not affiliated with, endorsed by, or operated by PetFinder.my or any real shelter. Do not deploy to the public internet or upload private footage without additional security and privacy engineering. The included model and sample footage are independently licensed. No actual payment or live camera is connected.

## Licenses
Original project source: Apache-2.0 (see LICENSE). Original project documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The notebook's original code cells are Apache-2.0; original text is CC BY 4.0. The upstream model, upstream adapter and third-party media retain their existing licenses. See MEDIA.md.

The captioned Walkthrough.mp4 combines actual local UI screenshots and actual processed footage; Cover.jpg is the media-gallery cover.
