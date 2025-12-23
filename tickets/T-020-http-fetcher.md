# T-020 HTTP/HTML fetcher

Why?
We need robust HTML fetching with retries and sane defaults, and we must persist raw HTML to `cache/` for later extraction.

What needs to be done?
- Implement HTTP client with timeouts, redirects, retries/backoff.
- Allow headers, proxy, and UA via config.
- Save HTML and metadata into structured paths under `cache/`.

How?
- Fetch API: returns {html, final_url, status, fetched_at, content_type}.
- Write to `cache/{site_id}/{yyyy-mm-dd}/raw/{url_hash}.html` and metadata to `meta/{url_hash}.json`.
- No retries in v1: on failure, record failure and continue; metrics: latency, statuses, bytes.


