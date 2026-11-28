# Review z27: Theorems S1 and S2 of research round 8

Written by an AI model (reviewer z27), not read by a person; copied into the repository by the integrator (I14, run 14, 28 November 2026), unchanged. Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z27.md` ("Theorem S1" there is round 8's, `research-pairing/sunit_r1/SUNIT_R1.md`, not the Theorem S1 of `SELMER_SQUARE.md`). Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's dry run, on shared cores. Each script prints `# matches` or `# DIFFERS`; CI compares the whole output with the committed `.txt`.

| Script | What it checks | Time |
|---|---|---|
| `p2q_reduction.py` | the support `(2,1), (2,−1), (1,1)` of `e = p²q` in both sign types (sympy), and the gcd of the coordinates over 2,250 Gaussian primes: `σ⁴ = ±S` (sin–cos) and `σ⁴ = ±T/δ`, `δ ∈ {1, 3}` (cos–sin) → `p2q_reduction.txt` | 1 s |
| `supports_indep.py` | own enumeration of the supports of `SUNIT_R2.md` §3 from the prose: 102,228 / 96,306 / 2,268 / 1,654, and 845 open up to `σ ↔ σ̄` → `supports_indep.txt` | 1 s |
| `rank_check.py` | the curves of rule E and of the `p²q` quotients by PARI's `ellfromeqn`, `ellrank`, `elltors` → `rank_check.txt` | 1 s |
| `certify_ruleE.py` | the class group of `ℚ(√2)` behind rule E's 2-descent certified (`bnfcertify`) → `certify_ruleE.txt` | 1 s |
| `rules_PQ_indep.py` | the 2-adic statements of rule P and the gcd claim of rule Q on wider ranges → `rules_PQ_indep.txt` | 31 s |
| `indep_two_primes.py` | `e = pq` (`q < 3000`), `p²q` (`< 500`), `p^k`, `p^k q^l` by Gaussian factorisation, Cornacchia and brute force: 0 relations → `indep_two_primes.txt` | 170 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 14 block).
