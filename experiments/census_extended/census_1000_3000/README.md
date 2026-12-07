# census2000: ratios with `1000 < m ≤ 3000` (not counted)

Written with Claude (an AI model) for this project (agent i17c, run 17, 30 November 2026). Added in run 17 so that every folder of
`experiments/` has a README; the files of this folder are unchanged.

**What.** The long-running AI session's census pipeline for `1000 < m ≤ 3000` (26 November 2026), written up in `CENSUS3000.md`: congruences (`gen_pairs.py`), the repository's class criterion, the second descent, rank-0 quotients, Demjanenko–Manin (`dm_pari.py`, outputs `dm*.jsonl` with their logs), the rank-1 route. If every program is right, every coprime ratio in that range is excluded, under the conditions of the write-up's label table (PARI's rank bounds; Demjanenko–Manin generators saturated only at primes `≤ 1000`; the conditions of the rank-1 route). **Tier.** D (computed, not proved; nothing above 1000 is in Lean); not counted, since the census stops at `m ≤ 1000`. **LEDGER.** Tier D row "Beyond the census, `1000 < m ≤ 9000`". **CI.** The job `build` compiles the programs; `experiments/README.md` ("Rerunning") says how to rerun them; `census_3000_11000/` continues the range.
