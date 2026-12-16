# Care Sponsor — A Little Care. A Closer Connection.

**A digital monthly sponsorship prototype for PetFinder.my AI Fur Good.** 

## Why this matters

Shelters need predictable funding, not just attention. Someone who cannot adopt can still support a waiting animal each month. Care Sponsor connects that contribution with two simple experiences: a personal camera-derived moment and a predictable daily Treat & Play routine. A sponsor chooses a pet, can share its monthly support with other people, and can support multiple pets at an illustrative bundle discount. When an animal is adopted, its sponsorship ends; the sponsor can choose another or stop. The shelter sets the contribution. We do not claim the fictional pets are live listings.

## Data science and modeling (30%)

Our real CPU computer-vision pipeline uses the permissively licensed NanoDet ONNX detector, per-animal LAB appearance histograms, species agreement, temporal continuity, and rejection on weak confidence, overlap, ambiguous margins or duplicate identities. The nearest-tray/marker assignment is our non-learning baseline; visual candidate matching is the comparator. Generated AprilTags demonstrate reusable enrollment markers rather than reliable identity tracking. We rank sufficiently continuous accepted crops by motion; we do not classify smiles, yawns, emotions or actual play. All proposed sponsor clips require staff review and can be held or revoked. Fresh diagnostic uploads never enter sponsored profiles.

We use two independently licensed source videos to create controlled tray swaps, enrollment and query segments with known source-slot labels. A later same-source slice is a challenge, not independent generalization. Counts below are correlated sampled frames, not independent animal events; they do not establish privacy or identity safety.

| Test | Baseline / previous policy | Strict candidate |
|---|---:|---:|
| Room, source-slot wrong assignments | Tray 43/72 | 0/20 accepted; coverage 20/78 |
| Later same-source slice | Tray 11/31 | 0/11 accepted; coverage 11/40 |
| Four previously inspected unfamiliar clips | 26/185 unexpected accepts | 0/185 |
| Ten new licensed source photos, thresholds locked beforehand | 4/13 unexpected accepts | 0/13 |

Nine of ten fresh photos yielded animal proposals; the other was a detector miss. A separate unfamiliar-cats video yielded zero detections over 48 frames: rejection was **not** tested. The puppies clip generated 22 candidates, all held. The new species and strict distance/margin policy trades coverage for fewer unexpected matches: prior room and later coverage 83% and 70% fell to 26% and 28%, respectively. Detector class mismatch held many Noor frames; only Luna obtained a room highlight. Unknown animals, similarly colored pets and occlusion remain hard. Learned re-identification and a 120-independent-event test are not validated.

A synthetic duplicate-source stress at 2, 4, 6, 10, 15 and 20 tiles measured detector/guard throughput of roughly 11–14 sampled frames/second on local CPU. The larger scenes produced no accepted IDs. Only two distinct source animals were copied; this does not validate ten or twenty distinct pets per camera, real all-day capacity or actual power. The public-ready notebook reuses the Python source and produces raw per-frame outcomes, example outputs, new-source diagnostics and costs; all seven code cells were executed locally. We will publish the aligned version only after approval.

## Impact and viability (30%)

The payer is a monthly sponsor, not an advertiser or the shelter. A shared RM20 contribution is an example, not a mandated price; three to four shares yield RM60–80/month per pet before costs. The shelter would be the recipient, using its own approved payment arrangement, not a wallet held by Care Sponsor. Every charge and ledger event in the prototype is simulated. Malaysian precedents include PAWS Animal Welfare Society's pet sponsorship and SPCA Selangor's monthly giving. These are precedents, not partners or measured demand.

Shelters already give essential meals, water, health care, appropriate enrichment and rest independently of fundraising. Extra treats or play are approved by carers at two fixed local windows (12:00 and 17:30). A shelter can mark an activity unsuitable. We invite: “Help us provide consistent care and a little extra joy for more waiting pets.” Support counters show coverage without blaming donors or withholding welfare. No voice calls or interaction with feeders.

Staff reviews identity, other pets and people before releasing a candidate. No approved clip means no sponsor clip; fresh uploads are lab-only. Adoption, cancellation, failed payments and revocation change demo entitlements; another person's subscription cannot confer access. In a real deployment this requires server-enforced authorization, safe capture zones and retention controls. Static demo assets are downloadable and the role switch is deliberately simulated. No actual sponsor, pilot, survey, staff time or willingness-to-pay result is claimed.

## Functionality and UX (20%)

Both a runnable local Python application and a static browser candidate use genuine inference. The browser performs ONNX WASM inference on-device rather than sending the video to an API, including short fresh-input diagnostics with initial candidate selection. Staff can preview, approve with two attestations, withhold, revoke, record a care window, and mark an animal adopted. Sponsor A/B share only approved pet replay in the sandbox. Invalid inputs and missing candidates can abstain. The two-feature sponsor view stays separate from the diagnostic lab. Forty actual local API checks pass; Chromium desktop and mobile viewport acceptance passed with fresh video, review, revocation, sponsor separation, lifecycle and funding scenarios. Actual iPhone Safari remains untested.

## Operating costs and margin (10%)

There is no metered inference API or paid hosting in the local prototype. The included static build runs on the visitor's CPU. Deployment economics are deliberately separate. Illustrative hardware: $50 camera plus $300 compute per camera, 36-month life, 25 W for 14 hours/day at $0.15/kWh, $1 monthly network/storage/hosting allocation. Monthly estimates: $12.30 per camera; $6.15/pet at two pets, $2.46 at five, $1.23 at ten, $0.61 at twenty. Our $1/pet-month technology target is **not achieved or validated** in real shelters. High occupancy is unverified. Payment example: Billplz public list price 2.3% + RM1.25 per successful monthly contribution, subject to actual merchant approval and terms. Exchange assumption RM4.18/$.

| Per 1,000 monthly users; 100 eligible pets; hypothetical ten pets/camera | Low | Example |
|---|---:|---:|
| Monthly sponsors | 20 (2%) | 200 (20%) |
| Gross RM | 400 | 4,000 |
| Payment fees RM | 34.20 | 342 |
| Tech RM | 514.02 | 514.02 |
| Review labor RM | 187.50 | 187.50 |
| Remaining before actual care RM | -335.72 | 2,956.48 |

Review assumption: at most one proposal/pet/day, half produce proposals, 45 seconds to review at RM10/hour; every proposed release is reviewed. All conversion, wages, electricity, lifetime and hardware are scenario inputs, not measured. The calculator exposes low occupancy, conversion, hours and review assumptions; the notebook includes full sensitivity. No profit, shelter receipts or market adoption are claimed.

## Demo and deployment (10%)

The captioned video shows the actual browser states, an actual silent motion highlight, HOLD, adoption and cost scenarios. The next step after competition would be one controlled, approved shelter pilot to measure review time, footage quality, real donor interest and costs. We target Budget Deployment with bounded on-device inference, and Premium Feature with recurring personal moments; Community Engagement is a potential benefit, not measured participation. Our priority is trustworthy, predictable support rather than a promise of a clip every day.

**Sources:** PAWS https://www.paws.org.my/ · SPCA Selangor https://www.spca.org.my/ · Billplz https://www.billplz.com/pricing · Full media, source, methods, limits and license details accompany the reproducible notebook and code.
