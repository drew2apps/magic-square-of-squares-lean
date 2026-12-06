# Review z21: the local step by exhaustion (`r12a`), (18313,120) (`r12c`), I8's tier-A ratios

Written by an AI model (reviewer z21), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), unchanged apart from the last four lines of `my_five.txt`, `my_four.txt` (the shell's `time` report), removed by the integrator so that the files are the scripts' output. Tier D, not counted; nothing here changes the census. The review itself is `reviews/review_z21.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `my_local.py five|four <ratios>` | a fifth implementation of the local step of the second descent, by disc refinement (written from the prose before the reviewer read `local_bf.py`): at the nine ratios open in 0.7.0 the change points, survivors and `|W_p|` agree with `r12a` → `my_five.txt`, `my_four.txt` | 6 s, 5 s |
| `my_tierA.py MODP I8 OUT` | the reviewer's own recount of I8's 387 tier-A ratios → `my_tierA_kept.txt` (identical lines to `i8_tierA.txt`) | 2 s |
| `dm58391/` | `experiments/census_extended/census_1000_3000/dm_pari.py` rerun by the reviewer on (58391,4960) and its partner (input `pairs.json`, output `out.jsonl`): the record behind the one tier-A line of `designed_survivor_hunt/i8/neither/neither_log.txt`; conditional on PARI's `ellrank` (rank 1), PARI's saturation at primes ≤ 1000 and floating-point heights | 36 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
