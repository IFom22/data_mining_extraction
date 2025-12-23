# T-190 Runbook and README

Why?
Clear docs ensure a new user can run step 1 quickly, then step 2 later, using `cache/` as the interface.

What needs to be done?
- Provide setup and run instructions for both steps and for re-running from cache.
- Include troubleshooting and examples.

How?
- Document default no-arg run (sequential steps); location of cache; how to run extraction-only mode (optional).
- Include sample configs showing:
  - Pagination template: `url_template: "https://site.com/list?page={page}"`, `start_page`, `end_page`, `page_step`
  - Extraction schema: `schema.fields: ["url","title","price","currency","timestamp"]`
- Explain logs and summaries, CSV output path, and failure logging.
- Keep README aligned with actual CLI/config behavior.


