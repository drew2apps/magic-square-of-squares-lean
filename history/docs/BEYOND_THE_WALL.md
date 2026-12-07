> **A snapshot of release 0.8.5 (4 December 2026).** Tiers have changed since (Lemma F, for example, is tier C since
> 0.9.0): for the current tier of every result see [LEDGER.md](../LEDGER.md). (Note added in 0.9.0 after the deep review DR26.)

# Magic squares of squares: past the wall

Written by an AI model (the conductor of the research sessions), 4 December 2026 (UTC); not read by a person. A
snapshot, for release 0.8.5, of the working document that recorded where the project is stuck, what was tried to get
past that point, and what a new attempt would need; corrected against the repository before release.

Tier words follow `LEDGER.md`: **tier D** means an AI-written proof or computation that no separate review has put in
tier C and no person has read. Every result named here is tier D unless it says otherwise. "Closed" means every
rational point was determined, not only shown finite.

**Lesson of 4 December.** Several findings first reported in the working document as new were already in the
repository: the closures of all six hard rows of the extended census, the law that primes ≡ 5 mod 8 divide m² + n²
to an even power (the Lean theorem `IsMSS.edge_norm`), the quotient multiplicities with the two-map
Demjanenko–Manin closures (Result 4 of `docs/G1_FULL_SYSTEM.md`), and the partner map (`CensusPartners`). Before
new work, search `docs/RESULTS_INDEX.md` (`scripts/tools/find_result.py`), `NOVELTY.md`, `LEDGER.md` and
`docs/LEAN_THEOREMS.md`.

## Where we stand

The curves of genus 0 and 1 on the surface are classified (both at tier C), and the arithmetic is closed one edge
ratio at a time for m ≤ 1000 (counted; 192 of the 425 closures are tier B) and, at tier D and with the conditions the extended census states, beyond. What remains is to show that the surface's rational points are not dense, which no known
method does for a surface like this one.

Every 3×3 magic square of squares is a rational point on **Ṽ**, the minimal resolution of a surface V ⊂ ℙ⁸ cut out
by six quadrics with 256 nodes. Squaring the entries gives a map V → ℙ² of degree 256 (Auel–Singer's degree-64
linear projection followed by squaring): the quotient by the sign-change group (ℤ/2)⁸, branched on the nine lines
where an entry vanishes. Ṽ is of general type and simply connected, with q = 0, b₂ = 766, c₁² = 576, c₂ = 768.

| Result | What it says | Status |
| --- | --- | --- |
| Census, m ≤ 1000 | All 425 edge ratios closed: 293 with a Lean proof, 132 by computation (233 / 192 until release 0.9.0) | Counted (tiers A, B) |
| Extended census | 21,598 rows (every ratio with 1000 < m ≤ 11000 that passes the congruences, and the two degenerate types to m = 14000), each with a computed closure; a few rest on one program, a numerical L-value or an assumed rank 1 (`experiments/census_extended/extended_table/README.md`). The six rows left open in the table are closed elsewhere: three by X9's second descent at twice-square partner ratios, three by H7's g4·K step or through a partner. The moonshot's route gives second closures for three of them ((12201, 7360), (13348, 3795), and (12204, 9853), the last conditional on a rank bound from one Magma command); its mirror lemma gives the fourth, (12703, 2767), only the partner closure already in the table | Tier D, not counted |
| Genus 0 (M3-12) | The only curves of geometric genus 0 on Ṽ are the 256 exceptional curves and the 128 conics | Tier C (since 0.8.0) |
| Genus 1 (G1E) | The 16 centre curves are the only curves of genus 1 | New in 0.8.5 (`experiments/curves_on_the_surface/genus1_classification/`); tier C (`LEDGER.md`, "Genus 1, the classification"; two separate AI reviews, REFG1E and REV25-A; no person has read it). Route (a) uses no bound on curve degree; the 1,977-line route (given Miyaoka's Remark G) was run in full, every certificate audited, a separate implementation agreeing on 20 lines |
| No families | Every curve on Ṽ carries only finitely many magic squares of nine distinct squares (the two classifications and Faltings) | Tier C (given Faltings): follows from G1E (tier C), M3-12 (tier C) or G1E-12, and Faltings |
| Conditional finiteness (C1) | Bombieri–Lang for Ṽ implies finitely many magic squares of nine distinct squares up to scaling | Tier C as an implication (from G1E); conditional on Bombieri–Lang |
| Genus 2 (G2, stopped 4 Dec) | A curve of genus 2 on Ṽ would lie over a plane curve of degree 8 to 292 and meet an exceptional curve | Tier D, partial; stopped on 4 December 2026, not a theorem (`experiments/curves_on_the_surface/genus2/`). Degree 8: 47 of 81 configurations excluded exactly over ℚ, 22 modulo a prime only, 12 open. No curve of genus 2, 3 or 4 was found |
| Fibre arithmetic (Lemma F, Lemma P) | Each fibre's Jacobian splits into elliptic and genus-2 pieces with forced multiplicities; the mirror map is a ℚ-automorphism | Tier D (`experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/`). Extends Result 4 of `docs/G1_FULL_SYSTEM.md` (multiplicities, two-map closures) and `CensusPartners` (the partner map). The full 20-class decomposition and the generic ranks of eleven of the 16 elliptic classes (4 classes rank 0, 12 rank 1 in all; those of E_08, E_LU, E_0L, E_04, E_L4 were already in the repository: `XEXC_GEOMETRY.md` §3, `EMIX_RANK.md`, REV25-C); the 16 elliptic classes have non-constant j-invariants |
| Density bound | Ratios with a solution of height ≤ X: O(X²/√log X) | Tier D; a special case of Loughran–Smeets 2016, Thm 1.2 (called "Theorem D" in the moonshot notes; not the repository's Theorem D). Its local law is `IsMSS.edge_norm` (Result 1b), and density zero itself was already argued in Result 1b; the rate is the addition |

**The wall.** A proof that no magic square of nine distinct squares exists would in particular show that the rational
points of this surface are not Zariski dense, which is open. The geometric half (which curves of genus ≤ 1 lie on Ṽ) is done, at the tiers above.
The arithmetic half is open for every surface of this kind, and the prior-art search (`docs/archive/PRIOR_ART_2026-12.md`)
found no unconditional method that applies.

## What was tried to get past it

Eleven routes were tried or checked against the literature; none gives non-density of rational points on Ṽ. Rows
1–6 are the project's own attempts; rows 7–11 come from the prior-art search of 3 December.

| # | Route | What it showed | Why it stops |
| --- | --- | --- | --- |
| 1 | Étale covers, then Faltings | The orbifold π₁ of (ℙ², nine lines with weight ½) has order 2¹⁵; the largest cover (degree 128) has q = 0; π₁(Ṽ) is trivial | No cover étale in codimension one maps to an abelian variety or a curve of genus ≥ 2; covers ramified along curves need infinitely many twists |
| 2 | Brauer–Manin (algebraic) | All candidate classes are constant on local points | No obstruction; Harari's formal lemma: classes ramified along the boundary add none for any finite subgroup of Br(U) (the whole Br(U) is not covered) |
| 3 | Fibre by fibre: Faltings, Lemma F, Demjanenko–Manin | Quotients with rank below their number of maps close a ratio exactly | One ratio at a time; infinitely many ratios, unbounded quotient ranks |
| 4 | Density sieve | O(X²/√log X) ratios with a solution | Local methods cannot do better (Loughran–Smeets, Conj. 1.6); most ratios fail, not all |
| 5 | Geometric Lang: classify low-genus curves | Genus 0 and 1 complete; genus 2 bounded to degrees 8–292 | Finishes the geometric half only; curves of genus ≥ 2 hold finitely many points anyway |
| 6 | Conic and symmetric-differential routes for genus 2 | H⁰(Z, S²Ω_Z) = 0 (G2, Theorem 9.6) | Kills the conic route |
| 7 | Lawrence–Venkatesh | Needs a family over Ṽ with large monodromy | Monodromy factors through π₁, trivial or (ℤ/2)⁷ |
| 8 | Corvaja–Zannier, Levin, Subspace theorem | Non-density of integral points | Needs integrality along 4–5 ample boundary components |
| 9 | Uniform Mordell (Dimitrov–Gao–Habegger, Kühne) | Bounds points per fibre by c(g)^(1+rank) | Not the number of fibres with points; ranks unbounded |
| 10 | Campana / Darmon orbifold Mordell | Would apply to (ℙ², ½·nine lines) | Open conjecture in dimension 2 |
| 11 | Selmer averages (Bhargava-type, Smith) | Would control ranks across the family | A thin family with full 2-torsion and unbounded average Selmer rank |

Tried on 4 December: **a uniform Selmer bound for E_08** (target A below). Two independent constructions of its
2-Selmer matrix agree that, on every residue class and one-prime family tested, dim Sel² is not forced down to 2 (so
rank 0 is not forced; evidence on samples, not a theorem); only the thin family p : 2 forces it, and
`IsMSS.edge_norm` already excludes that family. Adding the two isogeny Selmer dimensions overcounts dim Sel² by 2 on a few
ratios, so quote the matrix bound (`experiments/fibre_arithmetic_and_selmer/selmer_e08/`).

Found instead (tier D, one program each, `experiments/fibre_arithmetic_and_selmer/selmer_e08/`):
- *Generic ranks over ℚ(r):* of the 16 elliptic Lemma F classes, only E_08, E_LU, E′ and E″ have generic rank 0; by
  Silverman's specialisation theorem each rank-1 class can close only finitely many ratios by rank 0; with two or more
  maps (multiplicity ≥ 2) Demjanenko–Manin needs only rank below the multiplicity, which rank 1 does not prevent.
- *A parity barrier* (`parity_barrier/`): closed forms for the root numbers of those four classes (checked against
  PARI, and without PARI by the repository's own local root numbers); the four signs look independent, so on about
  1 ratio in 16 all four are −1, and there 2-descent cannot prove rank 0 for any of these four quotients (Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred). All 20 such ratios
  with m ≤ 1000 are closed in the census by other routes. A proof of the 1/16 would be a Chowla-type cancellation
  over m, n, m ± n and m² + n². The prime-2 factors of the closed forms are proved by hand for three of the four
  quotients (`parity_barrier/prime2/`; E″'s stays from data).
- *No uniform 2-descent family found* (`uniform_closure/`): a timeboxed search found none (not a theorem); the measured share of admissible ratios that
  2-descent on the four rank-0 quotients closes is at least about 0.42 in every sample (one program).

## What would get past it

Only two outcomes would solve the problem: a non-density theorem that covers Ṽ, or an actual magic square of
squares. Ṽ has rational points (the degenerate squares), so no local or Brauer–Manin obstruction on Ṽ can prove there are
none; for the open set U of squares with distinct entries this is not known; a proof must separate genuine points from degenerate ones.

| Target | What would be needed | Status (4 Dec) |
| --- | --- | --- |
| A. Close infinitely many ratios at once | A family of ratios on which a Lemma F quotient has Selmer rank below its number of maps for every member | Negative for E_08; the parity barrier: on about 1 ratio in 16, 2-descent proves rank 0 for none of the four rank-0 quotients |
| B. Second proofs of the hard rows | 4- or 8-descents, genus-2 methods | Independent second proofs only (the rows are closed). Open for (11165, 7548) and (13899, 1180), where 2-descent and Chabauty stop (next section): a 4- or 8-descent, or a new method |
| C. Paucity bound | A determinant argument for a singular projection of V to ℙ³ | Not pursued: no such theorem for singular images is known |
| D. Finish genus 2 | Rule out genus-2 curves at plane degrees 8–292, or find one | Open; geometry only so far (curves of genus ≥ 2 carry finitely many points) |
| E. Sweep past the census | The decision procedure on ratios of larger height | Needs a general-rank program and batch rank certificates |
| F. A new idea | A fibration of a cover of Ṽ over a curve of genus ≥ 2, an isotrivial piece of the fibre Jacobians, or a transcendental Brauer class | Low: q = 0 and trivial π₁ rule out the obvious versions; no Lemma F piece is isotrivial |

None of the six targets is reached; all are open. Where the methods tried stop: for A, 2-descent cannot prove rank 0 on a quotient whose
root number is −1, since the 2-Selmer rank then has odd parity, and on about 1 ratio in 16 all four root numbers are
−1; for B, 2-descent with Cassels–Tate leaves rank 0 or 2 for E_08 at (11165, 7548), which needs a 4- or 8-descent
(or L(E_08, 1) ≠ 0 with Kolyvagin), and at (13899, 1180) the genus-2 piece has rank J(ℚ) ≥ 2 without real
multiplication, so neither classical nor quadratic Chabauty applies; for C, the determinant method needs a theorem for singular
images that is not known; for D, genus-2 curves at plane degrees 8–292 are neither ruled out nor found; for E, there is no general-rank program and no
batch rank certificate. The public Magma calculator timed out or ran out of memory on the 4-descent, 2-power-isogeny
descent and genus-2 rank-bound requests of the moonshot (`experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/MS.md` §12, §15).

## The hard rows (second proofs)

All six hard rows already have tier-D closures (`experiments/census_extended/extended_table/build_table.py`, `OTHER_CLOSURES`):
(11165, 7548), (12204, 9853) and (13899, 1180) by X9's second descent at their twice-square partner ratios (review
REFX9K: holds with gaps), (12201, 7360) and (13348, 3795) by H7's g4·K step, and (12703, 2767) through its partner
(7735, 4968), which that step excludes. The moonshot's route gives second closures of three of them: (12201, 7360) and (13348, 3795) by two-map Demjanenko–Manin with exact interval height bounds,
(12204, 9853) through E_τ₁ on condition that rank E_τ₁(ℚ) ≤ 1 (a bound from one Magma command). Its mirror lemma for
(12703, 2767) is the partner closure already in the table. For the other two:

- **(11165, 7548).** E_08 has rank 0 or 2 (2-descent with Cassels–Tate); root number +1, torsion ℤ/4 × ℤ/2; no points
  on the four non-torsion 2-covers up to height 10⁶. Rank 0 would close the row; it needs a 4- or 8-descent, or
  L(E_08, 1) ≠ 0 with Kolyvagin (conductor about 3.8·10¹⁹).
- **(13899, 1180).** The genus-2 piece y² = (t² + 1)(1392400t² + 193182201)(194574601t² − 65603280t + 194574601) has
  rank J(ℚ) ≥ 2 and no real multiplication, so neither classical nor quadratic Chabauty applies. Over ℚ(i), every
  genus-1 quotient of the 2-covers through t = ±1 has rank ≥ 1 (ten have even rank ≥ 2 if Sha is finite); the last
  pair has 2-Selmer bounds 7 and 9. With ranks that 2-descent proves the route cannot be run (rank 1 on the last pair would need dim Sha[2] ≥ 6; REV25-C)
  (`experiments/fibre_arithmetic_and_selmer/selmer_e08/row3_chabauty/`).
- **(12204, 9853)**, for the newer route: only Magma's `TwoPowerIsogenyDescentRankBound` gives rank ≤ 1 for E_τ₁; a
  4-descent gave 3.

## Pitfalls already met

- A claimed √2-twist of the partner map was wrong; it is a ℚ-automorphism (Lemma P). Verify every map exactly over ℚ.
- "Pairing conjecture proved" was a misreading: only the dichotomy is proved in Lean.
- msolve silently misread input written with parentheses.
- Floating-point height bounds and "two programs agree" do not make a closure rigorous.
- Cubic models first proposed for (13899, 1180) over ℚ(i) were unsound: they drop the square class of the denominator
  of t.
- The density bound was re-derived before anyone noticed Loughran–Smeets; several results were re-derived that the
  repository already had. Search first.

## Sources

Read by AI agents (the prior-art agent, 3 December 2026), not by a person; `docs/archive/PRIOR_ART_2026-12.md` gives the
theorem numbers.
- Auel–Singer, arXiv:2609.09351: the 16 genus-1 curves, the 128 conics, no lines on V; no classification and no
  conditional theorem.
- Stoll–Testa, arXiv:1009.0388: the cuboid analogue, Question 7.5.
- Loughran–Smeets, arXiv:1511.08027: Theorem 1.2 contains the density bound.
- Dimitrov–Gao–Habegger, arXiv:1904.07268: uniform Mordell.
- Jarossay–Saettone–Svoray, arXiv:2310.12710: ramified covers for integral points (cuboid).
- Fisher, Math. Comp. 86 (2017): 2-power isogeny descent. Cassels–Flynn, ch. 14, and Kulesz–Matera–Schost: the
  mechanism behind Lemma F.
- Green–Tao, Matthiesen, Helfgott (math/0408141): the nearest known cases of the cancellation behind the 1/16.

The project's own material for this snapshot is in release 0.8.5: `experiments/curves_on_the_surface/genus1_classification/`,
`experiments/curves_on_the_surface/genus2/`, `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/`, `experiments/fibre_arithmetic_and_selmer/selmer_e08/`,
`docs/archive/PRIOR_ART_2026-12.md`, and the outside push-through reviews in `reviews/outside_review_v0_8_4/`.
