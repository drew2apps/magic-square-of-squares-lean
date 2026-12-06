# Review z28: an independent re-implementation of round 8's two-prime classification

Written by an AI model (reviewer z28), not read by a person; copied into the repository by the integrator (I14, run 14, 28 November 2026), unchanged. Tier D, not counted; nothing here changes the census. The review itself is `reviews/review_z28.md`. The scripts import functions of `../../../experiments/seven_squares/sunit_r2/s2_patterns.py` and `s2_search.py` (by executing the part before their main loop) and are run from this folder. PARI 2.17.4 (cypari2 2.2.9), Python 3.13. Each prints `# matches` or `# DIFFERS`; CI compares the whole output with the committed `.txt`.

| Script | What it checks | Time |
|---|---|---|
| `z28_patterns.py` (with `z28_rules.py`) | the support enumeration, Step U, shapes and rules written from the prose, compared support by support with `s2_patterns.py`; the totals asserted → `z28_patterns.txt` | 1 s |
| `z28_search.py` | all representations of `2e²` by PARI's `qfbsolve`, `p < q < 300`, `k, l ≤ 4`: the box formula and no relation; the nearest misses → `z28_search.txt` | 4 s |
| `z28_ultra.py` | the valuations `v_p(R)`, `v_q(R)` predicted by Step U and the first step on non-solutions → `z28_ultra.txt` | 22 s |
| `z28_sieve.py` | a search conditional on Theorem S2(b) for `l = 1` (`q < 10⁶`, `k ≤ 12`) → `z28_sieve.txt` | 27 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 14 block).
