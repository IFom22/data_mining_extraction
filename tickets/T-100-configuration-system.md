# T-100 Configuration system

Why?
We need a single source of truth for runtime, fetcher, controller, extraction, writer, and cache, with validation and defaults.

What needs to be done?
- Define global config and per-site configs with schema validation.
- Include cache paths and toggles for which step(s) to run.

How?
- Files: `config/app.yaml`, `configs/sites/*.yaml`.
- Keys (v1 minimal):
  - url_template (string with `{page}` placeholder), start_page, end_page, page_step (default: 1)
  - per_site_max_pages (default: 150)
  - per_domain_delay_seconds (default: 0)
  - concurrency (default: 5; small and safe)
  - fetch timeout seconds (default: 15)
  - cache base path (`cache/`)
  - output CSV path
  - extraction schema (provided entirely in config; field order = CSV header)
  - run mode (default: sequential all steps)
- Validate on load; provide defaults and print effective config on start.


