# T-015 Program states and pipeline flow

Why?
We need clear stages for a simple sequential flow: fetch → extract → write, with caching between steps to avoid long reruns during debugging and large-data handling.

What needs to be done?
- Define program states and transitions across the pipeline.
- Execute steps in order: CRAWLING → EXTRACTING → WRITING.
- Save intermediate artifacts in `cache/` between steps.
- Ensure resumability and visibility of progress between stages.

How?
- States: INIT → CRAWLING → EXTRACTING → WRITING → COMPLETED | FAILED. Allow STOPPING/PAUSED transitions on demand.
- Default run (no args): execute all three steps sequentially, persisting outputs to `cache/` after each step.
- Optional future: flags to run a single step using existing `cache/` artifacts.
- Cache layout: `cache/{site_id}/{yyyy-mm-dd}/raw/{url_hash}.html` and `cache/{site_id}/{yyyy-mm-dd}/meta/{url_hash}.json`.
- Record a run manifest: `cache/{run_id}/manifest.json` with seeds, limits, and timing to support step 2.

