# T-170 Error handling policy

Why?
We need predictable retry behavior and failure tracking across both steps without derailing the run.

What needs to be done?
- Define error categories and retry policies.
- Record failures to a separate artifact with context for triage.

How?
- Categories: network, HTTP 4xx/5xx, parse, extraction, write.
- No retries in v1: fail fast per URL; continue processing others.
- Write `failures.csv` with url, reason, category, retries, timestamps.


