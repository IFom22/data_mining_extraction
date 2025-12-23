# T-030 Crawl controller (queue, politeness)

Why?
We need to manage the crawl lifecycle efficiently for a few sites × 100+ pages using pagination templates, finishing step 1 quickly and producing cache artifacts.

What needs to be done?
- Implement queueing and stop conditions based on pagination ranges.
- Produce a run summary and manifest for step 2 to consume.

How?
- Seeds come from `url_template` + page range (see T-040); dedupe by canonical URL.
- No robots or politeness by default; optional per-domain delay can be set to 0.
- Stop when page range is exhausted or `per_site_max_pages` reached; write `manifest.json` into `cache/{run_id}/`.
- Expose stats: queued, visited, failed, elapsed; backpressure on error spikes.
- V1 simplicity: single-process with modest parallelism (or even single worker); no distributed components.


