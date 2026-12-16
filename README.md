# Care Sponsor — browser-only competition sandbox

This is an independent experimental prototype for PetFinder.my AI Fur Good, not PetFinder.my's product or a real shelter system. No payment, sign-in, real sponsor/animal records, or server-side entitlement exists. Sponsor A/B and the payment ledger are simulated in memory. Reloading the page resets the demo.

The NanoDet model runs on the visitor's device through the pinned ONNX Runtime Web 1.22.0 WASM CPU backend. Uploaded videos stay in a local temporary object URL; no upload or inference API exists. Bounded motion-selected crop sequences are replayed as silent image frames, not encoded downloadable videos. The browser variant uses confirmed initial fixture slots; the original Python benchmark decodes actual synthetic AprilTags. Neither system validates real shelter identity, human privacy or semantic behavior. Browser latency and device compatibility vary. There is no claim of actual live monitoring or all-day multi-pet throughput.

Code Apache-2.0; original documentation CC BY 4.0. NanoDet model Apache-2.0 (NANODET-LICENSE); ONNX Runtime Web MIT and accompanying third-party notices unchanged. Licensed video excerpts were re-encoded from the public release to silent VP9 WebM (MEDIA.md). The reproducible Python implementation and complete model/media package are at https://github.com/ngutrum/care-sponsor-ai-fur-good/releases/tag/v0.1. The browser-only implementation is separate from the Python implementation.

Local testing: serve this directory using `python -m http.server` and open the URL. On Chrome or a modern compatible browser, run the AI lab, try selecting a short licensed video, and use simulated sponsor controls. No external service/API key is required.
