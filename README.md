# Magic square of squares: what is proved in Lean, what is computed, what is open

[![CI](https://github.com/drew2apps/magic-square-of-squares-lean/actions/workflows/ci.yml/badge.svg)](https://github.com/drew2apps/magic-square-of-squares-lean/actions/workflows/ci.yml) [![DOI](https://zenodo.org/badge/1466891268.svg)](https://doi.org/10.5281/zenodo.24435351)

Is there a 3×3 magic square whose nine entries are distinct perfect squares? The question is open (it is
`MagicSquares.exists_magic_square_squares` in [formal-conjectures](https://github.com/google-deepmind/formal-conjectures)),
and **it is not solved here**.

**Written by AI models, read by no person.** Everything in this repository (the Lean code, the written proofs, the
programs, the reviews and this page) was written by AI models (Claude, made by Anthropic), directed by the
repository's owner, Drew (`drew2apps`). No person has read any of it. The reviews in `reviews/` are by separate AI
agents. What the Lean kernel checks does not depend on this; everything else does, and [LEDGER.md](LEDGER.md) says
which is which. Last release: 0.8.5 (4 December 2026; Zenodo DOI above); it contains runs 13 to 25 (rows so
marked came after release 0.7.0; rows marked 0.8.1 are new in 0.8.1, rows marked 0.8.2 in 0.8.2, rows marked 0.8.3
in 0.8.3). Release 0.8.5 adds, not counted, the classification of the curves of genus ≤ 1 on the
resolved surface (G1E, below; tier C after a second separate review) with its hardening and independent checks, and the research of 1–4 December 2026
(moonshots, Selmer sessions, genus 2 in progress; tier D), each result labelled already in the repository / extends / new /
withdrawn; a results index with a search script ([docs/RESULTS_INDEX.md](docs/RESULTS_INDEX.md),
`scripts/find_result.py`); no census count, Lean file or tier of a closure changes; after a final outside review of `081e699` it also holds
REV25-A's independent programs (`experiments/genus1_classification/independent/`), tier C for G1E is confirmed by the
owner, and the research is left open ([docs/BEYOND_THE_WALL.md](docs/BEYOND_THE_WALL.md)). Release 0.8.4 added no
mathematics: a build of the Lean closures of the census and of the capstone with no cache but Mathlib's, and a script
that repeats it from source ([docs/VERIFIED_BUILD.md](docs/VERIFIED_BUILD.md)) ([CHANGES.md](CHANGES.md)).

## Proved in Lean (tier A)

Checked by the Lean kernel, axioms `propext`, `Classical.choice`, `Quot.sound` only, no `sorry`, no `native_decide`.
Main library `MagicSquareOfSquares/` (Lean v4.33.1, Mathlib); `lean_rank/` is a second project (Lean v4.36.0, Mathlib,
M. Stoll's `EllipticCurves`, whose Mordell–Weil theorem it uses). The kernel checks proofs, not that a statement says
what is meant: the statements are short; no person has read them. Notation: roots `a b c / d e f / g h i`, centre
`e`, edge ratio `m : n = |b + d| : |h + f|` in lowest terms; the census rows assume `b ≠ d`, `h + f ≠ 0` (both hold when the
nine entries are distinct).

| Statement | Lean | File | Since |
|---|---|---|---|
| **Start here.** The definition written out (`isMSS_iff`); the nine exclusions of the second-descent chains under one name each (`no_mss_ratio_195_28`, …); the census reduced in Lean to 192 pairs: if a magic square of nine distinct squares has edge ratio `\|b + d\| : \|h + f\| = m : n` (lowest terms, either order, `n < m ≤ 1000`), then `(m, n)` is one of the 192 census pairs that only computation closes (`census_capstone`, `computationOnly192`) | `census_capstone`, `isMSS_iff`, `no_mss_ratio_m_n` | `lean_rank/LeanRank/Headline` (read first), `HeadlineCensus` | 0.8.1 |
| The nine necessary conditions of the Wikipedia list (entries odd, `≡ 1 (mod 24)`, …); Robertson's three reformulations; the published examples | `IsMSS.odd`, …, `openStatement_iff_three_progressions` | `Basic`, `Primes`, `Residues`, `Statement`, `Progressions`, `Examples`, … | 0.5.0 |
| `m : n` avoids 484 residue classes at 34 primes; for `m ≤ 1000` it is one of 425 pairs; if the entries are distinct, an edge root exceeds 500 in absolute value | `IsMSS.ratio_ne_of_le_1000`, `IsMSS.edge_root_gt_500` | `G1Census1000`, `G1Size` | 0.5.0 |
| 119 of the 425 pairs (those with `m² + n²` neither a square nor twice a square) are excluded by the cover descent; so for every ratio with `m ≤ 1000`, `m² + n²` is a square or twice a square (signed ratio `(b + d) : (h + f)`, assuming `b ≠ d`, `h + f ≠ 0`; the census form, both orders: `HeadlineCensus.no_mss_coverDescent`) | `IsMSS.ratio_ne_of_coverDescent`, `IsMSS.ratio_norm_sq_or_two_sq_of_le_1000` | `CoverDescent`, `CoverDescentTable` | 0.6.0 |
| The class of a solution, for every ratio, and its local form at odd primes, up to `ℤ_p` | `exists_class_struct`, `class_iff`, `exists_padic_point_of_table` | `CoverDescent`, `ClassLocal`, `ClassPadic` | 0.6.0 |
| The two elliptic quotients `E⁺`, `E⁻` of `y² = F0·F8·GL` have rank ≥ 1 for all rational `m, n` with `mn(m² − n²) ≠ 0`, and rank ≥ 2 when moreover `m² + n²` is twice a square | `theorem1_all`, `theorem2_all` | `lean_rank/LeanRank/UniformRankAll` | 0.6.0 |
| No magic square of nine distinct squares has signed edge ratio `(b + d) : (h + f)` equal to 4:3, 7:1, 12:5, 24:7, 17:7 or 31:17 (the census form, both orders: `Headline.no_mss_censusClosure`) | `no_mss_census` | `lean_rank/LeanRank/CensusClosureMSS` | 0.6.0 |
| Brunori's statement (formal-conjectures issue #8274, not proved) implies that the formal-conjectures statement is false | `not_openStatement_of_brunori` | `Brunori` | run 13 |
| The centre root of a 3×3 magic square of nine distinct squares has three distinct prime factors `≡ 1 (mod 4)` (claimed earlier, with another proof, in github.com/uwe-schwarz/magic-squares-of-squares) | `centre_three_split` | `NineTwoPrimesFinal` | run 15 |
| Seven distinct squares `c², c² ± a, c² ± b, c² ± (a + b)`: `c` is not `m·p^k·q^l` with `p ≠ q` primes `≡ 1 (mod 4)`, no prime `≡ 1 (mod 4)` dividing `m`, and `k + l ≤ 5` | `seven_hg5` | `SevenTwoPrimesP3Q2` | run 16 |
| Local laws (coprime `m, n`): the tuple `τ⁺ = (2,1,1,7)` passes the exact local test over `ℤ_2` iff `4 ∣ m`, over `ℤ_5` iff `25 ∣ m² + n²`; `τ⁺` and `τ⁻ = (2,1,14,2)` pass together at every prime (LL-2, LL-5, LL-S) | `passes_two_iff`, `passes_five_iff`, `passes_tau_iff` | `LocalLawTwo`, `LocalLawFive`, `LocalLaw` | run 16 |
| No 3×3 magic square of nine distinct squares has edge ratio 195:28 or 223:167 (the second-descent chain, end to end, no hypotheses; stated for the signed `(b + d) : (h + f)`, and since run 17 also for the census's `\|b + d\| : \|h + f\|` in both orders) | `no_mss_195_28`, `no_mss_223_167`; `no_mss_195_28_census`, `no_mss_223_167_census` | `lean_rank/LeanRank/NoMSS195Final`; `NoMSS195Census` | run 16; run 17 |
| The local step of that chain with five classes (the class of `u + iv` as well): a checker with its soundness proof, and its certificates at 719:161, 991:263 and 809:409 | `cls_of_entryCls5`; `class5_719_161`, `class5_991_263`, `class5_809_409` | `CensusLocalStep5`; `CensusLocalStep5At719`, `CensusLocalStep5At991`, `CensusLocalStep5At809` | run 17 |
| No 3×3 magic square of nine distinct squares has edge ratio 991:263 or 627:364 (the chain with the case split `t = 0` / `t = ∞`, end to end, no hypotheses; for the census's `\|b + d\| : \|h + f\|` in both orders) | `no_mss_991_263_abs`, `no_mss_991_263_abs_rev`, `no_mss_627_364_abs`, `no_mss_627_364_abs_rev` (signed: `no_mss_991_263`, `no_mss_627_364`) | `lean_rank/LeanRank/NoMSS991Census`; `NoMSS991Final` | run 17 |
| The same for 719:161 and 440:279 | `no_mss_719_161_abs`, `no_mss_719_161_abs_rev`, `no_mss_440_279_abs`, `no_mss_440_279_abs_rev` (signed: `no_mss_719_161`, `no_mss_440_279`) | `lean_rank/LeanRank/NoMSS719Census`; `NoMSS719` | run 17 |
| Rank 0 of two elliptic curves by a full 2-descent, over `ℚ × ℚ(i)` for `y² = x³ + 2289517201409088004x² + 1384466520307932706250913766056326404x` (861:620) and over `ℚ × ℚ(√2)` for `y² = x³ + 3729952748x² + 286616173619549764x` (809:409); their rational points are finite | `finrank_E861`, `finite_E861`; `finrank_E809`, `finite_E809` | `lean_rank/LeanRank/Descent861`, `GaussDescent`; `Descent809`, `Sqrt2Descent` | run 17 |
| No 3×3 magic square of nine distinct squares has edge ratio 861:620 (the second-descent chain, end to end, no hypotheses; for the census's `\|b + d\| : \|h + f\|` in both orders) | `no_mss_861_620_abs`, `no_mss_861_620_abs_rev` (signed: `no_mss_861_620`) | `lean_rank/LeanRank/NoMSS861Final`; `NoMSS861Census`, `NoMSS861` | run 17 |
| The same for 809:409 and 609:200 (the chain with the case split, end to end, no hypotheses) | `no_mss_809_409_abs`, `no_mss_809_409_abs_rev`, `no_mss_609_200_abs`, `no_mss_609_200_abs_rev` (signed: `no_mss_809_409`, `no_mss_609_200`) | `lean_rank/LeanRank/NoMSS809Closed`; `NoMSS809Final`, `NoMSS809` | run 17 |
| No 3×3 magic square of nine distinct squares has one of 144 listed edge ratios: 125 census pairs closed in tier B by an elliptic curve of rank 0 (99 of them had no Lean proof before; the other 26 are in the cover-descent table above) and 19 partners with `m > 1000`; for the census's `\|b + d\| : \|h + f\|` in both orders | `no_mss_rows_census` (signed: `CensusRows.no_mss_rows`) | `lean_rank/LeanRank/CensusRowsCensus`; `CensusRows`, `CensusRowsB1`–`B9`, `RankZeroRows`, `RankZeroNode`, `CensusTorsion` | run 17 |
| A general checker for rank 0 by a full 2-descent over `ℚ × ℚ(√D)` (any square-free `D ≠ 1`): a certificate that the kernel accepts (`c.check = true`), with every number of its list `c.primes` prime, gives `rank E(ℚ) = 0` for `y² = x(x² + ax + b)`, `a² − 4b = f²D`; K8's two descents re-derived through it (definitionally equal statements) and eight demonstrations; no census closure moves (0 of the 78 rank-0 computation-only closures can be closed by a 2-descent on the curves checked) | `QuadCert.finrank_eq_zero_of_cert` | `lean_rank/LeanRank/QuadCert`, `QuadDescent`, `QuadCert861`, `QuadCert809`, … | 0.8.2 |
| Some of the algebra and finite computations of the proof of Theorem M3-12 (below): identities, the solutions of Lemma 5.2, the smoothness statements of Lemma 5.4, the dual conics `Γ±`, Lemma 2.1, and, row by row in Table 1, the parity supports, `b`, the dimension `r + 1` of the span of 1 and the parity vectors over `F₂`, and the values of the genus and component formulas (numbering of the paper posted on aiXiv as aiXiv:2612.00004v1, <https://aixiv.online/abs/2612.00004>, not peer reviewed, not in this release; exactly as `LEDGER.md` lists them); the geometry is not formalised, so M3-12 stays tier C | 127 theorems (`table1_ranks`, `kappa_first_integral`, …) | `lean_rank/LeanRank/M3Identities`, `M3Finite`, `M3Rank` | 0.8.2 |
| More of the algebra of that proof, a second pass (REFK14's wording, exactly as `LEDGER.md` lists it in the row "The second Lean check of M3-12's algebra"): Lucas' form of every magic square over a commutative ring; the six quadrics at the level of points; the eight forms `1 + ia + jb` prime and pairwise non-associated, no product of a non-empty set of them a constant times a square (characteristic 0); on each cell line, in a chart `ℓ_c′ = 1` with `w² = ℓ_c/ℓ_c′`, the identity giving the `w`-orders of the coefficients of formula (2) (the orders that Computation 4.1(1) states for another chart); at each triple point, at the point `X(t, s)` of the chart (R1), `t`-orders exactly `[0,1,2,3,4]` and Appendix B's coefficients (the paper's cross-check); the algebra of a derivation proof of Proposition 5.5 (not the printed one); for every row of Table 1, `r` as a dimension and the kernel count `2^{8−r}`; not formalised: the charts, uniformisers and units in which these identities are read, Lemma 3.2's criterion, Lemma 3.5, the field theory of Proposition 5.5 (and its "genus 1"), Kummer theory, Riemann–Hurwitz, the deductions, so M3-12 stays tier C | 155 theorems (`isMagic_iff`, `lpoly_prime`, `no_square`, `web_derivation`, `table1_r`, …) | `lean_rank/LeanRank/M3K14Up`, `M3K14R1`, `M3K14Web`, `M3K14Misc`, `M3K14Kummer`, `M3K14Square` | 0.8.3 |

The Lean of run 16 has been built and audited, and reviewed as Lean in run 17 by R17L, a separate AI agent ([reviews/review_r17l.md](reviews/review_r17l.md): every counted theorem holds; the gaps were wording, fixed in run 17); no person has read it.
The Lean of run 17 was reviewed as Lean by separate AI agents: the chains at 991:263, 627:364, 719:161 and 440:279, and those at 861:620 and 809:409, 609:200 with the rank 0 of their curve as a hypothesis, by R17M ([reviews/review_r17m.md](reviews/review_r17m.md)); the two full 2-descents that discharge that hypothesis by R17N ([reviews/review_r17n.md](reviews/review_r17n.md)); the 125 census closures by R17O ([reviews/review_r17o.md](reviews/review_r17o.md)). Every counted theorem holds with no hypothesis; the gaps were wording, fixed in run 17; no person has read it.
The Lean of 0.8.2 was reviewed by separate AI agents: the general checker `QuadCert` by REFK12 ([reviews/review_refk12.md](reviews/review_refk12.md): holds; the triage's wording fixed), the M3-12 modules against the paper by REFK13 ([reviews/review_refk13.md](reviews/review_refk13.md): all 127 statements true; only its rewritten wording may be used for what they check, `LEDGER.md` row "The Lean check of M3-12's algebra"); no person has read it.
The Lean of 0.8.3 (K14's second pass on M3-12) was reviewed by REFK14, a separate AI agent ([reviews/review_refk14.md](reviews/review_refk14.md): all 155 statements hold; its 16 forged claims and its controls, among them a field control for `web_derivation` on ℚ(X), are run by CI; only its wording may be used for what they check, `LEDGER.md` row "The second Lean check of M3-12's algebra"); no person has read it.
Prior art for each row, and what is this repository's part: [NOVELTY.md](NOVELTY.md); nothing is claimed as new.

**Tier C (a written proof with exact computations, not in Lean; run 17, from research round 16):** the curves of geometric genus 0 on the resolution of the surface of 3×3 magic squares of squares are exactly the 256 exceptional curves and the 128 conics of the locus with three distinct entries (Theorem M3-12), so there is no non-constant rational family of magic squares of nine distinct squares over `ℂ` (that is, no non-constant rational map `ℙ¹ → V`; families are taken up to a common factor); checked by two AI agents with sympy, PARI and Magma, read by no person ([LEDGER.md](LEDGER.md), section "Round 16"; [experiments/research-pairing/round16_moonshot/](experiments/research-pairing/round16_moonshot/README.md); [reviews/review_m3v.md](reviews/review_m3v.md)). It does not decide whether such a square exists (a square could lie on a curve of genus 1 or outside every curve), and it changes no count. Since 0.8.2 some of its algebra and finite computations are also kernel-checked in Lean (the table above; the geometry is not); the M3-12 paper is posted on aiXiv as aiXiv:2612.00004, <https://aixiv.online/abs/2612.00004> (not peer reviewed; not in this release). Research round 17 (0.8.2; tier D; [experiments/research-pairing/round17/](experiments/research-pairing/round17/README.md), `LEDGER.md` section "Round 17") found regular symmetric differentials of degree 20 and 24 on the resolution `Ṽ` of the surface and, computed modulo primes on random lines, evidence, not a proof, that the 16 known curves of genus 1 are the only ones (since 0.8.5 a written proof at tier C, G1E, below).

**Tier D (run 20, release 0.8.3): curves of genus 1 on `Ṽ`** (G1-Z, G1-B and C1: D (AI-written proof resting on quoted theorems); the low degrees and the 16 curves: D (computed / experimental); the two kinds of tier D: `LEDGER.md`, "Tiers") ([experiments/genus1_bound/](experiments/genus1_bound/README.md); `LEDGER.md` section "Genus 1 (run 20)"; reviews [reviews/review_refg1b.md](reviews/review_refg1b.md), [reviews/review_ref20a.md](reviews/review_ref20a.md)): **given Miyaoka's Remark G** (Publ. RIMS 44 (2008), read only through page readers, by no person), every irreducible curve of geometric genus 1 on `Ṽ` lies over a plane curve of degree at most 152 (G1-B); none lies over a plane curve of degree 4 or 5 (Magma externally trusted); the 16 known curves of genus 1 (over the centre line) are defined over ℚ(i), not over ℚ, and have exactly 8 points over ℚ(i) each, all of them nodes (Auel–Singer's Remark 3.5 is earlier); and a conditional statement, C1, not new in substance (Stoll–Testa §7 for cuboids; Kepler71's note of 14 September 2026, §6, for this surface): Bombieri–Lang for `Ṽ` and the hypothesis that the 16 are the only curves of genus 1 would give only finitely many 3×3 magic squares of nine distinct squares up to scaling. Since release 0.8.5 that hypothesis is Theorem G1E (tier C, next paragraph); nothing here is counted.

**Tier C (release 0.8.5): the curves of genus ≤ 1 on `Ṽ` classified, G1E** (C: a written proof with exact computations, read by no person; [experiments/genus1_classification/](experiments/genus1_classification/README.md); `LEDGER.md` section "Genus 1, the classification"; reviews [reviews/review_refg1e.md](reviews/review_refg1e.md): holds with gaps given P1 (the regularity of the nine tensors), its gaps fixed in `G1E.md` §14; [reviews/review_rev25a.md](reviews/review_rev25a.md) (REV25-A): holds, the regularity reviewed and recomputed): over an algebraically closed field of characteristic 0, every curve of geometric genus ≤ 1 on `Ṽ` maps to a point or to one of 13 special lines of the plane, so the 16 curves over the centre line are the only curves of genus 1, and the 256 exceptional curves and the 128 conics the only rational ones. The proof uses no degree bound: nine regular symmetric 24-differentials of research round 17 put the tangent lift of such a curve in a rank locus, and an exact certificate over the generic line of a pencil (Newton-polygon lower bounds at 544 specialisations against one gcd modulo a prime, used only as an upper bound; both sides 27184) shows that the rank locus lies over the special lines. Its one cited step was re-derived and re-implemented by a second agent (H1), and the per-line certificate was run on 1977 lines and re-implemented independently by the long-running session. Consequences, tier C (given Faltings' theorem; C1 conditional on Bombieri–Lang): no curve on `Ṽ` carries infinitely many 3×3 magic squares of nine distinct rational squares up to scaling (with Faltings' theorem and M3-12), and C1 needs only Bombieri–Lang: Bombieri–Lang for `Ṽ` would give finitely many such squares up to scaling. Prior art: the 16 curves and the 128 conics are Auel–Singer's (arXiv:2609.09351, Props. 3.3, 3.1), who do not classify the curves and state no conditional theorem; Bruin–Thomas–Várilly-Alvarado (Algebra Number Theory 16 (2022), Thm 1.5) proved that there are only finitely many such curves, without a list; the method is of the family of Bogomolov, Vojta, García-Fritz and Bruin–Thomas–Várilly-Alvarado; a classification was not found in the sources searched. It does not decide whether a magic square of nine distinct squares exists, and it changes no count.

## The census of edge ratios `m ≤ 1000` (tier B, and nine ratios counted on tier-A rows)

**425 listed, 425 closed, 0 open.** Nine of the closures are the Lean theorems above, end to end with no hypotheses;
the census counts them by its counting rule ([docs/DECISIONS.md](docs/DECISIONS.md): a ratio excluded by a
kernel-checked theorem with no hypotheses, passed by a separate review, counts as closed; the owner adopted the rule
on 29 and 30 November 2026 for (195,28), (223,167), then (991,263), (627,364), (719,161), (440,279), then (861,620),
(609,200), (809,409)). Counting only the census's computer-algebra methods gives 416 closed and 9 open, as in
release 0.7.0 (422 and 3, 418 and 7 at the intermediate steps). Of the 425:
268 by an elliptic curve of rank 0; 122 + 18 by Demjanenko–Manin; 6 by four points on a curve of rank 2 or 3; 2 by
Magma's two-cover descent; 9 in Lean, end to end. 233 of the 425 have a Lean proof; 192 rest on PARI, Sage and Magma
and on derivations read by no person (`LEDGER.md`, tier B); since 0.8.2 the closing curve of each of the 192 is in
`scripts/g1_full/closing_curves_192.tsv` (every model rebuilt from `(m, n)` by CI; which of `global.py`'s curves
closes each of the 60 rank-0 rows is PARI's, class B in `OUTPUTS.md`) and each has a second program for its rank step
([experiments/census_second_program/](experiments/census_second_program/README.md); review refh18), which changes no
count and no tier. No ratio of the census is open. Every pair, with its method,
files, Lean theorem and the tier of its closure, is a row of [docs/CENSUS_TABLE.md](docs/CENSUS_TABLE.md), generated from the
repository's data by `scripts/census_table.py` and compared by CI; each of the nine Lean closures has a one-page packet in
[docs/reading/](docs/reading/README.md).

## Not proved here

- That a 3×3 magic square of distinct squares exists, or that none does.
- The census without computer algebra: 192 of its 425 closures rest on PARI, Sage and Magma and on derivations read
  by no person (tier B; for 8 of them PARI's upper rank bound is 3 and the bound 1 rests on Magma and on Fisher's
  `Θ₄`, tier C, only: (72,65), (137,7), (760,39), (799,721), (920,129), (945,248), (631,71), (351,280); three of them, (72,65), (137,7), (920,129), are also closed by the four-point argument with PARI's bound 3 (`scripts/g1_full/dm4_log.jsonl`; the separate, weaker tier they were in before 25 November 2026)); the other 233 have Lean proofs, which no person has read either.
- Seven squares with a centre root `m·p^k·q^l` for general exponents: open; for `k, l ≤ 6`, 28 supports are left
  (tier D, conditional; `LEDGER.md`, tier D).
- Anything beyond `m ≤ 1000` in the census: the scans of `experiments/` are tier D, not counted (since 0.8.2 most rank steps of the extended table `1000 < m ≤ 11000` (degenerate types to 14000) have a second program, Magma's descents (rank 0 on 3,212 of 3,234 curves; rank 1 with saturation at primes ≤ 2000 on 176 of 182; tier D), in [experiments/census-extended/](experiments/census-extended/README.md)).

## Where to look

[MAP.md](MAP.md) (every file and folder, by topic, and where each moved document is now) ·
[LEDGER.md](LEDGER.md) (the tier of every claim and what it rests on) · [NOVELTY.md](NOVELTY.md) (prior art) ·
[docs/RESULTS_INDEX.md](docs/RESULTS_INDEX.md) (every result under all its names; search it with `python3 scripts/find_result.py "<terms>"` before deriving anything) ·
[docs/BEYOND_THE_WALL.md](docs/BEYOND_THE_WALL.md) (where the project is stuck and what a new attempt would need) ·
[docs/reading/](docs/reading/README.md) (cover pages for a person asked to check one result) ·
[docs/OVERVIEW.md](docs/OVERVIEW.md) (the long README until run 17: every statement with its source, the file table,
the history) · [reviews/](reviews/README.md) (the AI reviews) · [REPRODUCE.md](REPRODUCE.md) and
[OUTPUTS.md](OUTPUTS.md) (rerun and check a copy) · [CHANGES.md](CHANGES.md) (history) ·
[docs/REFERENCES.md](docs/REFERENCES.md) (the literature).

## Check it

    python3 scripts/verify_manifest.py         # this copy is the committed one: MANIFEST OK
    lake exe cache get && lake build           # every proof of the main library (Lean v4.33.1)
    lake env lean scripts/Audit.lean           # the axioms of every theorem: AUDIT OK
    (cd lean_rank && lake exe cache get && lake build)   # the second project (Lean v4.36.0, ~13 GB RAM; REPRODUCE.md §4a); CI checks its #print axioms lines
    python3 -I -B scripts/check_counts.py      # the counts stated in the text, against their sources

The statements are what a reader should check first: if one does not say what its row says, please open an issue.

## Cite, licence

`CITATION.cff`; Zenodo [10.5281/zenodo.24435351](https://doi.org/10.5281/zenodo.24435351). Licence: Apache 2.0 (`LICENSE`).
