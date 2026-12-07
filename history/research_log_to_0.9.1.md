# Experiments: the run log until release 0.9.1

*Written by AI models (Claude) as this repository's `experiments/README.md` (runs 5–15 and the integrators of runs 16–21 and of 0.9.0); moved here verbatim in release 0.9.1 (POL), when that page became a topic index. Its relative links are those of `experiments/`: read them from there (`scripts/checks/check_links.py` resolves them through `history/MOVED_IN_0.9.1.tsv`). This is a record: nothing here is evidence for a current tier; `LEDGER.md` is.*

## What is here

*Integrator's note (i17c, run 17; an AI model): the table below stops before run 16. The
index of every folder by topic, the run-16 folders included, is `MAP.md` (sections 3 to 10); since run 17 every folder
here and in `research-pairing/` has a `README.md` (one paragraph: what, tier, `LEDGER.md` row, review, CI job). The long documents named
below by bare name are in `docs/` (`MAP.md`, section 13).*

| Folder | Write-up | What it claims (labels as in the write-up) |
|---|---|---|
| `census_extended/census_1000_3000/` | `CENSUS3000.md` | the census pipeline for `1000 < m ≤ 3000` |
| `census_extended/census_3000_11000/` | `CENSUS5000.md`, `CENSUS7000.md`, `CENSUS9000.md`, `CENSUS11000.md` | the same for `3000 < m ≤ 9000`, and (run 5, part 2) for `9000 < m ≤ 11000`: there every ratio is excluded under the same conditions, (10512,145) and its partner (10657,10367) only **conditionally on a rank being 1** (rank-1 route; PARI bounds [1,3], root number −1), (10871,4751) through its route-closed partner (7811,3060). Together, for `1000 < m ≤ 9000`: every coprime ratio with `1000 < m ≤ 9000` is excluded except **(7735,4968)**, which run 5 (`census_extended/census_3000_11000/g4k/`) excludes only **conditionally on rank C(ℚ) = 1** of the quotient C: y² = g4·K (that rank is PARI's bound only; the exact descent gives 2); **seven** exclusions are **conditional on a rank being 1** ((3540,2581), (4440,2231), (6121,959), (6671,2209), (6480,4961), (6903,5104), (8249,3720); the exact bounds for their five curves are 3, 5, 3, 3, 3, `census_extended/census_3000_11000/rank1/`); the nine rank-1-route exclusions are conditional on (a) the generator `G` generating `E1(ℚ)` modulo torsion (saturation checked at primes `≤ 2000`) and (b) an AI reading of the constants of Checcoli, Veneziano and Viada; every Demjanenko–Manin exclusion is conditional on PARI's generators (saturation checked only at primes `≤ 1000`); every rank bound is PARI's; (6557,324) and (6881,6233) rest on a **numerical** `L(E,1) ≈ 1.44409` (no rigorous tail bound); `census_extended/census_3000_11000/g4k/` gives them a second route, also conditional on rank C(ℚ) = 1 of their g4·K (PARI's bound; the exact descent gives 3 and 5), and `census_extended/census_3000_11000/lvalue/` an exact interval L(E,1) ∈ [1.444085955623, 1.444085956081] **conditional on PARI's `ellap`** at the good primes (not used by the census table) |
| `census_extended/census_3000_11000/table/` | `NOTES.md` | one table of all 20,682 ratios `1000 < m ≤ 11000` that pass the congruences, with the first step that closes each and that step's label (bookkeeping over the committed records): class 17,636, second descent 2,582, repository L-value 23, rank 0 231, Demjanenko–Manin 175, repository route 9, special 26; (7735,4968) has no closing record (OPEN there); 9 rows conditional on a rank being 1; 25 on a numerical L-value (the 2 above and 23 repository values for `m ≤ 3000`, PARI's with a tail bound) |
| `census_extended/census_3000_11000/lvalue/` | `NOTES.md` | the L-value above for w·f0·f8 of (6557,324) (the repository's `lball_exact` arithmetic, streamed over 1.21·10⁹ terms; conditional on PARI's `ellap`; the six sums from one run on the session's machine), and a rerun of `census_lvalue_big.py` for (700,529) that reproduces the committed record |
| `census/ratio_627_364_over_qi/` | `WRITEUP.md` | (627,364) over `ℚ(i)`: 2-descent and φ-descents (rank `≤ 2`), the Sha ratios across the isogeny class, a cyclic 4-isogeny descent (bounds 3 to 5), and a PARI implementation, written here, of the Cassels–Tate pairing on Sel² (earlier open implementations: PARI's `ellrank` over ℚ; Kepler71's Sage code over quadratic fields, 12 September 2026), which vanishes on Sel² of `E₁` (as `scripts/census/second_descent/kctp*.py` found) and, in run 5, on the deciding value of Sel² of `E₄`, so Sel² with its pairing cannot prove rank 0 for `E₄` (a second implementation, unreviewed) |
| `census_extended/stress_test_and_degenerate_types/` | `g1/` … `g4/NOTES.md` (with the session's `REPORT_G1.md` … `REPORT_G4.md`) | run 6, Roadmap G: a stress test of the four-class reduction on 340,000 random ratios to `m = 10⁹` (no survivor) with an exact local test at odd primes (`g1/`); which primes empty the four-class set, test 6 of `COMPLETE.md` §7 answered **no** (`g2/`); the census of the two degenerate types for `11000 < m ≤ 13000` (4 open, 3 conditional; `g3/`; in run 7 extended to `14000`: 916 ratios, 6 open, 3 conditional); a point search on the square-type fibres to `m = 20,000`, a search, not a certificate (`g4/`) |
| `census_extended/phantoms_and_survivor_hunt/` | `NOTES.md` and `h1/` … `h7/NOTES.md` (with the session's `HANDOFF_ROADMAP_H.md` and `REPORT_H<n>.md`) | run 7, Roadmap H: phantoms of the four-class descent (7 true partner pairs, all explained; `h1/`); no survivor among every non-degenerate ratio with `15000 < m ≤ 30000` (`h2/`); tables of the local images at good primes `≤ 1153`, the session's completeness step withdrawn (`h3/`); G1's three out-of-memory ratios (`h4/`); the quotients of (627,364), (991,263) (`h6/`); rank 1 for F4's `g4·K` at four ratios and the `E04` bounds of tier B by a full-2-torsion isogenous curve (`h7/`); G3's block `13000 < m ≤ 14000` is under `census_extended/stress_test_and_degenerate_types/g3/` |
| `local_laws_and_pairings/good_prime_removals_and_pairing/` | `NOTES.md` | run 9: are the good-prime removals of the four-class descent shadowed by the Cassels–Tate pairing on the pair curves? On 201 ratios that need a good prime, each of the 1,766 tuples left by the bad primes is also removed by the pairing (1,762) or by a pair curve of rank 0 (4); not at the degenerate controls (627,364), (991,263) (a candidate mechanism, not a proof; review z11: holds with gaps) |
| `research-pairing/` | `NOTES.md` (with the session's `PAIRING_FORMULA.md`) | run 10: on the pair curves `E_08`, `E_LU` (Frey curves of a Pythagorean triple) the Cassels–Tate pairing in closed form, Hilbert and Legendre symbols of `δ = mn·d0·d8`, resp. `(m² − n²)·dL·dU` (term at 2 numerical); agrees with `rank_second` on 28,918 distinct cases on 146 and 133 of the pilot's ratios (review z12: holds on the sample tested, with corrections: coprime `m > n`, counts per distinct case, literature); no known formula for the four mixed curves. Run 11: `note2/` (the local terms derived, tier C; review z13), `explore3/` (the mixed curves: a Rédei symbol with third entry `W`; review z14), `explore4/` (the pairing on all 937 four-form ratios `m ≤ 15000`; review z15), `explore5/` (Theorem B; the centre in the bad-prime test; ghost laws; reviews z14, z16) |
| `census/exchange_symmetry/` | `NOTES.md` | run 10: the exchange symmetry for the rational system (tier A, `Exchange.lean`, `ExchangeCensus.lean`; for `IsMSS` the second ratio was already in the library) and a check at the nine ratios open in 0.7.0: a solution there with `t ∉ {0, ±1, ∞}` has its second ratio outside the census range (not reviewed by a separate agent apart from the pre-publication referee) |
| `fibre_arithmetic_and_selmer/genus3_fibre_jacobian/` | `NOTES.md` | run 11 (build agent t12, on a separate session's note): `y² = F0·F8·L·U` has its Jacobian isogenous to `E1 × E2 × E3` (tier C); at the nine ratios open in 0.7.0 every `E_i` has a point of infinite order, so no rank-0 closure and no Demjanenko–Manin route; the (627,364) corner curve over `ℚ(i)` is not a ℚ-curve; not reviewed by a separate agent |
| `census_extended/fisher_pairings_rank_one_rows/` | `NOTES.md` | run 11 (build agent t11): Fisher's pairings on I5's nine curves; two bounds 5 → 3, none reaches 1, so the rows conditional on a rank being 1 stay conditional (tier C; not reviewed by a separate agent) |
| `census/ratio_627_364_two_coverings/` | `NOTES.md` | run 11 (build agent t13): (627,364) over `ℚ(i)`, a 2-covering search of about 5·10¹⁰ pairs, no point of infinite order; rank 2 not proved (tier D; not reviewed by a separate agent) |
| `census_extended/designed_survivor_hunt/` | `NOTES.md` and the session's `HANDOFF_ROADMAP_I*.md`, `REPORT_I<n>.md` | run 11: a separate long-running session's roadmap I, parts 1–2 (I1, I2, I3, I4 interim, I5, I8 checkpoint); review z17: every output reproduces under PARI 2.17.4, with corrections |
| `research-pairing/` (rounds 6 and 7: `note4/`, `explore_rev/`, `fisher2017_check/`, `five_form_pairing/`, `family_theorem/`, `theta4_440_279/`, `sunit_theorem/`, `pairing_conjecture/`, `xexc_geometry/`, `xexc_prior_art/`) | each folder's `NOTES.md`, which opens with the review's verdict; the session's summaries `ROUND6_NOTES_2026-11-27.md`, `ROUND7_NOTES_2026-11-27.md`; the index at the end of `local_laws_and_pairings/pairing_formula/NOTES.md` | run 13 (first released in 0.8.0): revision 4 of the pairing note (tier C, given T1–T4; z20); the pairing on the five-form problem (tier D; z19); law (b) in all cases, Theorem A, Theorem F (tier C; F conditional on formula (3), no new exclusion; z19); `Θ₄ ≠ 0` on the curve of (440,279), (719,161) (tier C, beside the `L`-value route; z18); Theorem S given Evertse–Schlickewei–Schmidt and Lemma R1 (tier C; z22); Theorems E and G of the pairing conjecture (tier C, G conditional on formula (3); z23); the geometry of X5 ≅ Auel–Singer's V and X_exc (tier C/D; z24). No count changes |
| `census/local_step_exhaustion/` | `NOTES.md` (with the session's `REPORT_R12A.md`) | run 13 (first released in 0.8.0): the local step of the second descent by exhaustion at the nine ratios open in 0.7.0, both systems: exactly the two degenerate tuples, as the repository's programs say (computed, exact; review z21: holds, with a fifth implementation) |
| `census_extended/theta3_18313_120/` | `NOTES.md` (with the session's `NOTES_R12C.md`) | run 13 (first released in 0.8.0): (18313,120) and its partner closed by `Θ′₃` and Demjanenko–Manin, conditional on Fisher's Lemma 2.2 / `Θ′₃` as t11 implements them (tier C; review z21: holds); both already excluded at tier A; the t11 patch, now applied to `census_extended/fisher_pairings_rank_one_rows/` |
| `census/theta4_719_161/` | `NOTES.md` (with the session's `NOTES_R12E.md`) | run 13 (first released in 0.8.0): Fisher's `Θ₄` on the three 2-isogenies of the curve of (440,279), (719,161), the other orientation of `census/theta4_440_279/` (tier C; review z18: holds with gaps, one gap closed by a written argument of the reviewer) |
| `census/ea_dm/` | `NOTES.md` | run 13 (first released in 0.8.0; build agent B2; review z26: holds): Demjanenko–Manin on `E_a` (multiplicity 2 in the Jacobian of `y² = F0·F8·F4`) with two maps; rank 1 exactly and only degenerate points at (223,167), (609,200), (809,409), and (195,28) through its partner (tier D; not counted; since run 16 (195,28) and (223,167), and since the third decision of run 17 (609,200), (809,409), are counted closed on their Lean proofs, `docs/DECISIONS.md`) |
| `../reviews/checks/z18/` … `../reviews/checks/z26/` | `README.md` in each | run 13: the checks of reviews z18 to z26 (the reports are in `../reviews/`) |
| `research-pairing/` (round 8: `sunit_r1/`, `sunit_r2/`, `good_prime_mechanism/`, `xexc_curves/`) | each folder's `NOTES.md`; the session's summary `ROUND8_NOTES_2026-11-27.md` | run 14 (first released in 0.8.0): Theorem S1 of round 8, a second proof of Lemma R1 with its rank-one form (tier C; review z27: holds; R1 itself is in Lean, `FewSplitPrimes.lean`); Theorem S2 (no seven-square configuration with centre root `pq`; a written proof) and the two-prime classification, `e = p²q` reduced and open for seven-square configurations (for nine squares excluded by Theorem 124, `nine_two_primes/`) (tier C; reviews z27, z28: hold; rule E rests on PARI); Proposition N and Theorem E over ℤ (tier C; review z29: hold, with the gap of Proposition N's conclusion named), the good-prime model (tier D); curves of genus ≤ 1 on X5 and X_exc and the generic rank of `E_mix` (tiers C and D; review z30: holds with gaps) |
| `exceptional_locus/exceptional_family_search/`, `local_laws_and_pairings/smallest_killing_prime/`, `seven_squares/few_centre_primes_search/` | `NOTES_L2.md`, `NOTES_L3.md`, `NOTES_L4.md` | run 14 (first released in 0.8.0; the long-running session, round 14; review z31: hold): the exceptional family to ratio height 10⁷, no non-degenerate square; the smallest killing good prime at I2's 3,876 ratios, at most 229; no seven-square configuration with one or two primes `≡ 1 (mod 4)` in the centre root in the ranges searched (the one-prime runs check Lemma R1, the `pq` centres Theorem S2) (tier D) |
| `centre_primes/nine_two_primes/` | `NOTES.md`, then `NINE_TWO_PRIMES.md` | run 14 (first released in 0.8.0; research agent N9; review z33: holds): Theorem 124, no magic square of nine distinct squares with coprime entries has centre root `p^k q^l` (`p ≠ q` primes `≡ 1 (mod 4)`, `k, l ≤ 124`); with Lemma R1, none whose centre root has at most two such primes, each to an exponent at most 124 (tier C: a written proof read only by AI agents, scoped to nine squares; open here above 124 and for seven squares; an earlier AI-generated, unrefereed archive claims all exponents for nine squares, see `REFERENCES.md`, run 15) |
| `../reviews/checks/z27/`, `../reviews/checks/z28/`, `../reviews/checks/z29/`, `../reviews/checks/z31/`, `../reviews/checks/z33/` | `README.md` in each | run 14: the checks of reviews z27, z28, z29, z31 and z33 (the reports, with z30's and z32's, are in `../reviews/`) |
| `centre_primes/nine_two_primes_all/`, `nine_two_primes_check/` (round 9) | `NOTES.md`, then `NINE_TWO_PRIMES_ALL.md` (revision 3); the check `CHECK_T2.md`; the session's summary `ROUND9_NOTES_2026-11-28.md` | run 15 (first released in 0.8.0; the research session, checked by its own hostile sub-agent; review z34: holds): Theorem T2, no magic square of nine distinct squares with coprime entries has centre root `p^k q^l` for any `k, l`, so with Lemma R1 at least three primes `≡ 1 (mod 4)` divide the centre root of every such square (tier C, scoped to nine squares; a necessary condition only; kernel-checked since run 15 with Lemma R1, `MagicSquareOfSquares/NineTwoPrimes*.lean`, tier A; a different proof of a statement claimed earlier in an AI-generated, unrefereed archive, see `REFERENCES.md`, run 15); Theorem 124 (`nine_two_primes/`) stays as its bounded form |
| `centre_primes/nine_three_primes/` (round 9) | `NOTES.md`, then `NINE_THREE_PRIMES.md` | run 15 (first released in 0.8.0; sub-agent `three`; review z36, part A: holds): the seven shapes for three primes, Lemma X3, Theorems N3-P and N3-Q (renamed from P and Q; rank 0 of five curves by a 2-descent and by `L(E,1) ≠ 0`); squarefree `p1p2p3`: 101 of 177 supports excluded, 76 in 6 orbits open (tier C; N3-P's all-vertex case is in the uwe-schwarz archive) |
| `seven_squares/seven_two_primes/` (round 10), `hourglass_long_shots/` (round 11) | `NOTES.md`, then `SEVEN_TWO_PRIMES.md`, `LONG_SHOTS.md`; `PRIOR_ART_7.md`; `ROUND10_NOTES_2026-11-28.md`, `ROUND11_NOTES_2026-11-28.md` | run 15 (first released in 0.8.0; sub-agents `sev`, `ff`; review z38: the proofs hold): seven squares with two primes: Lemmas HgA, HgB, Theorem HgSide, Theorems Hg21 (`p²q`), Hg41 (`p⁴q`), Hg5 (`k + l ≤ 5`), Hgl1 (`p^k q`), HgFin (finiteness, by Faltings), Theorem HgCyc and Corollary HgCyc1, Lemmas HgT, HgQ4 (tier C; names after z38, the old ones in parentheses); 131 supports with `k, l ≤ 6` open (tier D); the two-prime case for seven squares stays open |
| `census/nine_ratios_sheets/` (round 10) | `NOTES.md`, then `SUMMARY.md`, `CERTIFICATE_LIST.md`, `SHEET_*.md` | run 15 (first released in 0.8.0; sub-agent `nine`; review z39: holds with fixes): one sheet for each of the nine ratios open in 0.7.0 (seven open since run 16), a summary table and a certificate list for the Lean builders; a documentation item, no ratio changes tier |
| `seven_squares/hourglass_four_forms/` (round 11) | `NOTES.md`, then `FOUR_FORMS.md` | run 15 (first released in 0.8.0; sub-agent `dp`; review z39): the genus-5 curve `D_P`, `Jac(D_P) ~ E1² × E3 × E4²`, its 32 trivial points, a Mordell–Weil sieve with height bounds that are conditional, not theorems; a dead end (tier D) |
| `seven_squares/few_centre_primes_search/` (three primes), `local_laws_and_pairings/tau_els_sieve/`, `seven_squares/two_prime_supports/`, `local_laws_and_pairings/pairing_conjecture_strong_form/` | `NOTES_L4.md` (section "Three primes"), `NOTES_L6.md`, `NOTES_L7.md`, `NOTES_L1.md` | run 15 (first released in 0.8.0; the long-running session, rounds 15 and 16; review z36, part B: hold): no three-prime relation in four ranges (L4-3); no everywhere locally soluble τ± at a non-degenerate ratio with `m ≤ 10⁷` (L6); L7 conditional on Theorem S2(a), (b): nothing for `t^k r`, `k ∈ {2, 3}`, `r < 10⁹`, and `p²q²` to `10⁸`; L1: no five-form survivor in 23,815 ratios; the 2/5 class rule of `l6_classes.py` sampled, not proved (tier D) |
| `seven_squares/hourglass_fixed_cofactor/`, `hourglass_fixed_prime_power/`, `hourglass_fixed_cofactor_check/` (round 11) | `NOTES.md` in each, then `FIXED_COFACTOR.md` (revision 3); the check `CHECK_FC.md` (a record of revision 1) | run 15 (first released in 0.8.0; the research session and its sub-agent `chkfc`; review z37: holds): Theorem HC (formerly FC; tier C), for a fixed cofactor `M` every seven-square configuration with centre root `M·q^l` comes from a finite exact procedure; (HC1) none for `M ≤ 10⁷`, (HC2) none for `p^k ≤ 10⁹` (tier D, bounded statements); Step A and Step B (i)–(ii) are in the uwe-schwarz archive's `block-balance.md`; the two-prime case for seven squares stays open |
| `../reviews/checks/z34/`, `../reviews/checks/z36/`, `../reviews/checks/z37/`, `../reviews/checks/z38/`, `../reviews/checks/z39/` | `README.md` in each | run 15: the checks of reviews z34, z36 (edited by the integrator), z37 (two paths made relative), z38 and z39 (the reports, with z35's, are in `../reviews/`) |
| `../reviews/checks/x6/`, `../reviews/checks/z7/`, `../reviews/checks/z8/`, `../reviews/checks/z9/`, `../reviews/checks/z11/` … `../reviews/checks/z17/` | `README.md` in each (z7–z9, z11–z14, z17; z15, z16 in their reports) | the reviews' own checks of roadmap G (run 6), roadmap H (run 7), `conductor-t10` (run 9), `research-pairing` (runs 10, 11) and roadmap I (run 11) |
| `HANDOFF_26NOV.md` | | the session's one-page summary |

The pipeline is: congruences (`census_extended/census_1000_3000/gen_pairs.py`) → the repository's class criterion → second descent
(`census_extended/census_3000_11000/wide_pari.py`, `sd_pari.py`) → rank-0 quotients (the repository's `scripts/census/g1_full/global.py`, unchanged) →
Demjanenko–Manin (`census_extended/census_1000_3000/dm_pari.py`) → the rank-1 route (`census_extended/census_3000_11000/route/route_pari.py`). Each stage's inputs and
outputs are the `.json`/`.jsonl` files beside the scripts; the logs are kept as they were written.

## Rerunning

- Tools: Python 3 with cypari2 (the runs used PARI 2.19.1; this repository's CI pins cypari2 2.2.9, which bundles an
  older PARI), numpy, and `gp`.
- Paths: the scripts were run from the session's own folders and still name them. From the repository root, a copy that
  runs here is made by
  ```
  cp -r experiments /tmp/exp && cd /tmp/exp
  grep -rl <workspace>/repo . | xargs sed -i "s|<workspace>/repo|$OLDPWD|g"
  grep -rl <workspace>/mss-experiments . | xargs sed -i "s|<workspace>/mss-experiments|/tmp/exp|g"
  ```
  (the first path is a clone of this repository at `391e693`; the census programs it uses — `scripts/census/g1_full/global.py`,
  `scripts/census/gauss_descent/`, `scripts/census/second_descent/` — are identical at `391e693` and at this commit, apart from
  `scripts/census/second_descent/lball_exact.py`, which these experiments do not import, and new files).
- Run times are hours for the full census stages; no CI job reruns this folder (`docs/OUTPUTS.md`, class B).

## Not included

The prime and `a_p` arrays of the (6557,324) and (700,529) L-value runs (about 465 MB for (6557,324); `lvalue/r6557/run.sh`
rebuilds them in about 2 hours on 4 cores). (Run 5's first bundle said the `9000 < m ≤ 11000` run was not included; it
is now, see "Run 5, part 2".)

## Review and corrections

A separate AI agent reviewed this folder before it was committed (26 November 2026, UTC). It recomputed every count of
every stage table from the `.json`/`.jsonl` files (each ratio that passes the congruences appears exactly once; the
partner map is right, also for partners outside the range), re-ran `gen_pairs.py` on four sub-ranges (identical
listings), and re-ran a sample of closures of every stage under PARI 2.17.4 (10 second-descent records, 9 rank-0
ratios, 18 Demjanenko–Manin curves, 5 route runs, the conditional Demjanenko–Manin run): all reproduce. It read the
Hilbert-reciprocity shortcut of `census/ratio_627_364_over_qi/ctp/ctp.gp` and found it correct under the hypotheses now stated in
`WRITEUP.md`, and recomputed the deciding pairing value on `E₄` (0). Its verdict: include after fixes. Applied here:

- `CENSUS3000.md`: "every ratio with m ≤ 3000" corrected to `1000 < m ≤ 3000` ((627,364) and (991,263) are not excluded).
- The headline sentences of `CENSUS3000/5000/7000/9000.md`, the running total of `CENSUS9000.md` and `HANDOFF_26NOV.md`
  now list every condition: PARI's rank bounds, the Demjanenko–Manin generators, the nine route exclusions and their
  conditions (a), (b), and the numerical `L`-value of (6557,324), (6881,6233).
- `CENSUS7000.md`: (6903,5104) rests on rank 1 and the Demjanenko–Manin generator condition (not (a), (b)); "rank 1 or 3"
  and "0 or 2" now say "if Ш[2^∞] is finite"; the tail of the `L`-series has an elementary bound (below 0.01); the BSD
  ratio (15.9999999997) is a consistency check, not evidence.
- `CENSUS9000.md`: PARI's lower bound 2 for two curves may come from parity (one point), so rank 2 there needs Ш finite;
  no exclusion depends on it.
- `census/ratio_627_364_over_qi/`: after the review, the session sent an updated bundle with the drivers and logs of the pairing's
  validation (`ctp/validation/`: 9 curves over ℚ, six of them with pairing rank 2, the shortcut equal to the direct
  method on all 9; 8 curves over `ℚ(i)`, two with pairing rank 2) and a second logged run on `E₄` (`ctp/run627b.log`,
  the deciding entries 0, each twice); `WRITEUP.md` and `HANDOFF_26NOV.md` now cite these files, and `run627.out` for the
  first run. The check used over `ℚ(i)` holds only without elements of order 4 in Ш (noted there). Still without
  drivers or logs here: the 4-isogeny descent's six test curves and `l1_sieve.py` against `ellL1` (marked so).
  `ctp/validation/val_Q.err` holds one line, `INCONSISTENT at inf [1, 1, 0]`, which the write-up does not explain.

Not changed: `census/ratio_627_364_over_qi/ctp/torsion_E4.gp` still tests "is a square" at 300 split primes (heuristic in that direction;
the review made it exact in its own copy, with the same result; so did review agent x3 of run 5,
`../reviews/checks/x3/torsion_exact.py`).

## Run 5 (26 November 2026)

The same session sent a second bundle (run 5, part 1), reviewed by a separate AI agent (`reviews/review_x3.md`) and
committed with these changes: its PARI stand-in for sympy (`sympy_pari_shim.py`, `run_shim.py`) is left out and the
scripts import sympy (with the stand-in, 7 of 11 of its checks fail under PARI 2.17.4; with sympy all reproduce the
committed outputs); the scripts' fallback paths to the session's folders are removed; logs that only show a script
stopping on its own assertion are left out. Everything is tier D, written with an AI model.

- `census_extended/census_3000_11000/g4k/` (F4, `NOTES.md`): Demjanenko–Manin on C: y² = g4·K in exact arithmetic. **If rank C(ℚ) = 1**, every
  solution of (7735,4968), (6557,324) and (6881,6233) is degenerate. Rank 1 is PARI's `ellrank` bound only; the exact
  descent gives 2, 3, 5. Conditional. Since run 7 (`census_extended/phantoms_and_survivor_hunt/h7/`): rank 1 exactly for (7735,4968) and (6881,6233) by the complete 2-descent with the Cassels–Tate pairing on the 2-isogenous curve with full 2-torsion (review z7: holds; tier D); (6557,324) through its partner.
- `census_extended/census_3000_11000/rank1/` (F2, `NOTES.md`): exact rank bounds 3, 5, 3, 3, 3 for the five curves behind the seven
  conditional ratios ((8249,3720) lowered from 5, D1 of (12007,1799) from 4). None reaches 1.
- `census/ratio_627_364_over_qi/` (F1): the real-place fix in `ctp/ctp.gp` and the logs that explain `val_Q.err`
  (`ctp/validation/val_Q_run1.err`, `val_Q_run2.err`; the rerun's `val_Q.err` is empty and `val_Q.log` unchanged); the
  driver and log of the 4-isogeny descent's six test curves (`four/validation/`); `WRITEUP.md` updated to match.
  `ctp/run627b.log` is kept as committed (the session's copy only adds a hand-written stop note, now in `WRITEUP.md`).

## Run 5, part 2 (committed in run 6)

The session's second bundle (F0, F5), reviewed by a separate AI agent (`reviews/review_x4.md`; its own checks are in
`../reviews/checks/x4/`) and committed with these changes: no PARI stand-in for sympy (`table/class_step.sh` now calls the
repository's programs with sympy); the census table reads the class step from the repository's committed outputs (the
session's byte-identical rerun copies, 2.1 MB, are not committed); the label of (6903,5104) in the table corrected (rank 1
and the Demjanenko–Manin generator condition, not (a), (b)); `CENSUS11000.md`'s headline now lists the conditions; the
binaries are left out. Everything is tier D, written with an AI model.

- `census_extended/census_3000_11000/CENSUS11000.md` and its records (`s11_*`, `g11k*`, `dm11k*`, `pipe11k.*`, `route/*10512*`): the range
  `9000 < m ≤ 11000`, 6536 ratios. The review recomputed the stage counts and re-ran a sample of every stage under
  PARI 2.17.4 (10 second-descent ratios, 10 rank-0 inputs, 10 Demjanenko–Manin inputs, the route and effort-8 rank bounds
  of (10512,145), the class step for `10000 < m ≤ 11000` with sympy): all reproduce. (10512,145), (10657,10367) are
  correctly conditional.
- `census_extended/census_3000_11000/table/` (`NOTES.md`): the table above. The review recounted it with separate code and regenerated the
  congruence lists (the same 20,682 ratios), and checked 25 rows of every step kind and every hand-entered "special" row
  against its record. The 26 special rows are typed in from the write-ups; the script checks no record for them.
- `census_extended/census_3000_11000/lvalue/` (`NOTES.md`): (6557,324): L(E,1) ∈ [1.444085955623, 1.444085956081], so L(E,1) ≠ 0, **conditional
  on PARI's `ellap`** at the good primes ≤ 1.21·10⁹ (sampled against the repository's exact `a_p` certificate at
  50,600 primes, no disagreement) and on one run of the six sums outside CI. With the torsion step, which the review
  made exact (`../reviews/checks/x4/tors6557.py`), this would exclude (6557,324) and (6881,6233) with PARI used only through `ellap` (and the six sums
  from that one run). The census table keeps their numerical label. (700,529): the rerun equals the committed record.

## Roadmap G (committed in run 6)

A bundle from a separate AI session (27 November 2026, UTC; run with PARI 2.19.1 and real sympy 1.14), reviewed by a
separate AI agent (`reviews/review_x6.md`; its own checks are in `../reviews/checks/x6/`) and committed with the changes listed in
each folder's `NOTES.md`. Everything is **tier D** (computed; experiments, not counted), written with an AI model. Nothing
changes the census, which stops at `m ≤ 1000`.

- `census_extended/stress_test_and_degenerate_types/g1/` (`NOTES.md`): **no survivor among 340,000 random coprime ratios** (20,000 per dyadic range,
  `10⁴ ≤ m ≤ 10⁹`; 3 of them of the degenerate types): each of the other 339,997 is excluded by the class criterion of `COMPLETE.md` §7, or (63 of them) by the four-class descent
  at the primes of the supports and the good primes `≤ 150`. The review emptied the 63 again with the repository's own
  local test only. New: `exact_local.py`, the local test of `tuple_descent.Local` at an odd prime without a depth cap
  (residue symbols on the residues of a disc, Weil's bound for their sign patterns, roots shared in `ℤ[i]` closed in
  form); tested against the repository's test and against explicit local points, not proved. One degenerate control,
  (1109503,597671), keeps four tuples besides those of its degenerate points; the review found them **locally soluble
  everywhere** (explicit points at 2 and at every bad prime; the good primes by `exact_local.py` and a short argument);
  whether a rational point has one of these classes is open (run 7, `census_extended/phantoms_and_survivor_hunt/h1/`: none does).
- `census_extended/stress_test_and_degenerate_types/g2/` (`NOTES.md`): **the bad primes alone do not always empty the four-class set**: they leave tuples for 101
  of the 997 ratios of test 4 and 836 of the 8,739 of test 7, each tuple with explicit local points at 2 and (found by
  the review) at every odd bad prime; good primes up to 181, all `≡ 1 (mod 4)`, empty all 9,736; irredundant kill sets;
  no residue-symbol law found and no conjecture stated.
- `census_extended/stress_test_and_degenerate_types/g3/` (`NOTES.md`): the 611 ratios of the two degenerate types with `11000 < m ≤ 13000` that pass the
  congruences, each with its closing step and label (`CENSUS_TABLE_G3.tsv`, the format of `census_extended/census_3000_11000/table/`): **open**
  (11165,7548), (12201,7360), (12204,9853), (12703,2767); **conditional on a rank being 1** (11441,1519), (11969,4529),
  (12007,1799); (12416,5313) by the rank-1 route, conditional on (a), (b). PARI rank bounds throughout; other types with
  `m > 11000` not covered. One row's label regenerated from the corrected table. Run 7 added the block `13000 < m ≤ 14000` (305 ratios; open (13348,3795), (13899,1180); `g3/NOTES.md`, last section), so the table now has 916 rows.
- `census_extended/stress_test_and_degenerate_types/g4/` (`NOTES.md`): on the 3,573 square-type ratios with `m ≤ 20,000`, none of the points listed (height up
  to 64 times the largest generator's, on the subgroup of PARI's points, wherever PARI's rank bounds meet) gives a
  solution or a non-degenerate `t` with four of the five forms squares. **A search, not a certificate** (PARI's ranks,
  saturation at primes `≤ 100`, floating-point heights; 1,741 ratios with a full search on E+ or E−); its outputs are
  PARI 2.19.1's and are not reproduced bit for bit under 2.17.4.
- Not committed: nothing of the bundle except the two input lists of `g2/` (copies of repository files) and four
  per-worker files of `g2/` (their lines are the `_all` files). The scripts find the repository through `MSS_REPO`, or
  else `../../..`; `g3/`'s pipeline calls `census_extended/census_3000_11000/` scripts that still name the session's folders ("Rerunning" above).

## Roadmap H (committed in run 7)

Fable's roadmap-H bundle (a separate AI session, PARI 2.19.1) was reviewed by three separate AI agents, z7 (H7), z8 (H1,
H3) and z9 (H2, H4, H6, G3's block 13000; reports `reviews/review_z7.md`, `review_z8.md`, `review_z9.md`; their own
checks in `../reviews/checks/z7/`, `../reviews/checks/z8/`, `../reviews/checks/z9/`), and committed with the session's text unchanged apart from those lines, and a `NOTES.md` in each of `h1`–`h4`, `h6`, `h7` that takes precedence (`census_extended/phantoms_and_survivor_hunt/NOTES.md` has the summary). The main corrections: H3's
Hasse–Weil step used the wrong curve and is withdrawn (good primes above 1153 do remove label vectors; a complete local test needs good primes `≡ 1 (mod 4)` below 67,583 and `≡ 7 (mod 8)` below 1154, by z8's argument with Hasse–Weil quoted); H1's scan skipped the primes of `m² + n²` and of the octic above
20,000, so 5 of its 12 phantom pairs, the "open" one among them, are not phantoms, and the 7 true pairs are all
explained; H2's hunts count 2,131 distinct ratios beyond `m = 30,000`, not 2,421. At integration `h2/h2_control.py`
was given a fallback path for G2's list, and G3's table was rebuilt from the repository's table (the session's copy
had lost run 6's correction of (12007,1799)). Not committed: the session's own copy of G3's folder (its block-13000
records were added to `census_extended/stress_test_and_degenerate_types/g3/`).

## The folders' names until 0.8.5 (moved here from the topic READMEs' column "Until 0.8.5" in 0.9.1)

Each topic README listed its folders with their name until release 0.8.5; that column moved here (the folder links rebased to this file). Every old path, file by file: `history/MOVED_IN_0.9.0.md`.

### `experiments/census/`

| Folder | Until 0.8.5 |
|---|---|
| [`ea_dm/`](../experiments/census/ea_dm/README.md) | `experiments/ea_dm/` |
| [`exchange_symmetry/`](../experiments/census/exchange_symmetry/README.md) | `experiments/exchange/` |
| [`five_class_local_step/`](../experiments/census/five_class_local_step/README.md) | `experiments/l12-five-class-step3/` |
| [`last_pair_ranks/`](../experiments/census/last_pair_ranks/README.md) | `experiments/research-pairing/last_pair_ranks/` |
| [`local_step_exhaustion/`](../experiments/census/local_step_exhaustion/README.md) | `experiments/r12a/` |
| [`nine_ratios_routes/`](../experiments/census/nine_ratios_routes/README.md) | `experiments/research-pairing/nine_ratios_routes/` |
| [`nine_ratios_sheets/`](../experiments/census/nine_ratios_sheets/README.md) | `experiments/research-pairing/nine_ratios_sheets/` |
| [`nine_ratios_specs/`](../experiments/census/nine_ratios_specs/README.md) | `experiments/research-pairing/nine_ratios_specs/` |
| [`plain_descent_routes/`](../experiments/census/plain_descent_routes/README.md) | `experiments/research-pairing/x9_plain_descent_routes/` |
| [`ratio_627_364_over_qi/`](../experiments/census/ratio_627_364_over_qi/README.md) | `experiments/open-ratio/` |
| [`ratio_627_364_two_coverings/`](../experiments/census/ratio_627_364_two_coverings/README.md) | `experiments/conductor-t13/` |
| [`second_programs/`](../experiments/census/second_programs/README.md) | `experiments/census_second_program/` |
| [`theta4_440_279/`](../experiments/census/theta4_440_279/README.md) | `experiments/research-pairing/theta4_440_279/` |
| [`theta4_719_161/`](../experiments/census/theta4_719_161/README.md) | `experiments/r12e/` |
| [`two_descent_triage/`](../experiments/census/two_descent_triage/README.md) | `experiments/k12_triage/` |

### `experiments/census_extended/`

| Folder | Until 0.8.5 |
|---|---|
| [`census_1000_3000/`](../experiments/census_extended/census_1000_3000/README.md) | `experiments/census2000/` |
| [`census_3000_11000/`](../experiments/census_extended/census_3000_11000/README.md) | `experiments/census-wide/` |
| [`designed_survivor_hunt/`](../experiments/census_extended/designed_survivor_hunt/README.md) | `experiments/roadmap-i/` |
| [`extended_table/`](../experiments/census_extended/extended_table/README.md) | `experiments/census-extended/` |
| [`fisher_pairings_rank_one_rows/`](../experiments/census_extended/fisher_pairings_rank_one_rows/README.md) | `experiments/conductor-t11/` |
| [`phantoms_and_survivor_hunt/`](../experiments/census_extended/phantoms_and_survivor_hunt/README.md) | `experiments/roadmap-h/` |
| [`stress_test_and_degenerate_types/`](../experiments/census_extended/stress_test_and_degenerate_types/README.md) | `experiments/roadmap-g/` |
| [`theta3_18313_120/`](../experiments/census_extended/theta3_18313_120/README.md) | `experiments/r12c/` |

### `experiments/local_laws_and_pairings/`

| Folder | Until 0.8.5 |
|---|---|
| [`explore3/`](../experiments/local_laws_and_pairings/explore3/README.md) | `experiments/research-pairing/explore3/` |
| [`explore4/`](../experiments/local_laws_and_pairings/explore4/README.md) | `experiments/research-pairing/explore4/` |
| [`explore5/`](../experiments/local_laws_and_pairings/explore5/README.md) | `experiments/research-pairing/explore5/` |
| [`explore_rev/`](../experiments/local_laws_and_pairings/explore_rev/README.md) | `experiments/research-pairing/explore_rev/` |
| [`family_theorem/`](../experiments/local_laws_and_pairings/family_theorem/README.md) | `experiments/research-pairing/family_theorem/` |
| [`fisher2017_check/`](../experiments/local_laws_and_pairings/fisher2017_check/README.md) | `experiments/research-pairing/fisher2017_check/` |
| [`five_form_pairing/`](../experiments/local_laws_and_pairings/five_form_pairing/README.md) | `experiments/research-pairing/five_form_pairing/` |
| [`good_prime_mechanism/`](../experiments/local_laws_and_pairings/good_prime_mechanism/README.md) | `experiments/research-pairing/good_prime_mechanism/` |
| [`good_prime_removals_and_pairing/`](../experiments/local_laws_and_pairings/good_prime_removals_and_pairing/README.md) | `experiments/conductor-t10/` |
| [`local_law_2_5/`](../experiments/local_laws_and_pairings/local_law_2_5/README.md) | `experiments/research-pairing/local_law_2_5/` |
| [`note2/`](../experiments/local_laws_and_pairings/note2/README.md) | `experiments/research-pairing/note2/` |
| [`note4/`](../experiments/local_laws_and_pairings/note4/README.md) | `experiments/research-pairing/note4/` |
| [`pairing_conjecture/`](../experiments/local_laws_and_pairings/pairing_conjecture/README.md) | `experiments/research-pairing/pairing_conjecture/` |
| [`pairing_conjecture_strong_form/`](../experiments/local_laws_and_pairings/pairing_conjecture_strong_form/README.md) | `experiments/l1-strong-form/` |
| [`pairing_formula/`](../experiments/local_laws_and_pairings/pairing_formula/README.md) | experiments/research-pairing/ (its top: NOTES.md, PAIRING_FORMULA.md and the run-10 scripts) |
| [`smallest_killing_prime/`](../experiments/local_laws_and_pairings/smallest_killing_prime/README.md) | `experiments/l3-killing-prime/` |
| [`tau_els_sieve/`](../experiments/local_laws_and_pairings/tau_els_sieve/README.md) | `experiments/l6-els-sieve/` |
| [`tau_failure_atlas/`](../experiments/local_laws_and_pairings/tau_failure_atlas/README.md) | `experiments/l9-failure-atlas/` |
| [`weak_form_tau/`](../experiments/local_laws_and_pairings/weak_form_tau/README.md) | `experiments/research-pairing/weak_form_tau/` |

### `experiments/exceptional_locus/`

| Folder | Until 0.8.5 |
|---|---|
| [`exceptional_family/`](../experiments/exceptional_locus/exceptional_family/README.md) | `experiments/research-pairing/exceptional_family/` |
| [`exceptional_family_search/`](../experiments/exceptional_locus/exceptional_family_search/README.md) | `experiments/l2-exceptional/` |
| [`exceptional_rank/`](../experiments/exceptional_locus/exceptional_rank/README.md) | `experiments/research-pairing/x8_exceptional_rank/` |
| [`xexc_curves/`](../experiments/exceptional_locus/xexc_curves/README.md) | `experiments/research-pairing/xexc_curves/` |
| [`xexc_geometry/`](../experiments/exceptional_locus/xexc_geometry/README.md) | `experiments/research-pairing/xexc_geometry/` |
| [`xexc_prior_art/`](../experiments/exceptional_locus/xexc_prior_art/README.md) | `experiments/research-pairing/xexc_prior_art/` |

### `experiments/curves_on_the_surface/`

| Folder | Until 0.8.5 |
|---|---|
| [`genus1_bound/`](../experiments/curves_on_the_surface/genus1_bound/README.md) | `experiments/genus1_bound/` |
| [`genus1_classification/`](../experiments/curves_on_the_surface/genus1_classification/README.md) | `experiments/genus1_classification/` |
| [`genus2/`](../experiments/curves_on_the_surface/genus2/README.md) | `experiments/genus2/` |
| [`round16_moonshot/`](../experiments/curves_on_the_surface/round16_moonshot/README.md) | `experiments/research-pairing/round16_moonshot/` |
| [`round17/`](../experiments/curves_on_the_surface/round17/README.md) | `experiments/research-pairing/round17/` |

### `experiments/fibre_arithmetic_and_selmer/`

| Folder | Until 0.8.5 |
|---|---|
| [`forced_class/`](../experiments/fibre_arithmetic_and_selmer/forced_class/README.md) | new in 0.9.1 |
| [`genus3_fibre_jacobian/`](../experiments/fibre_arithmetic_and_selmer/genus3_fibre_jacobian/README.md) | `experiments/genus3/` |
| [`moonshot_arithmetic/`](../experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/README.md) | `experiments/research-pairing/moonshot_ms/` |
| [`selmer_e08/`](../experiments/fibre_arithmetic_and_selmer/selmer_e08/README.md) | `experiments/selmer_e08/` |

### `experiments/centre_primes/`

| Folder | Until 0.8.5 |
|---|---|
| [`nine_three_primes/`](../experiments/centre_primes/nine_three_primes/README.md) | `experiments/research-pairing/nine_three_primes/` |
| [`nine_two_primes/`](../experiments/centre_primes/nine_two_primes/README.md) | `experiments/research-pairing/nine_two_primes/` |
| [`nine_two_primes_all/`](../experiments/centre_primes/nine_two_primes_all/README.md) | `experiments/research-pairing/nine_two_primes_all/` |
| [`nine_two_primes_check/`](../experiments/centre_primes/nine_two_primes_check/README.md) | `experiments/research-pairing/nine_two_primes_check/` |
| [`sunit_r1/`](../experiments/centre_primes/sunit_r1/README.md) | `experiments/research-pairing/sunit_r1/` |
| [`sunit_theorem/`](../experiments/centre_primes/sunit_theorem/README.md) | `experiments/research-pairing/sunit_theorem/` |

### `experiments/seven_squares/`

| Folder | Until 0.8.5 |
|---|---|
| [`few_centre_primes_search/`](../experiments/seven_squares/few_centre_primes_search/README.md) | `experiments/l4-few-primes/` |
| [`fixed_cofactor_sweeps_extended/`](../experiments/seven_squares/fixed_cofactor_sweeps_extended/README.md) | `experiments/l8-hc-extend/` |
| [`hourglass_fixed_cofactor/`](../experiments/seven_squares/hourglass_fixed_cofactor/README.md) | `experiments/research-pairing/hourglass_fixed_cofactor/` |
| [`hourglass_fixed_cofactor_check/`](../experiments/seven_squares/hourglass_fixed_cofactor_check/README.md) | `experiments/research-pairing/hourglass_fixed_cofactor_check/` |
| [`hourglass_fixed_prime_power/`](../experiments/seven_squares/hourglass_fixed_prime_power/README.md) | `experiments/research-pairing/hourglass_fixed_prime_power/` |
| [`hourglass_four_forms/`](../experiments/seven_squares/hourglass_four_forms/README.md) | `experiments/research-pairing/hourglass_four_forms/` |
| [`hourglass_long_shots/`](../experiments/seven_squares/hourglass_long_shots/README.md) | `experiments/research-pairing/hourglass_long_shots/` |
| [`review_fixes_rounds_12_13/`](../experiments/seven_squares/review_fixes_rounds_12_13/README.md) | `experiments/research-pairing/review_fixes_r12_r13/` |
| [`seven_cone_crosscheck/`](../experiments/seven_squares/seven_cone_crosscheck/README.md) | `experiments/research-pairing/seven_cone_crosscheck/` |
| [`seven_cone_curves/`](../experiments/seven_squares/seven_cone_curves/README.md) | `experiments/research-pairing/seven_cone_curves/` |
| [`seven_cone_diagonal/`](../experiments/seven_squares/seven_cone_diagonal/README.md) | `experiments/research-pairing/seven_cone_diagonal/` |
| [`seven_cone_residual/`](../experiments/seven_squares/seven_cone_residual/README.md) | `experiments/research-pairing/seven_cone_residual/` |
| [`seven_cone_symmetric/`](../experiments/seven_squares/seven_cone_symmetric/README.md) | `experiments/research-pairing/seven_cone_symmetric/` |
| [`seven_cyclotomic/`](../experiments/seven_squares/seven_cyclotomic/README.md) | `experiments/research-pairing/seven_cyclotomic/` |
| [`seven_goal_baker/`](../experiments/seven_squares/seven_goal_baker/README.md) | `experiments/research-pairing/seven_goal_baker/` |
| [`seven_goal_cones/`](../experiments/seven_squares/seven_goal_cones/README.md) | `experiments/research-pairing/seven_goal_cones/` |
| [`seven_goal_eliminations/`](../experiments/seven_squares/seven_goal_eliminations/README.md) | `experiments/research-pairing/seven_goal_eliminations/` |
| [`seven_goal_modular/`](../experiments/seven_squares/seven_goal_modular/README.md) | `experiments/research-pairing/seven_goal_modular/` |
| [`seven_goal_residual/`](../experiments/seven_squares/seven_goal_residual/README.md) | `experiments/research-pairing/seven_goal_residual/` |
| [`seven_two_primes/`](../experiments/seven_squares/seven_two_primes/README.md) | `experiments/research-pairing/seven_two_primes/` |
| [`side_chabauty/`](../experiments/seven_squares/side_chabauty/README.md) | `experiments/research-pairing/x7_side_chabauty/` |
| [`sunit_r2/`](../experiments/seven_squares/sunit_r2/README.md) | `experiments/research-pairing/sunit_r2/` |
| [`two_prime_supports/`](../experiments/seven_squares/two_prime_supports/README.md) | `experiments/l7-two-prime-supports/` |

### `experiments/cuboid_and_related/`

| Folder | Until 0.8.5 |
|---|---|
| `hill_preprint/` | `scripts/hill/` |
| `perfect_triangle/` | `scripts/perfect_triangle/` |
| `rational_distance/` | `scripts/rational_distance/` |

### `experiments/archive/`

| Folder | Until 0.8.5 |
|---|---|
| [`research_session_rounds/`](../experiments/archive/research_session_rounds/README.md) | experiments/research-pairing/ (README.md and the round summaries) |
| `session_summaries/` | experiments/HANDOFF_26NOV.md |
