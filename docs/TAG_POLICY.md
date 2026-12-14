# Tags, and what the paper is regenerated from (26 November 2026)

The results of the paper were produced by **different commits of the harness**, one per experiment (table `tab:commits` in the paper, the
`code_commit` of every manifest). Re-running everything with a single commit would take days of queue time and would not change a number, so the paper makes a
different promise, in two parts:

1. **Every raw result keeps the commit that produced it.** The commit is in the result file (`code_commit`, `code_dirty = false`) and in the manifest
   of the experiment. The harness at that commit is the harness that measured.
2. **Every table and figure is regenerated from the raw results by one set of analysis tools**, the one at the tag `analysis-v1`. The command
   `make verify-paper` does it and compares with the tracked files (`results/derived/`), so a reader needs only the raw results and this repository.

## Tags

| Tag | Commit | Meaning |
|---|---|---|
| `harness-v1` | `6e94ecd` | The last commit that changed what the harness does (`bench/`): the one that produced E22. Later commits under `bench/` only add the read-only `storage_check.sbatch`. The harness commits of E6-E21 and E23 are ancestors of it. |
| `analysis-v1` | `2837c28` | The commit at which `make verify-paper` first passed (28 steps): analysis tools, generators of paper sections, registry (`docs/PAPER_VERIFY.json`) and tracked analysis files agree with the raw results. Superseded by `analysis-v2`; kept. |
| `analysis-v2` | `d39f64f` | `analysis-v1` plus the checks of the headline numbers (`docs/PAPER_CLAIMS.json`) and of the table cells (`analysis/check_tables.py`); passes 30 steps. Superseded by `analysis-v3`; kept. |
| `analysis-v3` | `aaa213d` | `analysis-v2` plus the E10 reruns (pgvector 4 GB on `hamsi`, the whole matrix on `orfoz`): two more analyses (20), eight more claims (35), the table `tab:caps_nvme` and the 4 GB row of `tab:caps` in the table check (10 tables), per-repetition values in the E10 analysis; passes 32 steps. Superseded by `analysis-v4`; kept. The row you read was added after the tag, in the commit that holds `results/derived/verify_paper_analysis-v3.json`. |
| `analysis-v4` | `7dea7a9` | `analysis-v3` plus the manuscript shortened to journal length and split into `paper/main.tex` and `paper/supplement.tex`: the checks of the generated sections, the headline claims (37) and the table cells (10) read both files, the structure is checked per file, and the supplement is covered by `supplement_structure`; passes 33 steps. Superseded by `analysis-v5`; kept. The row you read was added after the tag, in the commit that holds `results/derived/verify_paper_analysis-v4.json`. |
| `analysis-v5` | `0189b1e` | `analysis-v4` plus the layout fixes found by compiling the manuscript and the supplement for the first time (with Tectonic 0.17.0): floats placed with `[!tbp]`, wide generated tables in a `resizebox`, no doubled period after run-in paragraph headings; the generators of E19, E21, E22, E23, M7 and the commit table changed, the numbers did not; passes 33 steps. Superseded by `analysis-v6`; kept. The row you read was added after the tag, in the commit that holds `results/derived/verify_paper_analysis-v5.json`. |
| `analysis-v6` | `075ca73` | `analysis-v5` plus the editing pass for readability: the prose template of the E19 generator was rewritten in shorter sentences (the numbers did not change), and the hand-written sections of the manuscript were edited; passes 33 steps. The one the paper cites. The row you read was added after the tag, in the commit that holds `results/derived/verify_paper_analysis-v6.json`. |

If an analysis tool, a generator or a tracked analysis file changes after `analysis-v6`, the tag is not moved: a new tag `analysis-v7` is made and the change is
recorded here. The paper text may change after the tag (G9 rewrites it), because `verify-paper` checks the generated sections and the structure of whatever text is in
`paper/main.tex`, not the prose.

## What `make verify-paper` checks, and what it does not

Checks: (from `analysis-v4`) the 37 headline numbers of the abstract, discussion and conclusion are recomputed from the analysis files (`docs/PAPER_CLAIMS.json`) and the cells of the ten hand-typed result tables (`analysis/check_tables.py`: E1, E5, E4, E6, E8, E9, E10 on hamsi, E10 on orfoz, E18, E20) equal the values recomputed from the analysis files (E1, E4 and E5 from the archived baseline through `bench/paper_numbers.py`); the 20 tracked analysis files are regenerated from the raw results and equal the tracked ones (floats to a relative 1e-9, ignoring timestamp and root path); the
six sections and tables written by generators (`scripts/*_section.py`, `scripts/commits_table.py`) are in `paper/main.tex` verbatim; environments, labels and references of the
paper are consistent and there is no open `\todo`; every table and figure of the paper is bound to an experiment, a manifest and an analysis file that exist
(`docs/PAPER_VERIFY.json`), and each manifest's commit is an ancestor of the checkout; the unit tests pass.

Not checked: the numbers typed into the prose of the sections that have no generator and are not among the headline claims (the discussion of E6, E8-E10, E17, E18, E20 and the earlier sections), and the cells of `tab:laptop` and the descriptive tables. They were copied from the analysis
summaries by hand, and the analysis files they come from are checked, not the copying. The first run of the table check found three values that had been copied from a rounded display instead of the stored number (2.01 for 2.00, 571 for 570, 3.94 for 3.93) and a ratio computed from rounded cells (2.4 for 2.3); they were corrected, which is what this check is for. E1-E5 (archived before the provenance system) are bound through
`data-manifests/baseline_2026-11-14.json`, `results/derived/paper_source_index.json` and the figure reproduction, which check files and figures, not provenance of seeds and commits.
The E22 run-1 analysis is regenerated with the analysis tools of commit `936736e`, the ones that produced it, because the later tool implements the second protocol.

## Use

```
make verify-paper            # raw results in ../artifacts, report in results/derived/verify_paper_<tag or commit>.json
make verify-paper ARTIFACTS=/path/to/artifacts
```
The raw results are not in git (about 3 GB); the manifests give their checksums (`artifact_tree`). The command needs a clean worktree for an `ok` verdict.
