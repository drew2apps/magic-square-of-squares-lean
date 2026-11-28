# Review z29: Proposition N, the good-prime model and Theorem E over ℤ

Written by an AI model (reviewer z29), not read by a person; copied into the repository by the integrator (I14, run 14, 28 November 2026), with the absolute paths of the reviewer's scratch folder replaced by paths relative to this folder and a banner line added to each script. Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z29.md`. Python 3.13, sympy 1.14.0, numpy; `my_t2.py` imports `experiments/referee_z16/z16_five.py` (cypari2). Each script prints `# matches` or `# DIFFERS`; CI compares the whole output with the committed `.txt`.

| Script | What it checks | Time |
|---|---|---|
| `propN_check.py` | Proposition N (a) at 80 ratios with an own exact local test in `ℚ_p ⊗ ℚ(i)`; kills above 61 → `propN_check.txt` | 5 s |
| `klein_check.py` | the identities of `GOOD_PRIME.md` §2.2, `s_p` and the Klein invariance at six primes → `klein_check.txt` | 1 s |
| `branch_effect.py` | points over the branch points add allowed vectors (the "iff" of §1 fails) → `branch_effect.txt` | 1 s |
| `hw_threshold.py` | the thresholds 67,583 / 66,562 / 2,370,560 / 1154 exactly → `hw_threshold.txt` | 2 s |
| `disc8.py` | good primes are those where the 8 branch points are distinct (sympy) → `disc8.txt` | 1 s |
| `law_q.py` | the corrected bad-prime law `(dL·dU/q) = 1` → `law_q.txt` | 14 s |
| `my_cand.py 400` | `Cand` from the Lean-ready prose equals round 7's definition → `my_cand_400.txt` | 2 s |
| `my_t1.py 100 200` | each lemma of `THEOREM_E_LEAN_READY.md` on points satisfying its own hypotheses → `my_t1_100_200.txt` | 10 s |
| `gen_f0f8.py 500 100000` | the lemmas on 5,688 non-axis points with `F0`, `F8` squares → `gen_f0f8_500_100000.txt` | 3 s |
| `spot25.py` | the aggregates of `GOOD_PRIME.md` §5 and five ratios in detail → `spot25.txt` | 1 s |
| `my_t2.py b`, `my_t2.py a` | T2b and T2a of `theorem_e.py` with z29's `Cand` → `my_t2b.txt`, `my_t2a.txt` (T2a: 224 s, not in CI) | 27 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 14 block).
