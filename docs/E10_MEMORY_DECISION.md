# Memory experiment: decision against the supervisor's criterion (26 November 2026)

The supervisor's answer of 17 November sets the criterion for the memory experiment for 1 December: the full query set, repetitions, an independent cold start; the
cgroup part stays. This note compares E10 (`data-manifests/e10_full_0b0b905.json`, commit `0b0b905`, analysis `results/derived/e10_full_0b0b905_summary.md`) with it.

| Criterion | Evidence in E10 | Met |
|---|---|---|
| Full query set | Each pass runs all 1,677 queries, one client, in a random order that differs per pass and per repetition (`bench/workload.py: pass_order`); the earlier 300-query set is gone. | yes |
| Repetitions | Three repetitions per system and limit, each a separate Slurm job (one job per system, limit and repetition); standard deviations over repetitions are in the summary. | yes, except the cells below |
| Independent cold start | Each limit restarts the server with its files evicted from the page cache (`evict_page_cache`), recorded as `resident_before_evict` and `resident_after_evict`. Pass 0 is the cold start (no warm-up); the later passes are the steady state; both are reported separately. A repetition is a new job on a new build. | yes |
| cgroup | The limit is a Slurm step cgroup (`srun --mem`, cgroup v2). `memory.current` of the server's cgroup is read after the passes and stored in every result (30 of 30 results; Qdrant at 4 GB reads 4.00 GiB, i.e. at the limit). | yes |
| Equal memory accounting | pgvector is run with two buffer settings (1 GB, and a quarter of the limit); Qdrant is memory-mapped. The page cache is inside the cgroup for both. | yes |
| NVMe | The nodes we used have none (two `hamsi` nodes, one `barbun` node, `smp`; `docs/STORAGE_CHECK.md`). `orfoz` has NVMe (one node checked, 28 Nov) with a different processor. Every result is labelled HDD, worst case. | not done (`orfoz` not used so far) |

## What is missing, and the default

* **pgvector at 4 GB** (both buffer settings): the arms did not finish within the 3 h job limit (tasks 10 and 11 were killed at the limit, the other four were
  cancelled before they started). The paper reports them as "did not finish" and does not extrapolate. The cold start at 8 GB already takes about 2,000 s and the steady state about
  0.6 to 1.2 s per query, so a 4 GB arm needs more than the 3 h limit that killed tasks 10 and 11 (an estimate; it was not run).
* Default (recorded now, as the plan says): **the cells stay reported as not completed.** Running them is a single command
  (`manage.py` resubmit with a longer limit), roughly 3 repetitions x 2 arms x more than 3 h on a queue that currently waits many hours; it would only add a pgvector
  number below the size of its index, where it is already known to be unusable. The decision to run them anyway is the author's.

## Conclusion

The memory experiment meets the supervisor's criterion for 1 December on every point the cluster allows. The two things it does not have, NVMe and pgvector at 4 GB, are
stated in the paper where the results are (Section Memory Pressure, Threats to Validity).

## Decision of 28 November (supersedes the default above)

The default above (leave the 4 GB cells as "did not finish") rested on two assumptions that did not survive checking: the 3 h limit is ours (the partition allows 3 days), and the cluster has no NVMe (`orfoz` has;
`docs/STORAGE_CHECK.md`). The decision, with the cost in `docs/E10_NVME_PLAN.md`:

1. **Set 1, `hamsi`:** run the six pgvector 4 GB tasks again with a 48 h limit, same commit and configs. If they do not finish in 48 h, the paper says so.
2. **Set 2, `orfoz`:** a separate set with the whole E10 matrix on NVMe, reported in its own table as another platform. Cut line: cells that do not finish by 9 December are dropped, and what is left stays labelled "HDD, worst case".
3. Submission of either set waits for the author's `/goal` for G13 and G14.

## Result (30 November to 3 December)

Both sets finished with a clean strict audit. Set 1: the six pgvector 4 GB tasks took 2.8 to 3.6 h; 2.3 s (1 GB buffers) and 2.2 s (buffers = limit/4) per query at steady state (`docs/E10_4G_RERUN.md`). Set 2, orfoz (NVMe): 36 of 36 tasks; pgvector at 4 GB about 100 ms, at 8 GB 36 ms (quarter-limit arm)
(`docs/E10_ORFOZ_NVME.md`, `docs/E10_ORFOZ_CHECKS.md`). Both are in the paper (Section Memory Pressure, `tab:caps`, `tab:caps_nvme`).

