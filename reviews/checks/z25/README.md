# Review z25: `Brunori.lean` and `GaussValuation.lean`

Written by an AI model (reviewer z25), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), unchanged (the unchanged copies of `indep_class.py` and `gauss_descent.py` the reviewer loaded are not committed; the repository's own files are byte-identical to them). Tier D (a check of tier-A statements against the programs), not counted; nothing here changes the census. The review itself is `reviews/review_z25.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `dsets_check.py IC GD` | builds the sets `D_0, D_8, D_4, D_L, D_U` from the conclusions of the Lean theorems (`alpha0_mem_D0`, …, `gamma4_D`) as classes of `K*/K*²` and compares them with `indep_class.support_set` (file IC) and `gauss_descent.dsets` (file GD) at the nine ratios open in 0.7.0 and ten others: the same sets → `dsets_check.txt`, last line `ALL EQUAL: True` | 1 s |
| `dsets_neg.py dsets_check.py` | negative tests of the class comparison (a dropped element, a non-square multiple are detected); prints `negative tests OK` | 1 s |
| `brunori_search.py N` | an exhaustive search for counterexamples to Brunori's statement with hypotenuse ≤ N: none for N = 10⁶ (`brunori_1e6.txt`, about 25 minutes; not in CI) |  |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
