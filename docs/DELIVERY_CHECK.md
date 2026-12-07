# Delivery check

Run at 2026-12-07 19:07 UTC on commit `cc2c0d2`. Produced by `scripts/delivery_check.py`.

| Check | Result | Detail |
|---|---|---|
| unit tests | ok | Ran 300 tests in 6.532s |
| strict audits (zero errors and zero warnings) | ok | 48 audit files; none with errors or warnings (documented exceptions: the E10 all-attempts audit, and the archived baseline E1-E5, whose warnings are only the provenance fields it predates) |
| manifests | ok | 41 manifests; commits, tracked files and table bindings are checked by verify-paper below |
| worktree clean | ok | no tracked changes |
| branch pushed | ok | paper-full-revision at cc2c0d2, origin at cc2c0d2 |
| tag harness-v1 | ok | 6e94ecd local; remote 6e94ecd |
| tag analysis-v1 | ok | 2837c28 local; remote 2837c28 |
| tag analysis-v2 | ok | d39f64f local; remote d39f64f |
| tag analysis-v3 | ok | aaa213d local; remote aaa213d |
| verify-paper (analyses, sections, structure, bindings, claims, tables) | ok | VERIFY_PAPER OK commit=cc2c0d2 tag=None steps=31 failed=[] |

Verdict: **all checks hold**
