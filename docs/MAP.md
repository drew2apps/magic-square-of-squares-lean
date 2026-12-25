Written with Claude (an AI model) for this project.

# Map of the repository

Where everything is, by topic (first written 30 November 2026, run 17; covers release 0.8.5, 4 December 2026, and the
restructure of release 0.9.0, which regrouped `experiments/` and `scripts/` by topic: every old path and its new place is in
[history/MOVED_IN_0.9.0.md](../history/MOVED_IN_0.9.0.md); the folders of `experiments/` are in section 14). The tier of a claim is that of `LEDGER.md` (A Lean; B the
census closures by computation; C written proof checked by separate AI reviews, not yet peer-reviewed; D (computed / experimental) or D (AI-written proof
resting on quoted theorems); E quoted; W withdrawn); prior art is in `docs/NOVELTY.md`; the labels met most often are explained in [docs/GLOSSARY.md](GLOSSARY.md). Since
run 17 the long documents are in `docs/` under the names they always had, so a document named anywhere by its bare
name (`` `LAST_PAIR.md` §15 ``) is `docs/LAST_PAIR.md`; the last section lists every file that moved. Paths in the
tables are from the top of the repository.

**Kinds of folder in `experiments/`** (none of it is counted in the census; since release 0.9.0): ten topic folders,
`census/` (the work behind the census `m ≤ 1000`), `census_extended/` (`m > 1000`), `local_laws_and_pairings/`,
`exceptional_locus/`, `curves_on_the_surface/`, `fibre_arithmetic_and_selmer/`, `centre_primes/`, `seven_squares/`,
`cuboid_and_related/` and `archive/`, each with a `README.md` that lists its folders with their tier and their name until
0.8.5. Inside them every folder is the work of one AI session or agent: the separate research session (rounds 6–17; until
0.9.0 under `research-pairing/`), the separate long-running session (its roadmaps G, H, I and rounds 12–23), or the
conductor's build agents; the id of the session or agent is in the folder's `README.md` (one paragraph: what, tier,
`LEDGER.md` row, review, CI job). The programs of the review `reviews/review_<id>.md` are in `reviews/checks/<id>/`.

## 0. The top level

| Path | What |
|---|---|
| `README.md` | One page (0.9.1: rewritten as a front door, about 550 words): the main results at a glance with their tiers, how the pieces fit, how to check, where to read more, the papers, how this was made |
| `docs/README.md` | (0.9.1) The index of `docs/`: every file by what a reader wants from it, the order of authority, which check reads which document |
| `docs/LEAN_RESULTS.md` | (0.9.1) The statements proved in Lean, one row each with its theorem names, files and release (the README's table until 0.9.1) |
| `docs/MAP.md` | This file |
| `CONTRIBUTING.md` | (0.9.0) How to check a census row, add a Lean proof, a computation or a review; the rules (tiers, LEDGER first, Rule 0, no "new" without a prior-art search, pinned files) |
| `LEDGER.md` | The tier of every claim and what it rests on; the census table (tier B) |
| `docs/NOVELTY.md` | Prior art for every result, what is this repository's part, what was searched |
| `REPRODUCE.md`, `docs/OUTPUTS.md` | How to check a copy and rerun everything; the committed outputs that CI does not regenerate |
| `requirements.txt`, `scripts/checks/check_pins.py` | (0.9.0) Every Python package CI installs, at the version CI uses; the workflows install from it as constraints, and the check makes sure no workflow names a version itself |
| `scripts/checks/quick.sh` | (0.9.0) The quick check of a copy, plain Python, under a minute (`REPRODUCE.md`, "Quick") |
| `scripts/checks/check_readme_numbers.py` | (0.9.0) The counts of `README.md` (first screen, G1E, M3-12, the Lean table's counts, the census rank-0 rows, "Not proved here", the 0.9.0 section; since 0.9.1 in the documents those sections moved to: `docs/LEAN_RESULTS.md`, the census, curves and fibre-arithmetic topic READMEs, `docs/RESULTS_INDEX.md`) against the files they come from; `--selftest` plants ten changes |
| `scripts/census/g1_full/README.md` | (0.9.0) The map of the census programs: method, program, output, census rows; how to check one rank-0 row |
| `CHANGES.md` | The history, run by run (a record) |
| `MANIFEST.sha256`, `scripts/checks/verify_manifest.py` | The SHA-256 of every file, checked by CI |
| `scripts/checks/ci_memlog.sh` | The memory log of the Lean jobs of `ci.yml` and `lean-ci.yml` (run 18: every 15 s; the peak at the end of the job; why the jobs set `LEAN_NUM_THREADS=2`: `REPRODUCE.md`, section 4a) |
| `scripts/checks/check_counts.py`, `scripts/checks/check_links.py` | The counts stated in the text against their sources; every relative Markdown link resolves and this map names every Lean file, document and experiments folder |
| `scripts/checks/check_sums.py` | Every checksum list inside the tree (`SHA256SUMS`, `*.sha256`, the G1E `MANIFEST.txt`) holds for the files it names; the lists that name files outside the tree are named in the script with the reason; `--selftest` plants two faults |
| `scripts/checks/check_tiers.py` | (0.9.0) Every tier stated for a labelled result (G1E, M3-12, G1-B, Lemma F, …) in README, RESULTS_INDEX, CITATION, MAP, the glossary, G1E.md, H1.md and the topic READMEs agrees with `LEDGER.md`; `--selftest` plants flips |
| `CITATION.cff`, `LICENSE` | Citation; Apache 2.0 |
| `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, `MagicSquareOfSquares.lean` | The main Lean project (Lean v4.33.1, Mathlib `0df444a`) |
| `.github/workflows/ci.yml` | CI (the jobs are described in `REPRODUCE.md` §4) |
| `.gitattributes` | (0.9.1) No line-ending conversion anywhere (`* -text`: pinned bytes stay pinned on every checkout); binary data marked; generated files and records marked for GitHub's diffs and statistics |
| `papers/` | (0.9.1) The three papers written from this repository (rational curves, genus at most one, edge ratios): PDF, LaTeX source and supplement archive each, as released on 7 December 2026, with `SHA256SUMS`; they cite this repository at v0.9.0 (`5322aec`); [README](../papers/README.md). `papers/CITED_FILES.tsv` lists every repository file they cite with its SHA-256 at `5322aec`, and `scripts/checks/check_cited_files.py` (run by `quick.sh`) checks that none has changed or moved |
| `.github/workflows/qf78.yml` | (0.9.1) The Lean build of `lean_rank/LeanRank/QF78/` (LR78's 60 census rows): two build parts and a job `census` (Census, the forged claims); runs on pushes to `lean-ci/**`, tags, pull requests, by hand and on main with `[full ci]` (`REPRODUCE.md` §4) |
| `docs/` | The long documents (sections 2–10 below), `docs/DECISIONS.md` (the owner's decisions on the census), `history/docs/OVERVIEW.md` (the README until run 17, kept whole), `docs/reading/` (cover pages for a person asked to check one result), `history/docs/`, `docs/audit/` |
| `reviews/` | The reviews by separate AI agents (a record; `reviews/README.md` lists them); the programs of `review_<id>.md` are in `reviews/checks/<id>/` ([reviews/checks/README.md](../reviews/checks/README.md)) |
| `experiments/` | The experiments beyond the census, in ten topic folders (section 14; [experiments/README.md](../experiments/README.md)); none of it is counted |
| `history/` | (0.9.1) Records of earlier states, not evidence for any current tier: `research_log_to_0.9.1.md` (the run log that `experiments/README.md` held until 0.9.1, verbatim, and the topic READMEs' former column "Until 0.8.5") (0.9.2) `surface_w_2026-12-08/`: the research record of the surface W, `MOVED_IN_0.9.2.tsv` and `restructure_0_9_2/`. (23 December 2026) `surface_w_2026-12-23/`: the record of the surface W, continued (reports only; eight of them not reviewed). |
| `scripts/tools/topic_tables.py`, `scripts/tools/topic_map.tsv` | (0.9.1) The "Results" table of each topic README and the summary of `experiments/README.md`, generated from `LEDGER.md` (the map gives a topic to the rows that name no `experiments/` path); `--check` in `quick.sh` |
| `scripts/checks/`, `scripts/census/`, `scripts/tools/` | What CI runs to check the tree (the Lean audit, the counts, links and manifest checks); the census programs; the search (`find_result.py`), the theorem lists (`lean_theorems.py`), the census table (`census_table.py`) |
| `history/MOVED_IN_0.9.0.md` | Every path that moved or was removed in release 0.9.0, old → new, and the other changes of the restructure |
| `history/restructure_0_9_0/` | The restructure's "nothing lost" test (`check_content_kept.py`, `rs_editlog.py`, the move map and the removals), rerunnable against `8aa1cfa` and `be2a0f2` ([README](../history/restructure_0_9_0/README.md); added after REV09-A) |
| `history/docs/REPRODUCE_JOBS_0.8.5.md` | (0.9.0) `REPRODUCE.md` section 4 as it was until 0.8.5: the CI jobs with their history (runs, agents, counts, CI run ids) |
| `docs/GLOSSARY.md` | (0.9.0) The labels a reader meets most often (tiers, result names, curves, methods, run and review ids), one or two lines each, with where they live; `find_result.py` for the rest |

## 1. The Lean library

All tier A (kernel-checked, standard axioms only). `MagicSquareOfSquares/` is the main library; `lean_rank/` a second
project on Lean v4.36.0 with M. Stoll's `EllipticCurves` (CI job `rank`). One line per file, with its description,
is in the file table of `history/docs/OVERVIEW.md` ("Files"); the statements are listed in `LEDGER.md`, tier A.

| Topic | Files (`MagicSquareOfSquares/` unless said) |
|---|---|
| **Start here** (run 18, K11; revised by i18 after the review R18H): `lean_rank/LeanRank/`, the definition written out, the nine exclusions under one name each, and the census capstone `census_capstone` (a ratio `m ≤ 1000` of a square of nine distinct squares is one of the 192 pairs of `computationOnly192`; the ratio `1 : 1` cannot occur, `edge_sums_ne`); forged variants in `lean_rank/scripts/HeadlineForge.lean` (K11) and `lean_rank/scripts/R18hForge.lean` (R18H) | `Headline`, `HeadlineCensus` |
| Definitions, the nine conditions of the Wikipedia list, Robertson's reformulations, examples | `Defs`, `Basic`, `Primes`, `Residues`, `Primitive`, `Progressions`, `Curve`, `Elliptic`, `Triangles`, `Examples`, `Statement` |
| The G1 system and the congruence census (`m : n` avoids 484 classes; 425 pairs to 1000; an edge root exceeds 500) | `G1`, `G1Classes`, `G1Primes`, `G1Certificates` (generated), `G1Full`, `G1FullCertificates` (generated), `G1Bridge`, `G1Census1000` (generated), `G1Norm`, `G1Centre`, `G1Statement`, `G1Size`, `G1SizeCheck` (generated) |
| Algebra behind tiers B and C (identities; no curve, height or rank) | `G1Relations`, `G1FourPoints`, `G1Sigma`, `G1SigmaGeneric`, `GaussDescent`, `SecondDescentIdentities`, `SevenSquares` |
| The four-class descent and the class of a solution (119 of the 425 closed; the class for every ratio; local form up to `ℤ_p`) | `CoverDescent`, `CoverDescentTable` (generated), `ClassLocal`, `ClassConic`, `ClassOdd`, `ClassFive`, `ClassTable`, `ClassHensel`, `ClassPadic` |
| The 2-descent map; Theorem 2 of `UNIFORM_RANK.md` at the 127 twice-square ratios | `TwoDescentMap`, `TwoDescentCertificates` (generated by `scripts/census/g1_full/two_descent_certs.py`) |
| The exchange symmetry | `Exchange`, `ExchangeCensus` |
| The census certificates, the partner map, the local step of the second-descent chain (run 16); Gaussian valuations, step 2 of the chain (run 13) | `CensusCertificates`, `CensusPartners`, `CensusLocalStep`, `CensusLink`, `GaussValuation` |
| Run 17 (K5, K6, K9): the local step of the second-descent chain with five classes (a generic checker) and its certificates at 719:161 and 991:263, searched and checked by the exact twin `scripts/census/census_local_step5/gen_cert5.py`, and at 809:409 (K9; searched with the same twin, outside the repository); also compiled by `lean_rank/` | `CensusLocalStep5`, `CensusLocalStep5At719`, `CensusLocalStep5At991`, `CensusLocalStep5At809` |
| Primes of the centre (nine squares): Brunori's statement, Lemma R1, Theorem T2 (`centre_three_split`) | `Brunori`, `FewSplitPrimes`, `NineTwoPrimes`, `NineTwoPrimesReduction`, `NineTwoPrimesEndgame`, `NineTwoPrimesLemmaH`, `NineTwoPrimesPatterns`, `NineTwoPrimesFinal` |
| Three primes in the centre root: Lemma R, Lemma I and the half relation, statements about Gaussian integers, not about squares (the algebra of `experiments/centre_primes/nine_three_primes_squarefree/`, whose result is tier D); forged variants in `scripts/checks/ThreePrimeForge.lean` | `ThreePrimeRelations` |
| Seven squares, two primes, `k + l ≤ 5` (`seven_hg5`) | `SevenTwoPrimes`, `SevenTwoPrimesSmall`, `SevenTwoPrimesBox`, `SevenTwoPrimesP3Q`, `SevenTwoPrimesFinal`, `SevenTwoPrimesP4Q`, `SevenTwoPrimesP3Q2`, `SevenTwoPrimesCert64`; controls `SevenTwoPrimesChecks`, `SevenTwoPrimesChecks2`, `SevenTwoPrimesChecks3`, `SevenTwoPrimesChecks4` |
| Local laws over `ℤ_p` (LL-2, LL-5, LL-S) | `LocalLaw`, `LocalLawTwo`, `LocalLawFive`, `LocalLawFiveTable` (generated by `scripts/census/local_law/gen_ll5_table.py`) |
| `lean_rank/LeanRank/`: ranks of the two curves of `F0·F8·GL` (Lemma B, Lemma D, Theorems 1 and 2 of `UNIFORM_RANK.md`) | `Rank`, `Index`, `LemmaB`, `Theorem1Family`, `Theorem1Order`, `Theorem2Family`, `LemmaDEquiv`, `LemmaDReduction`, `LemmaDBridge`, `TwoIsogenyMaps`, `Zsqrt2`, `E1RankGlue`, `E1Descent`, `E1RankZero`, `TorsionE1`, `UniformRank`, `UniformRankAll`, `EminusModel` |
| `lean_rank/LeanRank/`: rank 0 through Stoll's `x − T` map; six census ratios end to end (`no_mss_census`) | `RankZero`, `RankZeroPoints`, `RankZeroGen`, `RankZeroGenCurve`, `RankZeroCensus` (generated), `CensusClosure` (generated), `CensusClosureMSS` |
| `lean_rank/LeanRank/`: run 16, the second-descent chain at 195:28 and 223:167 (`no_mss_195_28`, `no_mss_223_167`), rank 0 at 223:167, 719:161, 991:263 | `RankZero195`, `RankZero223`, `RankZero719`, `RankZero991`, `RankZero991Rows`, `EulerCrit`, `RankZeroTwist`, `RankZeroTwist2`, `RankZeroCert3`, `RankZeroMaps`, `RankZeroIsog`, `SecondDescent195`, `NoMSS195`, `NoMSS195Final` |
| `lean_rank/LeanRank/`: run 17, the same two closures in the census's form `\|b + d\| : \|h + f\|`, both orders (`no_mss_195_28_census`, `no_mss_223_167_census`), the weak forms and their non-vacuity controls (from review r17l's controls); forged variants in `lean_rank/scripts/NoMSS195CensusForge.lean` | `NoMSS195Census` |
| `lean_rank/LeanRank/`: run 17 (K5), the second-descent chain at 719:161 and its partner 440:279 (`no_mss_719_161`, `no_mss_440_279`), the census's form (the ratio of the absolute values of `b + d` and `h + f`, both orders) and the weak forms; forged variants in `lean_rank/scripts/NoMSS719Forge.lean` | `SecondDescent719`, `NoMSS719`, `NoMSS719Census` |
| `lean_rank/LeanRank/`: run 17 (K6), the second-descent chain at 991:263 and its partner 627:364 (`no_mss_991_263`, `no_mss_627_364`), the census's form (the ratio of the absolute values of `b + d` and `h + f`, both orders) and the weak forms; forged variants in `lean_rank/scripts/NoMSS991Forge.lean` | `SecondDescent991`, `SecondDescent991Link`, `NoMSS991`, `NoMSS991Final`, `NoMSS991Census` |
| `lean_rank/LeanRank/`: run 17 (K10, K8), the second-descent chain at 861:620 (`NoMSS861Final.no_mss_861_620`, the census's form (the ratio of the absolute values of `b + d` and `h + f`, both orders) and the weak forms; in `NoMSS861`, `NoMSS861Census` the same with the rank of its curve as a hypothesis), the curve as the model of the chain's twist (`SecondDescent861Link`), and rank 0 of that curve by a 2-descent over `ℚ × ℚ(i)` (K8: `Descent861.finrank_E861`, with the generic pieces in lean_rank's own `GaussDescent`, not the main tree's); forged variants in `lean_rank/scripts/SecondDescent861Forge.lean` and `Descent861Forge.lean`, controls in `Descent861Checks.lean`; (861,620) counted closed on `NoMSS861Final.no_mss_861_620_abs`, `…_abs_rev` since the third decision of run 17 (`docs/DECISIONS.md` §3; reviews r17m, r17n) | `SecondDescent861`, `SecondDescent861Link`, `NoMSS861`, `NoMSS861Census`, `NoMSS861Final`, `GaussDescent`, `Descent861` |
| `lean_rank/LeanRank/`: run 17 (K9, K8), the second-descent chain at 809:409 and its partner 609:200 (`NoMSS809Final.no_mss_809_409`, `no_mss_609_200`, the census's form, both orders, and the weak forms, with the hypothesis `hrank`, rank 0 of the chain's curve; `NoMSS809Closed`: the same with `hrank` discharged by K8's `Descent809.finrank_E809`, a 2-descent over `ℚ × ℚ(√2)` with the generic pieces in `Sqrt2Descent`); the local step is `CensusLocalStep5At809` of the main tree; forged variants in `lean_rank/scripts/NoMSS809Forge.lean` and `Descent809Forge.lean`, controls in `Descent809Checks.lean`; (809,409), (609,200) counted closed on `NoMSS809Closed.no_mss_809_409_abs`, `no_mss_609_200_abs` and their `…_abs_rev` since the third decision of run 17 (`docs/DECISIONS.md` §3; reviews r17m, r17n) | `SecondDescent809`, `SecondDescent809Link`, `NoMSS809`, `NoMSS809Final`, `NoMSS809Closed`, `Sqrt2Descent`, `Descent809` |
| `lean_rank/LeanRank/`: run 17 (K7), rank 0 from a rows certificate (the class of `x` restricted by local tests, then the rows of the full test; node tests and Euler's criterion), a torsion step by reduction (`CensusTorsion`), and for 144 ratios (125 census pairs, 19 partners with `m > 1000`) the census closure through the curve `w·f0·f8` in Lean (`CensusRows.no_mss_rows`), and its census form (the ratio of the absolute values of `b + d` and `h + f`, both orders) with the list checked against the census (`CensusRowsCensus`, from the controls of review r17o); batches generated by `lean_rank/scripts/gen_census_closure_rows.py`; forged variants in `lean_rank/scripts/CensusRowsForge.lean`, `CensusTorsionForge.lean`, `CensusIsogForge.lean`, `CensusRowsCensusForge.lean`, controls in `CensusRowsChecks.lean`, `CensusTorsionChecks.lean`, `CensusIsogChecks.lean`; second proofs of closures already counted (no count changes; 99 of the 125 census pairs had no Lean proof before: `LEDGER.md`, tier A and the breakdown of tier B; review r17o) | `RankZeroRows`, `RankZeroNode`, `CensusTorsion`, `CensusRowsB1`, `CensusRowsB2`, `CensusRowsB3`, `CensusRowsB4`, `CensusRowsB6`, `CensusRowsB7`, `CensusRowsB8`, `CensusRowsB9` (generated), `CensusRows`, `CensusRowsCensus` |
| `lean_rank/LeanRank/`: run 18 (K12; review REFK12; release 0.8.2), a general checker for a full 2-descent over `ℚ × ℚ(√D)` (any square-free `D ≠ 1`, no units or class group needed): `QuadCert.finrank_eq_zero_of_cert` turns a certificate that the kernel accepts (`c.check = true`), with every number of its list `c.primes` prime, into rank 0 of `y² = x(x² + ax + b)`; second proofs (definitionally equal statements) of K8's `finrank_E861`, `finrank_E809` (`QuadCert861`, `QuadCert809`) and eight demonstrations over other quadratic fields (class numbers 1 to 208), generated by `lean_rank/scripts/gen_quad_cert.py`; forged certificates in `lean_rank/scripts/QuadCertForge.lean` (17), controls in `QuadCertChecks.lean`. No census closure moves (0 of the 78 rank-0 computation-only closures can be closed by a 2-descent on the curves checked) | `QuadDescent`, `QuadCert`, `QuadCert861`, `QuadCert809`, `QuadCertD7`, `QuadCertDm6`, `QuadCertDm119`, `QuadCertD1241`, `QuadCertDm527`, `QuadCertDm1`, `QuadCertD45241`, `QuadCertDm32039` (generated) |
| `lean_rank/LeanRank/`: run 19 (K13; review REFK13; release 0.8.2), some of the algebra and finite computations of the proof of M3-12 (the paper posted on aiXiv as aiXiv:2612.00004v1, <https://aixiv.online/abs/2612.00004>, not peer reviewed; a later version, with different numbering, is `papers/rational-curves/` (release 0.9.1), posted on aiXiv as aiXiv:2612.00004v2 on 7 December 2026; `LEDGER.md`, section "Round 16", for exactly which): polynomial identities over every commutative ring, solution sets and smoothness over fields of characteristic 0, finite facts over `ℤ` and `ℤ[√3]`, for each row of Table 1 the dimension `r + 1` of the span of 1 and the parity vectors as `Module.finrank` over `ZMod 2`; the geometry is not formalised (M3-12 stays tier C); 38 forged variants in `lean_rank/scripts/M3IdentitiesForge.lean`, controls in `M3IdentitiesChecks.lean` | `M3Identities`, `M3Finite`, `M3Rank` |
| `lean_rank/LeanRank/`: run 20 (K14; review REFK14, [reviews/review_refk14.md](../reviews/review_refk14.md); release 0.8.3), a second pass on the algebra of the proof of M3-12, 155 theorems, exactly the facts of `LEDGER.md`'s row "The second Lean check of M3-12's algebra" (REFK14's wording): Lucas' form of every magic square over a commutative ring; the six relations and the six quadrics at the level of points; the eight forms `1 + ia + jb` prime, pairwise non-associated, no product of a non-empty set of them a constant times a square (characteristic 0); the points over `α = 0`; on each cell line, in a chart `ℓ_c′ = 1` with `w² = ℓ_c/ℓ_c′`, the identity giving the `w`-orders `[2,1,0,1,0]` (`[2,1,2,1,0]` on `E = 0`) of the coefficients of formula (2) (`M3K14Up`, generated); at each triple point, at the point `X(t, s)` of the chart (R1), `t`-orders exactly `[0,1,2,3,4]` and Appendix B's coefficients (`M3K14R1`, generated); the algebra of a derivation proof for Proposition 5.5 and §5.1, Lemma 5.4's base points and meeting points (`M3K14Web`); `Γ±` parametrised over `ℤ` (`M3K14Misc`); for every row of Table 1, `r` as a dimension in `F₂^𝓘/⟨1⟩` and the kernel count `2^{8−r}` (`M3K14Kummer`); not formalised: the charts, uniformisers and units in which these identities are read, Lemma 3.2's criterion, Lemma 3.5, the field theory of Proposition 5.5, Kummer theory, Riemann–Hurwitz, the deductions (M3-12 stays tier C). Generator `lean_rank/scripts/gen_m3k14.py` (compared by CI), the SymPy checks of the hand-written certificates `m3k14_certs.py` (output `m3k14_certs.txt`); forged variants `lean_rank/scripts/M3K14Forge.lean` (F1–F29) and REFK14's `RefK14Forge.lean` (G1–G16); controls `M3K14Checks.lean` (C1–C12), REFK14's `RefK14Checks.lean` (CT1–CT5), `RefK14FieldA.lean`, `RefK14FieldB.lean` (a field control for `web_derivation` on ℚ(X)), `RefK14Diag.lean` (D1) | `M3K14Up`, `M3K14R1`, `M3K14Web`, `M3K14Misc`, `M3K14Kummer`, `M3K14Square` |
| `lean_rank/LeanRank/QF78/`: run 28 (LR78; review REV-LR78, [reviews/review_revlr78.md](../reviews/review_revlr78.md); release 0.9.1), 60 census ratios excluded end to end by 4-descents (rank 0 of 36 curves; four on the 2-isogenous curve), the census's form and the capstone sharpened to 132 pairs; built by the workflow `qf78`, not by the `rank` jobs; `LEDGER.md`, row "60 more census ratios excluded end to end in Lean, by 4-descents" | 320 modules: the framework `Leaf`, `Tree`, `TreeR`, `Map`, `Coset`, `Assembly`, `Gen`, `Chunk`, `Fast`, `FastT`, `RowChunk`; the 36 class certificates `C<m>_<n>*` (generated by LR78's generator, untrusted, every datum re-checked by the kernel); the batches `Rows1`–`Rows11`; `Controls`; `Census` (`no_mss_qf78_census`, `census_capstone_qf78`, `computationOnly132`); forged claims `lean_rank/scripts/QF78Forge.lean`, `QF78RowsForge.lean`, `QF78CensusForge.lean` |
| Tests run by CI, not part of the libraries | `scripts/checks/Audit.lean` (axioms of every theorem; output `scripts/checks/audit_output.txt`), `scripts/checks/AuditInternal.lean`, `scripts/checks/CoverDescentChecks.lean`, `scripts/checks/TwoDescentChecks.lean`, `scripts/checks/LocalLawForge.lean`, `scripts/checks/ThreePrimeForge.lean`; `lean_rank/scripts/*Forge.lean` (forged claims that must fail), `*Checks.lean`, `CensusClosureAxioms.lean`, `RefK14FieldA.lean`, `RefK14FieldB.lean`, `RefK14Diag.lean` (controls that must compile); `scripts/checks/declared_theorems.txt` (the count, 1573) |

## 2. The census of edge ratios `m ≤ 1000` (tier B; 425 listed, 425 closed, 0 open)

| Path | What |
|---|---|
| `LEDGER.md`, tier B; `docs/DECISIONS.md` | The census table and what each row rests on; the owner's decisions on (195,28), (223,167) (run 16), on (991,263), (627,364), (719,161), (440,279) and on (861,620), (609,200), (809,409) (run 17) |
| `docs/G1_FULL_SYSTEM.md` | The five forms, the 34 obstructing primes, the census and its closures (rank 0, Demjanenko–Manin, the curves of `F0·F8·GL`) |
| `docs/FOUR_POINTS.md` | The four-point argument (6 ratios, counted apart) |
| `docs/CLASS.md`, `docs/COMPLETE.md` | The class of a solution (two pages); Theorem C, the local information at the bad primes (tier C, partly in Lean) |
| `docs/UNIFORM_RANK.md` | Theorems 1 and 2 (rank ≥ 1, ≥ 2), in Lean (`lean_rank/`) |
| `docs/SELMER_SQUARE.md`, `docs/SQUARE_SECTION.md`, `docs/BARRIER.md` | The 2-isogeny Selmer bound of `E⁺`, `E⁻` at the square-type ratios; the second descent on the coverings of the class 2; why no local test can exclude a ratio with a degenerate solution |
| `docs/AUDIT_REQUEST.md` | What an outside reader is asked to check, with four closures worked out |
| `docs/REVIEWING.md` | How to check this work: the five claims, where each proof is, what to run, how long it takes, how to report |
| `history/docs/PAPER.md` | A short note on release 0.5.0, not updated (a status line points to the present state) |
| `scripts/census/g1_full/`, `scripts/census/cover_descent/`, `scripts/census/gauss_descent/`, `scripts/census/g1_audit.py`, `scripts/census/g1_census.py`, `scripts/census/g1_good_primes.py`, `scripts/census/g1_three_kinds.py`, `scripts/census/degenerate_squares.py` | The programs and their outputs (`open_pairs_1000.txt`, `dm_closures.txt`, `dm_evidence.txt`, Magma transcripts `*_raw.txt`) |
| `docs/VERIFIED_BUILD.md`, `scripts/checks/verify_targets.sh`, `lean_rank/scripts/VerifiedTargets.lean`, `lean_rank/scripts/VerifiedTargetsForge.lean`, `lean_rank/scripts/axioms_targets.txt`; `lean_rank/scripts/Ref21hForge.lean`, `lean_rank/scripts/Ref21hChecks.lean` (the review REF21H's forged claims and controls of the capstone) | A verified build of the census closures and the capstone (agent vb, release 0.8.4): the nine pairs' census forms and the capstone with their statements restated and their axioms printed, the committed output that CI compares, a script that repeats the check from source (`bash scripts/checks/verify_targets.sh`), the byte-compare with the trees the reviews built, CI run #98 |
| `scripts/checks/check_counts.py`, `scripts/checks/check_counts_data.json` | The moving numbers against their sources and against the sentences that state them |
| `docs/CENSUS_TABLE.md`, `scripts/tools/census_table.py` | One row per census pair (425): `m`, `n`, the type of `m² + n²`, the tier-B method and its files, the Lean theorem if any, the tier of the closure (Lean / computation only), the programs and any second program; generated from the files above (run 18, d18), regenerated and compared by CI's job `quick` |
| `scripts/census/g1_full/closing_curves_192.py`, `scripts/census/g1_full/closing_curves_192.tsv`, `experiments/census/second_programs/` | The closing curve of each of the 192 closures that rested on computations only until release 0.9.0 (132 since 0.9.1; the other 60 also have a Lean proof, by LR78's 4-descents) (model, run pair, map from the pair, method; every model rebuilt by the script), and second programs for them (run 18, h18; review REFH18, [reviews/review_refh18.md](../reviews/review_refh18.md): holds with gaps, its fixes applied; release 0.8.2): Magma's verbatim answers (rank 0 of the 60 closed by `ellrank` alone by a descent, 2-descent with the Cassels–Tate pairing or `TwoPowerIsogenyDescentRankBound`, on the curve or its isogeny class; rank ≤ 1 and saturation of the generator on all 71 curves of the 94 computation-only Demjanenko–Manin closures, 46 of which had only parsed answers before; rank, height pairing matrix and saturation for the two four-point curves), the torsion step and `L(E,1) > 0` without PARI for all 60 (given modularity and Kolyvagin), an own exact 2-descent finding `dim Sel² ≥ 4` on every curve with full rational 2-torsion of the 60's classes (so K7's generator has no input); checked by CI's job `quick` |
| `experiments/census/two_descent_triage/` | K12's triage (run 18): can a full 2-descent move a rank-0 computation-only closure to Lean? 0 of the 136 rows (the 78 such closures and K7's Sha-blocked rows), by REFK12's exact lower bounds `dim Sel² > dim E(ℚ)[2]` on all 772 curves of the closing classes; K12's programs and output, K7's input, REFK12's programs (`refk12/`); tier D (computed / experimental), not counted; in the repository since 0.8.4, the cheap steps rerun by i21 (`README.md` there) |
| `scripts/census/g1_full/rerun_0_8_4/` | Fisher's `Θ₄` and the Fisher descents it builds on rerun in the pinned environment (34 steps, `run.sh`, every output equal to the committed one) and the Magma tier recounted (`recount.py`, one row per counted ratio; 8 of the 192 have the upper rank bound 1 from Magma and `Θ₄` only), agent ft, release 0.8.4; `README.md` there |
| CI jobs | `quick`, `four-points`, `scan-5000`, `scan-15000` (`REPRODUCE.md` §4) |

## 3. The nine ratios open in 0.7.0 (none open since the third decision of run 17) and the second descent

| Path | What | Tier |
|---|---|---|
| `docs/SECOND_DESCENT_CHAIN.md` | The argument for seven of the nine ratios open in 0.7.0 as one chain of eleven steps, with what each rests on; the table of the Lean names at (195,28), (223,167) | C/D; in Lean at the two (and, with X9's case split or the full 2-descents of run 17, at the other seven: `LEDGER.md`, tier A) |
| `docs/SECOND_DESCENT.md`, `docs/GAUSS_DESCENT.md` | The two descent experiments (Gaussian descent; the second descent on genus-1 curves) | D |
| `docs/LAST_PAIR.md` | Theorem A for (627,364), (991,263) | C |
| `docs/KCTP_627.md` | The corner K-curves of (627,364): the Cassels–Tate pairing over `ℚ(i)` | D |
| `docs/audit/SECOND_DESCENT_SHEET.md`, `docs/audit/THEOREM_A_SHEET.md` | Checking sheets for the chain and for Theorem A (W1, run 13) | — |
| `experiments/census/nine_ratios_sheets/` | One sheet per ratio, a summary, the certificate list for the Lean builders (round 10; review z39) | documentation |
| `experiments/census/nine_ratios_specs/` | Specifications of the local step and of the height constants (review z43) | C/D |
| `experiments/census/nine_ratios_routes/` | Routes for the nine ratios (round 14; review z51) | D |
| `experiments/census/plain_descent_routes/` | Rank-0 routes by a plain 2-descent for three pairs open in run 16 (agent X9; review z46) | D |
| `experiments/exceptional_locus/exceptional_rank/` | The exceptional locus of the second descent, a uniform subfamily (agent X8; review z45) | C/D |
| `experiments/census/last_pair_ranks/` | Ranks for the last pair (review z48) | D |
| `experiments/exceptional_locus/exceptional_family/` | The exceptional family; XF-4 = X8's Theorem P (round 14; review z51) | C/D |
| `experiments/seven_squares/review_fixes_rounds_12_13/` | Corrections to rounds 12, 13, 13b after reviews z41, z47 | D |
| `experiments/census/theta4_440_279/`, `experiments/census/theta4_719_161/` | Fisher's `Θ₄` on the curve of (440,279), (719,161), both orientations | C |
| `experiments/census/ea_dm/` | Demjanenko–Manin on `E_a` (build agent B2; review z26) | D |
| `experiments/census/local_step_exhaustion/` | The local step by exhaustion at the nine ratios open in 0.7.0 (review z21) | D |
| `experiments/census/five_class_local_step/` | Step 3 (the five-class local step) at (719,161), (991,263), (809,409) once more, from the prose (long-running session, round 20; review z52) | D |
| `experiments/census/ratio_627_364_over_qi/`, `experiments/census/ratio_627_364_two_coverings/` | (627,364) over `ℚ(i)`: descents, the Cassels–Tate pairing, a 2-covering search | D |
| `experiments/fibre_arithmetic_and_selmer/genus3_fibre_jacobian/` | `y² = F0·F8·L·U`, Jacobian `~ E1 × E2 × E3` (build agent t12) | C |
| `experiments/census/exchange_symmetry/` | The exchange symmetry, with `Exchange.lean` | A, D |
| Lean | Section 1, run-16 rows | A |

## 4. Nine squares: primes of the centre

| Path | What | Tier |
|---|---|---|
| `experiments/centre_primes/sunit_theorem/`, `sunit_r1/` | Theorem S (an S-unit bound) with review z22's Lemma R1; Theorem S1, a second proof of Lemma R1 (rounds 6–7 and 8; reviews z22, z27) | C |
| `experiments/centre_primes/nine_two_primes/` | Theorem 124 (exponents ≤ 124; agent N9; review z33) | C |
| `experiments/centre_primes/nine_two_primes_all/`, `nine_two_primes_check/` | Theorem T2, all exponents (round 9; review z34); in Lean as `centre_three_split` | C, A |
| `experiments/centre_primes/nine_three_primes/` | Three primes: seven shapes, Theorems N3-P, N3-Q (review z36) | C |
| `experiments/centre_primes/nine_three_primes_squarefree/` | Three distinct primes, squarefree part `pqr`: no square; 356 orbits, four links, `check_all.py` (reviews REV_PAT, REV_SQ, REV_HALF, REV_L26, REV3; after 0.9.2, INT095) | D |
| Lean | `Brunori`, `FewSplitPrimes`, `NineTwoPrimes*`; `ThreePrimeRelations` (Gaussian integers only) | A |

## 5. Seven squares (the hourglass)

| Path | What | Tier |
|---|---|---|
| `experiments/seven_squares/sunit_r2/` | Theorem S2: no seven-square configuration with centre root `pq` (round 8) | C |
| `experiments/seven_squares/seven_two_primes/`, `hourglass_long_shots/` | Theorems Hg21, Hg41, Hg5 and the two-prime case (rounds 10, 11; review z38); in Lean as `seven_hg5` | C, A |
| `experiments/seven_squares/hourglass_fixed_cofactor/`, `hourglass_fixed_prime_power/`, `hourglass_fixed_cofactor_check/` | Theorem HC (a fixed cofactor), the sweeps (HC1), (HC2) (round 11; review z37) | C, D |
| `experiments/seven_squares/hourglass_four_forms/` | The genus-5 curve `D_P` (a dead end; review z39) | D |
| `experiments/seven_squares/seven_cyclotomic/` | 7C-T, 7C-A, 7C-B, 7C-P, 7C-Q2 (round 12; review z41) | C |
| `experiments/seven_squares/seven_goal_eliminations/`, `seven_goal_modular/`, `seven_goal_cones/`, `seven_goal_baker/`, `seven_goal_residual/` | Rounds 13, 13b: the residual 86 → 54 (review z47) | C, D |
| `experiments/seven_squares/side_chabauty/` | The side supports with twist ±3 (agent X7; review z49): 54 → 34 | D |
| `experiments/seven_squares/seven_cone_diagonal/`, `seven_cone_symmetric/`, `seven_cone_crosscheck/`, `seven_cone_curves/` | Round 14: the six separable cone supports closed (the first two, cross-checked in the third; review z50): 34 → 28; the fourth describes the 28 left as curves | D |
| `experiments/seven_squares/seven_cone_residual/` | **The current residual**: `residual_k6_l6_round14.txt`, 28 supports, 88 sign patterns | D |
| `experiments/seven_squares/few_centre_primes_search/` | Centres with one or two primes `≡ 1 (mod 4)`, and three primes (long-running session; reviews z31, z36) | D |
| `experiments/seven_squares/two_prime_supports/`, `fixed_cofactor_sweeps_extended/` | The open supports of Theorem S2; (HC2) rerun to `10⁹`, and the sweeps (HC1) extended to `M ≤ 10⁸` and (HC2) to `p^k ≤ 10¹¹` (round 20) (reviews z36, z51, z52) | D |
| `scripts/census/search/` | The search for seven square entries to centre root `10⁹` (`seven.c`, `seven_brute.c`) | D |
| Lean | `SevenSquares`, `SevenTwoPrimes*` | A |

## 6. Local laws and the `τ±` sieve

| Path | What | Tier |
|---|---|---|
| `experiments/local_laws_and_pairings/good_prime_mechanism/` | Proposition N (the tuples `τ±`), Theorem E over ℤ, the good-prime model (round 8; review z29) | C, D |
| `experiments/local_laws_and_pairings/local_law_2_5/` | LL-2, LL-5, LL-S, LL-3, LL-7, LL-T (review z42); LL-2, LL-5, LL-S in Lean | C, A |
| `experiments/local_laws_and_pairings/weak_form_tau/` | LG-1 … LG-6, LG-C, LG-H; the `τ±` sieve to `3·10⁸` (review z48) | C, D |
| `experiments/local_laws_and_pairings/smallest_killing_prime/`, `tau_els_sieve/`, `tau_failure_atlas/` | The smallest killing good prime; the sieve of everywhere locally soluble `τ±` to `3·10⁸` (round 20; review z52); the failure atlas | D |
| `experiments/census_extended/phantoms_and_survivor_hunt/` | Roadmap H (`h3/`: the local images at good primes) | D |
| `scripts/census/local_law/` | The generator of `LocalLawFiveTable.lean` | — |

## 7. Pairings and descent machinery

| Path | What | Tier |
|---|---|---|
| `experiments/research-pairing/` (top: `NOTES.md`, `PAIRING_FORMULA.md`, `ROUND*_NOTES_*.md`, scripts) | The research session's notes, round by round; the Cassels–Tate pairing on the pair curves in closed form (run 10; review z12) | C, D |
| `experiments/local_laws_and_pairings/note2/`, `note4/` | The local terms of the pairing derived (review z13); the fourth note | C |
| `experiments/local_laws_and_pairings/explore3/`, `explore4/`, `explore5/`, `explore_rev/` | Explorations 3–5 (mixed curves, the pairing on 937 ratios) and their corrected versions (reviews z14–z16, z20) | D |
| `experiments/local_laws_and_pairings/family_theorem/`, `pairing_conjecture/`, `five_form_pairing/`, `fisher2017_check/` | Law B and the family; the pairing conjecture; the five-form pairing; a check of Fisher (2017) | C, D |
| `experiments/local_laws_and_pairings/pairing_conjecture_strong_form/` | A stress test of the strong form of the pairing conjecture (review z36) | D |
| `experiments/local_laws_and_pairings/good_prime_removals_and_pairing/`, `fisher_pairings_rank_one_rows/`, `theta3_18313_120/` | Good-prime removals against the pairing (review z11); Fisher's pairings on I5's curves; (18313,120) by `Θ′₃` (review z21) | C, D |
| `scripts/census/second_descent/`, `scripts/census/g1_full/rank_*.py` | Rank bounds: the second 2-descent with the Cassels–Tate pairing, Fisher's `Θ₄` | D |
| `experiments/fibre_arithmetic_and_selmer/forced_class/` | The forced Cassels–Tate class on `E′` (research of 5–6 December 2026; release 0.9.1; [README](../experiments/fibre_arithmetic_and_selmer/forced_class/README.md)): `local_law/` (Theorem 1 (forced class): `c ∈ Sel²(E′)` iff (P5) ∧ (P2)), `theorem_b/` (Theorem B (forced class) on the family F with Corollaries 1–4, Theorem B′, `PROOF.md` with the review REV-B's replacement texts applied), `sign_laws/` (Theorem OP, Lemma F1, Theorems R and S), `positive_proportion/` (Theorems P, P′, P″: κ = 0.4533, 0.4765, 0.5210 of tier-A partner classes, ordered by `N`), `limits/` (the recount, K2, ceiling classes, level 4, round 33, the cuboid pilot), `programs/` (a second pairing program); `census_second_routes.tsv` (71 census pairs with a second route; no count change) | D |
| `scripts/census/g1_full/local_xs_wide_test.py`, `local_xs_reproducers.tsv`, `LOCAL_XS_0.9.1.md` | The opt-in fix of `DFull.local_xs` (`WIDE_LOCAL_XS`, release 0.9.1): the 107 rows where it found no local point (research job `research17`), and the 52 CI commands run before and after | D |

## 8. Geometry

| Path | What | Tier |
|---|---|---|
| `experiments/exceptional_locus/xexc_geometry/`, `xexc_curves/`, `xexc_prior_art/` | The surfaces `X5` (the five forms) and `X_exc`: their geometry, curves of genus ≤ 1 on them, prior art (rounds 6–7, 8; reviews z24, z30) | C, D |
| `experiments/curves_on_the_surface/round16_moonshot/` | Research round 16, "the moon shot" (integrated in run 17; `README.md` there, `ROUND16_NOTES_2026-11-30.md`): **M3-12**, the curves of genus 0 on the resolution of the surface of magic squares of squares are the 256 exceptional curves and the 128 conics, so no non-constant rational family of magic squares of nine distinct squares over `ℂ` (that is, no non-constant rational map `ℙ¹ → V` whose image meets the locus of nine distinct entries (the 128 conics are rational curves with three distinct entries); families are taken up to a common factor) (`moonshot_m3_bombieri_lang/` with `ERRATUM_M3.md`; the round's review `moonshot_m3_check/`; the independent verification and prior art `m3_verification/`, reviews m3v, m3p); Theorem M2-U and the locus as elliptic surfaces (`moonshot_m2_surfaces/`, `moonshot_m2_check/`); the negative results M1, M4, M5 (`moonshot_m1_local/`, `moonshot_m1_check/`, `moonshot_m4_m5_scouting/`); outside ideas (`moonshot_wild/`); the LL-5 note and the reading guide to `no_mss_195_28` (`ll5_note_and_guide/`) | C (M3-12), D |
| `experiments/curves_on_the_surface/round17/` | Research round 17 (integrated in run 19, release 0.8.2; `README.md` there, `ROUND17_NOTES_2026-11-30.md`; review [reviews/review_ref17.md](../reviews/review_ref17.md)): regular symmetric differentials of degree 20 and 24 beyond `ω₄` (`round17_tensor_scan/`), the curves of genus ≤ 1 as a rank locus, computed modulo primes on random lines (`round17_contracted_locus/`; evidence, not a proof), Route B's kill test (`round17_genus1_bound/`), M2-U in families and five more rank-one routes (`round17_m2u_families/`, `round17_rank_one_routes/`), written proofs of the computed steps of M3-12 (`round17_m3_proofs/`), the cuboid surface (`round17_cuboid_scouting/`, superseded); `LEDGER.md` section "Round 17"; since 0.8.4 `run_ts_summary.sh` runs `round17_tensor_scan/ts_summary.py` from the repository's own files (i21) | D |
| `experiments/curves_on_the_surface/genus1_bound/` | Curves of genus 1 on the resolution `Ṽ` (run 20, agents g1c, g1f, g1p; reviews [reviews/review_refg1b.md](../reviews/review_refg1b.md), [reviews/review_ref20a.md](../reviews/review_ref20a.md); release 0.8.3; `README.md` there: the files, what is established given what, the corrections after review, how to run every script): **G1-B**, given Miyaoka's Remark G (read only through page readers), every curve of geometric genus 1 lies over a plane curve of degree at most 152 (`G1C.md` §2, `G1B_NOTE.md`, `g1b_note_check.py`); the double cover `Z` branched at the 256 nodes (G1-Z); none over a plane curve of degree 4 or 5 (G1-Q4, G1-Q5; Magma, transcripts in `lowdeg/`); G1-B0 without Remark G; searches over `F_p` (`search/`); a check of round 17's tensors (`r17check/`); `g1p/`: the 16 curves over the centre line (`E(ℚ(i)) ≅ ℤ/2 × ℤ/4`, 8 points each, all nodes) and the conditional statement C1 (finiteness under Bombieri–Lang and the hypothesis that the 16 are the only curves of genus 1; not new in substance) | D (AI-written proof resting on quoted theorems: G1-Z, G1-B given Remark G, C1 conditional; D (computed / experimental): the low degrees, the 16 curves) |
| `experiments/curves_on_the_surface/genus1_bound/`, its files | `README.md` (every file, what it is, the command and time of every script), `G1C.md`, `G1B_NOTE.md`; at the top `g1b_note_check.py`, `g1_degree_bound.py`, `z_table3.py`, `real_sigma_probe.py`, `bmy_bound.py`, `bmy_table.py`, `z_explicit.py`, `h_group.py` with their `.txt` outputs; `search/` (`rat_b4.py`, `quartic_b0.py`, `d4_quartics.py`, `analyse_quartics.py`, `p7_hits.py`, outputs); `structure/quotients.py`; `r17check/` (`eta20_check.py`, `check_more.py`, `rank_check.py`, `single_vs_orbit.py`, outputs); `lowdeg/`: `configs_d4.py`, `configs_d5.py`, `configs_d5all.py` with their `.json` lists and `.txt` outputs, `conics_s0.py`, `d5_crossref.py`, `debug_ctrl.py`, `gen_magma_d4.py`, `gen_magma_gen.py`, `gen_magma_compact.py`; `lowdeg/magma/` (g1c's Magma transcript `g1c_raw.txt`, `README.md`); `lowdeg/magma_g1f/` (g1f's requests `g1f_ctrl.m`, `g1f_m9_*.m`, transcript `g1f_raw.txt`, `gen_g1f_requests.py`, the control `ctrl_local.py`, `ctrl_config.json`, `README.md`); `lowdeg/prop/` (`gen_prop.py`, the sent requests `g1f_pr_*.m`, `prop_selftest.py`, `run_sing.py` and the Singular outputs `sing_prop_*.txt`, `README.md`); `lowdeg/refg1b_m9/` (REFG1B's files `orig_*`, byte for byte, `m9_patD_run.py`, `run_all.sh`, `rerun_all.txt`); `lowdeg/sqrt_enc/` (`sqrt_enc.py`, requests `g1f_sq_*.m`, `g1f_sqr_0.m`); `g1p/G1P.md`, `g1p/scripts/` (`centre_curves.py`, `descent_qq.py`, `pari_check.py`, outputs); since 0.8.4 `ref20a_singular/` (REF20A's `b_enum.py`, `b_v2map.py`, `b_myenc.py`, `b_myenc_test.py`, `b_singular48.py` with their outputs, `v3map.json`; i21's `i21_singular_control.py`, reruns and `sing_inputs.sha256`; `README.md`) | D |
| `experiments/curves_on_the_surface/genus1_classification/` | The classification of the curves of genus ≤ 1 on `Ṽ` (release 0.8.5; agents g1e, H1 (the G1E hardening) and the round-23 long-running session; reviews [reviews/review_refg1e.md](../reviews/review_refg1e.md), [reviews/review_rev25a.md](../reviews/review_rev25a.md); `README.md` there: the theorem, the chain with its independent checks, the consequences, prior art, what a person must read, how to rerun, what a rerun does not show): **G1E**, every curve of geometric genus ≤ 1 maps to a point or one of the 13 special lines, so the 16 curves over the centre line are the only curves of genus 1 (no degree bound used); the corollary that no curve carries infinitely many magic squares of nine distinct rational squares; C1 with Bombieri–Lang alone | C (G1E, G1E-12, H1, the corollary, C1; reviews REFG1E, REV25-A); D (the 1977-line run); since 0.9.1 `G1E_supplement/` (the supplement of the genus-one paper, `papers/genus-one/`, unpacked: independent recomputations with their outputs and hashes) and `controls/README.md` (why `controls_run1.txt` and `controls_run2.txt` are superseded by `controls_run3.txt`) |
| `experiments/curves_on_the_surface/genus1_classification/`, its files | `README.md`, `G1E.md` (the proof), `G1E_EVIDENCE.md` (the symbolic check, complete), `RUN_1977.md`; G1E's scripts byte for byte (`g1e_lib.py`, `line_cert.py`, `generic_cert.py`, `run_pencil.py`, `collect_pencil.py`, `controls_planted.py`, `special_lines.py`, `p6_sage.py`, `symbolic_check.py`, `sym_driver.sh`; `MANIFEST.txt`) and their outputs (`gen_spec/` 544 JSON, `gen_check.txt`, `gen_modp/`, `certs/`, `certs_pencil_test/`, `controls/`, `sym/`, logs); `g1e_run.py` (I25: runs them from the repository; the tensor file is `curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json`, not copied), `i25_rerun.txt`; `h1/` (H1: `H1.md`, `p1/` regularity, `p4/` the plain-Python checker, `p5/` the genera and conics; `README.md`); `run_1977/` (`README.md`, `ROUND23_LR_NOTES.md`, `l1/certs_1977.tar.xz` with `certs_1977.sha256`, `collect_1977.txt`, shard logs, `crosschecks/`; `l3/`, the independent re-implementation; `check_certs_1977.py`); `independent/` (REV25-A's own programs and outputs, with a README: P1, P5, both sides of Lemma GL at `c* = −2`, the lower side at all 544 slopes, a tally of the 1977 certificates) | C, D |
| `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/` | Agent ms's moonshots (release 0.8.5; 2–4 December 2026; reviewed only in part, by REV25-C; `README.md` there labels every item already in repo / extends / new / withdrawn): covers and Faltings (the orbifold group of the arrangement, order 2¹⁵), the `κ`-fibration, uniformisation, a construction search, Brauer classes, the density bound for the edge ratios (a special case of Loughran–Smeets 2016, Thm 1.2, given `Δ = 1/2`; its law "L5" is Result 1b's `IsMSS.edge_norm`), Lemma F (extends Result 4 of `docs/G1_FULL_SYSTEM.md`; tier C since 0.9.0, with `Δ = 1/2`: `tier_c/`, below), Demjanenko–Manin second routes for three of the six rows of the extended census ((12201, 7360), (13348, 3795), and (12204, 9853), the last conditional on a rank bound from one Magma command) that already had closures (the mirror lemma gives (12703, 2767) only its partner closure) (nothing in the census table changes); `MS.md`, `LEMMA_F_NOTE.md`, `item1/` … `item19/` | D |
| `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/` | The tier promotions of 0.9.0 for the moonshot (writer w1, review r1, [reviews/tier_promotions_0.9.0/](../reviews/tier_promotions_0.9.0/README.md); each folder unedited from the bundle, with its `README.md`): `lemma_f/`, Lemma F with a written proof and a second exact program (39 atoms, 20 classes, exact over `ℚ(m/n)` and at the 18 rows of `atoms_18`); `delta_half/`, `Δ = 1/2` for every smooth proper model of the edge-ratio fibration, with two corrections to `MS.md` §8.3 | C (since 0.9.0; passed by 0.9.0's hostile review REV09-T, a separate AI review) |
| `experiments/curves_on_the_surface/genus2/` | Toward curves of genus 2–4 on `Ṽ` (agent g2; release 0.8.5; **partial; stopped on 4 December 2026 by the owner; not a theorem**; reviewed only in part, by REV25-C; `README.md` there: G2's status table at plane degree 8, 47 exact / 22 modulo a prime / 12 open of 81 configurations, and the labels): a curve of genus 2 meets an exceptional curve and lies over a plane curve of degree `8 ≤ d ≤ 292` (given Remark G); `H⁰(Z, S²Ω_Z) = 0` (tier C since 0.9.0: `tierC/thm96/`); curves of genus 25 and 41 over octics; `G2.md`, `q1/` … `q6/` | D |
| `experiments/curves_on_the_surface/genus2/tierC/` | The tier promotions of 0.9.0 for genus 2 (writer w3, review r3, [reviews/tier_promotions_0.9.0/](../reviews/tier_promotions_0.9.0/README.md); each folder unedited from the bundle, with its `README.md`): `low_degree/`, genus 2–4 not over plane curves of degree ≤ 3, genus 2 and 4 not over rational quartics and quintics; `thm96/`, `G2.md` Theorem 9.6, `H⁰(Ṽ, S²Ω) = 0` and `H⁰(Z, S²Ω_Z) = 0` (with review r3's exact count, python-flint; its `m = 4` run in CI's `research17`) | C (since 0.9.0; passed by 0.9.0's hostile review REV09-T, a separate AI review) |
| `experiments/fibre_arithmetic_and_selmer/genus3_fibre_jacobian/` | See section 3 | C |

## 9. Beyond the census (`m > 1000`; not counted)

| Path | What | Tier |
|---|---|---|
| `experiments/census_extended/census_1000_3000/`, `experiments/census_extended/census_3000_11000/` | The census pipeline for `1000 < m ≤ 11000` (`CENSUS3000.md` … `CENSUS11000.md`; `census_3000_11000/table/`) | D |
| `experiments/census_extended/extended_table/` | The extended census table (run 18, x9k; review [reviews/review_refx9k.md](../reviews/review_refx9k.md); release 0.8.2): every closure of `1000 < m ≤ 11000` (degenerate types to 14000) with its closing curve and a second program (Magma's descents: rank 0 on 3,212 of the 3,234 rank-0 curves; rank 1 and saturation at primes ≤ 2000 on 176 of 182); the three G3 pairs left open by every earlier step closed by X9's case split (tier D); `build_table.py` and 19 forged inputs, run by CI's job `quick` | D |
| `experiments/fibre_arithmetic_and_selmer/selmer_e08/` | Selmer sessions of 3–4 December 2026 (outside AI sessions; release 0.8.5; reviewed only in part, by REV25-C; `README.md` there labels every piece): `E_08`'s full 2-Selmer matrix (`e08_selmer/`; extends DES-17), the generic ranks over `ℚ(m/n)` of Lemma F's 16 elliptic classes (four of rank 0), the parity barrier (`parity_barrier/`: closed forms of the four root numbers, about 1 ratio in 16 with all four −1, where 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients; the 20 such ratios `m ≤ 1000` are closed in the census; the conductor's checks without PARI; `parity_barrier/prime2/`: the prime-2 factors proved for three of the four), `uniform_closure/` (no uniform 2-descent family found in a timeboxed search, not a theorem; measured closure share ≥ about 0.42), row (13899, 1180) (`row3_qi/`, `row3_chabauty/`: why elliptic Chabauty over ℚ(i) cannot close it with ranks that 2-descent proves; the row stays closed through its partner), another session's Selmer program with its correction (`other_session/`); the `p : 2` family withdrawn (Result 1b) | D |
| `experiments/fibre_arithmetic_and_selmer/selmer_e08/e08_selmer/tier_c_w2/`, `e08_selmer/generic_rank/tier_c/`, `parity_barrier/tier_c_w2/` | The tier promotions of 0.9.0 for the Selmer sessions (writers w1, w2; reviews r1, r2, [reviews/tier_promotions_0.9.0/](../reviews/tier_promotions_0.9.0/README.md); each folder unedited from the bundle, with its `README.md`): `E_08`'s 2-Selmer group as the kernel of an explicit matrix, every local image proved (PARI agrees on 7,442 ratios, review r2); the generic-rank lower bounds of twelve of Lemma F's classes (with Lemma F); the closed forms of the root numbers of `E_08`, `E_LU` and of `E′` when `4 \| mn`, every local factor proved (tier D (second kind) since the deep review DR26, the prime-2 factors `w₂` included; `E″` and `E′` at `v₂(mn) = 1` stay D) | C (since 0.9.0; passed by 0.9.0's hostile review REV09-T, a separate AI review); `parity_barrier/tier_c_w2/`: D (second kind) since the deep review DR26, the prime-2 factors included |
| `experiments/census_extended/stress_test_and_degenerate_types/`, `phantoms_and_survivor_hunt/`, `designed_survivor_hunt/` | Roadmaps G, H, I of the long-running session (runs 6, 7, 11; the reviews are named in their notes) | D |
| `experiments/exceptional_locus/exceptional_family_search/` | The exceptional surface (`m² + n²` a square, `U² + V²` twice a square) to ratio height `10⁷`: no non-degenerate square (review z31) | D |
| `experiments/exceptional_locus/surface_w/`, `docs/SURFACE_W.md`, `history/surface_w_2026-12-08/` | (0.9.2) The surface W: a magic square of squares whose edge ratio obeys the corner law, in Gaussian form (the case `c = 1` of `G1_FULL_SYSTEM.md`; as a set L2′'s exceptional family), studied fibre by fibre; `surface_w/` holds the programs that rerun the six LEDGER rows (`lib/`, `reduction/`, `fibres/`, `congruent/`, `corner_law/`, `degenerate_dm/`, `search/`; `negative/bak/` since 23 December 2026), `history/surface_w_2026-12-08/` the research record (reports, notes, exploratory runs; `history/MOVED_IN_0.9.2.tsv`); reviews review_closure, review_r3c, rev010_A, rev010_B, REF010. 23 December 2026 (after 0.9.2): the section "The surface W, continued" (seven rows), its programs `degenerate_sym/`, `degenerate_f/`, `parity/`, `m4a_box/`, `negative/swap/`, `twists_c4/`, the record `history/surface_w_2026-12-23/`, reviews rev_c0sym, rev_108f, rev_parity, rev_b3box, rev_wildC, rev_c4k (`reviews/checks/rev_*/`). 24 December 2026 (after 0.9.2, INT095): `class_census/`, the class censuses of W (`e = 1` to `r ≤ 10^7`, mixed to `r ≤ 118,000`, the twelve `W_k` of sign +1), row "The class censuses of W (surface W)"; reviews rev_fc, rev_census, rev_b9, rev_rho, rev_pi1, rev_mix2 (`reviews/checks/rev_fc/` …); the record of the wall rounds, `history/wall_2026-12-24/`; `twists_sign/`, the sign law for `W_k` (Theorem R, Law R_k, the sign −1 theorem; one written proof of Theorem R, shared, two of the rest, and one checker, `check_sign.py`), row "The sign law for the twisted surfaces `W_k` (surface W)" | D |
| `docs/SURFACE_W_OPEN.md` | (0.9.3) What is open on the surface W, stated exactly: three statements (the class `e = 1` on large fibres, the mixed classes, the twisted surfaces of sign +1) that would exclude every square given rows at tiers A and D (an implication at tier D; no method is known for any of them); and, quoted at tier E, the strong Bombieri–Lang conjecture claimed in December 2026, with which the implication C1 would give finitely many squares. Adds no result | D (an implication); E (quoted claims) |
| `history/sessions/session_summaries/HANDOFF_26NOV.md` | The long-running session's one-page summary of 26 November 2026 | — |

## 10. Neighbouring problems

| Path | What | Tier |
|---|---|---|
| `docs/PERFECT_TRIANGLE.md`, `experiments/cuboid_and_related/perfect_triangle/` | A Heron triangle with rational medians (frozen) | D |
| `docs/RATIONAL_DISTANCE.md`, `experiments/cuboid_and_related/rational_distance/` | A point at rational distance from the corners of the unit square | D |
| `docs/HILL_NOTE.md`, `experiments/cuboid_and_related/hill_preprint/` | A reading of the last step of Hill's preprint (arXiv:2510.08286) | — |
| `history/docs/KEPLER71_G1_AUDIT.md` | An earlier audit of the Kepler71 G1 family, superseded by `docs/G1_FULL_SYSTEM.md` | — |
| `docs/REFERENCES.md` | The literature, with what was read and how | — |
| `history/docs/PRIOR_ART_2026-12.md` | Agent PRIOR's prior-art search of 3 December 2026 (Auel–Singer read in full from its source; low-genus curves, the Lang–Vojta consequence, magic squares of squares, fibre arithmetic; what blocks going further), with an integrator's header listing the later corrections (release 0.8.5) | — |
| `docs/RESULTS_INDEX.md`, `docs/LEAN_THEOREMS.md`, `docs/LEAN_THEOREMS_RANK.md`, `scripts/tools/find_result.py`, `scripts/tools/lean_theorems.py` | Every result with its aliases, tier, place and release (since 0.8.5; agent INDEX, with the rows of release 0.8.5 added by I25); every Lean theorem with file:line (generated by `lean_theorems.py`; since 0.9.0 `--count` gives the one theorem count of the documents, 10530 Lean theorems (`theorem` and `lemma` declarations: 1579 in `MagicSquareOfSquares/`, 8951 in `lean_rank/LeanRank/`), and `--check` checks it); a search over them, `docs/NOVELTY.md`, `LEDGER.md` and `docs/` (run it before computing anything new) | — |
| `history/docs/RECONCILE_0.8.5.md` | Agent INDEX's reconciliation of the unreleased work of 1–4 December 2026 against v0.8.4: 91 rows, each labelled already in repo / extends / new / withdrawn with file:line, the known overlaps, the names that collide (release 0.8.5; the labels of `docs/NOVELTY.md` §2.15–§2.16) | — |
| `history/docs/BEYOND_THE_WALL.md` | The conductor's snapshot (4 December 2026) of where the project is stuck, what was tried to get past it and what a new attempt would need (release 0.8.5) | — |

## 11. Reviews

`reviews/README.md` lists every review (by separate AI agents; none is a reading by a person). The programs of
`reviews/review_<id>.md` are in `experiments/referee_<id>/` (every such folder has a `README.md` since run 17):
`x3/`, `x4/`, `x6/`, `z7/`, `z8/`, `z9/`, `z11/`,
`z12/`, `z13/`, `z14/`, `z15/`, `z16/`, `z17/`, `z18/`,
`z19/`, `z20/`, `z21/`, `z22/`, `z23/`, `z24/`, `z25/`,
`z26/`, `z27/`, `z28/`, `z29/`, `z31/`, `z33/`, `z34/`,
`z36/`, `z37/`, `z38/`, `z39/`, `z41/`, `z42/`, `z43/`,
`z44/`, `z45/`, `z46/`, `z47/`, `z48/`, `z49/`, `z50/`,
`z51/`, `z52/`. The other reviews (the s, t, v, w, y series, x1, x2, z10, z30, z32, z35, z40, `review_bundle.md`, and run 17's separate Lean reviews `review_r17l.md`, whose census-form controls are in `lean_rank/LeanRank/NoMSS195Census.lean`, `review_r17m.md`, the review of the chains of K5, K6, K9 and K10, and `review_r17n.md`, the review of K8's full 2-descents, whose own controls are not in the repository, and `review_r17o.md`, the review of K7's census closures, whose controls are `lean_rank/LeanRank/CensusRowsCensus.lean`, and run 18's `review_r18h.md`, the review of K11's census capstone, whose forge file is `lean_rank/scripts/R18hForge.lean` and two of whose controls are in `lean_rank/LeanRank/HeadlineCensus.lean`, and the reviews released in 0.8.2: `review_refk12.md` (K12's `QuadCert`), `review_refh18.md` (h18's second programs for the 192), `review_refx9k.md` (the extended census), `review_refk13.md` (K13's M3-12 modules; its forged claims R1–R12 and controls P1–P2 are in `lean_rank/scripts/M3IdentitiesForge.lean`, `M3IdentitiesChecks.lean`) and `review_ref17.md` (research round 17), whose programs are not in the repository) have no such folder;
`reviews/referee_*.md` and `panel_*.md` are the reviews of whole integrated diffs before publication.
Since 0.9.0, `reviews/tier_promotions_0.9.0/` holds the review trail of the seven tier promotions (`r1/`, `r2/`, `r3/`, each
with its programs, outputs and `SHA256SUMS`, and `CONFIRM.md`; [README](../reviews/tier_promotions_0.9.0/README.md)).
Also since 0.9.0: [reviews/review_dr26.md](../reviews/review_dr26.md), the deep review DR26 of the 0.9.0 working tree by an
AI referee (17 findings; what was applied: `CHANGES.md`, 0.9.0).
Since 0.9.1: [reviews/review_revb.md](../reviews/review_revb.md), the hostile review REV-B of Theorem B (forced class) and its
inputs, with its programs in [reviews/checks/revb/](../reviews/checks/revb/README.md); [reviews/review_revp.md](../reviews/review_revp.md),
the hostile review REV-P of Theorems P, P′, P″ (forced class), with its programs in [reviews/checks/revp/](../reviews/checks/revp/README.md);
[reviews/review_revl.md](../reviews/review_revl.md), the hostile review REV-L of the other sign laws, with its programs in [reviews/checks/revl/](../reviews/checks/revl/README.md);
[reviews/checks/independent/](../reviews/checks/independent/README.md), independent checks of the 155-digit prime of the forced class (a Pocklington–Lehmer proof, an ECPP verifier) and of the G1E certificate (a re-implementation of Table 1 and Computation 4.7 of the G1E paper); [reviews/review_revlr78.md](../reviews/review_revlr78.md), the hostile Lean review REV-LR78 of LR78's 60 census rows by 4-descents (`lean_rank/LeanRank/QF78/`), with its programs in [reviews/checks/revlr78/](../reviews/checks/revlr78/README.md); [reviews/review_ref091.md](../reviews/review_ref091.md), the pre-publication referee REF091 of the release candidate, with its small programs (among them an independent primality proof of Corollary 3's `q`) in [reviews/checks/ref091/](../reviews/checks/ref091/README.md).
The programs of run 17's `review_m3v.md` and `review_m3p.md` (Theorem M3-12 of research round 16) are in `experiments/curves_on_the_surface/round16_moonshot/m3_verification/`. The forged claims and controls of run 20's `review_refk14.md` are `lean_rank/scripts/RefK14*.lean` (run by CI); REFG1B's exact exclusion of the nine quintic classes (`review_refg1b.md`) is `experiments/curves_on_the_surface/genus1_bound/lowdeg/refg1b_m9/`; the programs of `review_refg1e.md` (REFG1E's own code, 0.8.5) are not in this repository; the programs of `review_ref20a.md` are not in this repository, except, since 0.8.4, those that settle 7 of g1c's 39 quintic classes without Magma (`experiments/curves_on_the_surface/genus1_bound/ref20a_singular/`); the programs of `review_refk12.md` for K12's triage are, since 0.8.4, in `experiments/census/two_descent_triage/refk12/`. Run 21's `review_ref21h.md` (the review of `Headline.lean` and `HeadlineCensus.lean` as changed after R18H; release 0.8.4): its forged claims are `lean_rank/scripts/Ref21hForge.lean` and seven of its controls `lean_rank/scripts/Ref21hChecks.lean`, both run by CI.
Since 0.9.2: [reviews/review_closure.md](../reviews/review_closure.md), [reviews/review_r3c.md](../reviews/review_r3c.md), [reviews/review_rev010a.md](../reviews/review_rev010a.md) and [reviews/review_rev010b.md](../reviews/review_rev010b.md), the four separate AI reviews of the surface W (`docs/SURFACE_W.md`), with their programs in [reviews/checks/closure/](../reviews/checks/closure/README.md), [reviews/checks/r3c/](../reviews/checks/r3c/README.md), [reviews/checks/rev010a/](../reviews/checks/rev010a/README.md) and [reviews/checks/rev010b/](../reviews/checks/rev010b/README.md); and [reviews/review_ref010.md](../reviews/review_ref010.md), the pre-publication referee REF010 of the candidate first called 0.10.0 (no programs committed); [reviews/review_ref092.md](../reviews/review_ref092.md), the pre-publication referee REF092 of the 0.9.2 tree (no programs committed). After 0.9.2 (INT095, 24 December 2026): [reviews/review_rev_pat.md](../reviews/review_rev_pat.md), [review_rev_sq.md](../reviews/review_rev_sq.md), [review_rev_half.md](../reviews/review_rev_half.md) and [review_rev_l26.md](../reviews/review_rev_l26.md), the four separate AI reviews of three primes, squarefree (`experiments/centre_primes/nine_three_primes_squarefree/`), with their programs in `reviews/checks/rev_pat/`, `rev_sq/`, `rev_half/`, `rev_l26/`, and [review_rev3.md](../reviews/review_rev3.md), REV3, the review of that folder as packaged, with its programs in `reviews/checks/rev3/`; [review_rev_fc.md](../reviews/review_rev_fc.md), [review_rev_census.md](../reviews/review_rev_census.md), [review_rev_b9.md](../reviews/review_rev_b9.md), [review_rev_rho.md](../reviews/review_rev_rho.md), [review_rev_pi1.md](../reviews/review_rev_pi1.md) and [review_rev_mix2.md](../reviews/review_rev_mix2.md), the six of the class censuses of W, with their programs in `reviews/checks/rev_fc/`, `rev_census/`, `rev_b9/`, `rev_rho/`, `rev_pi1/`, `rev_mix2/`; [review_ref094.md](../reviews/review_ref094.md), the pre-publication referee REF094 of an earlier tarball of the documents of 23 December 2026 (no programs committed); [review_rev_lawq.md](../reviews/review_rev_lawq.md), [review_rev2_wk.md](../reviews/review_rev2_wk.md), [review_rev_trace.md](../reviews/review_rev_trace.md) and [review_rev_pg.md](../reviews/review_rev_pg.md), the four reviews of the sign law for `W_k`, with their programs in `reviews/checks/rev_lawq/`, `rev2_wk/`, `rev_trace/`, `rev_pg/`; [review_revq.md](../reviews/review_revq.md), REVQ, the review of that folder as packaged (programs in `reviews/checks/revq/`); [review_revlean.md](../reviews/review_revlean.md), REVLEAN, the review of `MagicSquareOfSquares/ThreePrimeRelations.lean` and its documents (programs in `reviews/checks/revlean/`).

## 12. For a referee

Start with `README.md`, then `docs/reading/` (one cover page per result: the statement, the files in order, what the
computer did, what to check first, the known gaps; drafts, sent to nobody), then `LEDGER.md` for the tier of anything
else and `docs/NOVELTY.md` (§1 lists the candidates for what may be this repository's own). `docs/AUDIT_REQUEST.md` has
four census closures worked out by hand.

| Path | Result |
|---|---|
| `docs/reading/README.md` | The index of the packets |
| `docs/reading/THEOREM_B.md` | (0.9.1) (h) Theorem B of the forced class: the statement, what to read in order, what Lean and the programs did, what is quoted, what is left to the reader |
| `docs/reading/CHAIN_195_223.md` | (a) the eleven-step chain behind `no_mss_195_28`, `no_mss_223_167` (tier A) |
| `docs/reading/LOCAL_LAWS.md` | (b) LL-2, LL-5, LL-S over `ℤ_p` (tier A) |
| `docs/reading/THEOREM_124.md` | (c) Theorem 124, nine squares with two primes in the centre (tier C) |
| `docs/reading/THREE_CENTRE_PRIMES.md` | (d) `centre_three_split`, three primes `≡ 1 (mod 4)` in the centre root (tier A) |
| `docs/reading/FIVE_CLASS_STEP.md` | (e) a stub: the five-class local step and the exclusions at 991:263, 627:364, 719:161, 440:279 (tier A) |
| `docs/reading/FULL_DESCENTS_861_809.md` | (f) a stub: the full 2-descents of run 17 and the exclusions at 861:620, 809:409, 609:200 (tier A) |
| `docs/reading/M3_12_referee_packet.md` | (g) a referee packet for M3-12, the rational curves on the resolved surface of magic squares of squares (tier C; run 18, p18) |
| `experiments/curves_on_the_surface/genus1_bound/G1B_NOTE.md` | (h) the degree bound G1-B for curves of genus 1 on the same surface, given Miyaoka's Remark G, in the order a referee would check it, with the pages of Miyaoka (2008) a person must read (tier D; run 20, g1f, corrected after review REF20A) |
| `docs/reading/G1E_READER.md` (since 0.9.0); `experiments/curves_on_the_surface/genus1_classification/G1E.md`, `h1/H1.md` | (i) the classification G1E of the curves of genus ≤ 1 on the same surface, with no degree bound: the reader packet (the theorem, the 13 special lines, the dependency graph, where each step is checked, the about 8 pages a person must read, in order); the proof itself in `G1E.md` and H1.md (tier C; release 0.8.5, g1e, hardened by H1, reviewed by REFG1E and REV25-A) |
| `docs/reading/ratio_195_28.md`, `docs/reading/ratio_223_167.md`, `docs/reading/ratio_991_263.md`, `docs/reading/ratio_627_364.md`, `docs/reading/ratio_719_161.md`, `docs/reading/ratio_440_279.md`, `docs/reading/ratio_861_620.md`, `docs/reading/ratio_809_409.md`, `docs/reading/ratio_609_200.md` | One page for each of the nine census closures counted on Lean (run 18, d18): the statement, the chain in at most twelve steps with the Lean name and file of each, the curves and how rank 0 is proved, what is trusted, the separate review, what to check first (tier A) |
| `docs/CENSUS_TABLE.md` | Every census pair with its method, files, Lean theorem and the tier of its closure (generated; section 2) |

## 13. Old name → new place

**Release 0.9.1** renamed one folder (INT33): `reviews/checks/refpap/` is `reviews/checks/independent/` (the same files;
the program headers and the README reworded); the 28 files moved by its polish are in §15 and `history/MOVED_IN_0.9.1.tsv`.

**Release 0.9.0** regrouped `experiments/` and `scripts/` by topic and renamed the folders that carried an agent's or a
roadmap's id: the table of every old path and its new place is [history/MOVED_IN_0.9.0.md](../history/MOVED_IN_0.9.0.md). The
table below is the move of run 17.

Every move of run 17 (30 November 2026); the names did not change. Records (`CHANGES.md`, `reviews/`, the
`experiments/` notes, committed outputs, Lean docstrings, program comments) keep the old paths: resolve them here.

| Old path | New path |
|---|---|
| `README.md` (the long README, all sections: "What is proved", "Conditions on the edge roots", "What is not proved", "Files", "Reproduce", "How this was made", "Sources") | `history/docs/OVERVIEW.md` (the new `README.md` is one page) |
| `AUDIT_REQUEST.md` | `docs/AUDIT_REQUEST.md` |
| `BARRIER.md` | `docs/BARRIER.md` |
| `CLASS.md` | `docs/CLASS.md` |
| `COMPLETE.md` | `docs/COMPLETE.md` |
| `FOUR_POINTS.md` | `docs/FOUR_POINTS.md` |
| `G1_FULL_SYSTEM.md` | `docs/G1_FULL_SYSTEM.md` |
| `GAUSS_DESCENT.md` | `docs/GAUSS_DESCENT.md` |
| `HILL_NOTE.md` | `docs/HILL_NOTE.md` |
| `KCTP_627.md` | `docs/KCTP_627.md` |
| `LAST_PAIR.md` | `docs/LAST_PAIR.md` |
| `PAPER.md` | `history/docs/PAPER.md` |
| `PERFECT_TRIANGLE.md` | `docs/PERFECT_TRIANGLE.md` |
| `RATIONAL_DISTANCE.md` | `docs/RATIONAL_DISTANCE.md` |
| `REFERENCES.md` | `docs/REFERENCES.md` |
| `SECOND_DESCENT.md` | `docs/SECOND_DESCENT.md` |
| `SECOND_DESCENT_CHAIN.md` | `docs/SECOND_DESCENT_CHAIN.md` |
| `SELMER_SQUARE.md` | `docs/SELMER_SQUARE.md` |
| `SQUARE_SECTION.md` | `docs/SQUARE_SECTION.md` |
| `UNIFORM_RANK.md` | `docs/UNIFORM_RANK.md` |
| `archive/KEPLER71_G1_AUDIT.md` | `history/docs/KEPLER71_G1_AUDIT.md` |
| `audit/SECOND_DESCENT_SHEET.md`, `audit/THEOREM_A_SHEET.md` | `docs/audit/SECOND_DESCENT_SHEET.md`, `docs/audit/THEOREM_A_SHEET.md` |

Not moved in run 17 (in 0.9.0 `OUTPUTS.md` went to `docs/OUTPUTS.md`, and `experiments/`, `scripts/` were regrouped: `history/MOVED_IN_0.9.0.md`): `docs/OUTPUTS.md`, `REPRODUCE.md`, `LEDGER.md`, `docs/NOVELTY.md`,
`CHANGES.md`, every Lean file, `scripts/`, `experiments/` (no folder moved or renamed: programs there build paths from
their depth), `reviews/`.

**Folder names** (since release 0.9.0) say what a folder holds; the id of the session or agent that made it
(`r12a`, `conductor-t11`, roadmap letters, `l<N>-`, `x<N>_`, `ms`, `referee_<id>`) is in the folder's `README.md` and in
the table of `history/MOVED_IN_0.9.0.md`.

## 14. The folders of `experiments/` (release 0.9.0)

Every topic folder and every folder inside one (the README of each topic folder gives each folder's tier and its name
until 0.8.5; sections 2–10 above give the documents and the results by topic).

| Topic folder | What | Folders |
|---|---|---|
| [`census/`](../experiments/census/README.md) | the work behind the census `m ≤ 1000` (second programs, the nine ratios open in 0.7.0, the exchange symmetry) | `ea_dm/`, `exchange_symmetry/`, `five_class_local_step/`, `last_pair_ranks/`, `local_step_exhaustion/`, `nine_ratios_routes/`, `nine_ratios_sheets/`, `nine_ratios_specs/`, `plain_descent_routes/`, `ratio_627_364_over_qi/`, `ratio_627_364_two_coverings/`, `second_programs/`, `theta4_440_279/`, `theta4_719_161/`, `two_descent_triage/` |
| [`census_extended/`](../experiments/census_extended/README.md) | `m > 1000`, not counted: the scans to 11000 and beyond, the extended table, the three roadmaps | `census_1000_3000/`, `census_3000_11000/`, `designed_survivor_hunt/`, `extended_table/`, `fisher_pairings_rank_one_rows/`, `phantoms_and_survivor_hunt/`, `stress_test_and_degenerate_types/`, `theta3_18313_120/` |
| [`local_laws_and_pairings/`](../experiments/local_laws_and_pairings/README.md) | the Cassels–Tate pairing notes and explorations, the pairing conjecture, LL-2/LL-5, the `τ±` sieve and atlas | `explore3/`, `explore4/`, `explore5/`, `explore_rev/`, `family_theorem/`, `fisher2017_check/`, `five_form_pairing/`, `good_prime_mechanism/`, `good_prime_removals_and_pairing/`, `local_law_2_5/`, `note2/`, `note4/`, `pairing_conjecture/`, `pairing_conjecture_strong_form/`, `pairing_formula/`, `smallest_killing_prime/`, `tau_els_sieve/`, `tau_failure_atlas/`, `weak_form_tau/` |
| [`exceptional_locus/`](../experiments/exceptional_locus/README.md) | the exceptional locus of the second descent, the square-type family, the surfaces `X5`, `X_exc` | `exceptional_family/`, `exceptional_family_search/`, `exceptional_rank/`, `surface_w/` (0.9.2), `xexc_curves/`, `xexc_geometry/`, `xexc_prior_art/` |
| [`curves_on_the_surface/`](../experiments/curves_on_the_surface/README.md) | rounds 16 and 17, genus 1 (G1-B, the G1E classification), genus 2 | `genus1_bound/`, `genus1_classification/`, `genus2/`, `round16_moonshot/`, `round17/` |
| [`fibre_arithmetic_and_selmer/`](../experiments/fibre_arithmetic_and_selmer/README.md) | the Selmer sessions on `E_08`, the moonshot arithmetic, the genus-3 quotient, the forced Cassels–Tate class (0.9.1) | `forced_class/`, `genus3_fibre_jacobian/`, `moonshot_arithmetic/`, `selmer_e08/` |
| [`centre_primes/`](../experiments/centre_primes/README.md) | nine squares: the primes of the centre root | `nine_three_primes/`, `nine_three_primes_squarefree/`, `nine_two_primes/`, `nine_two_primes_all/`, `nine_two_primes_check/`, `sunit_r1/`, `sunit_theorem/` |
| [`seven_squares/`](../experiments/seven_squares/README.md) | seven squares (the hourglass) | `few_centre_primes_search/`, `fixed_cofactor_sweeps_extended/`, `hourglass_fixed_cofactor/`, `hourglass_fixed_cofactor_check/`, `hourglass_fixed_prime_power/`, `hourglass_four_forms/`, `hourglass_long_shots/`, `review_fixes_rounds_12_13/`, `seven_cone_crosscheck/`, `seven_cone_curves/`, `seven_cone_diagonal/`, `seven_cone_residual/`, `seven_cone_symmetric/`, `seven_cyclotomic/`, `seven_goal_baker/`, `seven_goal_cones/`, `seven_goal_eliminations/`, `seven_goal_modular/`, `seven_goal_residual/`, `seven_two_primes/`, `side_chabauty/`, `sunit_r2/`, `two_prime_supports/` |
| [`cuboid_and_related/`](../experiments/cuboid_and_related/README.md) | the perfect triangle, rational distance, the note on Hill's preprint | `hill_preprint/`, `perfect_triangle/`, `rational_distance/` |
| (`archive/`, until 0.9.1) | records: the session summaries; since 0.9.1 [history/sessions/](../history/sessions/README.md) (section 15) | `research_session_rounds/`, `session_summaries/` |

## 15. Moved in release 0.9.1

Release 0.9.1 (POL) moved 28 files, none of them cited by the papers in `papers/` (`papers/CITED_FILES.tsv`): records
of earlier states to `history/`, and two reference documents from the root to `docs/`. Every file, old → new:
`history/MOVED_IN_0.9.1.tsv` (read by `scripts/checks/check_links.py` to resolve the links of records); the map, the
tool and every line it edited: `history/restructure_0_9_1/`.

| Old path | New path | Why |
|---|---|---|
| `NOVELTY.md` | `docs/NOVELTY.md` | prior art per result: reference, not a front document |
| `MAP.md` | `docs/MAP.md` | this map: reference, not a front document |
| `experiments/archive/` | `history/sessions/` | records of the AI sessions (round notes 6–14, the 26 November summary) |
| `docs/archive/` | `history/docs/` | superseded documents (the README until run 17, the 0.5.0 note, RECONCILE_0.8.5, the 0.8.5 CI jobs, a prior-art log, the Kepler71 audit) |
| `docs/BEYOND_THE_WALL.md` | `history/docs/BEYOND_THE_WALL.md` | a snapshot of release 0.8.5 |
| `docs/MOVED_IN_0.9.0.md` | `history/MOVED_IN_0.9.0.md` | the 0.9.0 redirect table, next to 0.9.1's |
| `scripts/tools/restructure_0_9_0/` | `history/restructure_0_9_0/` | the 0.9.0 "nothing lost" tools, records of that work |
| `experiments/README.md` (its run log) | `history/research_log_to_0.9.1.md` | the sections from "What is here" to the end, verbatim; `experiments/README.md` stays, as the topic index |

Not moved, though the 1.0.0 plan (`next/p100/POLISH_PLAN.md`, outside the repository) proposed it: `experiments/` →
`research/` (the papers cite 616 files under `experiments/curves_on_the_surface/`), the five folders whose names state
a tier, and the three notes on neighbouring problems (`docs/PERFECT_TRIANGLE.md`, `docs/RATIONAL_DISTANCE.md`,
`docs/HILL_NOTE.md`).

## 16. Release 0.9.2: the surface W

Release 0.9.2 (R092) moved no file of the repository: it split the surface W of a candidate first called 0.10.0
(never released) into the programs that rerun the six LEDGER rows, `experiments/exceptional_locus/surface_w/`, and the
research record, `history/surface_w_2026-12-08/`. Every file of that candidate's folder and its place:
`history/MOVED_IN_0.9.2.tsv` (read by `scripts/checks/check_links.py`, like the 0.9.1 table); the split's tools and every
line it edited in the candidate's files: `history/restructure_0_9_2/`.
