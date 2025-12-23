# T-005 Minimal 3-step pipeline

Why?
We want the simplest possible program: get the data, find important data, write to CSV. Each step completes before the next begins, with cached artifacts between steps for fast debugging and resilience.

What needs to be done?
- Define and implement three sequential steps:
  1) Get the data (fetch HTML) from a pagination URL template
  2) Find important data (extract from HTML using config)
  3) Collect important data to CSV (write normalized records)
- Save intermediate results in `cache/` after each step.
- Provide a single default run that executes steps 1→2→3.

How?
- After step 1, write raw HTML and metadata to `cache/{site_id}/{yyyy-mm-dd}/raw|meta/`.
- After step 2, write normalized records as NDJSON or line-delimited JSON to `cache/{run_id}/records.ndjson`.
- Step 3 reads `records.ndjson` and writes/extends the CSV at the configured output path.
- Keep v1 minimal: single-process, no retries, no headless browser.

