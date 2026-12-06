# referee_x3: the programs of review x3

Written by an AI model (i17c, run 17, 30 November 2026), not read by a person. Added in run 17 so that every folder of
`experiments/` has a README; the files of this folder are unchanged.

**What.** The checks that the separate hostile AI reviewer x3 wrote and ran for `reviews/review_x3.md` (run 5): the long-running session's run-5 bundle (`experiments/census_extended/census_3000_11000/g4k/`, `census_3000_11000/rank1/`, `ratio_627_364_over_qi/ctp/`): independent rank, index, torsion and Demjanenko–Manin checks (`rank_pari.py`, `index_indep.py`, `torsion_exact.py`, `dm_indep.py`, `q2_indep.py`, the negative tests `neg_indep.py`) and the shell bundles `ci_bundle*.sh`. The report says which file checks which claim, and gives the commands. **Tier.** These are the reviewer's own computations, evidence for the review's verdicts (tier D as computations); the claims checked are tier D (beyond the census, not counted). **LEDGER.** the tier-D rows "Beyond the census, `1000 < m ≤ 9000`" and "(627,364): the rank over `ℚ(i)` of the corner curve". **CI.** no job reruns this folder; `ci_bundle.sh` is the reviewer's own runner.
