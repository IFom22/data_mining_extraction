# T-160 Performance and concurrency

Why?
We need good throughput in step 1 while respecting site limits and local resource constraints; step 2 should process cached files efficiently.

What needs to be done?
- Implement bounded concurrency, rate limits, and backpressure.
- Add guards for memory/disk usage, especially in `cache/`.

How?
- V1 default: single worker or very small worker pool to keep behavior simple.
- Default config: concurrency=5, per_domain_delay_seconds=0.
- Optional: worker pool with per-domain tokens; global cap driven by config.
- Adjust concurrency based on error/latency thresholds.
- Benchmarks for small/medium workloads; metrics captured in logs.


