# Care Sponsor v0.2 — Public independent audit
**Status: review candidate · NOT submitted to Kaggle · NOT production-ready.** Dec 16, 2026. Review this exact branch; the default branch and live demo are v0.1 and are not changed.

Care Sponsor proposes digital recurring sponsorship for rescue pets, centered on two features: individual AI camera-derived, staff-approved silent moments and scheduled Treat & Play. A pet may have several sponsors, and adoption stops the old subscription. Payments, identity/access roles, shelter actions and adoption are simulated; basic welfare never depends on sponsorship.

## Start here
- [Independent audit brief (English)](AUDIT-BRIEF.md)
- [v0.2 implementation report (Vietnamese)](CARE-SPONSOR-G2G4-IMPLEMENTATION-REPORT-2026-12-16.md)
- [Earlier G0/G1 report](CARE-SPONSOR-G0G1-AUDIT-REPORT-2026-12-15.md)
- [Competition writeup draft](Care-Sponsor-Writeup-v0.2.md)
- [160-second demo MP4](Care-Sponsor-Demo-v0.2.mp4) (captioned, no narration)
- [Notebook — locally executed, not a revised Kaggle run](care-sponsor/Care-Sponsor-Kaggle.ipynb)
- [Python implementation & instructions](care-sponsor/README.md) | [Browser implementation](browser/README.md)
- [Raw results and benchmarks](care-sponsor/results/) | [Evidence and QA logs](evidence/)
- [Source changes](SOURCE-CHANGES.patch) | [Changed file manifest](CHANGED-FILES.json)
- [Rules verification history](RULES-VERIFICATION.md) | [Release checklist](RELEASE-CHECKLIST.md) | [Public disclosure notes](PUBLICATION-NOTES.md)

## Historical public v0.1 links (not v0.2)
- [Competition overview](https://www.kaggle.com/competitions/petfinder-ai-fur-good/overview)
- [Rules](https://www.kaggle.com/competitions/petfinder-ai-fur-good/rules)
- [Original live demo](https://ngutrum.github.io/care-sponsor-ai-fur-good/)
- [Original public Kaggle notebook](https://www.kaggle.com/code/ngutrum/care-sponsor-ai-fur-good-cpu-vision?scriptVersionId=383540544)
- [Original 92-second YouTube Unlisted](https://youtu.be/KhAcMzrA4Cc)

## Reproduce
Download or clone this exact branch, verify `sha256sum -c SHA256SUMS` at the checkout root. Then follow care-sponsor/README.md and evidence/REPRODUCE-QA.md. Serve browser/ from a local static server. Do not upload personal footage. 
