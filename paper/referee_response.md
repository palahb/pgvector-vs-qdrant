# Response to Referee — Working Draft

Internal document. It becomes the point-by-point response after the author and the referee
have agreed on the scope. Do not send it externally in its current form. Every number below
is taken from a validated result set (strict audit, zero errors and warnings); the source
manifest is named next to each response. A comment marked **open** has no new evidence yet.

## Overall response

We thank the referee for identifying the distinction between single-query latency and CPU
efficiency, the uncontrolled segment parallelism, the asymmetric ingestion tuning and the
memory-study design. The revision is reorganized around quantified benchmark confounders
(Section 4, with a detection and avoidance checklist) instead of a "which system is faster"
ranking. The headline "Qdrant's engine is 3-4x faster" has been replaced by separate
latency and CPU-per-query results. Following the supervisor's answer of 17 November, the title and framing are limited to unfiltered ANN search
and the manuscript now also contains a profile and counter decomposition (E19), a test of half-precision and int8 storage (E20), of a connection pooler (E21), of
Poisson open-loop load (E22) and a sensitivity analysis of ranking quality (E23). Filtered and hybrid search, mixed read/write load, more than eight cores, other PostgreSQL
extensions, a second embedding model and the 10M scale (parts of M8, M9, M10 and the freshness items) are listed as future work. The manuscript is regenerated from the raw results with
`make verify-paper` (tags `harness-v1` and `analysis-v3`, `docs/TAG_POLICY.md`).

## Major comments

### M1 — Latency versus CPU efficiency: addressed

- Evidence: E6 (`data-manifests/e6_full_9050d65.json`, 54 results, three builds per cell) and
  E8 (`data-manifests/e8_full_fe88da1.json`, 48 results).
- Qdrant was run with 1, 2, 4 and 8 target segments and with the search pool limited to one
  thread or left automatic. Server CPU milliseconds per query are reported next to latency
  at matched Recall@10 = 0.95.
- At 1M, pgvector: 7.63 ms latency, 7.53 ms CPU. Qdrant with one segment: 2.62 ms and
  4.32 ms (ratios 2.9x and 1.7x). Four segments (the default): 2.25 ms and 5.20 ms (3.4x and
  1.4x). Eight segments: 1.72 ms and 7.43 ms (4.4x and 1.0x). At 500K the eight-segment CPU
  ratio is 0.9x. Across the eight HNSW settings of E8 at 500K, latency is 2.4-3.2x lower and
  CPU 1.3-1.6x lower.
- This agrees with the referee's estimate from saturation throughput (1.2-1.7x) and shows
  that the latency ratio mostly measures intra-query parallelism.
- Manuscript: Abstract, new subsection "Latency Versus CPU Cost" (Table `tab:cpu`),
  HNSW Parameters (Table `tab:hnsw`), Discussion, Conclusion. The phrase "3-4x faster
  engine" now reads "lower single-client latency" and is paired with the CPU result.

### M2 — Segment count: addressed

- Evidence: E6, as above.
- The segment sweep is in Table `tab:cpu`. Setting `default_segment_number=1` yields two
  public segments (one non-empty indexed segment plus an empty appendable one); the
  requested target, the public count and the per-segment state are all recorded, and a run
  fails if any vector is unindexed.
- Not done: pgvector parallel index scans or partitioning to emulate segmentation. The
  asymmetry (one graph against several) is stated in the text.

### M3 — Asymmetric tuning: partly addressed

- Evidence: E9 (`data-manifests/e9_full_31de7f4.json`, 36 results, three interleaved builds
  per arm on one node).
- Qdrant ingestion was tuned with larger batches, parallel upload streams and deferred
  indexing. Total build time falls from 152 s to 99 s at 500K and from 356 s to 206 s at 1M.
  Ingestion and index-wait are reported separately.
- The build claim is withdrawn and rewritten: logged pgvector is 1.2x faster than Qdrant's
  baseline upload at 1M, but Qdrant with tuned ingestion is 1.4x faster than logged pgvector.
- Search-side levers named by the referee: halfvec storage (E20) and a connection pooler (E21) are now measured (see the section of new commitments). Huge pages were not measured.

### M4 — Rotational disk and WAL: partly addressed (builds stay on the spinning disk; the memory experiment was repeated on NVMe, see M5)

- Evidence: E9.
- WAL, checkpoint and write volume are recorded per phase. At 1M the load writes 4.6 GB of
  WAL and the final checkpoint writes 13.9 GB in 80 s (about 175 MB/s, matching the measured
  167 MB/s of the disk). With an unlogged table the load takes 22 s instead of 93 s and
  scales linearly. The 1M load is therefore limited by logging to the spinning disk.
- Builds on NVMe: not done. The nodes we used for them (two `hamsi` nodes, one `barbun` node, `smp`) have a single rotational disk and no NVMe device (`docs/STORAGE_CHECK.md`); the only other storage on a `hamsi` node is a 93 GB `tmpfs` in memory, which would remove the disk rather than test a faster one. The `orfoz` partition has NVMe (one node checked) with a different processor, so a repetition there is a separate platform. Build times are labelled as specific to this disk (a worst case), and the paper says so.

### M5 — Memory working set: addressed, also on NVMe

- Evidence: E10 (`data-manifests/e10_full_0b0b905.json`), 30 usable results (strict audit
  clean), 1M vectors, ef=128.
- Each system and limit (including "none") starts from a restarted server with an evicted
  page cache; one client runs three passes over all 1,677 queries, each in its own random
  order; the first pass is the cold start and the later passes are the steady state. Three
  repetitions with their own order seeds. pgvector also has an arm with `shared_buffers`
  equal to a quarter of the limit. Page faults, bytes read, resident memory and cgroup
  memory are recorded per pass.
- The referee's suspicion is confirmed. With the 300-query subset pgvector was back to
  3.6 ms at 8 GB; with the full query set it is at 636 ms (1,171 ms for the equalized arm).
  Qdrant stays at 1.2 ms down to 8 GB. At 4 GB, just below Qdrant's data size, Qdrant
  settled to 1.2-1.4 ms in two of three repetitions and was still at 35 ms in the third.
- The "Qdrant tolerates tighter limits" claim is replaced by these results in the Memory
  section, Discussion, Threats and Conclusion.
- 4 GB pgvector: the first run, with a 3 h job limit that we had set ourselves, did not finish (the partition allows 3 days). The six jobs were run again with a 48 h limit on the same commit and configuration
  (`data-manifests/e10_4g_rerun_0b0b905.json`, strict audit clean) and finished in 2.8 to 3.6 h: pgvector needs 2.3 s (1 GB buffers) and 2.2 s (buffers = limit/4) per query at steady state, 0.4 to 0.5 queries per second;
  every pass reads 17 to 21 GB from the disk.
- NVMe (the supervisor's suggestion of 17 November): the whole matrix was run again on the `orfoz` partition (`data-manifests/e10_orfoz_nvme_full_0b0b905.json`, 36 of 36 tasks, strict audit clean),
  same commit, configuration and seeds, as a separate platform (112 cores, a different processor), never pooled with the `hamsi` set. pgvector at 8 GB needs 36 ms and at 4 GB about 100 ms per query, 21 to 33 times less than on the disk; the memory-resident cells
  differ by 1.2 to 1.7 times between the platforms. The order of the systems is the same. Limits, stated in the paper and in `docs/E10_ORFOZ_CHECKS.md`: eight of the nine `orfoz` nodes were checked directly for NVMe (the ninth, orfoz324, was not); one node had a different CPU layout;
  five of twelve Qdrant runs had slow steady passes that we cannot explain; the pgvector 1 GB-buffer arm at 8 GB is at a capacity threshold (20.5, 4.0 and 35.7 ms).
- The decision record is `docs/E10_MEMORY_DECISION.md`.

### M6 — Internal inconsistencies: addressed

- Evidence: `docs/M6_THROUGHPUT_RECONCILIATION.md`, E8.
- The Table 5 and Figure 3 difference is not a transcription error: the E1 concurrency run
  used the matched-recall `ef=384` while the sparser E2 grid reached the target at
  `ef=512`, which has about 0.009 higher recall and 19-21% lower throughput for both engines.
- Every row of the new HNSW table is the mean of three independent builds, interpolated to
  the recall target. Build-to-build standard deviation of the interpolated latency is
  0.2-4.5% of the mean.
- Per-table source statement (supervisor's 17 November request): the manuscript's new table
  `tab:sources` gives for every table and figure the number of builds, the jobs and nodes, and
  the `ef` point. In E1 the two engines were built and measured on different nodes, and the
  concurrency figure uses the smallest swept `ef` reaching 0.95 (pgvector 192, 384, 512; Qdrant
  96, 384, 384). E6 uses the same rule, so its recall is 0.951-0.957 and not identical for the
  two engines; E8 interpolates.
- The non-monotonic pgvector latency over graph density is not build-to-build noise
  (3.6 and 4.9 standard errors of the difference); it is systematic and its cause is open.

### M7 — Matched recall: addressed

- Evidence: E6 and E8 (per-build linear interpolation of latency and CPU in recall) and E18
  (`data-manifests/e18_full_7d1b1c4.json`, per-query recall).
- Per-query recall distributions are now stored and reported (new subsection "Per-Query
  Recall"). At the smallest swept ef reaching a mean of 0.95, about 80% of queries return all
  ten neighbors; at 768 and 1024 dimensions about 6% of queries have a recall below 0.8 and
  about 2% find at most five neighbors, and the worst query finds none. The two engines have
  almost the same tails at each dimension, so matching on the mean does not hide a
  difference in the worst queries.
- Throughput at exactly the matched recall: done (`scripts/m7_section.py`, `analysis/analyze_m7.py`). The plateau of each build is corrected to a recall of exactly 0.95 with its own CPU-per-query curve (qps x cpu(matched ef) / cpu(0.95)); the formula is checked against the second ef that each window ran at (within 4% at 32 clients; it does not apply at 8 clients for Qdrant, where the window is not saturated). At 1M (E20, 3 builds) the corrections are +13.9% for pgvector and +10.6% for Qdrant, so the plateau ratio is 1.59 instead of 1.64; at 500K (E8, 24 builds) +6.2% and +6.7%. The single-build E1 figures were not recomputed because that run recorded no CPU per query.

### M8 — Closed loop and eight cores: partly addressed (open loop done, E22)

- Open loop: done (E22, `data-manifests/e22_full_6e94ecd.json`; paper section Open-Loop Load). Poisson arrivals at 50, 80, 95 and 110% of each build's closed-loop capacity, three builds per engine at 1M. Where both engines settle, pgvector's p99 is 2.1 times Qdrant's (80% load); pgvector did not settle at 95% (a start-up backlog drained throughout the 90 s window), Qdrant did. The first protocol (60 s windows) and the criterion added after seeing the second run are disclosed in `docs/E22_DESIGN.md` and the paper.
- Core scaling beyond 8 cores stays future work (supervisor decision of 17 November).

### M9 — RAG workload scope: addressed by scope reduction (title and framing, approved 17 November), nDCG as a sensitivity analysis

- No new evidence. The supervisor approved removing "RAG" from the title: unfiltered ANN search.
  Filtered and hybrid search and mixed read-write stay future work.
- nDCG@10 (E23): done as a sensitivity analysis (see the section of new commitments). The earlier
  statement that the qrels were at hand had not been verified; they have now been downloaded and the
  coverage of the 1M prefix measured (0.72%).

### M10 — Scale and model generality: partly addressed

- The Cohere embed-v3 statement was checked against documentation: v3 is not trained with a
  Matryoshka objective, so the manuscript now calls the dimensionality experiment "prefix
  truncation" and states that it does not transfer to native low-dimensional models.
- Not done: 10M scale (a single point if time allows) and a second model (future work).

### M11 — Engine-time boundaries: partly addressed (E19 adds the causal decomposition; see the section Causal Decomposition)

- Evidence: E1 server-side counters (single build per scale) and the E7 pilot.
- The manuscript compares engine-side times only at one client and uses server CPU time per
  query, measured from outside, for the efficiency comparison. User-space instruction and
  cycle counts per query are reported by client path.
- Not done: eBPF attribution (no privileges on the cluster); a real-data repetition of the
  perf measurement (the E7 pilot used synthetic data and only checks that counters work).

### M12 — Planner fallback exposure: addressed, upstream report open

- Evidence: E17 (`data-manifests/e17_full_a5bb141.json`, 20 builds, 360 cells, strict audit
  clean) and the E1 default-planner run.
- The default planner's plan was recorded for every combination of 100K-1M vectors,
  128/384/768/1024 dimensions and 18 values of ef (16-1000), with the best index and scan
  plan costs. 9 of 360 cells (2.5%) use a sequential scan; all are at 768 or 1024 dimensions
  (9 of 180, 5.0%, in 6 of 10 builds) and none at 128 or 384. The affected ef values form
  narrow ranges that move with N (for example only ef=256 at 500K and only ef=512 at 1M, at
  1024 dimensions). The scan plan costs the same at 768 and 1024 dimensions because the heap
  holds only pointers, and 3.0-3.8x less than at 128 dimensions.
- The earlier "about 250x" wording is replaced by the like-for-like 218x measured at 500K,
  1024 dimensions, ef=256, and "more than 200x" in the abstract. The latency of the scan plan
  was not measured in the other eight affected cells.
- Mechanism checked against the source: the condition in `hnswcostestimate` (pgvector 0.8.6)
  predicts the ef at which the index cost drops in all 20 builds (for example 320 at 500K x 1024,
  cost 13,323 at ef=256 to 3,782 at ef=320); the manuscript's earlier wording ("estimated index pages
  exceed the heap pages") was imprecise and now reads "estimated pages visited at startup".
- Not done: running the reproducer and sending the upstream report. A draft issue with a
  reproducer script is in `docs/PGVECTOR_ISSUE_DRAFT.md`; the script has not been run, and nothing has
  been sent to the pgvector maintainers (needs the author's approval). The manuscript says so.

## Minor comments

1. TODOs and references: done. No `\todo` remains; Zhang et al. (the case study is PASE,
   not pgvector, and is described accordingly), Pan et al., VectorDBBench, the TRUBA
   acknowledgement and the Cohere statement were checked against primary sources.
2. Experiment map: done (Table `tab:expmap`, E1-E6, E8, E9).
3. Expanded confounder section: done as a table with measured effects plus a
   detection-and-avoidance checklist (`tab:checklist`).
4. Table splitting: done (mechanism/effect table and checklist table).
5. Dataset statistics: partly done. Passage length is in Table 1 (161.7 mean, 155 median
   words). The ground-truth method is now stated from the code: exact inner product over the
   whole corpus in float32 with batched matrix products, corpus norms 0.99994-1.00007, and no
   rule for ties at rank 10 (not counted, so a tied neighbor may count as a miss). Qrels
   coverage is not done: the TREC DL qrels are not in the repository.
6. Qdrant response flags: done in the text. All three Qdrant paths set the payload off
   explicitly; no path requests vectors (client default `False` checked in qdrant-client 1.19.1,
   and the raw gRPC request leaves the field unset). The server's response was not inspected,
   and the harness does not set `with_vectors=False` explicitly; doing so would be a code
   change with new gates.
7. pgvector `hnsw.iterative_scan`, compile flags, ISA: partly done. The scan settings are now
   recorded in every result (`iterative_scan` off, `max_scan_tuples` 20,000, `scan_mem_multiplier`
   1) and stated in the manuscript; the CPU supports AVX2 and AVX-512 (kernel probe). The
   compile flags and which instruction sets the binaries use were not recorded.
8. Per-page byte budget of the index size: done. The tuple layout was read from pgvector's
   `hnsw.h` (v0.8.0, tuple structs identical in v0.8.6): at 1024 dimensions an element tuple
   takes 4,176 bytes, so two do not fit on a page; level-0 neighbor tuples of 200, 392 and 776
   bytes (M=16, 32, 64) fit beside it. The same budget predicts the measured half page per vector
   at 768 dimensions (E17: 249,433 pages for 500K vectors).
9. Fixed-`ef` figure: open.
10. d=768 outlier: done (E18, three builds per dimension). The single-build drop to 0.871 shrinks
    to 0.877 +/- 0.001 over three builds, 0.008 below 640 dimensions and 0.002 below 896; pgvector's
    recall at ef=64 lies between 0.870 and 0.885 across all dimensions. A dip of about 0.008
    remains and its cause was not found.
11. Wording: done for the three headline sentences; REST statement scoped to the official
    Python REST client.
12. Abstract: done (about 240 words, three findings).
13. Old-harness table: done (Table `tab:laptop`): latency at four `ef` values, recall,
    build times at three scales, throughput and p99, each from the archived course result files
    next to the controlled-harness value. The "pgvector about three times faster" wording was
    corrected: in the archive the ratio is 3.7x at ef=16, 2.6x at 32, 2.2x at 64 and 1.6x at 128.

## New commitments after the supervisor's reply of 17 November

Recorded in `docs/HOCA_CEVAP_17_KASIM.md`; none has results yet.

1. Causal analysis of the latency gap (E19), highest priority: done and bounded. New subsection Causal Decomposition (`data-manifests/e19_full_518a444.json`, three builds each of pgvector, Qdrant with four segments and with one segment at 1M). Function names resolve from `perf report` once the images are unpacked, so the profile is by function, not only by counter. pgvector's extra CPU is not more distance work: it reads fewer vectors than Qdrant (5.2K against 6.9K and 8.9K per query) but spends about 2.3 times the cycles per read (3342 against 1410-1427), 49% of its cycles outside distance and element loading (buffer manager 25%, unresolved postgres addresses 16%, visited set and heaps 6%). Neither engine exposes a per-query distance count and there is no root or eBPF, so the count is a proxy (cache misses, calibrated against pgvector's block counter) with upper bounds, and user-space cycles only are profiled.
2. `halfvec` and `int8` quantization (E20): done. New subsection Quantization with three builds per arm at 1M (`data-manifests/e20_full_77f7567.json`). halfvec makes the index 0.334 times as large and the build 0.59 times as long with no detectable change in search speed or recall; int8 makes Qdrant 0.63 times as slow per query (0.55 times the CPU) with a highest recall within 0.0024, but does not shrink the storage directory. The earlier statement that pgvector needs about twice the bytes is restated as a property of the 32-bit layout (index 1.5-1.9 times Qdrant's float32 storage, 0.48-0.65 times with halfvec). Qdrant's float32 storage size varies between builds (3.94-5.24 GiB) for a reason we did not find.
3. PgBouncer (E21): done. New subsection Connection Pooling (`data-manifests/e21_full_2516ade.json`, `docs/E21_DESIGN.md` written before the measurement). PgBouncer 1.25.1 (image pulled by digest), transaction pooling, pool of 8 equal to the server cores, three connection modes on each of three builds. Result: a tail-latency control, not a throughput gain: p99 at 32 and 48 clients is 0.48 and 0.42 of direct connections, throughput 1.01 and 1.04 times, below saturation 0.95-0.97, at ef=64 0.75-0.83; the pooler costs about 0.09 ms of CPU per query. The Discussion's advice was rewritten accordingly. Two defects of the harness hook were found and fixed before use: session-level SET does not survive transaction pooling (each pooled query now carries SET LOCAL in its own transaction, and an arm without the pooler isolates that cost) and the pooler CPU was read from the wrong process.
4. Minimal open-loop generator (E22): done. New subsection Open-Loop Load (`data-manifests/e22_full_6e94ecd.json`). Poisson arrivals at 50, 80, 95 and 110% of each build's closed-loop capacity, latency from the planned send time, three builds per engine at 1M. Where both settle, pgvector's p99 is about twice Qdrant's (54.5 against 25.7 ms at 80%); Qdrant settles at 95% (p99 30.2 ms, 1.35 times its closed-loop value); pgvector did not settle at 95% within 90 s because a start-up backlog was still draining. Two protocol changes were made after seeing data and are disclosed in the paper and in `docs/E22_DESIGN.md`: a first run with 60 s windows is kept only as a record, and the label 'settled' was added after the first stability rule called a draining backlog steady. One ef per build, at most 64 queries in flight.
5. nDCG@10 with TREC DL qrels (E23): done as a sensitivity analysis. The gate rule was fixed before measuring (`docs/E23_GATE.md`). The 1M corpus holds 0.72% of the judged-relevant documents (385 of 53,761), so absolute nDCG is not reported; 63 judged queries have a relevant document in it, and on those the ratio of approximate to exact search is reported (`data-manifests/e23_full_5276f14.json`). At recall 0.95 pgvector keeps 97.9% and Qdrant 98.4% of exact nDCG@10, with intervals that contain zero. The v2 and v2.1 document ids are byte offsets in different files, so documents were matched by url; comparing ids gave a false zero. The statement in the status mail that the qrels were at hand was not verified when it was written.

The manuscript's harness commit will be pinned with a tag; tables are regenerated from raw
results with the tagged analysis tools and each raw result keeps the commit that produced it.
