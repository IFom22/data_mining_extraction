# T-080 Persistence and state (cache, resume)

Why?
We want to avoid re-fetching content, enable resuming runs, and bridge step 1 and step 2 via a shared cache.

What needs to be done?
- Create a `cache/` directory structure and write raw HTML + metadata.
- Persist visited set and queue checkpoints for resume.
- Store a run manifest listing seeds, limits, and outputs for step 2.

How?
- Paths: `cache/{site_id}/{yyyy-mm-dd}/raw/{url_hash}.html`, `meta/{url_hash}.json`, and `cache/{run_id}/manifest.json`.
- Periodically snapshot visited/counters to `cache/{run_id}/state.json`.
- V1: keep it simple—no Bloom filter or DB; use plain files with clear naming.


