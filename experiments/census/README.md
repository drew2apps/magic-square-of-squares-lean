Written with Claude (an AI model) for this project.

# `experiments/census/`: the census of edge ratios m ≤ 1000: the work behind it

Added in 0.9.0, when `experiments/` was regrouped by topic; the paths in this folder's notes and programs were updated to the new layout (the old paths: [docs/MOVED_IN_0.9.0.md](../../docs/MOVED_IN_0.9.0.md)). Labels used here (tiers, result names such as G1E or M3-12, agent and review ids such as z15 or REV25-A, run numbers) are explained in [docs/GLOSSARY.md](../../docs/GLOSSARY.md).

The computations and written arguments that the census of `m ≤ 1000` rests on or was checked against, apart from the census programs themselves (`scripts/census/`) and the Lean libraries: the second programs of the computation-only closures (tier B, `second_programs/`), the 2-descent triage of run 18, and the work on the nine ratios that were open in 0.7.0 (sheets, specifications, routes, plain-descent routes, Fisher's `Θ₄`, the local step, (627,364) over `ℚ(i)`) and the exchange symmetry. Tiers as in each folder's README and `LEDGER.md` (B for the second programs; C and D for the rest, A for the Lean files the exchange symmetry goes with); the census counts are `README.md`'s and are not changed by anything here.

| Folder | What (from its README) | Tier | Until 0.8.5 |
|---|---|---|---|
| [`ea_dm/`](ea_dm/README.md) | Demjanenko–Manin on `E_a` (run 13, build agent B2) | D. | `experiments/ea_dm/` |
| [`exchange_symmetry/`](exchange_symmetry/README.md) | the exchange symmetry (run 10) | A (the Lean files) and D (the check). | `experiments/exchange/` |
| [`five_class_local_step/`](five_class_local_step/README.md) | the five-class step 3 at the three twice-square ratios, once more (long-running session, round 20) | D (computed, exact). | `experiments/l12-five-class-step3/` |
| [`last_pair_ranks/`](last_pair_ranks/README.md) | ranks for the last pair (research session, rounds 13, 13b) | D. | `experiments/research-pairing/last_pair_ranks/` |
| [`local_step_exhaustion/`](local_step_exhaustion/README.md) | the local step of the second descent by exhaustion (long-running session, round 12 A) | D (computed, exact). | `experiments/r12a/` |
| [`nine_ratios_routes/`](nine_ratios_routes/README.md) | the routes for the nine census ratios open in 0.7.0, checked again, and the 45 ratios beyond (run 16, research round 14, sub-agent `nine`) | D (computed), with NR-1 a written proof (tier C); more in its README | `experiments/research-pairing/nine_ratios_routes/` |
| [`nine_ratios_sheets/`](nine_ratios_sheets/README.md) | one sheet per ratio open in 0.7.0 (research session, round 10) | D (documentation). | `experiments/research-pairing/nine_ratios_sheets/` |
| [`nine_ratios_specs/`](nine_ratios_specs/README.md) | specifications for the local step and the height constants (research session, round 10) | C/D. | `experiments/research-pairing/nine_ratios_specs/` |
| [`plain_descent_routes/`](plain_descent_routes/README.md) | rank-0 routes by a plain 2-descent for three pairs open in run 16 (run 16, agent X9) | D (MAP.md) | `experiments/research-pairing/x9_plain_descent_routes/` |
| [`ratio_627_364_over_qi/`](ratio_627_364_over_qi/README.md) | (627,364) over `ℚ(i)` (an experiment; the ratio is counted closed since run 17, on Lean) | D; not counted. | `experiments/open-ratio/` |
| [`ratio_627_364_two_coverings/`](ratio_627_364_two_coverings/README.md) | (627,364), a point search over `ℚ(i)` (run 11) | D. | `experiments/conductor-t13/` |
| [`second_programs/`](second_programs/README.md) | a second program for the census closures that rest on computations only (run 18, agent h18) | B (second programs for tier-B steps). | `experiments/census_second_program/` |
| [`theta4_440_279/`](theta4_440_279/README.md) | Fisher's `Θ₄` on the curve of (440,279) (research session) | C (computed exactly; conditional on Fisher (2017) as implemented). | `experiments/research-pairing/theta4_440_279/` |
| [`theta4_719_161/`](theta4_719_161/README.md) | Fisher's `Θ₄` on the curve of (440,279), (719,161) (long-running session, round 12 E) | C. | `experiments/r12e/` |
| [`two_descent_triage/`](two_descent_triage/README.md) | can a 2-descent move a computation-only closure to Lean? (K12's triage, REFK12's exact bounds) | D (computed / experimental) | `experiments/k12_triage/` |
