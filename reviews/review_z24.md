# z24 report

Written by an AI model (z24), not read by a person.

Started: Sat Nov 28 05:42:27 UTC 2026

Scope: experiments/research-pairing/xexc_geometry/ and xexc_prior_art/ (round 7, commit dcb1de8).

## 1. Re-runs (05:50 UTC)

Read each script first: they only print (no file writes; `sys.path` gets only their own folder `xexc_geometry/`).
Ran from the worktree root with `nice python3 -I`, output to `/home/claude/conductor/z24/*.out`:

| script | time here | diff against committed .txt | last line |
|---|---|---|---|
| `branch.py` | 0.7 s | identical | `# matches` |
| `qcheck.py` | 0.9 s | identical | `# matches` |
| `fibres.py` | 6.2 s | identical | `# matches` |

No `FAIL` line in any output. PARI 2.17.4 here (CI's version).

## 2. Independent recomputation of the branch data and invariants (06:04 UTC)

`/home/claude/conductor/z24/indep.py` (1.8 s), written from the prose of `XEXC_GEOMETRY.md` before reading
`xg_common.py`'s point code: the twelve forms over `Z[i]` in `(m,n,u,v)`, exact resultants and discriminants over
`Q(i)` (sympy `QQ_I`) for all 66 pairs, exact gcds for common points of three curves; points then located at 60
digits only to attach labels, and every pair count of the numerical list is asserted equal to the exact count.

- Classes: the eight graphs are `(1,1)`, the x-fibres `x = ±i` are `(1,0)`, the t-fibres `(0,1)`. Total branch class
  `(10,10)` for X5, X_exc and X_max alike.
- Exact: each of the 28 graph pairs meets in 2 distinct points (discriminant ≠ 0), hence transversally; no point
  lies on three graphs; 16 (graph, graph, fibre) concurrences, all of type `{0,8}+fibre` or `{L,U}+fibre`; no graph
  through `(±i, ±i)`. So: **60 points, 16 ordinary triple points, 44 nodes** (8 self-nodes of the `D_j`, 4 fibre
  crossings `(±i,±i)`, 32 crossings of `{0,8}` with `{L,U}`), nothing worse. `octic.py`: the 32 cross nodes lie over
  the roots of `m⁸ + 14m⁴n⁴ + n⁸` (all 16 resultants divide it over `Q(i)`). **Holds.**
- Pardini (normal cover; flat because a normal surface is Cohen–Macaulay; `π_*O = ⊕ L_T⁻¹`, `2L_T` = sum of the
  branch divisors on which `T` is −1), Künneth for `h^i(O(−a,−b))`:

  | | `h⁰,h¹,h²` of `O` | χ | K | K² | A1 points | e(normal) | e(resolution) | 12χ − K² |
  |---|---|---|---|---|---|---|---|---|
  | X5 | 1, 0, 111 | 112 | `π*O(3,3)` | 576 | 256 | 512 | 768 | 768 |
  | X_exc | 1, 0, 207 | 208 | `π*O(3,3)` | 1152 | 384 | 960 | 1344 | 1344 |
  | X_max | 1, 0, 2815 | 2816 | `π*O(3,3)` | 18432 | 2048 | 13312 | 15360 | 15360 |

  `e` is computed topologically (strata: open part, curves minus special points, special points, each counted with
  `|G|/|stabiliser|` preimages), not from Noether; adding one per A1 gives `c₂` of the resolution, and Noether's
  formula then holds in all three cases. This is a genuine check: if the triple points gave smooth points (the
  bundle's first, withdrawn version), `c₂(X5)` would be 704 and Noether would fail (576 + 704 ≠ 1344).
- Local types: over a node of one `D_j` (same inertia) `w² = ab`: A1; over a crossing with independent inertia:
  smooth; over a triple point with three independent inertia elements: `z₁² = a, z₂² = b` is smooth and
  `z₃² = αz₁² + βz₂² + …` is A1. A1 points are rational and Gorenstein, so χ, `p_g`, q, K² of the resolution are
  those of the normal cover and K stays `π*O(3,3)`, ample (pull-back of an ample class by a finite map): the
  normal covers are canonical models, the resolutions minimal of general type. **Holds.**
- q: `h¹(O(−a,−b)) ≠ 0` only if one of `a, b` is 0 and the other ≥ 2. A character with `a_T = 0` contains no graph
  and no x-fibre, so `b_T ≤ 1` (there are only two t-fibres); symmetrically. So `h¹ = 0` for **all** 31, 63, 1023
  characters, including the small ones `(1,0), (0,1), (1,1), (2,1), (1,2)`. **Holds** (the reason is structural:
  only two fibres in each direction).
- Quotient double covers `Y_T`: types re-derived by hand from `(a,b) = (k+ε_x, k+ε_t)`: X5 5 rational, 10 K3, 10+5+1
  general type; X_exc 15 rational, 10 K3, 12 properly elliptic (`p_g = 2`), 26 general type. Agrees with `branch.txt`.

### X5 against Auel–Singer, and which surface they treat

`magic_check.py`: with the four edge cells `(ma ± nb)², (na ± mb)²`, the five forms fill a 3×3 magic square with
centre F4 (8 arrangements = the dihedral group), and `m/n = (r₁+r₂)/(r₃+r₄)`, `a/b = (r₁+r₂)/(r₃−r₄)` recovers the
ratios from the edge roots (the needed relation `r₁² − r₂² = r₃² − r₄²` is "opposite edges sum to twice the
centre"). So X5 → V ⊂ P⁸ is birational onto Auel–Singer's V (V is a normal complete intersection, hence
irreducible). V has only A1 points and `ω_V = O_V(3)` (very ample); X5 has only A1 points and `K = π*O(3,3)` ample.
Both are therefore the canonical model of the same surface: **X5 ≅ V**. The numerical match is forced, and it is a
check of the branch-locus analysis, not independent evidence about V.

Auel–Singer, opened by me through a summarising reader (arXiv abstract, arXiv PDF v1, arXiv HTML v1, the PDF on the
first author's page): v1 only, 8 September 2026, unrefereed. V ⊂ P⁸ = all 3×3 magic squares of squares, complete
intersection of type (2,2,2,2,2,2), degree 64, **256 A1 points over Q(√2, i) = Q(ζ₈)**; Lemma 1.1 `ω = O_V(3)`,
general type; Theorem 2: `Ṽ` simply connected, `b₂ = 766`, torsion-free, **c₁² = 576, c₂ = 768**, H² odd unimodular
of signature (223, 543), **q = 0**; the Hodge diamond `1 / 0 0 / 111 544 111 / 0 0 / 1` (**p_g = 111**) is printed
in the author's PDF and missing from the arXiv HTML rendering; **χ(O) = 112 is not printed** (Noether); Theorem 1
Aut of order 2048; Proposition 3.1: 128 / 32 / 16 components of genus 0 / 5 / 49, degree 2 / 8 / 32. Every number of
the X5 row matches exactly. Independent second source: Bruin–Thomas–Várilly-Alvarado §7 give `K² = (n−5)²2^{n−2}`
and `c₂ = (n²−7n+16)2^{n−3}` for the resolution of a nodal complete intersection of `n−2` quadrics in Pⁿ: 576 and 768
at `n = 8`. The fields also match: nodes over the self-nodes need √2, over `(±i,±i)` need `i, √2`, over triple points
`i` only.

## 3. The q = 0 argument and what it excludes (06:05 UTC)

**Pardini route.** Recomputed above: `h¹ = 0` for every character of X5 (31), X_exc (63), X_max (1023). Holds, and
the resolution has the same q (rational singularities). Every quotient has `q = 0` (invariant forms) and every
intermediate cover of `X_max → P¹×P¹` is a quotient of X_max. A (Z/2)^k-cover of P¹×P¹ branched only on the twelve
curves is a quotient of X_max over C: `H₁(P¹×P¹ ∖ D; Z) = Z¹²/(rows (1,…,1,0,0,1,1), (1,…,1,1,1,0,0))`, so its
2-elementary quotient has rank 10 (P¹×P¹ is simply connected, Pic torsion-free). So "q = 0 for every (Z/2)^k-cover
branched on the twelve curves" holds. A dominant map from any of these surfaces to a curve of genus ≥ 1 would pull
back a non-zero holomorphic 1-form: excluded. **Holds.**

**Frobenius-gcd route: it is a proof, not only a heuristic**, under hypotheses that hold here:
(i) `q(X̃) = g(base) + dim Tr_{K/Q̄}(J_η)` for a fibration with connected fibres (here base P¹_y for X_exc, whose
fibres are connected because `x² + 1` is a square on the y-line; P¹_x for X5);
(ii) the C(y)/C-trace is the Q(y)/Q-trace B base-changed (the trace commutes with separable extension of the
constant field), so B is an abelian variety over Q;
(iii) Kani–Rosen: `J_η ~ ∏_T J(C_T)` over 31 characters, so `B ~ ∏ B_T` with `B_T` the trace of `J(C_T)`;
(iv) at a good fibre `(p, y₀)`: `B_K → J` and a quasi-inverse `J → B_K` extend over the smooth locus (homomorphisms
of abelian schemes over a normal base extend), so `B_{F_p}` is isogenous to a factor of `J(C_T)_{y₀}`; B has good
reduction at p because it is isogenous to a factor of `J_{y₀'}` for a rational lift `y₀'` with good reduction;
(v) hence `P_{B_T,p} | gcd_{y₀} P_{C_T(y₀)}`, and gcd = 1 at one prime forces `B_T = 0`.
The computational input is the exactness of PARI's `hyperellcharpoly` (tier D). What it does **not** see: factors
that are isotrivial but twisted (constant only after a ramified base change). `gcd_sensitivity.py`: on the pencil
s = x/t the j = 1728 factor `y² = 1 + s²t⁴` gives gcd 1 over the a-line at p = 41, 53, 61, 73, 89 (twisted), and a
common factor `x² − a_p x + p` over the a with `a(a²−1)` a square (where it becomes constant): the test detects
constant factors and is blind to twists, as the argument says. (At p ≡ 3 mod 4 a j = 1728 factor is supersingular
and every fibre gives `x² + p`, so such primes give false positives, never false negatives.)

Second implementation (`qgcd2.py`, own forms from the prose, X_exc over the y-line, 4 s): all 26 characters have
gcd 1 at p = 43 and at p = 59. At p = 61, 73, 89 the character `{0,8,L,U}` is blind, and at p = 47 `{0,8}`, `{L,U}`:
`qgcd3.py` shows that for `y² = F0F8LU` at p ≡ 1 (mod 4) only 1 to 3 distinct L-polynomials occur over all good
fibres (e.g. p = 53: one polynomial, factors `x² − 6x + 53` and `x² + 10x + 53`, i.e. `a_p ∈ {6, −10}`, the two
values ≡ p + 1 mod 16 in the Hasse interval): forced 2-power torsion, as `qcheck.py`'s docstring says; at
p = 43, 47, 59, 67 its gcd is 1 on both lines. So the warning in the docstring is accurate and the certificate at
p = 43 stands. **Holds** (tier D for the computation; the reduction to it is a written argument that holds).

**What q = 0 does not exclude** (gaps in the wording, not in the mathematics):
1. *Étale covers of `X̃_exc`.* None of the listed covers is étale over `X̃_exc`: `X_max → X_exc` is ramified exactly
   at the 256 A1 points over the eight self-nodes of the `D_j` (stabiliser `⟨σ_{j+}, σ_{j−}⟩` meets the kernel), and
   `X_exc → X5` at the 64 points over `(±i, ±i)`; on smooth models they are branched along (−2)-curves. `X̃5 = Ṽ` is
   simply connected (Auel–Singer), but `π₁(X̃_exc)` was not computed, and q = 0 for X_exc says nothing about q of
   its étale covers. For rational points (Chevalley–Weil) only those matter.
2. *2-covers branched elsewhere can have q > 0.* On the pencil s = x/t (Stein base `P¹_a`, `s = 2a/(a²−1)`), the
   double cover `X' = X_exc ×_{P¹_a} {w² = a(a²−1)}` maps onto an elliptic curve, so `q(X') ≥ 1`. It is branched
   along the degenerate fibres over `a ∈ {0, ±1, ∞}` (the curves `x = 0, ∞`, `t = 0, ∞`), which are reduced, so it is
   not étale; it is étale over the locus of distinct entries. `XEXC_GEOMETRY.md` §3 says the trivialising cover is
   ramified, but "q = 0 on the whole tower of 2-covers" (ROUND7 line 67, XEXC line 227) reads as if all 2-covers
   were covered.
3. *Node-branched abelian covers of V not coming from P¹×P¹.* Abelian covers of V étale outside the nodes are
   classified by the binary code of even sets of the 256 nodes (`H₁(Ṽ ∖ ∪E_i) = (Z/2)^{dim}` since `Ṽ` is simply
   connected and `E_i² = −2`). The intermediate covers of `X_max → X5` give a **5-dimensional** subcode, supported
   on the 192 nodes over the eight self-nodes and the four points `(±i,±i)` (derived here: the even set of
   `√f`, f a character of X_max modulo those of X5, is fixed by the parities `|f ∩ {j±}|` and `[x± ∈ f] + [t± ∈ f]`;
   the map is injective; X_exc is the 64-node word). The 64 nodes over the 16 triple points lie in no word of this
   subcode (the local group there, of order 16 with abelianisation (Z/2)³, is not abelian), and whether the full
   code is larger was not determined. So "every node-branched 2-cover of V has q = 0" is not shown.

Minor: ROUND7 line 52 says "The same holds for X5 and for the (Z/2)¹⁰-cover", after naming two arguments; for X_max
only the Pardini argument was made (no gcd test). [nit]

## 4. Fibre genus, pencils, isotrivial factors, E_a (06:06 UTC)

- **Rulings.** Fibre of X5 over general x: (Z/2)⁵-cover of P¹_t branched at the 10 roots of the five quadratics
  (8 graph points, `t = ±i`), all inertia of order 2: `2g − 2 = 32(−2) + 10·16 = 96`, **g = 49**. X_exc over x: the
  fibre splits in two (√(x²+1) is constant on it); over the Stein base P¹_y each component is the same (Z/2)⁵-cover,
  **g = 49**. By the exchange the same for t. **Holds.**
- **(1,1)-pencils.** `indep.py` recomputes the genus of all 1566 pencils with two base points among the 60 points
  (not on one fibre) by Riemann–Hurwitz on the general member (branch points: residual intersections with each
  branch curve, plus the exceptional curve over a base point when the sum of the inertia elements of the curves
  through it is non-zero; group = span of the inertia elements that occur): the distribution is identical to
  `branch.txt` §5 (4 pencils 49/97, 2 pencils 49/113, then 200, 64, 768, 128, 400 pencils of genus 97–113 on X5 and
  193–225 on X_exc). For s = x/t by hand: `F0|C = (1+s²)t²`, branch points 4 (F8) + 4 (L) + 4 (U) + 4 (fibres) = 16;
  X5: (Z/2)⁴ → 49; X_exc: (Z/2)⁵ → 97. **Holds.**
- **Overclaim: "no fibration of genus below 49" and "no multiple fibres"** (ROUND7 lines 67–68; XEXC line 227–228).
  Only the two rulings and the (1,1)-pencils based at two of the 60 points were examined. A fibration of X_exc is
  over P¹ (q = 0) and its fibres push forward to a rational family of curves of some class (a, b) on P¹×P¹; with
  `K·F = 3·deg·(a+b)` nothing above bounds the genus from below by 49 for classes other than (1,0), (0,1), (1,1).
  Kepler71's 21 line pencils of the del Pezzo model were not matched either (XEXC §8 says so). [fix]
- **Overclaim: "The only isotrivial factors have j = 1728"** (ROUND7 line 61; XEXC line 228). Shown: no hyperelliptic
  quotient of the x-fibre is isotrivial (210 cross-ratios, exact); the 26 quotient Jacobians have no constant
  factor (gcd test). Not shown: absence of *twisted* constant factors in the Jacobians of the genus-3 and genus-4
  quotients (the gcd test is blind to them, see section 3), and any statement about other pencils than s = x/t and
  the rulings. On X_max the x-fibre has four j = 1728 elliptic quotients (by hand). [fix]
- **E_a: proved, and not new.** `Jac(y² = F0·F8·F4) ~ E_a × E_a` over Q(m,n) follows from two exact facts, both in
  `XEXC_GEOMETRY.md` §3 and checked by `fibres.py`: `F0F8F4 = h(t²)` with `h` cubic, so the bielliptic genus-2 curve
  has Jacobian isogenous to `{y² = h(T)} × {y² = T·h(T)}` (standard); and `T³h(1/T) = h(T)`, so
  `(T, y) ↦ (1/T, y/T²)` is a Q-isomorphism between the two. The 46 Frobenius comparisons are a check, not the
  evidence. ROUND7 line 65–66 ("not proved") and `NOTES.md` line 46 (under "Tested") understate it: it is tier C.
  But E_a **is in the repository already**: it is `f0·g4·f8` (and, isomorphic to it, `w·f0·g4·f8`) of
  `G1_FULL_SYSTEM.md` Result 3 (`scripts/g1_full/global.py` lines 31, 34), and it is the first quotient written in
  `five_form_pairing/NOTES.md` line 91–92. What is new is that the two quotients are isomorphic, i.e. E_a has
  multiplicity 2; the Result 4 table (`G1_FULL_SYSTEM.md` line 224) counts "the other curves of Result 3" once. [fix]
- **A lead, outside the brief (tier D, not attempted):** `ea_open.py`, PARI `ellrank` on E_a at the nine open ratios
  and their partners: bounds `[1,1]` at (223,167), (609,200), (809,409) (and at 223,167's partner (195,28) `[1,3]`;
  (609,200), (809,409) are partners of each other), `[2,2]` at (627,364), (719,161), (991,263), `[1,3]` or `[2,4]`
  elsewhere. With multiplicity 2 and rank 1, the Demjanenko–Manin argument of Result 4 (two maps
  `C → E_a`: `T = t²` and `T = 1/t²`) applies in principle to the couples (195,28)~(223,167) and (609,200)~(809,409).
  Whether its height bound gives a listable range was not examined; nothing here changes a count.
- **Rank 0 of E_08, E_LU over C(x) and C(y).** Re-derived by hand for E_08: roots `±ix, ±i/x` of the quartic, j
  non-constant (cross-ratio `((x²−1)/(x²+1))²`), discriminant with six zeros of order 4 (x = 0, ∞, ±1, ±i): six I4,
  K3, Shioda–Tate `2 + r + 18 ≤ 20`, r = 0; over the y-line the base change is ramified at x = ±i: 8 I4 + 2 I8,
  χ = 4, `2 + r + 24 + 14 ≤ 40`, r = 0. E_LU is the −1 twist of E_08 (checked by hand: `X ↦ X − C²` maps
  `X(X+A²)(X+C²)` to `X(X−C²)(X−B²)` since `C² − A² = B²`). **Holds.**
- **Bombieri–Lang paragraph** (XEXC lines 238–239): "a curve of geometric genus ≤ 1 other than the (−2)-curves has
  K·C ≥ 3 and must pass through nodes or be singular" — the first half is right (`K·C = 3·deg·(a+b)`), the second
  does not follow from it (adjunction gives `C² = 2g − 2 − K·C < 0` for a smooth such curve, which is allowed).
  Delete "and must pass through nodes or be singular" or prove it. [nit] The finiteness of curves of genus ≤ 1 on
  X_exc from BTVA through the finite map X_exc → X5 ≅ V holds (the image of a curve of genus ≤ 1 has genus ≤ 1).

## 5. Prior art: what I could confirm (06:07 UTC)

All web reading below is through the same summarising reader the sub-agent used (WebFetch); it is a second
reading, not a page-by-page one. The Kepler71 repository was cloned read-only into
`/home/claude/conductor/z24/ext/kepler71` (commit `d18639c2982c981bdf66e9d1c82034b369668aef`, 26 September 2026,
the same commit as `PRIOR_ART.md`) and grepped; nothing in it was executed.

Confirmed:
- **Auel–Singer** (arXiv:2609.09351, v1 only, 8 September 2026): every item of `PRIOR_ART.md` finding 1 and §1.1
  that I asked about: V ⊂ P⁸ complete intersection (2,2,2,2,2,2), degree 64; 256 A1 over Q(√2, i) = Q(ζ₈);
  Lemma 1.1 (`ω = O_V(3)`, general type); Theorem 2 (simply connected, `b₂ = 766`, torsion-free, `c₁² = 576`,
  `c₂ = 768`, signature (223, 543), q = 0; Hodge diamond with 111/544/111 in the author's PDF, missing in the arXiv
  HTML); Theorem 1 (order 2048, `D₄ ⋉ μ₂⁹/μ₂`); Proposition 3.1 (128/32/16 components, genus 0/5/49, degree
  2/8/32); the projection `[F:G:H]` of degree 64; the rank-518 sublattice and the bound 544 (abstract); χ(O) not
  printed; the HTML's Gröbner basis shows five distinct quadrics (the rendering oddity the sub-agent noted); their
  introduction cites BTVA for "finitely many curves of genus 0 and 1".
- **Bruin–Thomas–Várilly-Alvarado** (arXiv:1912.08908, v3 12 October 2021, DOI 10.2140/ant.2022.16.1377):
  "algebraically quasi-hyperbolic" = finitely many curves of geometric genus 0 or 1; Theorem 1.5 is the statement
  for `X_ms ⊂ P⁸`; 256 nodes exceed `ℓ_min(8) = 217`; the argument is on the resolution. ROUND7 line 71–72 holds.
- **Stoll–Testa** abstract page: title "Curves on the surface of cuboids", DOI 10.1090/mcom/4238, 48 singular
  points (the invariants are not on the abstract page; not checked).
- **Kepler71**: `FABLE_BOMBIERI_LANG_V_2026-09-15.md` header and §2.1–2.4: the 4-nodal quartic del Pezzo model with
  four genus-5 branch curves, pairwise tangent at 8 points, `256 = 4·48 + 16·4`; the 21 line pencils (8 through
  triple points of genus 49, 12 of genus 129, the general one 321), non-isotriviality proved for 49 and 321 only;
  the "72 and 96" argument against a diagonal product-quotient; `84 + 27 = 111`. `FABLE_CLOSING_INFINITY` §2.1
  "Theorem A" and the correction at its line 9 (no ban on genus ≥ 2 fibrations over P¹; Chevalley–Weil without
  S-integrality fails), and the "loophole" paragraph (covers `W → V` étale over `V ∖ lines` with `q(W) > 0`).
  `FABLE_INTEGRAL_POINTS` header (one non-central S-unit cell gives finiteness; two give effective finiteness).
  All as `PRIOR_ART.md` §1.5 and §5.2 report them.

Not confirmed (not opened by me): Auel–Singer Theorem 3/§5 details (1204 curves, 256 + 416 + 384 + 148), Remarks
1.3, 5.2, A.2, Propositions 3.3–3.7, §4, Appendix A; BTVA Theorem 1.2 and the last page number 1405; Stoll–Testa's
invariants and §4; Beauville; Stoll 2007 (Theorem 8.6, Corollary 7.3); Katz–Rabinoff–Zureick-Brown; Stoll's
uniform bounds; Bremner 1999/2001; Várilly-Alvarado's survey; Evertse–Schlickewei–Schmidt; Kepler71's computations
(their Sage scripts were not run). The eight pages the sub-agent could not open I did not try.

Status corrections:
- ROUND7 line 78 "Published: the invariants of the surface (Auel–Singer)": it is an unrefereed arXiv preprint
  (v1). Say "In an unrefereed preprint". [nit]
- `PRIOR_ART.md` line 31 (finding 2: "assumes … that the normal model of X5 is V") and line 458 (§4 ("Whether q(X_exc) = 0 … is then
  the first thing to settle … the count ignores the singular points of the branch locus")) are superseded: X5 ≅ V
  (section 2 above) and `q(X_exc) = 0` with the singular points accounted for (`xexc_geometry/`). Add a pointer. [nit]
- The X_exc computation does close part of Kepler71's loophole: X_exc and X_max are étale over V minus nodes, and
  all 256 nodes lie on the "cell = 0" curves (e.g. over `(i, i)` two edge cells vanish; over the self-node `(0,0)`
  the cells `(na ± mb)²` vanish), so they are covers étale over Kepler71's U, with q = 0. That is a fair positive
  sentence to add; it is not in either note.

## 6. Verdicts, replacement text, LEDGER rows, CI lines (06:09 UTC)

| claim | verdict |
|---|---|
| X5 = (Z/2)⁵-cover branched on 8 octahedral graphs + fibres `x = ±i`, `t = ±i`; X_exc = (Z/2)⁶-cover on the same 12 curves | holds |
| branch locus: 16 ordinary triple points, 44 nodes, nothing worse | holds (exact, two implementations) |
| X5: q 0, p_g 111, χ 112, K² 576, c₂ 768, 256 A1; X_exc: 0, 207, 208, 1152, 1344, 384; general type | holds (Pardini + topological Euler number + Noether; K ample) |
| X5's numbers match Auel–Singer | holds, and more: X5 ≅ V (birational + both canonical models); χ = 112 is not printed there |
| q = 0 by `h¹` of all characters, on X_exc, X5, X_max, every quotient and intermediate cover | holds |
| Frobenius gcd as a second proof | holds as a proof (trace argument), computation tier D; blind to twisted constant factors |
| no dominant map to a curve of genus ≥ 1 from these surfaces | holds; does **not** extend to étale covers of X_exc, to 2-covers branched elsewhere (counterexample with q ≥ 1), or to node-branched covers outside the 5-dim subcode — wording must say so |
| both rulings genus 49; pencils x/t, xt genus 49 on X5, 97 on X_exc | holds |
| "no fibration of genus below 49", "no multiple fibres" | holds with gaps: only rulings and (1,1)-pencils examined |
| isotrivial factors only with j = 1728 | holds with gaps: only the hyperelliptic quotients of the rulings (and constant factors) were excluded |
| `Jac(y² = F0F8F4) ~ E_a²` "not proved", "possibly new" | the isogeny is proved (tier C); E_a is not new (`f0·g4·f8` of Result 3); its multiplicity 2 is |
| E_08, E_LU rank 0 over C(x), C(y) | holds |
| finitely many curves of genus 0 or 1 on X_exc (via BTVA) | holds (BTVA Theorem 1.5 confirmed; X_exc → V finite) |
| Prior art (Auel–Singer, BTVA, Kepler71 statements) | holds for every item I opened (section 5); "published" should be "unrefereed preprint" |

### Exact replacement text

1. `ROUND7_NOTES_2026-11-27.md` lines 48–49, replace "The X5 line equals … as far as the search went." with:
   > X5 is isomorphic to the surface V ⊂ P⁸ of 3×3 magic squares of squares of Auel–Singer (arXiv:2609.09351,
   > unrefereed preprint): the edge parametrisation is a birational map X5 → V, and both normal models have only A1
   > points and ample canonical class, so both are the canonical model (review z24). The X5 line must therefore agree
   > with their Theorem 2 (q = 0, h^{1,1} = 544, p_g = 111, c₁² = 576, c₂ = 768, 256 A1 points; χ = 112 by Noether,
   > not printed there), and it does: a check of the branch-locus analysis. No source was found for the X_exc line.
2. Same file, lines 50–55 (from "**The main question.**" to "not available anywhere in this tower."), replace with:
   > **The main question.** `q(X_exc) = 0`, by two arguments: vanishing of `h¹` for all 63 characters (Pardini), and
   > the K/k-trace: the gcd of the Frobenius polynomials over the good fibres of X_exc → P¹_y is 1 at p = 43 for all
   > 26 characters of positive genus, so no constant factor, given PARI's characteristic polynomials. The first
   > argument also gives `q = 0` for X5 and for the `(Z/2)¹⁰`-cover X_max branched on the twelve curves separately,
   > hence for every (Z/2)^k-cover of P¹ × P¹ branched on them (all are quotients of X_max), which includes every
   > Gaussian-descent cover and every pull-back of multiplication by 2 on the pair curves. So **no dominant map to a
   > curve of genus ≥ 1 exists from X_exc, from X5, from any quotient, or from any of these covers.** None of them
   > is étale over the smooth model of X_exc (they ramify at nodes). Not covered: étale covers of X_exc (`π₁` not
   > computed); 2-covers branched along other curves (the double cover by `√(a(a²−1))` on the pencil `s = x/t`
   > maps onto an elliptic curve, so it has `q ≥ 1`); node-branched covers of X5 outside the 5-dimensional family of
   > double covers inside X_max.
3. Same file, lines 59–62 (from "1,560 other pencils" to "ramify along degenerate fibres."), replace with:
   > the other 1,560 pencils of (1,1)-curves with two base points among the 60 crossing points have genus 97 to 113 on
   > X5 and 193 to 225 on X_exc; no line of (1,1)-forms contains three branch graphs; other fibrations were not
   > classified. No hyperelliptic quotient of a fibre of the rulings is isotrivial and none of their Jacobians has a
   > constant factor; on the pencil `s = x/t` the factor `y² = F8` is isotrivial with `j = 1728` (the
   > congruent-number curve of `2s`), with a trivialising cover ramified along degenerate fibres. Twisted constant
   > factors of the genus-3 and genus-4 quotients were not examined.
4. Same file, lines 65–66, replace the bullet with:
   > **Multiplicity 2 of E_a.** `Jac(y² = F0·F8·F4)` is isogenous over `Q(m, n)` to `E_a²`,
   > `E_a: y² = 2S(T+1)(n²T+m²)(m²T+n²)`: the sextic is `h(t²)` and `T³h(1/T) = h(T)` (exact; the 46 Frobenius
   > comparisons are a check). E_a is the curve `f0·g4·f8` of Result 3 of `G1_FULL_SYSTEM.md`, and `w·f0·g4·f8` is
   > isomorphic to it; what is new is the multiplicity 2, which the table of Result 4 does not list.
5. Same file, lines 67–68, replace "General type with ample canonical class, `q = 0` on the whole tower of 2-covers,
   no fibration of genus below 49, no multiple fibres, no constant factor." with:
   > General type with ample canonical class; `q = 0` on every (Z/2)^k-cover branched on the twelve curves; among the
   > rulings and the (1,1)-pencils no fibre genus below 49 and no multiple fibre; no constant factor in the fibres of
   > the rulings.
6. Same file, line 78: replace "Published:" with "In an unrefereed preprint (arXiv v1, 8 September 2026):".
7. `xexc_geometry/XEXC_GEOMETRY.md` §0, after "to a curve of genus >= 1.**" insert:
   > None of these covers is étale over the smooth model of X_exc (they ramify at nodes, section 6.2); étale covers
   > of X_exc and 2-covers branched along other curves are not covered (the double cover by √(a(a²−1)) on the
   > pencil s = x/t of section 3 has q ≥ 1).
8. Same file, lines 142–143, replace "I did not find E_a in the table … **To be checked against the repository before
   use.**" with:
   > E_a is the curve `f0·g4·f8` of Result 3 of `G1_FULL_SYSTEM.md` (`scripts/g1_full/global.py`), and `w·f0·g4·f8`
   > there is isomorphic to it by `w ↦ 1/w`; the table of Result 4 counts it once. A factor of multiplicity 2 is what
   > Demjanenko–Manin needs.
9. Same file, lines 227–228, replace "General type with ample K, q = 0 on the whole tower of 2-covers, … ramified
   along the degenerate curves." with:
   > General type with ample K; q = 0 on every (Z/2)^k-cover branched on the twelve curves; among the rulings and
   > the (1,1)-pencils no fibre genus below 49 and no multiple fibre; no constant factor in the fibres of the
   > rulings; the one isotrivial factor found (j = 1728, pencil s = x/t) has a trivialising cover ramified along the
   > degenerate curves. Other fibrations, and twisted constant factors of the genus-3 and genus-4 quotients, were not
   > examined.
10. Same file, lines 238–239: delete "and must pass through nodes or be singular".
11. `xexc_geometry/NOTES.md` line 46: move the bullet to "Proved" as
    > Jac(y² = F0F8F4) ~ E_a² over Q(m,n): bielliptic decomposition of y² = h(t²) and T³h(1/T) = h(T) (exact);
    > Frobenius comparison in 46 of 46 (ratio, prime) cases as a check. E_a = `f0·g4·f8` of `G1_FULL_SYSTEM.md`.
    and in line 69 delete "whether E_a is already used in the repository under another name;".
12. `xexc_prior_art/PRIOR_ART.md` line 31 and line 458: append "(Settled since: X5 ≅ V, review z24; `q(X_exc) = 0`
    with the singular points of the branch locus accounted for, `xexc_geometry/`.)"

### LEDGER rows

Tier C (written proof that holds):
- | X5 (the five-form surface: the (Z/2)⁵-cover of P¹×P¹ branched on eight (1,1)-graphs of octahedral Möbius maps
  and the fibres x = ±i, t = ±i, whose union has 16 ordinary triple points and 44 nodes) is isomorphic to Auel–Singer's
  surface V; 256 A1 points, q = 0, p_g = 111, χ = 112, K² = 576, c₂ = 768. X_exc (adjoining √(m² + n²)): 384 A1,
  q = 0, p_g = 207, χ = 208, K² = 1152, c₂ = 1344. Both minimal of general type, K = π*O(3,3) ample on the normal
  model. q = 0 also for the (Z/2)¹⁰-cover branched on the twelve curves separately, so no (Z/2)^k-cover branched on
  them and no quotient maps dominantly to a curve of genus ≥ 1 (not released) | `experiments/research-pairing/xexc_geometry/XEXC_GEOMETRY.md` §1–2, `branch.py` | Pardini (tier E); `branch.py` exact in Q(ζ₂₄); review z24: second implementation (exact resultants over Q(i), topological Euler number, Noether in all three cases, birational map X5 → V); Auel–Singer's numbers for V (tier E) |
- | `Jac(y² = F0·F8·F4) ~ E_a²` over Q(m, n), E_a = `f0·g4·f8` of Result 3: a factor of multiplicity 2 of the
  fibre's Jacobian (not released) | `XEXC_GEOMETRY.md` §3, `fibres.py` §5 | identities exact (PARI); 46 Frobenius comparisons; review z24 |
- | E_08 and E_LU have rank 0 over C(x) and C(y) (Shioda–Tate; 6 I4, resp. 8 I4 + 2 I8) (not released) | `XEXC_GEOMETRY.md` §3, `fibres.py` §3 | the Kodaira types by the script's rule; those of E_08 rederived by hand in review z24 |

Tier D (computed):
- | The Frobenius-gcd certificate for q = 0: gcd 1 at p = 43 for all 26 characters of positive genus, X_exc over the
  y-line and X5 over the x-line; with the K/k-trace argument it excludes a constant factor of the fibre's Jacobian
  (not released) | `xexc_geometry/qcheck.py` | proposed CI line; review z24's second implementation (`qgcd2.py`, p = 43, 59) |
- | Pencils: the two rulings have genus 49 on X5 and X_exc; of the 1566 (1,1)-pencils based at two of the 60
  crossing points, 6 have genus 49 on X5 and none has genus below 97 on X_exc; the symmetry group of the branch
  configuration has order 64 (not released) | `branch.py` §3–5 | review z24 (`indep.py`: the same distribution) |
- | Rank bounds of E_08, E_LU, E_mix, E_c1, E_c2, E_a at the 18 exceptional ratios with p ≤ 9 (PARI `ellrank`) (not
  released) | `fibres.py` §6 | none |

Tier E:
- | Structure of normal abelian covers (`π_*O = ⊕ L_χ⁻¹`, building data) | R. Pardini, *Abelian covers of algebraic
  varieties*, J. reine angew. Math. 417 (1991) 191–213 | Quoted from memory (sub-agent `geo`, review z24); not opened |
- | The surface of magic squares of squares has finitely many curves of geometric genus 0 or 1 (Theorem 1.5) |
  N. Bruin, J. Thomas, A. Várilly-Alvarado, Algebra Number Theory 16 (2022), doi:10.2140/ant.2022.16.1377
  (arXiv:1912.08908) | The statement and §7, by AI models through a summarising reader (sub-agent `prior`, review z24) |
- Existing Auel–Singer row, "Read how": add "Theorem 2, Lemma 1.1, Theorem 1 and Proposition 3.1 read again by
  review z24 through a summarising reader (the Hodge diamond from the author's PDF; it is missing in the arXiv HTML)".

### CI lines (times here, PARI 2.17.4)

    python3 -I experiments/research-pairing/xexc_geometry/branch.py | diff - experiments/research-pairing/xexc_geometry/branch.txt   # 0.7 s
    python3 -I experiments/research-pairing/xexc_geometry/qcheck.py | diff - experiments/research-pairing/xexc_geometry/qcheck.txt   # 0.9 s
    python3 -I experiments/research-pairing/xexc_geometry/fibres.py | diff - experiments/research-pairing/xexc_geometry/fibres.txt   # 6.2 s; prints ellrank bounds, PARI-version sensitive

If the conductor wants the independent check in the tree: `z24/indep.py` (1.8 s, sympy + mpmath) and
`z24/magic_check.py` (< 1 s) print only; they would need a committed output to diff against.

## 7. Questions a geometer would pose next

1. **π₁ and H₁ of `X̃_exc`.** `X̃_exc` blown up at the 64 fixed points is the double cover of `Ṽ` branched on 64
   disjoint (−2)-curves; `Ṽ` is simply connected. Is `X̃_exc` simply connected? (`H₁` is finite since q = 0.) Only
   étale covers matter for Chevalley–Weil; none is known.
2. **The code of even sets of the 256 nodes of V** (= `H¹(Ṽ ∖ ∪E_i, Z/2)`, all abelian covers of V étale off the
   nodes). X_max gives a 5-dimensional subcode on the 192 nodes over the self-nodes and `(±i,±i)` (X_exc is its
   64-node word). Is that the whole code? Are the 64 triple-point nodes, or all 256, an even set (the cuboid
   analogue, where the all-node double cover has q = 4)? What is q of each such double cover? Computable from the
   lattice spanned by the 256 E_i inside Auel–Singer's rank-518 sublattice.
3. **Brauer group.** `H¹(Q, Pic X̃_exc)` and the transcendental part (`p_g = 207`, `b₂ = 1342`,
   `h^{1,1} = 928`); whether the twists `m² + n² = d·□`, `d ≠ 1, 2`, have an empty Brauer–Manin set — that would be
   the pairing conjecture's "weak form" as a statement about X_exc's twists.
4. **Fibrations and isotriviality.** Classify the fibrations of `X̃_exc` (isotropic nef classes F with small `K·F`),
   at least those from Kepler71's 21 line pencils; is there an isotrivial one (Serrano: equivalent to being a
   quotient of a product with diagonal action)? Do the genus-3 and genus-4 quotients have twisted constant factors?
5. **Curves of genus ≤ 1 on X_exc.** BTVA gives finiteness, not a list. Known: 128 conics, 384 (−2)-curves. Do the
   graphs `t = ±x^{±1}` and the other dihedral graphs (genus 5 on X5, Auel–Singer's `Z_5`) split on X_exc into
   curves of lower genus? Are there curves of genus ≤ 1 through the 64 smooth points over `(±i,±i)`?
6. **The exchange quotient** `X_exc/⟨x ↔ t⟩` and the quotients by partner∘exchange and the diagonal subgroup:
   `p_g` from the trace on `H⁰(K)` (Pardini's eigensheaves are explicit), singularities, Kodaira dimension;
   `Aut(X_exc)` beyond the 4096 lifted elements. (On X5 the lifted group of order 2048 is all of `Aut(V)` by
   Auel–Singer's Theorem 1, since X5 ≅ V.)
7. **Generic ranks** of `E_mix` (≤ 6 over C(x), ≤ 14 over C(y)), `E_c1`, `E_c2`, `E_a` and of the four simple
   genus-2 Jacobians over Q(x); a uniform Demjanenko–Manin statement needs these first.
8. **The E_a lead** (section 4): Demjanenko–Manin on E_a at (223,167) and (609,200)~(809,409), where PARI gives
   rank exactly 1; check the bounds with a second program before relying on them.

## Final (06:10 UTC)

Bottom line: the geometry holds. I recomputed the branch configuration (exactly: 16 ordinary triple points, 44
nodes) and all invariants of X5, X_exc and X_max by a second implementation, with the Euler number computed
topologically so that Noether's formula is a real check (it holds in all three). X5 is isomorphic to Auel–Singer's
V (birational edge parametrisation, both canonical models), so the match of invariants is forced; I confirmed their
numbers (χ = 112 is not printed there). q = 0 holds by Pardini for every character; the Frobenius-gcd test is a
valid second proof through the K/k-trace (I reran it independently at p = 43, 59). Overclaims to fix: "q = 0 on the
whole tower of 2-covers" (only covers branched on the twelve curves; a 2-cover branched on degenerate curves has
q ≥ 1; étale covers and other node-branched covers not treated), "no fibration of genus below 49" and "only
isotrivial factors with j = 1728" (only the scanned pencils). E_a² is proved, not just tested, and E_a is already
`f0·g4·f8` of Result 3; its multiplicity 2 is new and gives a Demjanenko–Manin lead at two couples of open ratios.
Not checked: Auel–Singer's §3–5 beyond Proposition 3.1, the other theory papers, Kepler71's computations,
`π₁(X_exc)`, the even-set code. No count changes; nothing was edited in int13, pushed or posted.
