# E10 on orfoz: checks before the numbers go into the paper (30 November to 2 December 2026)

Results: 36 of 36 tasks and 3 of 3 pilot tasks completed, strict audit clean (`results/validated/e10_orfoz_nvme_*_0b0b905_audit.json`), analysis in `results/derived/e10_orfoz_nvme_full_0b0b905_*`.
A clean audit says the files are well-formed; the checks below ask whether the numbers can be used.

## 1. Is it NVMe on every node?

Direct check (`bench/slurm/storage_check_part.sbatch` pinned with `-w`): orfoz198, orfoz209 (the node with the odd CPU layout, point 2; checked 3 December), orfoz210 and orfoz320 have an NVMe device (Micron 7450, 894 GB) and `/` is on it. The other five nodes (169, 176, 257, 315, 324) are queued
(jobs 7114917, 7114918, 7114922, 7114923, 7114925; no start estimate that holds); the manifest says "check pending" for them.
Indirect evidence for all nine nodes: the twelve tasks of the two disk-sensitive pgvector arms (8 GB and 4 GB limit) ran in 4 to 140 ms per query on nine different nodes, against 636 to 2,268 ms on the rotational disks of hamsi. A rotational node would show up as one
of hundreds of milliseconds. The paper labels the set "orfoz, NVMe" and states that three nodes were checked directly.

## 2. Node layout differs on orfoz209

Eight of the nine nodes gave the job 112 CPUs spread over two sockets (cpus 0 to 111). **orfoz209 gave one socket and its SMT siblings** (cpus 0-55 and 112-167), so the server (cpus 0-7) and the client (cpus 8-55, 112-167) share physical cores there. Six tasks ran on it
(rep 3 of pg `sb1G` none and 8G, pg `sbq` 16G and 4G, Qdrant 16G and 4G).
Effect on the in-memory pgvector cells: none visible (`sb1G` none 3.8 ms against 4.0 and 4.1 on the other nodes; `sbq` none 1.9 ms on all three). The one high value is pg `sbq` 4G, 139.8 ms against 78.3 and 101.8, in a cell that varies a lot anyway; with one task it cannot be separated from that spread.
The harness records the cores in every result, so the layout is in the data. This is a limit of the set, stated in the paper.

## 3. pgvector `sb1G` at 8 GB: 20.5, 4.0 and 35.7 ms

Not noise: a capacity threshold. In the repetition that stayed at 4.0 ms (orfoz315) the steady passes read **0.0 GB** and the server cgroup held 7.92 GB; in the other two the steady passes read 5.9 to 8.0 GB per pass and the cgroup was at 8.59 GB.
At 8 GB the working set of this arm sits at the edge of the limit, so it either fits or it does not. The mean of the three (20.1 ms, standard deviation 15.8) describes neither case; the paper gives the three repetitions, not only the mean. The `sbq` arm at 8 GB (35.1, 35.5, 36.3 ms) is stable.
On hamsi all three repetitions of `sb1G` at 8 GB were slow (636 ms), so the threshold is a property of the arm at this limit, and where it flips depends on small differences.

## 4. Qdrant steady passes of 5 to 21 ms

Five of the twelve Qdrant runs on orfoz had steady passes of 5.2 to 21.0 ms instead of about 1 ms. In the 13.2 and 21.0 ms runs the mean and the p99 are equal (13.2 and 13.4 ms): every query is slow, not a tail; major faults and read bytes are zero, so it is not the disk.
Not explained. Two of the five are on orfoz209 (point 2); the others (`rep1 none` on orfoz198, `rep3 8G` on orfoz320) are on normal nodes, and the same node ran fast Qdrant tasks before and after. The runs with a slow steady state have a Qdrant storage of 6.3 to 6.4 GB (the fast ones 4.2 GB, some 6.2), but
that is an association, not a cause. On hamsi one Qdrant run (4G, rep 2) was also slow (34.6 ms). The paper reports the repetitions and uses no Qdrant number from these cells as a speed claim; the statement is that Qdrant does not degrade with the memory limit, not that it takes 1 ms.

## 5. Counters that do not compare across platforms

The pgvector `major_faults` counter reads 261,678 on hamsi (the number of 4 KB pages in 1 GB of shared buffers, 262,144, give or take) and 4 on orfoz, while `read_bytes` is of the same size on both (13.5 GB against 11.3 GB per pass at 8 GB). The cause was not determined. The paper
does not compare `major_faults` of pgvector across the two platforms and uses `read_bytes` and times.
