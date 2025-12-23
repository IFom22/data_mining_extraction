# T-040 URL pagination and scope rules

Why?
We need to generate page URLs dynamically from a provided main URL by changing only the page number, keeping step 1 fast and predictable.

What needs to be done?
- Support a simple pagination template provided in config.
- Generate a list of URLs by substituting a page number into the template for a specified range.
- Optional include/exclude filters for scope control.

How?
- Use a template with a `{page}` placeholder, e.g. `https://site.com/list?page={page}`.
- Config keys per site:
  - `url_template` (string with `{page}`)
  - `start_page` (int), `end_page` (int), `page_step` (int, default 1)
  - optional `include_patterns` / `exclude_patterns` (simple substrings or regex)
- Generate pages `start_page..end_page` and deduplicate.
- No HTML link discovery in v1; no sitemaps/RSS.


