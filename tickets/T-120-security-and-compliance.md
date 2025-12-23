# T-120 Security, robots.txt, compliance

Why?
This program is user-started (not autonomous). For v1, no robots.txt or crawl-delay handling is required.

What needs to be done?
- Disable robots.txt checks by default.
- Keep a simple User-Agent string configurable.
- Document that politeness is user-controlled via config delays if desired.

How?
- Config: `per_domain_delay_seconds` (default 0). Set non-zero if desired.
- No robots handling in v1; no automatic backoff.
- UA string set via config; default generic UA.


