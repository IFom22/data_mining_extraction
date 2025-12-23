# T-001 Project overview and scope

Why?
We need a simple, configurable pipeline that fetches HTML (step 1), extracts important data (step 2), and writes CSV (step 3) sequentially. Intermediate artifacts in `cache/` enable fast debugging and handling of larger datasets (target: a few sites × 100+ pages each).

What needs to be done?
- Define system boundaries and responsibilities for: runtime, fetcher, controller, discovery/scope, extraction, writer, config, logging, and cache.
- Confirm that default run performs steps 1→2→3 in sequence and saves intermediates to `cache/`.
- Keep v1 minimal: single-process; no retries, just failed end status; no headless by default; CSV output only.

How?
- Architecture: state-driven pipeline where each step writes/reads artifacts in `cache/`.
- Contracts: fetcher outputs HTML + metadata; extractor inputs those files, outputs normalized records; writer outputs CSV.
- Non-goals (v1): distributed crawling, databases, default browser automation.


