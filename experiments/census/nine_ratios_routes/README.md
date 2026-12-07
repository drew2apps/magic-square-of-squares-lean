# nine_ratios_routes: the routes for the nine census ratios open in 0.7.0, checked again, and the 45 ratios beyond (run 16, research round 14, sub-agent `nine`)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `NINE_RATIOS.md` (one table: ratio, partner, route, curves and ranks, what must be trusted; the NR-1 route
step by step; second routes; where a step is weaker than claimed; §A step 3 with five classes; §B the 45 ratios with
`1000 < m ≤ 3000`), `NR_LEMMA.md` (NR-1, the case split: a written proof), Lean-ready data (`NR_sheets.json`, four
`sheet_*.md`). X9's three routes are reproduced by PARI and an own descent; a second rank input for (223,167)
(`d = −223`, not isogenous to the chain's curve); beyond the census 36 of the 45 close with a plain 2-descent when
members up to `m = 4903` are used, 41 with the exact pairing, 4 need a pairing. This folder changes no count by itself (since run 16 the census counts (195,28), (223,167) as closed on the Lean proofs of `NoMSS195Final.lean`, and since run 17 (991,263), (627,364), (719,161), (440,279) on those of `NoMSS991Census.lean`, `NoMSS719Census.lean`, which formalise the NR-1 route of this folder (X9's case split): 425 listed, 422 closed, 3 open; at the time of this round 425 / 416 / 9).

**Tier.** D (computed), with NR-1 a written proof (tier C); nothing here is counted: of the nine, (195,28) and (223,167) are counted closed since run 16 on their Lean proofs (not on this folder), (991,263), (627,364), (719,161), (440,279) since run 17 on theirs, and the other three, (609,200), (809,409), (861,620), since the third decision of run 17 on theirs (`docs/DECISIONS.md` §3): none of the nine is open.

**Reviewer.** z51 (`reviews/review_z51.md`): F1 (the five-class step 3) holds and was already in the repository (z46);
F2, F3 concern the round-14 prompt's summary only; NR-1 holds; the (223,167) route holds as checked; X9's "31 closed,
14 left" and this folder's 36/41/4 are both right (members inside the list versus beyond); "all nine still rest on step
3, which is not in Lean" fails for (195,28) and (223,167) once the run-16 Lean is merged. Replacement texts applied. Since run 17 the five-class step 3 is in Lean (`MagicSquareOfSquares/CensusLocalStep5.lean`, build agent K5; review R17M: holds).

**Depends on.** `SECOND_DESCENT_CHAIN.md`, the step-3 programs (`tuple_descent.py`, `indep_class.py`), PARI/cypari2.

**Files.** As delivered; `NR_wide.py` (17 min), `NR_beyond_table.py` (20 min) were not rerun by the session; not in CI.
