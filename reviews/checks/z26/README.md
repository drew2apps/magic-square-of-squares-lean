# Review z26: build agent B2's Demjanenko–Manin on `E_a` (`experiments/census/ea_dm/`)

Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), with the absolute paths of the reviewer's scratch folder replaced by paths relative to this folder and a banner line added to each script; `iso195_exact.txt` and `forge.txt` were produced by the integrator from the scripts (after the change of `ea_dm.py`'s closing message, which `iso195_exact.py` prints through B2's code). Tier D, not counted; nothing here changes the census. The review itself is `reviews/review_z26.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; some scripts need Sage with eclib (passagemath-eclib, which `scripts/census/g1_full/requirements.txt` does not list), so they are not in CI.

| Script | What it checks | Time |
|---|---|---|
| `iso195_exact.py` | (195,28) directly, in exact arithmetic with B2's own routines: rank 1 on the explicit Vélu 2-isogenous curve `F` by `rank_second.py`'s descent and pairing, then the generator, height bound and listing of `ea_dm.py` → `iso195_exact.txt` (`status: closed`) | 10 s |
| `geom.py` | sympy: the maps `C → E_a`, the symmetries `t ↦ −t`, `t ↦ 1/t` (written from the prose before reading `ea_dm.py`) | 2 s |
| `forge.py` | more forged inputs through `ea_dm.run` (other generators, `5G + T2`, `101G`, a forged classifier, the other open ratios) → `forge.txt` | 65 s |
| `csearch.py` | a direct search for points of `y² = F0·F8·F4` at the four ratios, `t = u/v`, `0 ≤ u ≤ v ≤ 3000` (numpy) | minutes |
| `mult.py` | which of the twelve quotients of Result 3 are isogenous to `E_a` (`a_p` at 40 good primes; finder level) | seconds |
| `plant_search.py` (`plant_search.out`) | a search for a non-degenerate point of `C` in a rank-1 setting (none found for `m < 90`) | minutes |
| `anrank.py` (`anrank.out`) | PARI's analytic rank of `E_a` at (223,167) (numerical, a check only) | 333 s |
| `indep.py`, `indep2.py`, `isog.py`, `iso195.py`, `iso195b.py`, `binf.py` | Sage/eclib: torsion, Selmer ranks, `mwrank`, saturation, heights, the 2-isogenous curves of (195,28), the CPS constant (floats as a guide) | seconds to minutes |

The CI line (`iso195_exact.py`) is in the job `research` of `.github/workflows/ci.yml`.
