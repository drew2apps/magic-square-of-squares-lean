# nine_ratios_routes: the routes for the nine census ratios, checked again, and the 45 ratios beyond (run 16, research round 14, sub-agent `nine`)

Written by an AI model (I16c, the run-16 integrator), not read by a person.

**What.** `NINE_RATIOS.md` (one table: ratio, partner, route, curves and ranks, what must be trusted; the NR-1 route
step by step; second routes; where a step is weaker than claimed; §A step 3 with five classes; §B the 45 ratios with
`1000 < m ≤ 3000`), `NR_LEMMA.md` (NR-1, the case split: a written proof), Lean-ready data (`NR_sheets.json`, four
`sheet_*.md`). X9's three routes are reproduced by PARI and an own descent; a second rank input for (223,167)
(`d = −223`, not isogenous to the chain's curve); beyond the census 36 of the 45 close with a plain 2-descent when
members up to `m = 4903` are used, 41 with the exact pairing, 4 need a pairing. Counts unchanged (425 / 416 / 9).

**Tier.** D (computed), with NR-1 a written proof (tier C); the nine ratios stay counted as open.

**Reviewer.** z51 (`reviews/review_z51.md`): F1 (the five-class step 3) holds and was already in the repository (z46);
F2, F3 concern the round-14 prompt's summary only; NR-1 holds; the (223,167) route holds as checked; X9's "31 closed,
14 left" and this folder's 36/41/4 are both right (members inside the list versus beyond); "all nine still rest on step
3, which is not in Lean" fails for (195,28) and (223,167) once the run-16 Lean is merged. Replacement texts applied.

**Depends on.** `SECOND_DESCENT_CHAIN.md`, the step-3 programs (`tuple_descent.py`, `indep_class.py`), PARI/cypari2.

**Files.** As delivered; `NR_wide.py` (17 min), `NR_beyond_table.py` (20 min) were not rerun by the session; not in CI.
