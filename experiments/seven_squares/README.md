Written with Claude (an AI model) for this project.

# `experiments/seven_squares/`: seven squares: the hourglass

Added in 0.9.0, when `experiments/` was regrouped by topic; the paths in this folder's notes and programs were updated to the new layout (the old paths: [docs/MOVED_IN_0.9.0.md](../../docs/MOVED_IN_0.9.0.md)). Labels used here (tiers, result names such as G1E or M3-12, agent and review ids such as z15 or REV25-A, run numbers) are explained in [docs/GLOSSARY.md](../../docs/GLOSSARY.md).

The research session's and the long-running session's work on squares with seven square entries (the hourglass): two primes (`seven_hg5` in Lean), a fixed cofactor and a fixed prime power, cyclotomic and cone steps, Baker bounds, the residual after each round, side Chabauty, and the extended sweeps. Tiers C (written proofs) and D (computed), A for `seven_hg5`. Not counted in the census.

| Folder | What (from its README) | Tier | Until 0.8.5 |
|---|---|---|---|
| [`few_centre_primes_search/`](few_centre_primes_search/README.md) | centres with one, two or three primes `≡ 1 (mod 4)` (long-running session, rounds 14, 15) | D (the searches), with written lemmas. | `experiments/l4-few-primes/` |
| [`fixed_cofactor_sweeps_extended/`](fixed_cofactor_sweeps_extended/README.md) | the sweeps (HC1), (HC2) extended (long-running session, rounds 18 and 20) | D (computed, exact). | `experiments/l8-hc-extend/` |
| [`hourglass_fixed_cofactor/`](hourglass_fixed_cofactor/README.md) | Theorem HC, seven squares with a fixed cofactor (research session, round 11) | C (Theorem HC) and D ((HC1)). | `experiments/research-pairing/hourglass_fixed_cofactor/` |
| [`hourglass_fixed_cofactor_check/`](hourglass_fixed_cofactor_check/README.md) | the session's check of Theorem FC (round 11) | D when written (a record). | `experiments/research-pairing/hourglass_fixed_cofactor_check/` |
| [`hourglass_fixed_prime_power/`](hourglass_fixed_prime_power/README.md) | the sweep (HC2) (research session, round 11) | D. | `experiments/research-pairing/hourglass_fixed_prime_power/` |
| [`hourglass_four_forms/`](hourglass_four_forms/README.md) | the hourglass as four forms, a dead end (research session, round 11) | D. | `experiments/research-pairing/hourglass_four_forms/` |
| [`hourglass_long_shots/`](hourglass_long_shots/README.md) | far-fetched routes for seven squares (research session, round 11) | C (the written proofs) and D (the counts). | `experiments/research-pairing/hourglass_long_shots/` |
| [`review_fixes_rounds_12_13/`](review_fixes_rounds_12_13/README.md) | round 14's fixes to rounds 12–13b (run 16) | D. | `experiments/research-pairing/review_fixes_r12_r13/` |
| [`seven_cone_crosscheck/`](seven_cone_crosscheck/README.md) | each cone family's curves through the other family's 2-descent program (run 16, research round 14) | D (a computation comparing two programs of the same session). | `experiments/research-pairing/seven_cone_crosscheck/` |
| [`seven_cone_curves/`](seven_cone_curves/README.md) | the 28 cone supports left open, as curves (run 16, research round 14, sub-agent `conegeo`) | D (computed; 7H-G-2 and 7H-G-6 are written arguments). | `experiments/research-pairing/seven_cone_curves/` |
| [`seven_cone_diagonal/`](seven_cone_diagonal/README.md) | the three diagonal cone supports of the seven-square residual (run 16, research round 14, sub-agent `conediag`) | D (MAP.md) | `experiments/research-pairing/seven_cone_diagonal/` |
| [`seven_cone_residual/`](seven_cone_residual/README.md) | the seven-square residual for k, l ≤ 6 after round 14 (run 16) | D (computed), conditional on rounds 10–13b, X7 and the six closures. | `experiments/research-pairing/seven_cone_residual/` |
| [`seven_cone_symmetric/`](seven_cone_symmetric/README.md) | the three symmetric cone supports of the seven-square residual (run 16, research round 14, sub-agent `conesym`) | D (computed), as `seven_cone_diagonal/`. | `experiments/research-pairing/seven_cone_symmetric/` |
| [`seven_cyclotomic/`](seven_cyclotomic/README.md) | seven squares, cyclotomic statements (research session, round 12) | C (the statements) and D (the residual). | `experiments/research-pairing/seven_cyclotomic/` |
| [`seven_goal_baker/`](seven_goal_baker/README.md) | bounds by linear forms in logarithms (research session, rounds 13, 13b) | C (7G-B5 conditional on a quoted input, tier E). | `experiments/research-pairing/seven_goal_baker/` |
| [`seven_goal_cones/`](seven_goal_cones/README.md) | the cones of exponent ratios (research session, rounds 13, 13b) | C and D. | `experiments/research-pairing/seven_goal_cones/` |
| [`seven_goal_eliminations/`](seven_goal_eliminations/README.md) | modular eliminations (research session, rounds 13, 13b) | C (the certificates) and D (the residual). | `experiments/research-pairing/seven_goal_eliminations/` |
| [`seven_goal_modular/`](seven_goal_modular/README.md) | congruences modulo 8 (research session, rounds 13, 13b) | C. | `experiments/research-pairing/seven_goal_modular/` |
| [`seven_goal_residual/`](seven_goal_residual/README.md) | the residual after rounds 13, 13b (research session) | D. | `experiments/research-pairing/seven_goal_residual/` |
| [`seven_two_primes/`](seven_two_primes/README.md) | seven squares, two primes (research session, round 10) | C (the proofs), D (the counts); A for `seven_hg5`. | `experiments/research-pairing/seven_two_primes/` |
| [`side_chabauty/`](side_chabauty/README.md) | the seven-square side supports with twist ±3 (run 16, agent X7) | D (MAP.md) | `experiments/research-pairing/x7_side_chabauty/` |
| [`sunit_r2/`](sunit_r2/README.md) | Theorem S2, centre root `pq` (research session, round 8) | C. | `experiments/research-pairing/sunit_r2/` |
| [`two_prime_supports/`](two_prime_supports/README.md) | the open supports of Theorem S2 (long-running session, round 16) | D (conditional). | `experiments/l7-two-prime-supports/` |
