Written with Claude (an AI model) for this project (the topic index of release 0.9.1, POL; rows marked 0.10.0 by INT010). Until 0.9.1 this page
also held the run log of runs 5–15 and the integrators' notes; they are in
[history/research_log_to_0.9.1.md](../history/research_log_to_0.9.1.md), verbatim.

# `experiments/`: the research, by topic

The work beyond the census programs (`scripts/census/`) and the Lean libraries, in nine topic folders. **Nothing here
changes a census count.** Each result's tier is that of [LEDGER.md](../LEDGER.md): most are tier D (computed or
experimental), many have a written proof checked by separate AI reviews (tier C), a few go with Lean files (tier A).
The work was done by separate AI sessions, build agents and reviewing agents, and is committed here as they delivered
it, with the corrections listed in each folder's notes. The folder keeps its name because the papers in
[papers/](../papers/README.md) cite files under it by path. Labels (G1E, M3-12, REV25-A, run 17, …):
[docs/GLOSSARY.md](../docs/GLOSSARY.md). The programs of each review are in [../reviews/checks/](../reviews/checks/README.md).

## Topics

| Topic | What it is about | Start here |
|---|---|---|
| [census/](census/README.md) | the work behind the census `m ≤ 1000`: second programs, the nine ratios open in 0.7.0, Fisher's `Θ₄`, the exchange symmetry | its "Results" and "The results in words"; [docs/CENSUS_TABLE.md](../docs/CENSUS_TABLE.md) |
| [census_extended/](census_extended/README.md) | `m > 1000`, not counted: scans to 11000 and beyond, the extended table, roadmaps G, H, I | `extended_table/` |
| [local_laws_and_pairings/](local_laws_and_pairings/README.md) | the Cassels–Tate pairing notes, the pairing conjecture, the local laws LL-2 and LL-5, the `τ±` sieve | `note2/`, `note4/` |
| [exceptional_locus/](exceptional_locus/README.md) | the exceptional locus of the second descent, the square-type family, the surfaces `X5`, `X_exc`, and (0.10.0) the surface W | `exceptional_rank/`; `surface_w/` (0.10.0) |
| [curves_on_the_surface/](curves_on_the_surface/README.md) | the curves on the surface of magic squares of squares: M3-12 (genus 0), G1-B, G1E (genus ≤ 1), genus 2 | its "The results in words"; `genus1_classification/` |
| [fibre_arithmetic_and_selmer/](fibre_arithmetic_and_selmer/README.md) | the forced Cassels–Tate class (Theorems B and P), the Selmer sessions on `E_08`, the moonshot arithmetic, the genus-3 quotient | its "The results in words"; `forced_class/` |
| [centre_primes/](centre_primes/README.md) | nine squares: the primes of the centre root (Theorem 124, T2, three primes) | `nine_two_primes/` |
| [seven_squares/](seven_squares/README.md) | seven squares (the hourglass) | `seven_two_primes/` |
| [cuboid_and_related/](cuboid_and_related/README.md) | neighbouring problems: the perfect triangle, rational distance, the note on Hill's preprint | its README |

Each topic README opens with its **Results**: the rows of `LEDGER.md` that belong to it, with their tiers, generated
from `LEDGER.md` by `scripts/tools/topic_tables.py` (the map: `scripts/tools/topic_map.tsv`; `quick.sh` checks that
they are up to date). In all:

<!-- topics:begin -->

| Topic | LEDGER rows by tier (a row with several tiers counted at its first; generated from LEDGER.md by `scripts/tools/topic_tables.py`) |
|---|---|
| [census/](census/README.md) | A 27 · B 3 · C 7 · D 14 |
| [census_extended/](census_extended/README.md) | C 2 · D 13 |
| [local_laws_and_pairings/](local_laws_and_pairings/README.md) | A 1 · C 16 · D 13 |
| [exceptional_locus/](exceptional_locus/README.md) | C 6 · D 19 |
| [curves_on_the_surface/](curves_on_the_surface/README.md) | A 4 · C 9 · D 18 |
| [fibre_arithmetic_and_selmer/](fibre_arithmetic_and_selmer/README.md) | C 17 · D 9 |
| [centre_primes/](centre_primes/README.md) | A 1 · C 5 |
| [seven_squares/](seven_squares/README.md) | A 2 · C 10 · D 14 |
| [cuboid_and_related/](cuboid_and_related/README.md) | none |

<!-- topics:end -->

*The folders with tier-C results* (wholly or in part; checked against [docs/MAP.md](../docs/MAP.md) by the integrator INT27,
5 December 2026; `LEDGER.md` gives each result's tier): `local_laws_and_pairings/note2/`, `note4/`, `explore5/` §1,
`family_theorem/`, `pairing_conjecture/`, `five_form_pairing/`, `fisher2017_check/`, `good_prime_mechanism/`,
`local_law_2_5/`, `weak_form_tau/`, `good_prime_removals_and_pairing/`; `census_extended/fisher_pairings_rank_one_rows/`,
`census_extended/theta3_18313_120/`; `census/theta4_440_279/`, `census/theta4_719_161/`, `census/nine_ratios_specs/`;
`exceptional_locus/exceptional_rank/`, `exceptional_family/`, `xexc_geometry/`, `xexc_curves/`, `xexc_prior_art/`, `surface_w/` (0.10.0);
`centre_primes/sunit_theorem/`, `sunit_r1/`, `nine_two_primes/`, `nine_two_primes_all/`, `nine_two_primes_check/`,
`nine_three_primes/`; `seven_squares/sunit_r2/`, `seven_two_primes/`, `hourglass_long_shots/`,
`hourglass_fixed_cofactor/`, `hourglass_fixed_prime_power/`, `hourglass_fixed_cofactor_check/`, `seven_cyclotomic/`,
`seven_goal_*/`; `curves_on_the_surface/round16_moonshot/` (M3-12),
`curves_on_the_surface/genus1_classification/` (G1E); and since 0.9.0 the tier promotions:
`fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/` (Lemma F, `Δ = 1/2`),
`fibre_arithmetic_and_selmer/selmer_e08/e08_selmer/tier_c_w2/` (the Selmer matrix rule),
`selmer_e08/e08_selmer/generic_rank/tier_c/` (the generic-rank lower bounds), `curves_on_the_surface/genus2/tierC/`
(the low-degree exclusions, Theorem 9.6); and since 0.9.1 (the owner's decision of 7 December 2026)
`fibre_arithmetic_and_selmer/forced_class/` (Theorem 1, Part A, Theorem B with Corollaries 1–4, Theorem B′, Theorem OP,
Theorems P, P′, P″, the partner swap, Lemma F1, Theorem R; the rest of the folder tier D). The seventh promotion's folder, `selmer_e08/parity_barrier/tier_c_w2/`, holds
no tier-C result since the deep review DR26: the closed forms of the root numbers, their prime-2 factors `w₂` included,
are tier D (second kind).

## Rerunning

The programs of runs 5–15 were run from the sessions' own folders and still name them; how to make a copy that runs
here, and the tools they need: [history/research_log_to_0.9.1.md](../history/research_log_to_0.9.1.md), section
"Rerunning". The session summaries that were `experiments/archive/` until 0.9.1 are in
[history/sessions/](../history/sessions/README.md). Later folders say how to rerun them in their own READMEs; [REPRODUCE.md](../REPRODUCE.md) gives what CI
reruns.
