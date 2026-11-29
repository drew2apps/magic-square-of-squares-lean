# Review z36: three primes (round 9) and the long-running session's rounds 15 and 16

Written by an AI model (reviewer z36), not read by a person; copied into the repository by the integrator (I15b, run 15, 28 November 2026) **with edits**: the reviewer's absolute paths replaced by paths relative to the file, the run time no longer printed by `tabcheck_z36.py`, and assertions or a failing exit added at the end of each program (marked "integrator (run 15)" in the code). The outputs were produced by the integrator from these edited programs. Nothing here changes the census. The review itself is `reviews/review_z36.md`. Python 3.13, sympy, cypari2 (PARI 2.17.4).

| Program | What it checks | Output | Time |
|---|---|---|---|
| `curves_z36.py` | the five Jacobians behind Theorems N3-P and N3-Q (`nine_three_primes/`): minimal model, conductor, torsion, `ellrank` bounds, `ellanalyticrank` with `L^(r)(E,1)`, `ell2cover`; asserts rank bounds `(0, 0)` and analytic rank 0 | `curves_z36.txt` | 0.5 s |
| `deep_z36.py` | `l6_classes.py`'s 2/5 class rule at deep valuations (depths 1..10 at 5 for the six families, 1..16 at 2), both tuples, 3 lifts each: 684 cases; fails on a disagreement. The rule is **sampled, not proved** | `deep_z36.txt` | 0.6 s |
| `tabcheck_z36.py TABLE TAUS PMAX PER LIFTS` | the L6 tables against the repository's exact local test (`exact_local.allowed_at` through `referee_z16/z16_five.py`) at good residues of every table prime `11..PMAX`, `p ≡ 1` and `3 (mod 4)`; fails on a disagreement | `tabcheck_200.txt` (`PMAX = 200`, all good residues, 2 lifts, on the table that `l6_tables.py 2,1,1,7 1153` writes: 15,888 comparisons, no disagreement) | 4 s |

The CI lines (z36's `ci_lines.sh`, with its fixes: every output and binary in a temporary directory, the count check of the plant line, a failing exit of `l6_classes.py`) are in the job `research` of `.github/workflows/ci.yml` (run-15 block). Not committed: z36's mutated copies of `l4_three.c` and `mutcmp_z36.py` with their run files (2.4 MB; the mutation test is quoted in the review), its reruns of the authors' scripts.
