Written with Claude (an AI model) for this project.

# Moved in release 0.9.0

Release 0.9.0 regroups `experiments/` and `scripts/` by topic. Every old path below is the path at release 0.8.5; a
link into an earlier release keeps working when it names the tag (`.../blob/v0.8.5/<old path>`) and breaks when it names
`main` (GitHub does not redirect moved files). Inside a folder that moved whole every file keeps its path relative to
the folder. Records that keep their old paths are read with this table: the review reports in `reviews/` (outside
`reviews/checks/`), `CHANGES.md` before 0.9.0, committed outputs and logs, the files whose bytes are pinned by a
checksum or a certificate, and the docstrings of the Lean files (no Lean file is edited in this phase; their mentions of
moved paths are brought up to date with the next Lean build). Live documents, delivered notes, programs and the CI
workflows were rewritten to the new paths where a mention gave its path from the repository root or from its own file
(path substitutions only, apart from the changes listed at the end); short names relative to the former hub
`experiments/research-pairing/` (such as `explore3/cassels.py` or `xexc_geometry/XEXC_GEOMETRY.md`) and folder levels
written in prose were mostly left as they were, and are read with this table.

## Folders and files

| Old path (0.8.5) | New path (0.9.0) |
|---|---|
| `experiments/census_second_program/` | `experiments/census/second_programs/` |
| `experiments/k12_triage/` | `experiments/census/two_descent_triage/` |
| `experiments/research-pairing/nine_ratios_sheets/` | `experiments/census/nine_ratios_sheets/` |
| `experiments/research-pairing/nine_ratios_specs/` | `experiments/census/nine_ratios_specs/` |
| `experiments/research-pairing/nine_ratios_routes/` | `experiments/census/nine_ratios_routes/` |
| `experiments/research-pairing/x9_plain_descent_routes/` | `experiments/census/plain_descent_routes/` |
| `experiments/research-pairing/last_pair_ranks/` | `experiments/census/last_pair_ranks/` |
| `experiments/research-pairing/theta4_440_279/` | `experiments/census/theta4_440_279/` |
| `experiments/r12e/` | `experiments/census/theta4_719_161/` |
| `experiments/ea_dm/` | `experiments/census/ea_dm/` |
| `experiments/r12a/` | `experiments/census/local_step_exhaustion/` |
| `experiments/l12-five-class-step3/` | `experiments/census/five_class_local_step/` |
| `experiments/open-ratio/` | `experiments/census/ratio_627_364_over_qi/` |
| `experiments/conductor-t13/` | `experiments/census/ratio_627_364_two_coverings/` |
| `experiments/exchange/` | `experiments/census/exchange_symmetry/` |
| `experiments/census2000/` | `experiments/census_extended/census_1000_3000/` |
| `experiments/census-wide/` | `experiments/census_extended/census_3000_11000/` |
| `experiments/census-extended/` | `experiments/census_extended/extended_table/` |
| `experiments/conductor-t11/` | `experiments/census_extended/fisher_pairings_rank_one_rows/` |
| `experiments/r12c/` | `experiments/census_extended/theta3_18313_120/` |
| `experiments/roadmap-g/` | `experiments/census_extended/stress_test_and_degenerate_types/` |
| `experiments/roadmap-h/` | `experiments/census_extended/phantoms_and_survivor_hunt/` |
| `experiments/roadmap-i/` | `experiments/census_extended/designed_survivor_hunt/` |
| `experiments/research-pairing/NOTES.md` | `experiments/local_laws_and_pairings/pairing_formula/NOTES.md` |
| `experiments/research-pairing/PAIRING_FORMULA.md` | `experiments/local_laws_and_pairings/pairing_formula/PAIRING_FORMULA.md` |
| `experiments/research-pairing/assign.py` | `experiments/local_laws_and_pairings/pairing_formula/assign.py` |
| `experiments/research-pairing/check_local.py` | `experiments/local_laws_and_pairings/pairing_formula/check_local.py` |
| `experiments/research-pairing/check_local_08.txt` | `experiments/local_laws_and_pairings/pairing_formula/check_local_08.txt` |
| `experiments/research-pairing/check_local_LU.txt` | `experiments/local_laws_and_pairings/pairing_formula/check_local_LU.txt` |
| `experiments/research-pairing/controls.py` | `experiments/local_laws_and_pairings/pairing_formula/controls.py` |
| `experiments/research-pairing/ct08.py` | `experiments/local_laws_and_pairings/pairing_formula/ct08.py` |
| `experiments/research-pairing/natural_points_627.py` | `experiments/local_laws_and_pairings/pairing_formula/natural_points_627.py` |
| `experiments/research-pairing/parse.py` | `experiments/local_laws_and_pairings/pairing_formula/parse.py` |
| `experiments/research-pairing/note2/` | `experiments/local_laws_and_pairings/note2/` |
| `experiments/research-pairing/note4/` | `experiments/local_laws_and_pairings/note4/` |
| `experiments/research-pairing/explore3/` | `experiments/local_laws_and_pairings/explore3/` |
| `experiments/research-pairing/explore4/` | `experiments/local_laws_and_pairings/explore4/` |
| `experiments/research-pairing/explore5/` | `experiments/local_laws_and_pairings/explore5/` |
| `experiments/research-pairing/explore_rev/` | `experiments/local_laws_and_pairings/explore_rev/` |
| `experiments/research-pairing/family_theorem/` | `experiments/local_laws_and_pairings/family_theorem/` |
| `experiments/research-pairing/pairing_conjecture/` | `experiments/local_laws_and_pairings/pairing_conjecture/` |
| `experiments/research-pairing/five_form_pairing/` | `experiments/local_laws_and_pairings/five_form_pairing/` |
| `experiments/research-pairing/fisher2017_check/` | `experiments/local_laws_and_pairings/fisher2017_check/` |
| `experiments/research-pairing/good_prime_mechanism/` | `experiments/local_laws_and_pairings/good_prime_mechanism/` |
| `experiments/research-pairing/local_law_2_5/` | `experiments/local_laws_and_pairings/local_law_2_5/` |
| `experiments/research-pairing/weak_form_tau/` | `experiments/local_laws_and_pairings/weak_form_tau/` |
| `experiments/l1-strong-form/` | `experiments/local_laws_and_pairings/pairing_conjecture_strong_form/` |
| `experiments/l3-killing-prime/` | `experiments/local_laws_and_pairings/smallest_killing_prime/` |
| `experiments/l6-els-sieve/` | `experiments/local_laws_and_pairings/tau_els_sieve/` |
| `experiments/l9-failure-atlas/` | `experiments/local_laws_and_pairings/tau_failure_atlas/` |
| `experiments/conductor-t10/` | `experiments/local_laws_and_pairings/good_prime_removals_and_pairing/` |
| `experiments/research-pairing/x8_exceptional_rank/` | `experiments/exceptional_locus/exceptional_rank/` |
| `experiments/research-pairing/exceptional_family/` | `experiments/exceptional_locus/exceptional_family/` |
| `experiments/l2-exceptional/` | `experiments/exceptional_locus/exceptional_family_search/` |
| `experiments/research-pairing/xexc_geometry/` | `experiments/exceptional_locus/xexc_geometry/` |
| `experiments/research-pairing/xexc_curves/` | `experiments/exceptional_locus/xexc_curves/` |
| `experiments/research-pairing/xexc_prior_art/` | `experiments/exceptional_locus/xexc_prior_art/` |
| `experiments/research-pairing/round16_moonshot/` | `experiments/curves_on_the_surface/round16_moonshot/` |
| `experiments/research-pairing/round17/` | `experiments/curves_on_the_surface/round17/` |
| `experiments/genus1_bound/` | `experiments/curves_on_the_surface/genus1_bound/` |
| `experiments/genus1_classification/` | `experiments/curves_on_the_surface/genus1_classification/` |
| `experiments/genus2/` | `experiments/curves_on_the_surface/genus2/` |
| `experiments/selmer_e08/` | `experiments/fibre_arithmetic_and_selmer/selmer_e08/` |
| `experiments/research-pairing/moonshot_ms/` | `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/` |
| `experiments/genus3/` | `experiments/fibre_arithmetic_and_selmer/genus3_fibre_jacobian/` |
| `experiments/research-pairing/sunit_theorem/` | `experiments/centre_primes/sunit_theorem/` |
| `experiments/research-pairing/sunit_r1/` | `experiments/centre_primes/sunit_r1/` |
| `experiments/research-pairing/nine_two_primes/` | `experiments/centre_primes/nine_two_primes/` |
| `experiments/research-pairing/nine_two_primes_all/` | `experiments/centre_primes/nine_two_primes_all/` |
| `experiments/research-pairing/nine_two_primes_check/` | `experiments/centre_primes/nine_two_primes_check/` |
| `experiments/research-pairing/nine_three_primes/` | `experiments/centre_primes/nine_three_primes/` |
| `experiments/research-pairing/sunit_r2/` | `experiments/seven_squares/sunit_r2/` |
| `experiments/research-pairing/seven_two_primes/` | `experiments/seven_squares/seven_two_primes/` |
| `experiments/research-pairing/hourglass_long_shots/` | `experiments/seven_squares/hourglass_long_shots/` |
| `experiments/research-pairing/hourglass_fixed_cofactor/` | `experiments/seven_squares/hourglass_fixed_cofactor/` |
| `experiments/research-pairing/hourglass_fixed_prime_power/` | `experiments/seven_squares/hourglass_fixed_prime_power/` |
| `experiments/research-pairing/hourglass_fixed_cofactor_check/` | `experiments/seven_squares/hourglass_fixed_cofactor_check/` |
| `experiments/research-pairing/hourglass_four_forms/` | `experiments/seven_squares/hourglass_four_forms/` |
| `experiments/research-pairing/seven_cyclotomic/` | `experiments/seven_squares/seven_cyclotomic/` |
| `experiments/research-pairing/seven_goal_eliminations/` | `experiments/seven_squares/seven_goal_eliminations/` |
| `experiments/research-pairing/seven_goal_modular/` | `experiments/seven_squares/seven_goal_modular/` |
| `experiments/research-pairing/seven_goal_cones/` | `experiments/seven_squares/seven_goal_cones/` |
| `experiments/research-pairing/seven_goal_baker/` | `experiments/seven_squares/seven_goal_baker/` |
| `experiments/research-pairing/seven_goal_residual/` | `experiments/seven_squares/seven_goal_residual/` |
| `experiments/research-pairing/seven_cone_diagonal/` | `experiments/seven_squares/seven_cone_diagonal/` |
| `experiments/research-pairing/seven_cone_symmetric/` | `experiments/seven_squares/seven_cone_symmetric/` |
| `experiments/research-pairing/seven_cone_crosscheck/` | `experiments/seven_squares/seven_cone_crosscheck/` |
| `experiments/research-pairing/seven_cone_curves/` | `experiments/seven_squares/seven_cone_curves/` |
| `experiments/research-pairing/seven_cone_residual/` | `experiments/seven_squares/seven_cone_residual/` |
| `experiments/research-pairing/x7_side_chabauty/` | `experiments/seven_squares/side_chabauty/` |
| `experiments/research-pairing/review_fixes_r12_r13/` | `experiments/seven_squares/review_fixes_rounds_12_13/` |
| `experiments/l4-few-primes/` | `experiments/seven_squares/few_centre_primes_search/` |
| `experiments/l7-two-prime-supports/` | `experiments/seven_squares/two_prime_supports/` |
| `experiments/l8-hc-extend/` | `experiments/seven_squares/fixed_cofactor_sweeps_extended/` |
| `scripts/perfect_triangle/` | `experiments/cuboid_and_related/perfect_triangle/` |
| `scripts/rational_distance/` | `experiments/cuboid_and_related/rational_distance/` |
| `scripts/hill/` | `experiments/cuboid_and_related/hill_preprint/` |
| `experiments/HANDOFF_26NOV.md` | `experiments/archive/session_summaries/HANDOFF_26NOV.md` |
| `experiments/research-pairing/README.md` | `experiments/archive/research_session_rounds/README.md` |
| `experiments/research-pairing/ROUND6_NOTES_2026-11-27.md` | `experiments/archive/research_session_rounds/ROUND6_NOTES_2026-11-27.md` |
| `experiments/research-pairing/ROUND7_NOTES_2026-11-27.md` | `experiments/archive/research_session_rounds/ROUND7_NOTES_2026-11-27.md` |
| `experiments/research-pairing/ROUND8_NOTES_2026-11-27.md` | `experiments/archive/research_session_rounds/ROUND8_NOTES_2026-11-27.md` |
| `experiments/research-pairing/ROUND9_NOTES_2026-11-28.md` | `experiments/archive/research_session_rounds/ROUND9_NOTES_2026-11-28.md` |
| `experiments/research-pairing/ROUND10_NOTES_2026-11-28.md` | `experiments/archive/research_session_rounds/ROUND10_NOTES_2026-11-28.md` |
| `experiments/research-pairing/ROUND11_NOTES_2026-11-28.md` | `experiments/archive/research_session_rounds/ROUND11_NOTES_2026-11-28.md` |
| `experiments/research-pairing/ROUND12_NOTES_2026-11-28.md` | `experiments/archive/research_session_rounds/ROUND12_NOTES_2026-11-28.md` |
| `experiments/research-pairing/ROUND13_NOTES_2026-11-28.md` | `experiments/archive/research_session_rounds/ROUND13_NOTES_2026-11-28.md` |
| `experiments/research-pairing/ROUND13B_NOTES_2026-11-28.md` | `experiments/archive/research_session_rounds/ROUND13B_NOTES_2026-11-28.md` |
| `experiments/research-pairing/ROUND14_NOTES_2026-11-29.md` | `experiments/archive/research_session_rounds/ROUND14_NOTES_2026-11-29.md` |
| `experiments/referee_x3/` | `reviews/checks/x3/` |
| `experiments/referee_x4/` | `reviews/checks/x4/` |
| `experiments/referee_x6/` | `reviews/checks/x6/` |
| `experiments/referee_z7/` | `reviews/checks/z7/` |
| `experiments/referee_z8/` | `reviews/checks/z8/` |
| `experiments/referee_z9/` | `reviews/checks/z9/` |
| `experiments/referee_z11/` | `reviews/checks/z11/` |
| `experiments/referee_z12/` | `reviews/checks/z12/` |
| `experiments/referee_z13/` | `reviews/checks/z13/` |
| `experiments/referee_z14/` | `reviews/checks/z14/` |
| `experiments/referee_z15/` | `reviews/checks/z15/` |
| `experiments/referee_z16/` | `reviews/checks/z16/` |
| `experiments/referee_z17/` | `reviews/checks/z17/` |
| `experiments/referee_z18/` | `reviews/checks/z18/` |
| `experiments/referee_z19/` | `reviews/checks/z19/` |
| `experiments/referee_z20/` | `reviews/checks/z20/` |
| `experiments/referee_z21/` | `reviews/checks/z21/` |
| `experiments/referee_z22/` | `reviews/checks/z22/` |
| `experiments/referee_z23/` | `reviews/checks/z23/` |
| `experiments/referee_z24/` | `reviews/checks/z24/` |
| `experiments/referee_z25/` | `reviews/checks/z25/` |
| `experiments/referee_z26/` | `reviews/checks/z26/` |
| `experiments/referee_z27/` | `reviews/checks/z27/` |
| `experiments/referee_z28/` | `reviews/checks/z28/` |
| `experiments/referee_z29/` | `reviews/checks/z29/` |
| `experiments/referee_z31/` | `reviews/checks/z31/` |
| `experiments/referee_z33/` | `reviews/checks/z33/` |
| `experiments/referee_z34/` | `reviews/checks/z34/` |
| `experiments/referee_z36/` | `reviews/checks/z36/` |
| `experiments/referee_z37/` | `reviews/checks/z37/` |
| `experiments/referee_z38/` | `reviews/checks/z38/` |
| `experiments/referee_z39/` | `reviews/checks/z39/` |
| `experiments/referee_z41/` | `reviews/checks/z41/` |
| `experiments/referee_z42/` | `reviews/checks/z42/` |
| `experiments/referee_z43/` | `reviews/checks/z43/` |
| `experiments/referee_z44/` | `reviews/checks/z44/` |
| `experiments/referee_z45/` | `reviews/checks/z45/` |
| `experiments/referee_z46/` | `reviews/checks/z46/` |
| `experiments/referee_z47/` | `reviews/checks/z47/` |
| `experiments/referee_z48/` | `reviews/checks/z48/` |
| `experiments/referee_z49/` | `reviews/checks/z49/` |
| `experiments/referee_z50/` | `reviews/checks/z50/` |
| `experiments/referee_z51/` | `reviews/checks/z51/` |
| `experiments/referee_z52/` | `reviews/checks/z52/` |
| `reviews/pushthrough_d477b59/` | `reviews/outside_review_v0_8_4/` |
| `scripts/Audit.lean` | `scripts/checks/Audit.lean` |
| `scripts/AuditInternal.lean` | `scripts/checks/AuditInternal.lean` |
| `scripts/CoverDescentChecks.lean` | `scripts/checks/CoverDescentChecks.lean` |
| `scripts/LocalLawForge.lean` | `scripts/checks/LocalLawForge.lean` |
| `scripts/TwoDescentChecks.lean` | `scripts/checks/TwoDescentChecks.lean` |
| `scripts/audit_internal.txt` | `scripts/checks/audit_internal.txt` |
| `scripts/audit_line.txt` | `scripts/checks/audit_line.txt` |
| `scripts/audit_output.txt` | `scripts/checks/audit_output.txt` |
| `scripts/declared_theorems.txt` | `scripts/checks/declared_theorems.txt` |
| `scripts/check_counts.py` | `scripts/checks/check_counts.py` |
| `scripts/check_counts_data.json` | `scripts/checks/check_counts_data.json` |
| `scripts/check_links.py` | `scripts/checks/check_links.py` |
| `scripts/verify_manifest.py` | `scripts/checks/verify_manifest.py` |
| `scripts/verify_targets.sh` | `scripts/checks/verify_targets.sh` |
| `scripts/ci_memlog.sh` | `scripts/checks/ci_memlog.sh` |
| `scripts/find_result.py` | `scripts/tools/find_result.py` |
| `scripts/lean_theorems.py` | `scripts/tools/lean_theorems.py` |
| `scripts/census_table.py` | `scripts/tools/census_table.py` |
| `scripts/g1_full/` | `scripts/census/g1_full/` |
| `scripts/second_descent/` | `scripts/census/second_descent/` |
| `scripts/gauss_descent/` | `scripts/census/gauss_descent/` |
| `scripts/cover_descent/` | `scripts/census/cover_descent/` |
| `scripts/census_local_step5/` | `scripts/census/census_local_step5/` |
| `scripts/local_law/` | `scripts/census/local_law/` |
| `scripts/search/` | `scripts/census/search/` |
| `scripts/class_hensel_witness.py` | `scripts/census/class_hensel_witness.py` |
| `scripts/degenerate_squares.py` | `scripts/census/degenerate_squares.py` |
| `scripts/degenerate_squares.txt` | `scripts/census/degenerate_squares.txt` |
| `scripts/g1_audit.py` | `scripts/census/g1_audit.py` |
| `scripts/g1_census.py` | `scripts/census/g1_census.py` |
| `scripts/g1_good_primes.py` | `scripts/census/g1_good_primes.py` |
| `scripts/g1_three_kinds.py` | `scripts/census/g1_three_kinds.py` |
| `OUTPUTS.md` | `docs/OUTPUTS.md` |
| `docs/OVERVIEW.md` | `docs/archive/OVERVIEW.md` |
| `docs/PAPER.md` | `docs/archive/PAPER.md` |
| `docs/RECONCILE_0.8.5.md` | `docs/archive/RECONCILE_0.8.5.md` |
| `docs/PRIOR_ART_2026-12.md` | `docs/archive/PRIOR_ART_2026-12.md` |
| `experiments/genus1_classification/controls/-1_0_--force.json` | `experiments/curves_on_the_surface/genus1_classification/controls/m1_0_--force.json` (also renamed: a name starting with `-` is read as an option by shell tools) |
| `experiments/genus1_classification/controls/-1_1_--force.json` | `experiments/curves_on_the_surface/genus1_classification/controls/m1_1_--force.json` (the same) |

Not moved: `REPRODUCE.md` (the owner kept it at the top level), `LEDGER.md`, `NOVELTY.md`, `MAP.md`, `CHANGES.md`,
`CITATION.cff`, the Lean projects (`MagicSquareOfSquares/`, `lean_rank/`), `reviews/review_*.md`, and every other file
of `docs/`.

## Removed in 0.9.0 (the history keeps them)

| Path at 0.8.5 | Why | Kept copy (0.9.0 path) |
|---|---|---|
| `experiments/census-wide/route/scope_9k.err` | empty file (an empty stderr capture, log, test file or run marker) | — |
| `experiments/open-ratio/ctp/run627b.err` | empty file (an empty stderr capture, log, test file or run marker) | — |
| `experiments/open-ratio/ctp/run627c.err` | empty file (an empty stderr capture, log, test file or run marker) | — |
| `experiments/open-ratio/ctp/validation/val_Qi.err` | empty file (an empty stderr capture, log, test file or run marker) | — |
| `experiments/research-pairing/moonshot_ms/item4/corner_scan_80.out` | empty file (an empty stderr capture, log, test file or run marker) | — |
| `experiments/research-pairing/moonshot_ms/item4/test.jsonl` | empty file (an empty stderr capture, log, test file or run marker) | — |
| `experiments/research-pairing/x9_plain_descent_routes/result3_check.log` | empty file (an empty stderr capture, log, test file or run marker) | — |
| `experiments/open-ratio/four/dbg.gp` | a debugging snippet that no file names | — |
| `reviews/pushthrough_d477b59/blockers-A-to-F-research-addendum-…-20261203.md` | the owner's feedback to an outside session (its mathematical corrections are in `docs/BEYOND_THE_WALL.md`) | — |
| `experiments/research-pairing/round17/round17_contracted_locus/new24_p67108859.npy` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_p67108859.npy` |
| `experiments/research-pairing/round17/round17_contracted_locus/new24_p67108763.npy` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_p67108763.npy` |
| `experiments/research-pairing/round17/round17_contracted_locus/new24_s-1-1_p67108763.npy` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_s-1-1_p67108763.npy` |
| `experiments/research-pairing/round17/round17_contracted_locus/new24_s-11_p67108763.npy` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_s-11_p67108763.npy` |
| `experiments/research-pairing/round17/round17_contracted_locus/new24_s1-1_p67108763.npy` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_s1-1_p67108763.npy` |
| `experiments/research-pairing/round17/round17_contracted_locus/new20_p67108763.npy` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/curves_on_the_surface/round17/round17_tensor_scan/new20_p67108763.npy` |
| `experiments/research-pairing/round17/round17_contracted_locus/new20_p67108859.npy` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/curves_on_the_surface/round17/round17_tensor_scan/new20_p67108859.npy` |
| `experiments/referee_z15/session_data/out_997.jsonl` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/local_laws_and_pairings/explore4/out_997.jsonl` |
| `experiments/referee_z15/session_data/out_15000_0.jsonl` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/local_laws_and_pairings/explore4/out_15000_0.jsonl` |
| `experiments/referee_z15/session_data/out_15000_1.jsonl` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/local_laws_and_pairings/explore4/out_15000_1.jsonl` |
| `experiments/referee_z15/session_data/survivors.json` | exact copy; its readers read the kept copy (a one-line path change, noted in the folder README) | `experiments/local_laws_and_pairings/explore4/survivors.json` |

## Names that changed meaning

- `experiments/research-pairing/` no longer exists: its subfolders went to the topic folders above under their own
  names, its run-10 note and scripts to `experiments/local_laws_and_pairings/pairing_formula/`, and its round summaries
  and README to `experiments/archive/research_session_rounds/`. A relative path written for the old hub
  (`../research-pairing/<folder>/`) is now `../<folder>/` within one topic or `../../<topic>/<folder>/` across topics.
- `experiments/referee_<id>/` is `reviews/checks/<id>/`, beside the report `reviews/review_<id>.md`.
- `scripts/` holds three kinds: `scripts/checks/` (what CI runs to check the tree), `scripts/census/` (the census
  programs, siblings as before, so `../<sibling>` between them still holds) and `scripts/tools/` (the search, the
  theorem lists, the census table). The programs of the neighbouring problems (`perfect_triangle/`,
  `rational_distance/`, `hill/`) are in `experiments/cuboid_and_related/`.
- Agent, run and roadmap ids (`r12a`, `conductor-t11`, `roadmap-h`, `l8-`, `x9_`, `k12`, `ms`, `referee_`) are no longer
  folder names; each folder's README keeps the id, and the table above maps it.

## Other changes of the restructure (phase B of 0.9.0)

- **Machine paths.** Machine paths of the AI sandboxes normalised to `<workspace>/` in 0.9.0; the unedited records are
  in v0.8.5. In review reports, reviewers' notes, run outputs, delivered notes and live documents the prefix of a sandbox folder
  or of the owner's home folder became `<workspace>/` and the rest of each path was kept. Files whose bytes are pinned
  keep theirs. Exception: the review trail of the 0.9.0 promotions (`reviews/tier_promotions_0.9.0/r1`–`r3`), added
  after the restructure, keeps the reviewers' scratch paths (pinned; its README says so). The fix batch of 0.9.0 (after
  the review REV09-B) replaced what the restructure's patterns had missed: the folder of the owner's Magma client
  (`ask.py`) in 14 files and two runner scripts, a traceback path in `census/ratio_627_364_over_qi/second_phi.txt`,
  and the same folder in ten review records and two sandbox prefixes in two more (`<workspace>/`).
- **Programs.** Every machine path in a program is now relative to the program's own place in the repository
  (`Path(__file__).parents[k]`). Programs that a reviewer runs from a copy outside the tree also read `MSS_REPO` (the
  repository root), as several programs already did. A program that read a session's scratch folder that is not in
  the repository takes it from one documented variable, `MSS_WORKSPACE` (the folder the records call
  `<workspace>`), and stops or finds nothing when it is unset. `/tmp` in the CI workflows is `$RUNNER_TEMP`; programs
  that wrote scratch to `/tmp` create a temporary folder (`mktemp`, `tempfile.mkdtemp`).
- **Kept as they were** (with reasons in the folder READMEs): the exploration scripts of
  `experiments/local_laws_and_pairings/explore3/`, `explore4/`, `explore5/` and `note2/h2_check.py` read the research
  session's own `/tmp/rn`, `/tmp/mix`, `/tmp/t10`, `/tmp/z12` folders; they are records that do not run from the tree,
  and the CI wrappers that run `explore4/pipeline.py` (`five_form_pairing/five.py`, `family_theorem/shapes_family.py`,
  `pairing_conjecture/family_verify.py`) rewrite its paths in memory and refuse to run if such a folder exists.
- **Pinned files that name old paths** (their bytes may not change; the paths in them are read with this table):
  `curves_on_the_surface/genus1_classification/g1e_lib.py` and `p6_sage.py` (run through `g1e_run.py`, which since 0.9.0
  reads the old tensor path from `g1e_lib.py` itself), the three `parity_barrier_check_*.py` of
  `fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/` (run through the new runner
  `fibre_arithmetic_and_selmer/selmer_e08/parity_barrier_run.py`; its outputs equal the recorded
  `parity_barrier_check_results.txt`), the READMEs and notes listed by the `SHA256SUMS` of `selmer_e08/`, and the comment
  of `local_laws_and_pairings/tau_failure_atlas/l9_good.c`.
- **Generators of pinned Lean files** (`scripts/census/g1_full/gen_lean.py`, `gen_sizecheck.py`, `two_descent_certs.py`,
  `scripts/census/cover_descent/lean_cert.py`, `scripts/census/local_law/gen_ll5_table.py`) still write the old path of
  the generator into the Lean text they produce, so that their output equals the committed Lean file; the Lean files
  change with the next Lean build.
- **Outputs that a check regenerates** and that print a path (`census_extended/extended_table/CENSUS_EXTENDED.tsv`,
  `other_closures.json`; `census/second_programs/second_program.tsv`; the header of
  `scripts/census/g1_full/closing_curves_192.tsv`) were regenerated; the difference is the path only.
- **Duplicates removed** (the table above): the readers of `round17_contracted_locus/` and of `reviews/checks/z15/`
  now read the kept copies; both folder READMEs say so.
- **Private and internal content**: the owner's given name in chatter became "the owner" (attribution lines with his
  handle, `CITATION.cff` and the author line of `docs/archive/PAPER.md` are kept); clock times in his time zone were
  dropped; in delivered notes the session chatter ("nothing was committed, pushed, posted or sent") was dropped and
  headings addressed to the conductor were reworded (in the fix batch of 0.9.0 also where the sentence wraps across
  lines, seven notes, and two headings of `docs/archive/`). Review reports keep their addressing (records). Left as
  delivered: the notes to the conductor of round 12 (`census_extended/designed_survivor_hunt/NOTE_FOR_CONDUCTOR_R12_CP*.md`,
  labelled records that pinned reviews cite by name).
- **Checks taught the layout**: `scripts/checks/check_links.py` (rule (2): every folder of `experiments/` and every
  folder inside one is named in `MAP.md`; the records that are not failed for malformed table rows are the research
  session's folders at their new places and `reviews/checks/`, which is now read too), `check_counts.py` (the READMEs
  of `reviews/checks/` stay in its scan), `verify_manifest.py`, `verify_targets.sh`, `scripts/tools/census_table.py`.
- **Delivered records that did not run from the tree before the move** (static analysis of the planning agent: lines
  that reach `experiments/` itself or climb above the root, mostly in `curves_on_the_surface/round16_moonshot/` and
  `census_extended/designed_survivor_hunt/`) were rewritten by path only and not repaired; the programs that CI runs
  were checked by running the CI commands from the new paths (every step that needs neither Lean nor more than 4 GB,
  the long research jobs in part, by the executor and again by the review REV09-A from a clean clone), and by a run of
  all three workflows on GitHub for `ecb84a5` (green).

## How the restructure was checked

The executor's test compares release 0.8.5 with this tree file by file: every file of 0.8.5 is at its new path with the
same bytes, or differs from them by exactly the substitutions of an edit log (one row per substitution), or is listed
as removed above; no file outside this list was added except the topic READMEs of `experiments/`,
`experiments/local_laws_and_pairings/pairing_formula/README.md`, `reviews/checks/README.md`, the runner
`parity_barrier_run.py` and this table; the content multiset of 0.8.5 equals this tree's plus the removed files. The
moves are one commit of renames at 100% similarity (`git log --follow` keeps each file's history). The edit log is derived
from the two trees, so this test shows where every file went and that nothing was added or lost, not what each edit is;
that was checked by the review REV09-A (every changed line classified: 3,496 path lines, 560 machine-path lines, 141
lines of the owner's name or chatter, 162 inserted and 3 deleted lines in 13 files, 151 others read one by one; 40
edited files chosen at random read in full: path changes and the replacements above only). Since the fix batch of
0.9.0 the test can be rerun from the tree: [scripts/tools/restructure_0_9_0/](../scripts/tools/restructure_0_9_0/README.md)
(the edit log is regenerated by `rs_editlog.py`, so no machine path is committed). Three of the removed empty files,
the run markers `done_11000`, `done_12000`, `done_13000` of
`experiments/census_extended/stress_test_and_degenerate_types/g3/`, were put back in that fix batch: `run_g3.sh` and
`run_g3_stages.sh` read them (REV09-A).
