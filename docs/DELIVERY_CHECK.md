# Delivery check

Run at 2026-12-13 20:04 UTC on commit `e952734`. Produced by `scripts/delivery_check.py`.

| Check | Result | Detail |
|---|---|---|
| unit tests | ok | Ran 300 tests in 4.442s |
| strict audits (zero errors and zero warnings) | ok | 48 audit files; none with errors or warnings (documented exceptions: the E10 all-attempts audit, and the archived baseline E1-E5, whose warnings are only the provenance fields it predates) |
| manifests | ok | 41 manifests; commits, tracked files and table bindings are checked by verify-paper below |
| worktree clean | ok | no tracked changes |
| branch pushed | ok | paper-full-revision at e952734, origin at e952734 |
| tag harness-v1 | ok | 6e94ecd local; remote 6e94ecd |
| tag analysis-v1 | ok | 2837c28 local; remote 2837c28 |
| tag analysis-v2 | ok | d39f64f local; remote d39f64f |
| tag analysis-v3 | ok | aaa213d local; remote aaa213d |
| tag analysis-v4 | ok | 7dea7a9 local; remote 7dea7a9 |
| verify-paper (analyses, sections, structure, bindings, claims, tables) | ok | VERIFY_PAPER OK commit=e952734 tag=None steps=32 failed=[] |

Verdict: **all checks hold**
