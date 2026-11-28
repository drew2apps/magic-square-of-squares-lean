# Review z24: the X_exc geometry and its prior art

Written by an AI model (reviewer z24), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), unchanged; `indep.txt`, `magic_check.txt` and `qgcd2_43_59.txt` were produced by the integrator from the scripts (deterministic) so that CI can compare them. Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z24.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `indep.py` | a second implementation of the branch data: exact resultants and discriminants over `ℚ(i)` for the 66 pairs of the twelve curves (16 ordinary triple points, 44 nodes), the invariants of X5, X_exc, X_max by Pardini with a topological Euler number (Noether's formula a real check), and the genus of the 1,566 (1,1)-pencils → `indep.txt` | 3 s |
| `magic_check.py` | the edge parametrisation `X5 → V` (Auel–Singer's surface) and the recovery of both ratios → `magic_check.txt` | 1 s |
| `qgcd2.py P…` | the Frobenius-gcd test for `q(X_exc) = 0` over the y-line, the reviewer's own forms → `qgcd2_43_59.txt` (p = 43, 59) | 1 s |
| `qgcd3.py`, `gcd_sensitivity.py`, `octic.py`, `ea_open.py` | the 2-power-torsion blindness at p ≡ 1 (mod 4); the test's blindness to twisted constant factors; the octic of the cross nodes; PARI's `ellrank` on `E_a` at the open ratios (a finder; not in CI) |  |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
