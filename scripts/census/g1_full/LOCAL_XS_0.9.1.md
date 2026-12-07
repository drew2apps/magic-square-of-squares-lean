Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1. Not checked by a person.

# `DFull.local_xs` in release 0.9.1: the opt-in fix, and the CI commands run before and after

**The failure.** `DFull.local_xs` (`rank_second.py`) samples local points `x = e + u·p^k` with `k` in `[−6, 14)` and
asserts after 200,000 tries. Research round 28 found 107 (ratio, class, place) rows of the forced-class research where it
asserts: two roots are `p`-adically close (`v_p(e_i − e_j)` from 15 to 25; 106 rows at `p = 2`, one at `p = 17`), and
the local points lie deeper than `p^13` (`local_xs_reproducers.tsv`).

**Round 30's fix** widens the window to `[−6, 14 + V)`, `V = max v_p(e_i − e_j)`, in a second loop reached only where the
first loop found too few points. Round 30 said that runs that passed before never reach it, so that their outputs are
unchanged. **That is not so for a program that catches the assertion.** INT31 ran 52 CI commands that import
`rank_second.py` (the census-support job's Fisher, `Θ₄` and `rank_second.py` lines of `ci.yml`, and the lines of
`research.yml` whose programs use `DFull`, directly or through another module) three times in copies of the tree:
with the old file (with one log line added just before the assertion, to record where it fires), with round 30's
always-on diff, and with the file of this release. The old file's assertion fired four times (at `p = 2`), and with the
always-on diff `h7_e04_rank.py` (`experiments/census_extended/phantoms_and_survivor_hunt/h7/`, research job
`descents`), which catches the assertion and prints "pairing not computed", printed other lines (the pairings computed;
its conclusions "so rank = 1", "so rank ≤ 3" unchanged) and no longer matched its committed `h7_e04_rank.txt`.

**So the fix is in this release as an opt-in**: `rank_second.WIDE_LOCAL_XS = False` by default; a caller sets it to
`True` to get the second loop. With the default the code path is the old one, and the 52 outputs are identical to the
old file's (below; one differs only in its own timing line). `local_xs_wide_test.py` checks the 107 rows with the option on
(every row gives three points, each on the covering over `ℚ_p` by the test's own square test; 302 s on 2 shared cores)
and, with `--negative`, that the default still fails there and that a planted non-point is refused (`research.yml`,
job `research17`). The owner may prefer round 30's always-on version with a regenerated `h7_e04_rank.txt`.

| # | directory | command | before (old file) | 0.9.1 file (option off) | same? | round 30's always-on diff |
|---|---|---|---|---|---|---|
| 1 | `scripts/census/g1_full` | `python3 rank_second.py` | equal e36a428d1998ceec | equal e36a428d1998ceec | identical | same |
| 2 | `scripts/census/g1_full` | `python3 rank_second.py --negative` | equal ee546aa1cd528d01 | equal ee546aa1cd528d01 | identical | same |
| 3 | `reviews/checks/z51` | `python3 -I -B p_vs_xf.py 60 3` | match 82565caca1107831 | match 0721053b76f63d42 | differs only in its "run time" line | DIFFERENT (timing line only) |
| 4 | `experiments/census/ea_dm` | `python3 -I ea_dm.py` | match c3bef11c425c2b2a | match c3bef11c425c2b2a | identical | same |
| 5 | `experiments/census/ea_dm` | `python3 -I ea_dm.py --negative` | match db0dca6c5da96da6 | match db0dca6c5da96da6 | identical | same |
| 6 | `experiments/census/ea_dm` | `python3 -I ea_rank_z7.py` | match c5faf6406087a596 | match c5faf6406087a596 | identical | same |
| 7 | `experiments/census/ea_dm` | `python3 -I ea_rank_table.py` | match f8dcb4ca531930fa | match f8dcb4ca531930fa | identical | same |
| 8 | `reviews/checks/z26` | `python3 -I iso195_exact.py` | equal 475b038866939c8d | equal 475b038866939c8d | identical | same |
| 9 | `scripts/census/second_descent` | `python3 rank0_ct.py` | match 064de55ed7fb6f82 | match 064de55ed7fb6f82 | identical | same |
| 10 | `scripts/census/second_descent` | `python3 rank0_ct.py --negative` | match 51efef6737af8e98 | match 51efef6737af8e98 | identical | same |
| 11 | `experiments/census_extended/phantoms_and_survivor_hunt/h1` | `python3 h1_pairs.py --negative` | match 4ba3397b4661f711 | match 4ba3397b4661f711 | identical | same |
| 12 | `experiments/census_extended/phantoms_and_survivor_hunt/h1` | `python3 h1_rank0_exact.py --negative` | match 9728c1da6109f00e | match 9728c1da6109f00e | identical | same |
| 13 | `experiments/census_extended/phantoms_and_survivor_hunt/h1` | `python3 h1_iso.py` | match b00ffea47ad059e1 | match b00ffea47ad059e1 | identical | same |
| 14 | `experiments/census_extended/phantoms_and_survivor_hunt/h1` | `python3 h1_iso.py --negative` | match 0a3300c836c3239b | match 0a3300c836c3239b | identical | same |
| 15 | `experiments/census_extended/phantoms_and_survivor_hunt/h7` | `python3 h7_g4k_rank1.py` | match 8ace06592f2aebee | match 8ace06592f2aebee | identical | same |
| 16 | `experiments/census_extended/phantoms_and_survivor_hunt/h7` | `python3 h7_g4k_rank1.py --negative` | match 9321404f0abe506e | match 9321404f0abe506e | identical | same |
| 17 | `experiments/census_extended/phantoms_and_survivor_hunt/h7` | `python3 h7_e04_rank.py` | match 6d2065221bba79ae | match 6d2065221bba79ae | identical | DIFFERENT |
| 18 | `experiments/census_extended/phantoms_and_survivor_hunt/h7` | `python3 h7_e04_rank.py --negative` | match 1ad9c0e9f3125559 | match 1ad9c0e9f3125559 | identical | same |
| 19 | `experiments/census_extended/phantoms_and_survivor_hunt/h7` | `python3 h7_g4k_rank1.py 13348,3795 13899,1180` | equal 38e1f8190d425830 | equal 38e1f8190d425830 | identical | same |
| 20 | `experiments/local_laws_and_pairings/good_prime_removals_and_pairing` | `python3 -I t10_pairct.py --negative` | equal 3d4a1ec49df81cff | equal 3d4a1ec49df81cff | identical | same |
| 21 | `experiments/local_laws_and_pairings/good_prime_removals_and_pairing` | `python3 -I t10_pairct.py --h1control` | equal dd99afece430e252 | equal dd99afece430e252 | identical | same |
| 22 | `experiments/local_laws_and_pairings/good_prime_removals_and_pairing` | `python3 -I t10_pairct.py --summarize t10_997_a.txt,t10_997_b.txt,t10_15000_s100_a.txt,t10_15000_s100_b.txt` | equal e43921b36c0e7790 | equal e43921b36c0e7790 | identical | same |
| 23 | `reviews/checks/z17` | `python3 -I z17_neither.py a` | match 5d3bce605624b357 | match 5d3bce605624b357 | identical | same |
| 24 | `reviews/checks/z17` | `python3 -I z17_neither.py b` | match d17361d29edc9308 | match d17361d29edc9308 | identical | same |
| 25 | `reviews/checks/z17` | `python3 -I z17_neither.py c` | match 337f851dd495b0c7 | match 337f851dd495b0c7 | identical | same |
| 26 | `reviews/checks/z17` | `python3 -I z17_neither.py e` | match 08bfe4c684a8116a | match 08bfe4c684a8116a | identical | same |
| 27 | `experiments/census_extended/designed_survivor_hunt/i5` | `python3 i5_rank.py --negative` | match 2a74debd40ac9b54 | match 2a74debd40ac9b54 | identical | same |
| 28 | `experiments/census_extended/designed_survivor_hunt/i8` | `python3 i8_pairct.py --negative` | match 2dd6b5a232ef24c6 | match 2dd6b5a232ef24c6 | identical | same |
| 29 | `experiments/census_extended/designed_survivor_hunt/i8` | `python3 i8_pairct.py --compare50` | match 8dbb017dff4478f7 | match 8dbb017dff4478f7 | identical | same |
| 30 | `experiments/fibre_arithmetic_and_selmer/genus3_fibre_jacobian` | `python3 -I genus3_rank_upper.py` | equal 7d7ad81958e5eae5 | equal 7d7ad81958e5eae5 | identical | same |
| 31 | `scripts/census/g1_full` | `python3 rank_fisher.py` | equal 8f9a90c2512a6e4a | equal 8f9a90c2512a6e4a | identical | same |
| 32 | `scripts/census/g1_full` | `python3 rank_fisher.py --negative` | equal 19e491767d8a017f | equal 19e491767d8a017f | identical | same |
| 33 | `scripts/census/g1_full` | `python3 rank_fisher5.py` | equal fe72c2e28c81af38 | equal fe72c2e28c81af38 | identical | same |
| 34 | `scripts/census/g1_full` | `python3 rank_fisher5.py --negative` | equal 202dc2564107bc72 | equal 202dc2564107bc72 | identical | same |
| 35 | `scripts/census/g1_full` | `python3 rank_fisher5_local.py` | equal 6e8b36805c8f71a8 | equal 6e8b36805c8f71a8 | identical | same |
| 36 | `scripts/census/g1_full` | `python3 rank_fisher_theta4.py` | equal 1a631b7f378297c8 | equal 1a631b7f378297c8 | identical | same |
| 37 | `scripts/census/g1_full` | `python3 rank_fisher_theta4.py --negative` | equal 60428de80e9c5e7d | equal 60428de80e9c5e7d | identical | same |
| 38 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_k4.py` | equal 1481c1e60ebe3599 | equal 1481c1e60ebe3599 | identical | same |
| 39 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_k6.py` | equal 02783edbff891271 | equal 02783edbff891271 | identical | same |
| 40 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_recheck.py` | equal 3a5542fb494d21cb | equal 3a5542fb494d21cb | identical | same |
| 41 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_control.py` | equal 9880691b302f0507 | equal 9880691b302f0507 | identical | same |
| 42 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_gen.py 72,65` | equal ecc999a4235519e9 | equal ecc999a4235519e9 | identical | same |
| 43 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_gen.py 920,129` | equal 32f90044628662b0 | equal 32f90044628662b0 | identical | same |
| 44 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_gen.py 760,39` | equal fd1168e8c93bc0da | equal fd1168e8c93bc0da | identical | same |
| 45 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_gen.py 631,71 "--side=E'"` | equal e446005d81cf9c30 | equal e446005d81cf9c30 | identical | n/a (not rerun) |
| 46 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_gen.py 945,248 "--side=E'"` | equal 3e3debb0bb41908e | equal 3e3debb0bb41908e | identical | n/a (not rerun) |
| 47 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_gen_order.py` | equal 45c010dfc65e8abb | equal 45c010dfc65e8abb | identical | same |
| 48 | `scripts/census/g1_full` | `python3 rank_fisher_theta4_norm.py` | equal 74b1a2f9f57c5211 | equal 74b1a2f9f57c5211 | identical | same |
| 49 | `experiments/census/theta4_440_279` | `python3 -I theta4_E1.py` | equal 0bdde68e1f438493 | equal 0bdde68e1f438493 | identical | same |
| 50 | `experiments/census/theta4_719_161` | `python3 -I e_theta.py --negative` | match e186bfdb8c4c494c | match e186bfdb8c4c494c | identical | same |
| 51 | `experiments/census_extended/fisher_pairings_rank_one_rows` | `python3 -I t11_theta.py --negative` | match 39d3ef502ad78746 | match 39d3ef502ad78746 | identical | same |
| 52 | `experiments/census_extended/fisher_pairings_rank_one_rows` | `python3 -I t11_theta.py "Sig+(18313,120)"` | match 0f768440507e9894 | match 0f768440507e9894 | identical | n/a (not rerun) |

Columns 4 and 5: the comparison CI makes ("equal": the output equals the committed file; "match": the program printed
`# matches` and no `DIFFERS`) and the first 16 hex digits of the sha256 of the output. The runs used Python 3.13 with the
pinned packages (`requirements.txt`) and `SYMPY_GROUND_TYPES=gmpy`, as CI does. Round 30's diff was not rerun on rows
45, 46 and 52 (a quoting slip of the harness on its first pass); the old file's assertion did not fire on them.
