# Magic square of squares: what is proved in Lean, what is computed, what is open

[![CI](https://github.com/drew2apps/magic-square-of-squares-lean/actions/workflows/ci.yml/badge.svg)](https://github.com/drew2apps/magic-square-of-squares-lean/actions/workflows/ci.yml) [![DOI](https://zenodo.org/badge/1466891268.svg)](https://doi.org/10.5281/zenodo.24435351)

Is there a 3×3 magic square whose nine entries are distinct perfect squares? Nobody knows: the question is open (it is
`MagicSquares.exists_magic_square_squares` in [formal-conjectures](https://github.com/google-deepmind/formal-conjectures)),
and **it is not solved here**. This repository proves and computes partial results, and labels each one by how far
it can be trusted.

**What is established**

- **No edge ratio up to 1000.** Write the square's roots as `a b c / d e f / g h i` and its edge ratio as
  `m : n = |b + d| : |h + f|` in lowest terms. Congruences leave 425 ratios with `m ≤ 1000`, and all 425 are
  excluded (no magic square of nine distinct squares has one of them): 233 by proofs checked by the Lean kernel
  (tier A), 192 by computer algebra (tier B).
- **The curves of genus ≤ 1 on the surface are classified** (Theorem G1E, tier C). The magic squares of squares form
  a surface with 256 singular points; on its resolution the only curves of geometric genus 0 or 1 are the 256
  exceptional curves over those points, 128 conics and 16 curves of genus 1. So, with Faltings' theorem, no curve on the surface
  carries infinitely many magic squares of nine distinct squares up to scaling.
- **The problem itself stays open.** None of this shows that such a square exists, or that none does.

Tiers ([LEDGER.md](LEDGER.md), "Tiers"): **A** checked by the Lean kernel; **B** a census closure by computer algebra, with quoted theorems (some derivations not yet separately reviewed);
**C** a written proof with exact computations, checked by separate AI reviews; **D** computed or experimental, or a written proof resting on a theorem quoted from elsewhere; **E** quoted from
others' work; **W** withdrawn. When two
documents disagree, the order of authority is: LEDGER.md, then docs/RESULTS_INDEX.md, then the topic documents, then
run notes and reviews.

**How this was made.** The project is led by Drew (`drew2apps`), who set its direction, researched the literature,
reviewed the results and discussed them with others. The Lean code, the written proofs, the programs and these
documents were written with Claude, Anthropic's AI model. Each result says what has checked it: the Lean kernel
(tier A), computer algebra (tier B), or separate AI reviews of a written proof (tier C). The written proofs have not
yet been through independent peer review. [LEDGER.md](LEDGER.md) gives the details for every result.

## Check it

    bash scripts/checks/quick.sh                # under a minute, Python 3 only: files, counts, tiers, links, theorem lists
    lake exe cache get && lake build            # about 20 minutes: every proof of the main library (Lean v4.33.1)
    lake env lean scripts/checks/Audit.lean     # a few minutes: the axioms of every theorem; ends with AUDIT OK

Lean comes from elan (<https://github.com/leanprover/elan>); `lake` then installs the version named in `lean-toolchain`.
`lake exe cache get` downloads Mathlib's compiled files (several GB), and the main library needs about 10 GB of memory
([REPRODUCE.md](REPRODUCE.md), "Lean").

The second Lean project (`lean_rank/`, about 13 GB of memory) and everything CI reruns (about 2–3 hours on GitHub):
[REPRODUCE.md](REPRODUCE.md). The quick check compares the counts on this page with their sources: the census section by `check_counts.py`,
`census_table.py` and `check_readme_numbers.py`, most other counts of the first screen and of the sections below by
`check_readme_numbers.py` (its docstring lists them; the rest, such as 152 or the 8 points over ℚ(i), are traced in `LEDGER.md`), the
theorem count by `lean_theorems.py --check`, the tiers by `check_tiers.py` (against `LEDGER.md`); the numbers inside
the Lean statements (484 classes, 500, `k + l ≤ 5`, …) are those of the theorems named. The statements are what a
reader should check first: if one does not say what its row says, please open an issue.

## Where next

- [MAP.md](MAP.md): every file and folder, by topic.
- [LEDGER.md](LEDGER.md): the tier of every claim, and what it rests on.
- [docs/RESULTS_INDEX.md](docs/RESULTS_INDEX.md): every result under all its names; search it with
  `python3 scripts/tools/find_result.py "<terms>"` before deriving anything.
- [docs/GLOSSARY.md](docs/GLOSSARY.md): the labels used most often here (G1E, M3-12, `F0`, REV25-A, run 17, …), in a line or two; `find_result.py` finds the rest.
- [docs/reading/](docs/reading/README.md): reader packets, a cover page per result for a person asked to check it
  (G1E: [docs/reading/G1E_READER.md](docs/reading/G1E_READER.md)).
- [CONTRIBUTING.md](CONTRIBUTING.md): how to check a census row, add a proof or a computation, and the rules; its
  section "Where to help: open tasks" lists the checks that most need a person.

## Proved in Lean (tier A)

Checked by the Lean kernel, axioms `propext`, `Classical.choice`, `Quot.sound` only, no `sorry`, no `native_decide`:
5148 Lean theorems (`theorem` and `lemma` declarations: 1549 in `MagicSquareOfSquares/`, 3599 in `lean_rank/LeanRank/`).
Main library `MagicSquareOfSquares/` (Lean v4.33.1, Mathlib); `lean_rank/` is a second project (Lean v4.36.0, Mathlib,
M. Stoll's `EllipticCurves`, whose Mordell–Weil theorem it uses). The kernel checks proofs, not that a statement says
what is meant: the statements are short; they have not been independently refereed. Notation: roots `a b c / d e f / g h i`, centre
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
| The centre root of a 3×3 magic square of nine distinct positive squares has three distinct prime factors `≡ 1 (mod 4)` (claimed earlier, with another proof, in github.com/uwe-schwarz/magic-squares-of-squares) | `centre_three_split` | `NineTwoPrimesFinal` | run 15 |
| Seven distinct squares `c², c² ± a, c² ± b, c² ± (a + b)`: `c` is not `m·p^k·q^l` with `p ≠ q` primes `≡ 1 (mod 4)`, no prime `≡ 1 (mod 4)` dividing `m`, and `k + l ≤ 5` | `seven_hg5` | `SevenTwoPrimesP3Q2` | run 16 |
| Local laws (coprime `m, n`): the tuple `τ⁺ = (2,1,1,7)` passes the exact local test over `ℤ_2` iff `4 ∣ m`, over `ℤ_5` iff `25 ∣ m² + n²`; `τ⁺` and `τ⁻ = (2,1,14,2)` pass together at every prime (LL-2, LL-5, LL-S) | `passes_two_iff`, `passes_five_iff`, `passes_tau_iff` | `LocalLawTwo`, `LocalLawFive`, `LocalLaw` | run 16 |
| No 3×3 magic square of nine distinct squares has edge ratio 195:28 or 223:167 (the second-descent chain, end to end, with no hypothesis beyond the magic square and the distinctness of its squares; stated for the signed `(b + d) : (h + f)`, and since run 17 also for the census's `\|b + d\| : \|h + f\|` in both orders) | `no_mss_195_28`, `no_mss_223_167`; `no_mss_195_28_census`, `no_mss_223_167_census` | `lean_rank/LeanRank/NoMSS195Final`; `NoMSS195Census` | run 16; run 17 |
| The local step of that chain with five classes (the class of `u + iv` as well): a checker with its soundness proof, and its certificates at 719:161, 991:263 and 809:409 | `cls_of_entryCls5`; `class5_719_161`, `class5_991_263`, `class5_809_409` | `CensusLocalStep5`; `CensusLocalStep5At719`, `CensusLocalStep5At991`, `CensusLocalStep5At809` | run 17 |
| No 3×3 magic square of nine distinct squares has edge ratio 991:263 or 627:364 (the chain with the case split `t = 0` / `t = ∞`, end to end, with no hypothesis beyond the magic square and the distinctness of its squares; for the census's `\|b + d\| : \|h + f\|` in both orders) | `no_mss_991_263_abs`, `no_mss_991_263_abs_rev`, `no_mss_627_364_abs`, `no_mss_627_364_abs_rev` (signed: `no_mss_991_263`, `no_mss_627_364`) | `lean_rank/LeanRank/NoMSS991Census`; `NoMSS991Final` | run 17 |
| The same for 719:161 and 440:279 | `no_mss_719_161_abs`, `no_mss_719_161_abs_rev`, `no_mss_440_279_abs`, `no_mss_440_279_abs_rev` (signed: `no_mss_719_161`, `no_mss_440_279`) | `lean_rank/LeanRank/NoMSS719Census`; `NoMSS719` | run 17 |
| Rank 0 of two elliptic curves by a full 2-descent, over `ℚ × ℚ(i)` for `y² = x³ + 2289517201409088004x² + 1384466520307932706250913766056326404x` (861:620) and over `ℚ × ℚ(√2)` for `y² = x³ + 3729952748x² + 286616173619549764x` (809:409); their rational points are finite | `finrank_E861`, `finite_E861`; `finrank_E809`, `finite_E809` | `lean_rank/LeanRank/Descent861`, `GaussDescent`; `Descent809`, `Sqrt2Descent` | run 17 |
| No 3×3 magic square of nine distinct squares has edge ratio 861:620 (the second-descent chain, end to end, with no hypothesis beyond the magic square and the distinctness of its squares; for the census's `\|b + d\| : \|h + f\|` in both orders) | `no_mss_861_620_abs`, `no_mss_861_620_abs_rev` (signed: `no_mss_861_620`) | `lean_rank/LeanRank/NoMSS861Final`; `NoMSS861Census`, `NoMSS861` | run 17 |
| The same for 809:409 and 609:200 (the chain with the case split, end to end, with no hypothesis beyond the magic square and the distinctness of its squares) | `no_mss_809_409_abs`, `no_mss_809_409_abs_rev`, `no_mss_609_200_abs`, `no_mss_609_200_abs_rev` (signed: `no_mss_809_409`, `no_mss_609_200`) | `lean_rank/LeanRank/NoMSS809Closed`; `NoMSS809Final`, `NoMSS809` | run 17 |
| No 3×3 magic square of nine distinct squares has one of 144 listed edge ratios: 125 census pairs closed in tier B by an elliptic curve of rank 0 (99 of them had no Lean proof before; the other 26 are in the cover-descent table above) and 19 partners with `m > 1000`; for the census's `\|b + d\| : \|h + f\|` in both orders | `no_mss_rows_census` (signed: `CensusRows.no_mss_rows`) | `lean_rank/LeanRank/CensusRowsCensus`; `CensusRows`, `CensusRowsB1`–`B9`, `RankZeroRows`, `RankZeroNode`, `CensusTorsion` | run 17 |
| A general checker for rank 0 by a full 2-descent over `ℚ × ℚ(√D)` (any square-free `D ≠ 1`): a certificate that the kernel accepts (`c.check = true`), with every number of its list `c.primes` prime, gives `rank E(ℚ) = 0` for `y² = x(x² + ax + b)`, `a² − 4b = f²D`; K8's two descents re-derived through it (definitionally equal statements) and eight demonstrations; no census closure moves (0 of the 78 rank-0 computation-only closures can be closed by a 2-descent on the curves checked) | `QuadCert.finrank_eq_zero_of_cert` | `lean_rank/LeanRank/QuadCert`, `QuadDescent`, `QuadCert861`, `QuadCert809`, … | 0.8.2 |
| Some of the algebra and finite computations of the proof of Theorem M3-12 (below): identities, the solutions of Lemma 5.2, the smoothness statements of Lemma 5.4, the dual conics `Γ±`, Lemma 2.1, and, row by row in Table 1, the parity supports, `b`, the dimension `r + 1` of the span of 1 and the parity vectors over `F₂`, and the values of the genus and component formulas (numbering of the paper posted on aiXiv (aixiv.online, not arXiv) as aiXiv:2612.00004v1, <https://aixiv.online/abs/2612.00004>, not peer reviewed, not in this release; exactly as `LEDGER.md` lists them); the geometry is not formalised, so M3-12 stays tier C | 127 theorems (`table1_ranks`, `kappa_first_integral`, …) | `lean_rank/LeanRank/M3Identities`, `M3Finite`, `M3Rank` | 0.8.2 |
| More of the algebra of that proof, a second pass (in the words of the separate Lean review REFK14, exactly as `LEDGER.md` lists it in the row "The second Lean check of M3-12's algebra"): Lucas' form of every magic square over a commutative ring; the six quadrics at the level of points; the eight forms `1 + ia + jb` prime and pairwise non-associated, no product of a non-empty set of them a constant times a square (characteristic 0); on each cell line, in a chart `ℓ_c′ = 1` with `w² = ℓ_c/ℓ_c′`, the identity giving the `w`-orders of the coefficients of formula (2) (the orders that Computation 4.1(1) states for another chart); at each triple point, at the point `X(t, s)` of the chart (R1), `t`-orders exactly `[0,1,2,3,4]` and Appendix B's coefficients (the paper's cross-check); the algebra of a derivation proof of Proposition 5.5 (not the printed one); for every row of Table 1, `r` as a dimension and the kernel count `2^{8−r}`; not formalised: the charts, uniformisers and units in which these identities are read, Lemma 3.2's criterion, Lemma 3.5, the field theory of Proposition 5.5 (and its "genus 1"), Kummer theory, Riemann–Hurwitz, the deductions, so M3-12 stays tier C | 155 theorems (`isMagic_iff`, `lpoly_prime`, `no_square`, `web_derivation`, `table1_r`, …) | `lean_rank/LeanRank/M3K14Up`, `M3K14R1`, `M3K14Web`, `M3K14Misc`, `M3K14Kummer`, `M3K14Square` | 0.8.3 |

The Lean of runs 16 and 17 and of releases 0.8.2 and 0.8.3 was reviewed as Lean by separate AI agents (their reports are listed in [reviews/README.md](reviews/README.md)): every counted theorem holds with no unproved hypothesis, every M3-12 statement holds, and the gaps found were of wording, since fixed. For the M3-12 rows only the reviews' wording may be used for what the theorems check (`LEDGER.md`, rows "The Lean check of M3-12's algebra" and "The second Lean check of M3-12's algebra"). `LEDGER.md` names the review of every other row.
Prior art for each row, and what is this repository's part: [NOVELTY.md](NOVELTY.md); nothing is claimed as new.

## Written proofs about the surface (tier C), and experiments (tier D)

The 3×3 magic squares of squares form a surface `V ⊂ ℙ⁸` (six quadrics, 256 nodes); `Ṽ` is its resolution. Nothing in
this section is counted in the census, and none of it has been through independent peer review yet.

**G1E: the curves of genus ≤ 1 on `Ṽ` (tier C, release 0.8.5).**
- *Statement.* Over an algebraically closed field of characteristic 0, every curve of geometric genus ≤ 1 on `Ṽ` maps
  to a point or to one of 13 special lines of the plane. So the 16 curves over the centre line are the only curves of
  genus 1, and the 256 exceptional curves and the 128 conics are the only curves of geometric genus 0.
- *Proof.* It uses no degree bound. Nine regular symmetric 24-differentials of research round 17 put the tangent lift
  of such a curve in a rank locus. An exact certificate over the generic line of a pencil shows that the plane image
  of the rank locus contains no curve other than the special lines: Newton-polygon lower bounds at 544
  specialisations against one gcd modulo a prime, used only as an upper bound; both sides are 27184.
- *Checks.* Its one cited step was re-derived and re-implemented by a second agent (H1). The per-line certificate was
  run on 1977 lines and re-implemented independently by another AI session. Reviews:
  [reviews/review_refg1e.md](reviews/review_refg1e.md) (REFG1E: holds with gaps given P1, the regularity of the nine
  tensors; the gaps fixed in `G1E.md` §14) and [reviews/review_rev25a.md](reviews/review_rev25a.md) (REV25-A: holds;
  the regularity reviewed and recomputed). Files:
  [experiments/curves_on_the_surface/genus1_classification/](experiments/curves_on_the_surface/genus1_classification/README.md);
  `LEDGER.md`, section "Genus 1, the classification"; the reader packet
  [docs/reading/G1E_READER.md](docs/reading/G1E_READER.md).
- *Consequences* (tier C). Given Faltings' theorem (and M3-12), no curve on `Ṽ` carries infinitely many 3×3 magic
  squares of nine distinct rational squares up to scaling. C1 (the conditional finiteness statement, last bullet of "Earlier work on genus 1" below) now needs only Bombieri–Lang: Bombieri–Lang for `Ṽ`
  would give finitely many such squares up to scaling (a conditional statement).
- *Prior art.* The 16 curves and the 128 conics are Auel–Singer's (arXiv:2609.09351, Props. 3.3, 3.1); they do not
  classify the curves and state no conditional theorem. Bruin–Thomas–Várilly-Alvarado (Algebra Number Theory 16
  (2022), Thm 1.5) proved that there are only finitely many such curves, without a list. The method is of the family
  of Bogomolov, Vojta, García-Fritz and Bruin–Thomas–Várilly-Alvarado. A classification was not found in the sources
  searched. Bruin–Thomas–Várilly-Alvarado's §7 (read from the arXiv source, v3, on 5 December 2026:
  [BTVA_S7.md](experiments/curves_on_the_surface/genus1_classification/BTVA_S7.md)) proves only finiteness for this
  surface and says the explicit computation is out of reach; Bruin–Ilten–Xu (arXiv:2312.01722, Épijournal de
  Géométrie Algébrique 9 (2025)) do not mention magic squares. MathSciNet and zbMATH were not searched, so a person
  should check before this is called new.
- It does not decide whether a magic square of nine distinct squares exists, and it changes no count.

**M3-12: the curves of genus 0 (tier C, run 17, from research round 16).**
- The curves of geometric genus 0 on `Ṽ` are exactly the 256 exceptional curves and the 128 conics of the locus with
  three distinct entries (Theorem M3-12). So there is no non-constant rational family of magic squares of nine
  distinct squares over `ℂ` (no non-constant rational map `ℙ¹ → V` has its image meeting the locus of nine distinct entries: the rational curves on `V` are the 128 conics, each with three distinct entries; families are taken up to a common factor).
- Checked by two AI agents with sympy, PARI and Magma; not yet peer-reviewed ([LEDGER.md](LEDGER.md), section "Round 16";
  [experiments/curves_on_the_surface/round16_moonshot/](experiments/curves_on_the_surface/round16_moonshot/README.md);
  [reviews/review_m3v.md](reviews/review_m3v.md)). Since 0.8.2 some of its algebra and finite computations are also
  kernel-checked (the Lean table above); the geometry is not. G1E gives a second proof by another route (G1E-12).
- It does not decide whether such a square exists (a square could lie on a curve of genus 1 or outside every curve),
  and it changes no count. The M3-12 paper is posted on aiXiv (aixiv.online, not arXiv) as aiXiv:2612.00004v1,
  <https://aixiv.online/abs/2612.00004> (not peer reviewed; not in this release).

**Earlier work on genus 1 (tier D).** Research round 17 (0.8.2;
[experiments/curves_on_the_surface/round17/](experiments/curves_on_the_surface/round17/README.md), `LEDGER.md`
section "Round 17") found regular symmetric differentials of degree 20 and 24 on `Ṽ` and, computed modulo primes on
random lines, evidence, not a proof, that the 16 known curves of genus 1 are the only ones; since 0.8.5 that is G1E.
Run 20 (release 0.8.3; [experiments/curves_on_the_surface/genus1_bound/](experiments/curves_on_the_surface/genus1_bound/README.md);
`LEDGER.md` section "Genus 1 (run 20)"; reviews [reviews/review_refg1b.md](reviews/review_refg1b.md),
[reviews/review_ref20a.md](reviews/review_ref20a.md)) gave:
- G1-B, **given Miyaoka's Remark G** (Publ. RIMS 44 (2008), read only through text-extraction tools, not on the printed page): every
  irreducible curve of geometric genus 1 on `Ṽ` lies over a plane curve of degree at most 152. Like G1-Z, it is an
  AI-written proof resting on a quoted theorem, tier D. G1-B is not needed by G1E, which uses no degree bound; it is
  kept as the second route of the 1977-line run.
- No curve of genus 1 lies over a plane curve of degree 4 or 5 (Magma, trusted from outside; computed, tier D).
- The 16 known curves of genus 1 (over the centre line) are defined over ℚ(i), not over ℚ, and have exactly 8 points
  over ℚ(i) each, all of them nodes (computed, tier D; Auel–Singer's Remark 3.5 is earlier).
- C1 in its 0.8.3 form (tier D; not new in substance: Stoll–Testa §7 for cuboids, Kepler71's note of 14 September
  2026, §6, for this surface): Bombieri–Lang for `Ṽ` and the hypothesis that the 16 are the only curves of genus 1
  would give only finitely many 3×3 magic squares of nine distinct squares up to scaling. Since 0.8.5 that hypothesis
  is Theorem G1E, and C1's 0.8.5 form, which needs only Bombieri–Lang, is tier C.

## Tier C since release 0.9.0

Seven items of the research of 1–4 December 2026 have written proofs and second programs in exact arithmetic,
reviewed by separate AI agents: Lemma F (the Jacobian of the genus-49 edge-ratio curve is isogenous to a product of 39
atoms in 20 classes over `ℚ(m/n)`); `Δ = 1/2` for the edge-ratio fibration; the generic-rank lower bounds of Lemma F's elliptic classes;
`E_08`'s 2-Selmer matrix rule; the closed forms of the root numbers of `E_08`, `E_LU` and (when `4 ∣ mn`) `E′`, for coprime `m, n` with `m − n` odd; curves of genus 2–4
excluded over plane curves of low degree (degree ≤ 3; for genus 2 and 4 also rational curves of degree 4 and 5; genus 3
not covered for degrees 4 and 5); and Theorem 9.6, `H⁰(Ṽ, S²Ω) = 0`. The owner promoted all seven to tier C on
5 December 2026 on condition that the hostile review of release 0.9.0 passes them; that review, REV09-T, a separate AI
review of about 40 minutes, with its own programs, found that all seven hold, three with gaps in the wording of their
claims, fixed in this release ([reviews/review_rev09t.md](reviews/review_rev09t.md)). After the deep review DR26 (an
AI referee; [reviews/review_dr26.md](reviews/review_dr26.md)) the owner moved the full closed forms of the root numbers
to tier D (second kind): they agree with PARI at every ratio tested, but their proof rests on Rohrlich 1993, read only
through PDF-to-text tools. Their prime-2 factors `w₂` followed (owner, 5 December 2026): their reduction types at 2
are proved by hand, but their signs rest on the same reading. So six of the seven are at C, and the seventh is at D
(second kind), its prime-2 factors included. `LEDGER.md`, section "Tier promotions of 0.9.0", says what each rests on. The rest of that research
(moonshot arithmetic, Selmer sessions, the work on curves of genus 2–4, which is partial and was stopped on
4 December 2026) is tier D.

## The census of edge ratios `m ≤ 1000` (233 closures with a Lean proof, tier A; 192 by computation only, tier B)

**425 listed, 425 closed, 0 open.** Of the 425: 268 by an elliptic curve of rank 0; 122 + 18 by Demjanenko–Manin;
6 by four points on a curve of rank 2 or 3; 2 by Magma's two-cover descent; 9 in Lean, end to end. 233 of the 425
have a Lean proof; 192 rest on PARI, Sage and Magma, together with quoted theorems (modularity, Kolyvagin,
Mazur, height bounds) and derivations written here, most of which have not had a separate review (`LEDGER.md`, tier B).

- **The nine Lean closures** are theorems with no unproved hypothesis. They count because of the census's counting rule: a
  ratio excluded by a kernel-checked theorem that a separate review has passed counts as closed. The owner adopted the
  rule on 29 and 30 November 2026 for (195,28), (223,167), then (991,263), (627,364), (719,161), (440,279), then
  (861,620), (609,200), (809,409) ([docs/DECISIONS.md](docs/DECISIONS.md)). Counting only the computer-algebra
  methods gives 416 closed and 9 open, as in release 0.7.0 (422 and 3, 418 and 7 at the intermediate steps).
- **The 192 computation-only closures** each have their closing curve in `scripts/census/g1_full/closing_curves_192.tsv`
  (every model rebuilt from `(m, n)` by CI) and a second program for the rank step
  ([experiments/census/second_programs/](experiments/census/second_programs/README.md); review refh18). Which of
  `global.py`'s curves closes each of the 60 rank-0 rows closed by `ellrank` (the other 18 of the 78 computation-only
  rank-0 rows are closed by `L(E,1) ≠ 0`) is PARI's answer (class B in `docs/OUTPUTS.md`). None of this
  changes a count or a tier.
- **One row per pair.** [docs/CENSUS_TABLE.md](docs/CENSUS_TABLE.md) gives each pair's method, files, Lean theorem and
  the tier of its closure. It is generated from the repository's data by `scripts/tools/census_table.py`, and CI
  compares it. Each of the nine Lean closures has a one-page packet in [docs/reading/](docs/reading/README.md).

## Not proved here

- That a 3×3 magic square of distinct squares exists, or that none does.
- The census without computer algebra. 192 of the 425 closures rest on PARI, Sage and Magma and on derivations not
  yet peer-reviewed (tier B); the other 233 have Lean proofs.
  - For 8 of the 192, PARI's upper rank bound is 3. The bound 1 that the closure needs comes from either of two
    independent inputs and from no other source: Magma's `TwoPowerIsogenyDescentRankBound` (closed-source; run on the
    public calculator), or Fisher's `Θ₄` argument (tier C): (72,65), (137,7), (760,39), (799,721), (920,129), (945,248), (631,71), (351,280).
  - Three of them, (72,65), (137,7) and (920,129), are also closed by the four-point argument with PARI's bound 3
    (`scripts/census/g1_full/dm4_log.jsonl`), the separate, weaker tier they were in before 25 November 2026.
- Seven squares with a centre root `m·p^k·q^l` for general exponents: open; for `k, l ≤ 6`, 28 supports are left
  (tier D, conditional; `LEDGER.md`, tier D).
- Anything beyond `m ≤ 1000` in the census: the scans of `experiments/` are tier D, not counted. Since 0.8.2 most
  rank steps of the extended table `1000 < m ≤ 11000` (degenerate types to 14000) have a second program, Magma's
  descents: rank 0 on 3,212 of 3,234 curves, rank 1 with saturation at primes ≤ 2000 on 176 of 182 (tier D; tallied in
  `experiments/census_extended/extended_table/census_extended.txt`;
  [experiments/census_extended/extended_table/](experiments/census_extended/extended_table/README.md)).

## More documents

[NOVELTY.md](NOVELTY.md) (prior art for every result) · [docs/REFERENCES.md](docs/REFERENCES.md) (the literature) ·
[docs/BEYOND_THE_WALL.md](docs/BEYOND_THE_WALL.md) (where the project is stuck and what a new attempt would need) ·
[reviews/](reviews/README.md) (the AI reviews) · [docs/OUTPUTS.md](docs/OUTPUTS.md) (the committed outputs and how
each is made) · [CHANGES.md](CHANGES.md) (the history, release by release) ·
[docs/MOVED_IN_0.9.0.md](docs/MOVED_IN_0.9.0.md) (release 0.9.0 regrouped `experiments/` and `scripts/` by topic:
every old path and its new place) · [docs/archive/OVERVIEW.md](docs/archive/OVERVIEW.md) (the long README until
run 17, with every statement's source).

## Cite, licence

Last release: v0.9.0 (6 December 2026); what each release changed is in [CHANGES.md](CHANGES.md).
`CITATION.cff`; Zenodo [10.5281/zenodo.24435351](https://doi.org/10.5281/zenodo.24435351). Licence: Apache 2.0 (`LICENSE`).
