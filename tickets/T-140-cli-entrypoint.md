# T-140 CLI entrypoint (`run` command)

Why?
We need a simple entrypoint that starts working with no arguments and aligns with the stage separation (crawl first, extract later).

What needs to be done?
- Provide a zero-arg command that performs the CRAWLING step only.
- Offer a secondary action/toggle to run EXTRACTING+WRITING from `cache/`.
- Log summaries and exit codes for each mode.

How?
- Binary/script `crawler` (name TBD) with default mode `crawl_only`.
- Optional environment/config to run `extract_from_cache` mode.
- Help text documents modes, config path, and cache/output locations.


