# T-010 Runtime behavior (no-args run)

Why?
Running with zero arguments should start work immediately with sensible defaults and finish all three steps in sequence, while saving intermediate results to `cache/` for fast debugging.

What needs to be done?
- Define default behavior for no-args run: perform CRAWLING → EXTRACTING → WRITING sequentially.
- Read configuration from file if present; otherwise use defaults.
- Emit clear start/stop logs and exit codes.

How?
- No-args command enters states: INIT → CRAWLING → EXTRACTING → WRITING → COMPLETED.
- Config path `config/app.yaml` auto-detected; environment override optional.
- After each step, summarize outputs and cache paths; on final completion, print CSV path.


