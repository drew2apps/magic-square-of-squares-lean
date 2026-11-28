# Review z22: Theorem S and Lemma R1

Written by an AI model (reviewer z22), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), unchanged. Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z22.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `r1_check.py` | Lemma R1 (no seven-square configuration with a centre whose root has at most one prime ≡ 1 (mod 4)), tested exactly on 2,840 Gaussian-form hypotenuses and 2,659 brute-force hypotenuses `c ≤ 3000` → `r1_check.txt`; prints `# matches` | 2 s |
| `indep_search.py N` | an independent search for seven-square configurations `e², e² ± a, e² ± b, e² ± (a + b)` from the Gaussian factorisation of `e`: none for `e ≤ N` → `indep_search_20000.txt` (N = 20000) and `search_1e6.txt` (N = 10⁶, 72 s, not in CI) | 2 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
