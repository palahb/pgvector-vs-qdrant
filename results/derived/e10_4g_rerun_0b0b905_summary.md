# E10 memory limits

Verdict: **valid**; results read: 6; cells with data: 2; excluded: 0.

Mean ± standard deviation over repetitions of whole-query-set passes (1,677 queries, one client, ef=128, random order per pass). Cold is the first pass after a restart with an evicted page cache; steady is the last of the later passes.

| System | Limit | Cold mean ms | Cold wall s | Cold major faults | Steady mean ms | Steady p99 ms | Steady qps | Reps |
|---|---|---:|---:|---:|---:|---:|---:|---|
| pg_sb1G | 4G | 2444.2 ± 71.8 (n=3) | 4099 ± 120 (n=3) | 174455 ± 151080 (n=3) | 2268.06 ± 91.76 (n=3) | 4612.25 ± 199.21 (n=3) | 0.4 ± 0.0 (n=3) | 1,2,3 |
| pg_sbq | 4G | 2406.5 ± 328.7 (n=3) | 4036 ± 551 (n=3) | 174453 ± 151078 (n=3) | 2231.36 ± 363.68 (n=3) | 4591.42 ± 536.98 (n=3) | 0.5 ± 0.1 (n=3) | 1,2,3 |
