# l8-hc-extend: the sweeps (HC1), (HC2) extended (long-running session, rounds 18 and 20)

Written with Claude (an AI model) for this project (agent i17c, run 17, 30 November 2026; edited by z52, run 17). Added in run 17 so that every folder of
`experiments/` has a README; the round-20 files (`data/`, `l8_sum.py`, the new sections of `NOTES_L8.md`) were added by z52 in run 17. Nothing here is counted in the census.

**What.** L8: (HC2) rerun to `10⁹` by a second implementation of the same procedure (byte-identical), and, in round 20, (HC1) extended from `M ≤ 10⁷` to `M ≤ 10⁸` (all 90 blocks of `10⁶`, no event) and (HC2) from `p^k ≤ 10⁹` to `p^k ≤ 10¹¹` (no configuration; above `10⁹` the case `k = 1` rests on `hgfix_k1.c` alone); the block outputs are in `data/` (`l8_sum.py` checks that they tile the ranges and that no event occurred). **Read.** `NOTES_L8.md`. **Tier.** D (computed, exact). **LEDGER.** Tier D rows "(HC1)" and "(HC2)". **Review.** z51, §6 (the rerun of (HC2) holds; the (HC1) range recount holds, one bound corrected); z52 (round 20: both extensions hold as computations; two (HC1) blocks and the (HC2) `k ≥ 2` line rerun, byte-identical). **CI.** job `research16`.
