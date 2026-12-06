# Review z18: Fisher's `Θ₄` on the curve of (440,279) and (719,161)

Written by an AI model (reviewer z18), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), with their path lines one level deeper since 0.9.0 (the scripts find the repository at `../../..`). Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z18.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `z18_qp.py` | the reviewer's square classes and Hilbert symbols (agree with PARI's `hilbert` on 4,000 random pairs; a module) |  |
| `images.py`, `selmer_own.py` | the six 2-isogeny Selmer groups of `E1: y² = x(x + 161²)(x − 719²)` from the reviewer's own local images (classes certified by points, completeness by Tate duality) → `selmer_own.txt` | 79 s |
| `check_B_class.py phi2|phi1` | the local classes of `g0` captured in `r12e`'s run, against the reviewer's local images: excludes the wrong kernel point `T1` (φ2), `T2` (φ1) → `check_B_class_phi2.txt`, `_phi1.txt` | 5 s, 8 s |
| `hensel_recheck.py A|B|phi2|phi1 600` | every local term of the four main `Θ₄` computations re-derived at Hensel-certified points with the reviewer's Hilbert symbols, and no term −1 at the primes 47 ≤ p < 600 outside the place set → `hensel_recheck_*.txt` | 60–85 s each |
| `ctrl_B_orient.py <k> <curve>` | a vanishing control in `r12e`'s orientation (`C4` a torsor under the full-2-torsion curve) on the rank-2 curve y² = x(x + 17)(x − 9) (13 level-4 curves, all 0), and the cross-orientation values on two curves of the controls → `ctrl_B_orient_*_T*.txt`; hints `ctrl_hints_*.json` (PARI's `qfsolve` was the finder; a missing key would be written, which CI's `git diff` catches); prints `# matches` | 14–48 s each |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
