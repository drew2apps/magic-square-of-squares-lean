# PA: prior art for round 16 (the moon shot)

Written by an AI model, not read by a person. Sub-agent `m45`, 29–30 November 2026. No novelty or priority is
claimed for anything in this folder or in the round. **This is a bounded sweep, not a literature review.**

How to read the column "opened": **yes (m45)** = opened by me in this session through the fetch tool (an abstract
page or a summarised page; I did not read any paper in full); **repo** = recorded as read in `REFERENCES.md`,
`docs/NOVELTY.md` or `xexc_prior_art/PRIOR_ART.md` by an earlier agent or review of this repository, not re-opened by me;
**no** = named from memory or seen only as a title in a result list. Nothing is quoted; every description is a
paraphrase.

Lanes: my brief defines only M4 (descent on the torsors, uniformly on the locus), M5 (density one) and PA. The
briefs of M1, M2, M3, M6 were not available to me, so the column "bears on" is by **topic**: `BM` = Brauer–Manin or
descent obstruction on the surface or its fibres; `RK` = ranks and Selmer groups in the families of elliptic
quotients; `CH` = Chabauty, quadratic Chabauty, curves of low genus on the surface; `LOC` = local laws and local
solubility; `GEO` = geometry of the surface (invariants, Lang); `SRCH` = searches and records; `7/8` = the seven- and
eight-square problems. The conductor can map topics to lanes.

## 1. The table

| # | source | what it proves or reports | bears on | opened |
|---|---|---|---|---|
| 1 | A. Auel, B. Singer, *The algebraic geometry of 3-by-3 magic squares of squares*, arXiv:2609.09351v1 (8 Sep 2026, unrefereed) | The surface as a nodal complete intersection of six quadrics in `ℙ⁸`; automorphism group (Gale duality); Hodge diamond of a resolution; a Picard sublattice of rank 518 (bound 544); del Pezzo, K3, Enriques coordinate projections. The abstract names no Brauer–Manin, descent or local-solubility result; per the repository's readings (z24, z30, z33) the arithmetic statements are for centre 0 only | GEO, BM (M4: no descent set computed there), CH | yes (m45), abstract only; repo for the body |
| 2 | N. Bruin, J. Thomas, A. Várilly-Alvarado, *Explicit computation of symmetric differentials and its application to quasihyperbolicity*, Algebra Number Theory 16 (2022), arXiv:1912.08908 | The surface of magic squares of squares (and the cuboid surface) is algebraically quasihyperbolic: finitely many curves of geometric genus ≤ 1 (Theorem 1.5, per `REFERENCES.md`) | GEO, CH; with Bombieri–Lang it gives finiteness outside a closed set, nothing ratio by ratio | repo (title seen again by me in a result list) |
| 3 | A. Várilly-Alvarado, survey "Geometric disposition…" §4.3 and del Pezzo notes | Magic squares of squares as a test case for Lang's conjecture; a conjecture for `n × n` | GEO | repo |
| 4 | A. Bremner, *On squares of squares*, Acta Arith. 88 (1999) 289–297; *II*, Acta Arith. 99 (2001) 289–308 | The seven-square example; the geometry of configurations of squares; an octic K3 surface and its orbits | 7/8, GEO | repo (IMPAN pages) |
| 5 | J. P. Robertson, *Magic squares of squares*, Math. Mag. 69 (1996) 289–293 | Equivalences: three arithmetic progressions of squares, congruent-number curves, elliptic curves | RK | repo: "partial" (DOI failed) |
| 6 | C. Boyer, Math. Intelligencer 27 (2005); multimagie.com, page "Search for 3x3 squares of squares" | Survey and open problems; search records. As the page reads today: Rathbun (2006, cluster search for a second 7-square square: none; 2010: more than 116 million squares with six square entries: no new one), Rabern (2007), Morgenstern (2009: semi-magic squares to sum `3·5000²`; 2013–14: arithmetic progressions to step `2.4·10²¹` and `6·10²³`), Winkler (2012, sums below `3·320000²`, not exhaustive), Wesolowski (2018, 2020), Hurban (2017), Zimmermann–Pierrat–Thiriet (2015: solutions modulo `2ⁿ` to `2⁵⁹`). One 7-square example known (Bremner's); no 8-square example; both prizes unclaimed | SRCH, 7/8, LOC (the `2ⁿ` solutions are a local statement at 2) | yes (m45): the page opened this time (earlier sessions were refused) |
| 7 | Kepler71, github.com/Kepler71/magic-square-of-squares (last commit 26 Sep 2026) | Edge-ratio exclusions; `z ↦ −z` Demjanenko–Manin; bielliptic quadratic Chabauty on (15,8); "rank two necessary"; a 2-adic criterion of LL-2's shape and the principle behind Proposition N (a) | CH, RK, LOC | repo (z44) |
| 8 | uwe-schwarz/magic-squares-of-squares (AI-generated; from 20 Aug 2026) | Nine squares with centre root `p^k q^l`; hourglass S-unit step; three-block cases | 7/8 | repo (read only, nothing run) |
| 9 | Igkerdouki/magic-square-congrua (Sep 2026, "computer-assisted, unaudited") | Claims on seven squares with centre root `p²q`, parts of `p³q`, `p²q²` | 7/8 | repo (z44) |
| 10 | Samieinejad–Wolinski, ksamiein-eng/magic-squares-agents (Oct 2026) | Nine squares, two primes: a two-corner normal form; resultant certificates for `k + ℓ ≤ 7` (≤ 10 in v3) | 7/8 | repo (z44) |
| 11 | V. Voronsbekher, Zenodo doi:10.5281/zenodo.21910218 (13 Aug 2026) | No magic hourglass of squares with centre root a prime power or `pq` | 7/8 | repo (record page; PDF not opened) |
| 12 | Kantharr/MagicSquareOfSquaresResearch (Lean 4, Nov 2026) | Kernel-checked: no prime-power centre, nine squares and the three-pair shape | 7/8 | repo (z44) |
| 13 | rheard/magic-squares-rank-one; H. Asiryan, arXiv:2610.10643 (cuboid) | Rank ≥ 2 necessary on Robertson's congruent-number curves (resp. for a perfect cuboid) | RK (a condition on a hypothetical solution) | repo |
| 14 | Z. Wang, arXiv:1703.05909; Z. Wang, S. Zhang, arXiv:2303.05058 | Quadratic twists of `y² = x(x − a²)(x + b²)`, `2(a² + b²)` a square: `Sel₂` as the kernel of a Legendre matrix (Lemma 3.5), twists of rank 0 with `Ш[2^∞] ≅ (ℤ/2)²` | RK (M5: the same curves; density along twists, not along the conic), M4 (second level) | repo (`exc`, z45) |
| 15 | A. Smith, arXiv:1702.02325; arXiv:2207.05674, 2207.05143; arXiv:2503.17619 | `2^∞`-Selmer groups in quadratic twist families: corank 0 for half and 1 for half of the twists, first under conditions, in 2503.17619 for every `E/ℚ`; Goldfeld given BSD | RK (M5: twist families only) | yes (m45): abstracts of 2207.05674 and 2503.17619; the others no |
| 16 | Heath-Brown 1993/94; Swinnerton-Dyer 2008; Kane 2013; Klagsbrun–Mazur–Rubin; Klagsbrun–Lemke Oliver 2014; Bhargava–Shankar; Bhargava–Ho, arXiv:2207.03309 | 2-Selmer distributions for twists with full 2-torsion; average Selmer sizes in universal families by height; unbounded average 2-Selmer for curves with a 2-torsion point | RK (M5) | no (memory; titles seen for Kane, KMR, Bhargava–Ho) |
| 17 | N. Bruin, M. Stoll, arXiv:0803.2052, math/0604524; M. Stoll, math/0606465 | Two-cover descent; the experiment on genus-2 curves; the conjecture that finite abelian descent decides rational points on curves | BM (M4) | repo |
| 18 | A. Skorobogatov, *Beyond the Manin obstruction* (1999), *Torsors and rational points* (2001); B. Poonen, Annals 2010; Y. Harpaz, A. Skorobogatov, Ann. Sci. ENS 2014; C. Demarche 2009; Cao–Demarche–Xu, arXiv:1604.02709 | The étale–Brauer set; it equals the descent set; examples (a threefold; a surface) where it does not decide; descent versus Brauer–Manin on open varieties | BM (M4: framework only) | no (memory; 1604.02709 seen as a title) |
| 19 | R. van Luijk, thesis (2000); M. Stoll, D. Testa, arXiv:1009.0388 | The cuboid surface; the curves of low genus on it; Question 7.5 | GEO, CH (parallel problem) | repo |
| 20 | R. Peschmann, arXiv:2604.09328 (10 Apr 2026), *Quartic reductions and elliptic obstructions for perfect Euler bricks* | The perfect cuboid as two quartics being squares together; a one-parameter family of genus-3 hyperelliptic curves; on the elliptic quotient a Kummer character non-trivial on the 4-torsion and a 2-descent that excludes several families of square classes; search to `10³`; says itself that it does not settle the problem and points to a genus-5 covering and `ℚ(√2)` | BM, RK (the closest parallel to the class step and second descent of this repository, on the cuboid) | yes (m45), abstract only |
| 21 | R. Peschmann, arXiv:2604.28072, 2605.00573; Cipollini, arXiv:2609.14526 | Cuboid censuses of fibres (1,072; all 2,040 with `m ≤ 100`); bricks from a Mordell–Weil construction | SRCH, RK (parallel) | repo |
| 22 | N. Rome, S. Yamagishi, arXiv:2406.09364; arXiv:2411.01091 (titles) | Magic squares of `k`-th powers exist for `n ≥ 4` and large size (circle method) | none of the lanes (different range) | repo for the first; no for the second |
| 23 | Hill, arXiv:2510.08286 | A claimed proof of non-existence; the repository's reading (`HILL_NOTE.md`, DES-29) finds a gap; not withdrawn | — | repo |
| 24 | MathPages kmath417 (*Magic square of squares*), kmath511 | Classical parametrisations; the {2,1,1} subproblem | 7/8, RK | no (links seen; kmath511 not opened by anyone here) |

## 2. Per lane: does the literature already contain the expected result?

- **M4 (uniform descent on the locus):** not found. No source computes a descent set, a Brauer–Manin set or an
  étale–Brauer set for the surface or for its fibres; Auel–Singer do geometry; Peschmann's cuboid paper does a
  class step and a 2-descent on an elliptic quotient for the parallel problem and stops at the same kind of gap.
  The negative result M4-H is LG-H (this repository, run 13) moved to the locus; its principle (near a rational
  point every small prime passes) is in Kepler71's notes (`docs/NOVELTY.md` C4).
- **M5 (density one):** the tools exist only for quadratic twist families (rows 14–16); nothing covers the family
  along the conic. The parity statement is XF-7 of this repository; the heuristic M5-A was not found anywhere
  (a short computation, not claimed as new).
- **PA:** this file.
- **Topic BM (other lanes):** not in the literature for this surface, as far as searched.
- **Topic RK:** the Legendre-matrix form of `Sel₂` for the Frey curves is published (row 14); laws along the
  conic (X8's Theorem P, XF-4) were not found.
- **Topic CH:** Kepler71's bielliptic quadratic Chabauty on (15,8) (row 7); quasihyperbolicity (row 2).
- **Topic LOC:** Zimmermann–Pierrat–Thiriet's solutions modulo `2ⁿ` for seven squares (row 6) and Kepler71's
  2-adic criterion (row 7) are the only local statements found outside the repository.
- **Topic SRCH:** the records are those of row 6; none is stated as an excluded range of ratios `m:n`, so they
  are not directly comparable with the census.
- **Topic 7/8:** rows 4, 6, 8–12; open in every source read: seven squares with centre root `p^k q^l` in general.

## 3. Searches run in this session (web search tool), and what could not be opened

1. "Bruin Thomas Várilly-Alvarado Explicit computation of symmetric differentials … magic squares of squares surface".
2. "Bremner On squares of squares Acta Arithmetica 1999 2001 magic square seven squares K3 surface".
3. "Smith 2^infinity-Selmer groups, 2^infinity-class groups, and Goldfeld's conjecture general families distribution
   of Selmer groups 2022 arXiv".
4. "arXiv 2025 2026 magic square of squares 3x3 Brauer-Manin OR descent OR rational points surface".
5. "perfect cuboid Euler brick surface 2024 2025 2026 arXiv Brauer-Manin OR descent OR Lang's conjecture box variety".
6. "Bhargava Ho On average sizes of Selmer groups and ranks in families of elliptic curves having marked points …".
7. "Selmer group distribution one-parameter family elliptic curves non-isotrivial full 2-torsion not quadratic
   twists Legendre family …".
8. "magic squares of squares surface Brauer-Manin OR étale Brauer OR descent obstruction torsor".

Opened (fetch tool, summarised): arxiv.org/abs/2609.09351, /abs/2207.05674, /abs/2503.17619, /abs/2604.09328,
multimagie.com/English/SquaresOfSquaresSearch.htm. Titles seen in result lists and **not opened**:
arXiv:2503.21462 (2-Selmer ranks of quadratic twists over ℚ), 2104.06732 (even parity Goldfeld, congruent number
curves), 2606.06024 (survey on Cohen–Lenstra heuristics), 2312.09091 (conjectures on the perfect cuboid),
2512.09170, 2603.19215, 2504.10992, 1203.1030, 1307.7030, 1009.1365, 1604.02709, 2305.13228, 1610.03430 (elliptic
curves in recreational number theory), math/0411600.
**Not searched** (time): Zenodo and GitHub afresh (I relied on the repository's record of them), MathPages, the
journals directly, MathOverflow, zbMATH/MathSciNet (no access). **Not done:** reading any paper in full; checking
hypotheses and years of the items marked "no".
