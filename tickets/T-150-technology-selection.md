# T-150 Technology selection

Why?
We will use Python only for v1 to keep the implementation minimal and portable.

What needs to be done?
- Lock in Python and choose a minimal set of libraries for HTTP, parsing, config, and CSV.

How?
- Libraries (proposed):
  - requests (HTTP) or httpx (optional)
  - selectolax or lxml/BeautifulSoup (HTML parsing) — extraction step
  - pyyaml (config), csv (stdlib), pathlib/os (filesystem)
  - hashlib (url hash), datetime (timestamps), logging (stdlib)
- No headless browser in v1. Keep dependencies minimal and standard-library-first.


