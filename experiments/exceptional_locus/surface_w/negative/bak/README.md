Written with Claude (an AI model), 23 December 2026 (UTC), by the conductor of this project. Not checked by a person.

# `negative/bak/`: Bąk's marked ranks on the surface W (not a route)

**Tier D.** The remark "Bąk's marked ranks (surface W)" in the row "Negative results (surface W)" of
[LEDGER.md](../../../../../LEDGER.md), section "The surface W". K. Bąk's aiXiv:2612.02222 writes a 3×3 magic square of
nine distinct integer squares as `m + iS + jD` and proves rank conditions on `y² = x³ − D²x` and `y² = x³ − S²x`
(quoted at tier E). These programs ask whether those conditions close fibres of W. They do not: on W the two steps
vary along every fibre, so the conditions are on the pair `(τ, σ)`, not on a fibre.

| Program | What it computes | Command (from this folder) | Time | Output |
|---|---|---|---|---|
| `identity.py` | With the square built as in `../../reduction/verify.py`, symbolically: `m = (N(τ)N(σ))²`, steps `D1 = Im τ⁴·Re σ⁴`, `D2 = Im σ⁴·Re τ⁴`, the corners `E ± D1`, `E ± D2` and the edges | `python3 -I identity.py` | under a second | `identity_out.txt` (every line `True`) |
| `fibre_check.py` | For every fibre `F_τ` with `r ≤ R`: none of the five forms vanishes over `t1t2(t1² − t2²) = 0`, so `D1/w²`, `D2/w²` have simple zeros there and their square classes are not fixed on the fibre; and `core(dm) ≠ core(D1)` at `σ = 1` | `python3 -I fibre_check.py 60`, then `300` | under a second | `fibre_check_out.txt` (737 and 18,281 fibres; 0 and 0) |
| `generic_dep.py` | PARI `lindep` at 150 digits on 40 real samples of W and of `F_{2+i}`: no small integer relation among the marked points (numerical only), with a planted relation on `E_34` found as a control | `python3 -I generic_dep.py 1; python3 -I generic_dep.py 2` (two seeds) | under a second | `generic_dep_out.txt` |
| `nearmiss2.py` | Points of W with `N(Z1)`, `N(Z2)` squares (a genus-5 quotient of `F_τ`), `r ≤ 60`, `p, q ≤ 400`: none non-degenerate, so Bąk's theorems could not be tested on near misses | `python3 -I nearmiss2.py 60 400` | seconds | `nearmiss2_out.txt` |
| `prop111.py` | Bąk's Proposition 11.1 recomputed: every squarefree `n < 1254` has `ellrank` upper bound ≤ 2; `n = 1254` has rank 3; the least squarefree `n` with a rank-2 lower bound is 34 | `python3 -I prop111.py` | about 17 s | `prop111_out.txt` |

Packages: `sympy`, `numpy`, `cypari2` (PARI 2.17) as pinned in `requirements.txt`; `fibre_check.py` and `nearmiss2.py`
import `../../lib/swlib.py`. None of these programs uses Bąk's Theorems A, B or C; the conclusion "no fibre closes"
rests on the identity and the check of unramified points.
