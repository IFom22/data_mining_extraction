# T-050 Extraction framework (config-driven, dynamic)

Why?
Sites differ, so we need dynamic, per-site configs to extract important fields without code changes, running as step 2 over cached HTML.

What needs to be done?
- Load site configs and extract fields from `cache/.../raw/*.html`.
- Map results to a normalized schema with fallbacks and transforms.
- Isolate failures and log context for debugging.

How?
- Config per site in `configs/sites/{site}.yaml` (or JSON).
- Support CSS/XPath/regex, attributes, and transforms; optional page-type detection.
- Output normalized records and an extraction log for each processed file.


