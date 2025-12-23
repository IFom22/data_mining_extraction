# T-070 Output writer (CSV)

Why?
We need a reliable way to persist normalized records to CSV from step 2.

What needs to be done?
- Append rows with deterministic headers; handle file creation and quoting.
- Support configurable output path and optional daily partitioning.

How?
- On first write, create CSV with headers; otherwise append only.
- UTF-8, RFC-compliant quoting; atomic writes via temp files.
- One-process guarantee in v1; tests for commas, newlines, and unicode.


