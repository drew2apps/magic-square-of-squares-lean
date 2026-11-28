# Review z31: the long-running session's checkpoints 1–4 (L2′, L3, L4)

Written by an AI model (reviewer z31), not read by a person; copied into the repository by the integrator (I14, run 14, 28 November 2026), unchanged apart from a banner line; the outputs were produced by the integrator from these programs. Tier D, not counted; nothing here changes the census. The review itself is `reviews/review_z31.md`. PARI 2.17.4 (cypari2 2.2.9), Python 3.13, gcc.

| Program | What it checks | Time |
|---|---|---|
| `z31_indep.py two 600 3 3`, `z31_indep.py one 3000 12` | an independent implementation of L4's search from PARI's representations of `2e²` (not the Gaussian-power parametrisation): Lemma 1's and Lemma 3's counts, every relation, and the checksum that `l4_search two 600 3 3 0 1` / `l4_search one 3000 12` print → `z31_indep_two_600_3_3.txt`, `z31_indep_one_3000_12.txt` | 3 s, 1 s |
| `z31_plant.c` (`twop 60 3 3`, `two 20 3 3`) | planted relations in every pattern of L4's pruned search (the search code copied from `l4_search.c`): every line `wrong 0` → `z31_plant_twop_60_3_3.txt`, `z31_plant_two_20_3_3.txt` | < 1 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 14 block).
