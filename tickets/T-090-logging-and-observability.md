# T-090 Logging and observability

Why?
We need actionable visibility into progress and failures across both steps.

What needs to be done?
- Emit simple, human-readable logs and end-of-step summaries.
- Provide basic per-domain counts and error categorization.

How?
- Include minimal context (run_id, site_id) in logs.
- Summaries show pages fetched, failures, and CSV rows written.
- Console-only in v1; no JSON logs or external metrics sinks.


