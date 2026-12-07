# seven_cone_residual: the seven-square residual for k, l ≤ 6 after round 14 (run 16)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `residual_k6_l6_round14.txt`: **28 supports, 88 sign patterns** (by `k + l` = 7 … 12: 2, 2, 8, 6, 8, 2), one
line per support with its invariant `m` and the genus of its curve; `closed_round14.txt`: the six supports closed by
`seven_cone_diagonal/` (7H-D) and `seven_cone_symmetric/` (7H-S); `update14.py` → `update14.txt`: the bookkeeping from
the 34 supports (112 patterns) left after rounds 12–13b and X7. History of the count: 131 (round 11) → 86 → 84
(review z41) → 54 (rounds 13/13b) → 34 (X7) → 28. The seven-square two-prime case stays open; no census count changes.

**Tier.** D (computed), conditional on rounds 10–13b, X7 and the six closures.

**Reviewer.** z50: the bookkeeping 34 → 28 is one-to-one with z49's combined list (no pattern missing or doubled;
`reviews/checks/z50/z50_bookkeeping.py`, in CI).

**Depends on.** `reviews/checks/z49/residual_k6_l6_combined_z49.txt` (the 34), the 7H-D and 7H-S closures.

**Files.** As delivered.
