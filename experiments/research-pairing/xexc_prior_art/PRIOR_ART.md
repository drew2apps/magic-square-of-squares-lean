Written by an AI model, not read by a person.

# Prior art on the geometry of the 3×3 magic square of squares, and on the theory the X_exc reduction would lean on

Compiled on 27 November 2026 by the sub-agent `prior`. It is a literature search; no computation was run. Every
statement below is a paraphrase. Papers were read through an automated page reader (WebFetch) that returns a summary
made by a small model, so theorem numbers and figures are "as the reader returned them" unless marked otherwise; two
readings of the same paper that agree are marked "two readings". The Kepler71 notes were cloned and read directly
(they are in Russian; commit `d18639c`, 26 September 2026). Sources that could not be opened are named as such, and
nothing is quoted from them. Items marked "from memory" are standard facts recalled by the model and not checked
against a page in this session. The full list of searches and pages is in `NOTES.md`.

Names of surfaces. `V`: the surface of 3×3 magic squares of squares in `P^8` (Auel–Singer's name; `X_ms` in
Bruin–Thomas–Várilly-Alvarado; `M` in Várilly-Alvarado's survey). `Ṽ`: its minimal resolution. `X5`, `X_exc`: the
five-form surface and the exceptional surface of the coordinator's brief.

---

## 0. The ten findings that matter most for the X_exc reduction

1. **The invariants of `V` are published** (Auel–Singer, arXiv:2609.09351, Sept. 2026, Theorem 2 and Lemma 1.1; two
   readings): `Ṽ` is of general type, simply connected, `q = 0`, `p_g = 111`, `h^{1,1} = 544`, `K² = 576`, `c_2 = 768`
   (so `χ(O) = 112` by Noether's formula; the paper does not print `χ`), `V` has 256 nodes and `K_V = O_V(3)`.
2. **`K²(X_exc) = 1152 = 2·576`** in the brief's count. That is what a double cover of `V` branched only at nodes
   would have. It fits the following remark, which is this agent's and is not from a source: on `X5` the function
   `m² + n²` vanishes to even order along every divisor (the cover `X5 → P^1 × P^1` is ramified along `x = ±i`
   through `F4` alone), so `X_exc → X5` is a double cover that is unramified in codimension one, and the pairing
   conjecture says that of all its quadratic twists (`m² + n² = d·□`) only `d = 1, 2` carry rational points.
   A consistency check, also this agent's arithmetic: the brief's branch locus for `X5` has class `(10,10)`, so
   `K = O(3,3)` pulled back and `K² = 32·18 = 576`, the published `K²` of `V`. Not checked by computation; it
   assumes the brief's description of the branch locus, that the normal model of `X5` is `V`, and "unramified in
   codimension one" is over that normal model only.
3. **The model for exactly this situation is the cuboid surface** (Beauville, "A tale of two surfaces", Adv. Stud.
   Pure Math. 74 (2017), §2; Stoll–Testa, arXiv:1009.0388v3, §4): the cuboid surface `S̄` (`K² = 16`, `p_g = 7`,
   `q = 0`, 48 nodes) has a smooth double cover `Y` branched exactly at the 48 nodes with `q = 4`, `p_g = 7`,
   `K² = 32`, and `Y` is a quotient of a product of two genus-5 curves (the modular curve `X(8)`), mapping to a
   product of genus-2 curves. There the branch locus of `S̄ → P^1 × P^1` is of product type. For `V` the published
   notes say it is not (finding 5), and the brief's count gives `q = 0` for `X_exc`; the analogy is a thing to
   test, not a result.
4. **Finiteness of curves of genus 0 and 1 on `V` is a theorem** (Bruin–Thomas–Várilly-Alvarado, Algebra Number
   Theory 16 (2022), Theorem 1.5): `V` is algebraically quasi-hyperbolic. The curves are not listed; no
   Bombieri–Lang statement is proved by anyone.
5. **A public, unrefereed, AI-written notebook already contains much of the "structure" of the brief** (GitHub
   `Kepler71/magic-square-of-squares`, notes of 14–15 September 2026): `V` as a `(Z/2)^4`-cover of a 4-nodal quartic
   del Pezzo surface (a compactification of `P^1 × P^1`) branched on four genus-5 curves; eight non-isotrivial
   fibrations of `V` with fibres of genus 49; the statement that `q = 0` forbids dominant maps from `V` or any
   quotient to curves of genus ≥ 1; a numerical argument that `Ṽ` is not a diagonal product-quotient with canonical
   singularities; the splitting `p_g = 111 = 84 + 27`; and a reduction of "Bombieri–Lang for `V`" to a statement
   about specialisation of ranks. See section 1.5.
6. **No source was found** for: the surface `X_exc`; the statement "all solutions have `m² + n²` a square or twice a
   square"; a description of the five-form surface by eight graphs of octahedral Möbius maps and four fibres; any
   node-branched double cover of `V`; a Brauer group of `V`; any refereed use of Chabauty, descent or Brauer–Manin
   on the nine-square problem. Searches are listed in `NOTES.md`.
7. **Stoll's theorem** (Algebra Number Theory 1 (2007), Theorem 8.6, with Corollary 7.3): a curve with a non-constant
   morphism to an abelian variety `A` with `A(k)` finite and `Sha(k, A)` without non-trivial divisible elements has
   its rational points cut out by finite abelian descent, equivalently by the Brauer–Manin obstruction. It is a
   statement about one curve at a time.
8. **Uniform Chabauty** needs rank ≤ g − 3: Stoll (hyperelliptic, over `Q`): at most `33(g−1)+1` points for rank 0;
   Katz–Rabinoff–Zureick-Brown (any curve, over `Q`): at most `84g² − 98g + 28`. For genus 3 and rank 0 that is 67
   (resp. 490); for genus 4 and rank ≤ 1 about 130 (resp. 980). These bound the number of points; they do not
   determine them.
9. **Bombieri–Lang for surfaces is known only through maps to curves of genus ≥ 2 or to abelian varieties.** With
   `q = 0` and `π_1 = 1`, neither applies to `Ṽ` (Auel–Singer say so; Stoll–Testa say the same for the cuboid
   surface).
10. **The fibration by the ratio `m : n` is the "G1 family" of the Kepler71 notes**, and its genus-49 fibre and the
    five-form test are already credited to them in this repository (`G1_FULL_SYSTEM.md`).

---

## 1. The surface

### 1.1 Statement, dimension, equations

- A. Bremner, *On squares of squares II*, Acta Arith. 99 (2001), 289–308 (PDF opened; introduction): eliminating
  the three parameters of the general magic square from the nine "entry is a square" conditions gives a surface cut
  out by six quadrics in `P^8`. The paper says the surface is hard to analyse and does not determine its type; it
  does not mention Lang's conjecture. With six entries squared one gets three quadrics in `P^5`, a K3 surface when
  smooth.
- A. Bremner, *On squares of squares*, Acta Arith. 88 (1999), 289–297: **could not be opened** (two addresses
  failed). What is said about it here is second-hand (Kepler71's literature note, which says it was read in full
  there, and Auel–Singer): the square with seven square entries; a family with centre zero over
  `Q(i, √(µ³ − µ))`.
- A. Várilly-Alvarado, *The geometric disposition of Diophantine equations* (survey; NSF public-access copy opened;
  the copy carries no journal reference), §4.2–4.3: the surface `M ⊂ P^8` has dimension 2 and 256 ordinary double
  points; its desingularisation has Kodaira dimension 2. Lang's conjecture (his Conjecture 4.1) is stated; for
  surfaces the exceptional set is finitely many curves of genus 0 or 1. Theorem 4.2 there is the
  Bruin–Thomas–Várilly-Alvarado finiteness. Conjecture 4.3: `n × n` magic squares of distinct squares exist for all
  `n ≥ n_0`, expected `n_0 = 4`.
- A. Auel, B. Singer, *The algebraic geometry of 3-by-3 magic squares of squares*, arXiv:2609.09351v1 (8 September
  2026; arXiv HTML opened in three passes, and the PDF on the first author's page; unrefereed preprint).
  - §1.1: `V ⊂ P^8` is a complete intersection of type `(2,2,2,2,2,2)`, degree 64, with 256 `A_1` points defined
    over `Q(ζ_8)`. The projection to three coordinates is a map `V → P^2` of degree 64. Remark 1.3 (as returned):
    a weighted model with a degree-256 map to `P^2`, the Lucas parametrisation. The paper does not describe `V` as
    an abelian cover with named branch lines (as returned by the reader).
  - Lemma 1.1: `ω_V = O_V(3)` by adjunction; the nodes are resolved crepantly; `Ṽ` is of general type. Ampleness
    or minimality is not stated in the lemma (as returned).
  - After Lemma 1.1 and in the introduction: general type makes the scarcity of solutions consistent with
    Bombieri–Lang; the conjecture would put the rational points in finitely many curves and points, which would
    not by itself settle the problem, because one needs the specific open set `U` of distinct entries to have no
    rational points.
  - Theorem 1: the geometric automorphism group has order 2048, sign changes `(μ_2^9)/μ_2` extended by the dihedral
    group of the square; proof by Gale duality (§1.2).
  - Theorem 2 (§2): `Ṽ` simply connected; Hodge diamond `1 / 0 0 / 111 544 111 / 0 0 / 1`; `b_2 = 766`; torsion-free
    cohomology; `c_1² = 576`, `c_2 = 768`; `H²` odd unimodular of signature `(223, 543)`. End of §2: `Alb(Ṽ)` is a
    point, so there are no non-trivial maps to abelian varieties.
  - Theorem 3 and §5: geometric Picard group torsion-free, `518 ≤ ρ ≤ 544`; the rank-518 lattice is spanned by 1204
    explicit curves (256 exceptional, 416 from split hyperplane sections, 384 and 148 from lines on quartic del
    Pezzo and cubic surfaces). Remark 5.2: the authors expect `ρ = 544`. No discriminant was returned by the reader.
  - Proposition 3.1 and Remark 3.2: the locus of non-distinct entries has 176 smooth components over `Q`: 128
    conics (three distinct entries), 32 curves of genus 5 and degree 8 (five distinct), 16 curves of genus 49 and
    degree 32 (seven distinct). Propositions 3.6, 3.7: further components of genus 17 (degree 16), genus 5 and
    genus 1 (degree 4) in coordinate sections and over `Q(i, √3)`, `Q(√−2)`.
  - Propositions 3.3–3.5: the section `M = 0` (centre zero) splits over `Q(i)` into 16 curves isomorphic to
    `y² = x³ − x`; for a congruent number `d` there are infinitely many points of `U` with centre zero over
    `Q(i, √d)`.
  - §4: coordinate projections: 126 quartic del Pezzo surfaces (5 isomorphism classes), 126 cubic surfaces, 14
    octic K3 surfaces up to automorphism (Bremner's has Picard rank 20; the one carrying the seven-square example
    has rank 19), dodecic K3 and Enriques surfaces.
  - Appendix A: `V` contains no lines. Remark A.2: whether the 128 conics are all the conics on `V` is left open.
  - Not in the paper (as returned, and as recorded independently in Kepler71's literature note from the TeX
    source): no Brauer group; no fibration of `V`, no Mordell–Weil rank, no Chabauty or descent; no description of
    the Lang exceptional set. The introduction proposes, as a programme, the Brauer group of `Ṽ` and the étale
    Brauer–Manin set of `U`, and notes that because `Ṽ` is simply connected any étale input must come from covers
    ramified along the complement of `U`.

### 1.2 Curves of genus 0 and 1

- N. Bruin, J. Thomas, A. Várilly-Alvarado, *Explicit computation of symmetric differentials and its application to
  quasihyperbolicity*, Algebra Number Theory 16 (2022), 1377–1405, arXiv:1912.08908 (PDF opened). Theorem 1.5: the
  surface `X_ms ⊂ P^8` is algebraically quasi-hyperbolic (finitely many curves of genus 0 or 1). Method (§3, §7):
  Bogomolov's symmetric differentials, with the contribution of nodes computed after Wahl; 256 nodes exceed the
  threshold of 217 that the method needs for a complete intersection of six quadrics in `P^8`. The paper does not
  list the curves, does not compute the exceptional locus and does not give the invariants of `X_ms` (as returned).
  Unconditional.
- Same paper, Theorem 1.2 (cuboid surface, 48 nodes): apart from van Luijk's 32 conics every curve of genus 0
  passes through at least seven nodes; curves of genus 1 through at least two. Remark 1.3 credits a result of
  García-Fritz and Urzúa (Math. Z. 296 (2020), 573–593; not opened).

### 1.3 What was not found about `V`

No source found, in the searches listed in `NOTES.md`, for: the Brauer group of `Ṽ` or of `U`; `H^1(Q, Pic)`; the
full Picard lattice; a list of the curves of genus 0 and 1; any elliptic or genus-2 fibration of `Ṽ` in a refereed
or arXiv paper; any paper on magic squares of squares by Stoll, Skorobogatov, van Luijk, Festi, Ulas or Browning
(Bruin and Várilly-Alvarado appear only through the 2022 paper and the survey).

### 1.4 The model: the surface of perfect cuboids

- M. Stoll, D. Testa, arXiv:1009.0388v3 (author's PDF dated 24 February 2025 opened; the arXiv page gives the title
  as "Curves on the surface of cuboids" and DOI 10.1090/mcom/4238; earlier versions were titled "The surface
  parametrizing cuboids").
  - §1–2: `S̄ ⊂ P^6`, complete intersection of four quadrics, 48 nodes; the minimal desingularisation `S` is minimal
    of general type with `K² = 16`, `p_g = 7`, `q = 0`, `χ = 8`, `h^{1,1} = 64`, `c_2 = 80`; `S̄` is the canonical
    model. Theorem 1 / Proposition 4: `Aut` has order 1536, an extension of `S_4` by sign changes.
  - Theorems 8 and 10: `Pic S` is free of rank 64 (equal to `h^{1,1}`), generated by 140 explicit curves (48
    exceptional, 32 conics, 60 curves of genus 1), discriminant `−2^28`; the curves are defined over `Q(i, √2)`;
    `H^1(Q, Pic S) = 0` (Magma), so the algebraic Brauer group is constant. Corollary 9: no curves of odd degree.
    The proof reduces, through the Galois and automorphism actions, to the hyperplane class not being divisible by
    2.
  - §7, Theorems 15–17, Corollary 18: all integral curves of degree at most 6 (in the sense `C·K ≤ 6`) are the
    known ones. Question 19: is every curve of geometric genus ≤ 1 one of them? If yes, Bombieri–Lang would give
    finitely many rational boxes up to scaling. The paper notes that Faltings' theorem on subvarieties of abelian
    varieties does not apply to `S`.
  - §4: Beauville's construction made explicit: `X: u² = 2xy, v² = x² − y², w² = x² + y²` is a genus-5 model of
    `X(8)`; `G_0 = (Z/2)^3` (the kernel of `PSL_2(Z/8) → PSL_2(Z/4)`) acts by sign changes; `S̄ ≅ (X × X)/G_0`
    over `Q(i)` but not over `Q`; `S̄/G_0` is the quadric `a_1² + a_2² + a_3² = c²`, which is `P^1 × P^1` over
    `Q(i)`; `Y = (X × X)/G_0^+` is a smooth double cover of `S̄` ramified exactly at the 48 nodes and maps to a
    product of two copies of the genus-2 curve `y² = 2(x^5 − x)`; over `Q` the surface is a quotient of a Weil
    restriction, with a moduli interpretation (an elliptic curve over `Q(i)` with level-4 structure and a
    compatibility on 8-torsion). The authors use `Y` only to bound intersection numbers of curves of low genus
    with the exceptional divisor (Lemmas 20–21); they draw no conclusion on rational points from it.
  - §6: the K3 quotient (three quadrics in `P^5`, 12 nodes), Picard rank 20, discriminant `−32`.
- A. Beauville, *A tale of two surfaces*, arXiv:1303.1910 (PDF opened), §2: for a genus-5 curve `C` given by three
  quadrics `u² = a, v² = b, w² = c` in two variables, `(Z/2)^2` acts freely; `X = (C × C')/(Z/2)^2` is étale over a
  product of genus-2 curves, with `q = 4`, `p_g = 7`, `K² = 32`; its canonical map is 2-to-1 onto a complete
  intersection of four quadrics in `P^6` with 48 nodes; one member is the cuboid surface. Remark 3: these surfaces
  carry an irrational pencil of genus 2. No arithmetic consequence is drawn.
- E. Freitag, R. Salvati Manni, *Parameterization of the box variety by theta functions*, Michigan Math. J. 65
  (2016), 675–691, arXiv:1303.6495 (abstract only): the cuboid surface is a modular variety, defined over `Q(i)`.
  According to Stoll–Testa's introduction it is a divisor in a Siegel modular variety covered by a product of
  modular curves, which bounds the degree of unibranch rational curves by 176.
- R. van Luijk, *On perfect cuboids*, undergraduate thesis, Utrecht, 2000: **not opened** (PostScript). Known here
  only through Stoll–Testa and Bruin–Thomas–Várilly-Alvarado, who credit it with the automorphism group, the 32
  conics and the known curves of genus 1.
- Beukers–van Geemen on the cuboid surface: no page found; Stoll–Testa do not cite it (as returned).

**What the model shows.** For the cuboid surface the invariants, the Picard group with its Galois action and the
triviality of the algebraic Brauer–Manin obstruction are all known, the surface is covered (with ramification only
at nodes) by a product of curves of genus 5, and the problem is still open: the cover is defined over `Q(i)`, and
rational points lift only to twists, of which there are infinitely many. The same caveat is stated for `V` in the
Kepler71 note `FABLE_BOMBIERI_LANG_V` (§2.4, last paragraph): a product cover would help only if it were étale, or
if the twists could be bounded.

### 1.5 The Kepler71 notes (GitHub, unrefereed, written with several AI models)

`github.com/Kepler71/magic-square-of-squares`, 83 commits, last on 26 September 2026 (cloned and read; the README
calls it a lab notebook and says the problem is not solved there). The repository already cites it for the G1
family, the genus-2 curve `F0·F8·L` and the rank-two note. The notes below had not been cited; each carries its own
status line ("proved", "proved (software)", "from memory"), and none has had an outside review.

- `FABLE_BOMBIERI_LANG_V_2026-09-15.md`, §2.1: with the four corner cells `1 ± p`, `1 ± q` squares one gets two
  conics `x_1² + x_2² = 2`, `y_1² + y_2² = 2`; `D = {x_1² + x_2² = 2t², y_1² + y_2² = 2t²} ⊂ P^4` is a quartic del
  Pezzo surface with exactly four nodes, isomorphic to the product of the conics away from them; `V → D` is a
  `(Z/2)^4`-cover branched exactly on the four curves `B_ij = {x_i² + y_j² = t²}` of class `−2K_D` and genus 5,
  which are pairwise tangent at 8 points with no triple points; the 256 nodes are `4·48 + 16·4` (over tangency
  points and over the nodes of `D`). On `P^1 × P^1` the branch curves are of bidegree `(4,4)` with four nodes: not
  of product type. Status there: proved with software (Sage).
- §2.2: pencils of lines in the parameter plane `P^2` of the Lucas parametrisation give 21 fibrations: through each
  of the 8 triple points of the nine lines, connected fibres of genus 49 (a `(Z/2)^6`-cover of `P^1` with 7 branch
  points; Kani–Rosen count `20 + 15 + 12 + 2`), non-isotrivial; through each of the 12 double points, genus 129;
  through a general point (the slope pencil through the centre), genus 321 (a `(Z/2)^8`-cover with 9 branch
  points). Four of the eight genus-49 fibrations correspond to their "six-cell triples"; the other four were not
  used there.
- §2.3 and `FABLE_CLOSING_INFINITY_2026-09-14.md`, §2.1 ("Theorem A"): a smooth projective surface with `q = 0`
  has no dominant rational map to a curve of genus ≥ 1 and no non-constant map to an abelian variety, and the same
  holds for every surface it dominates; with Auel–Singer's `q = 0` and `π_1 = 1` this is applied to `V` and all
  quotients `V/H`. A correction in the same file (from a second model's review) notes that this does not forbid
  fibrations over `P^1` with fibres of genus ≥ 2, and that Chevalley–Weil needs integrality. The note names the one
  loophole left: a cover `W → V`, étale over the open set of interest, with `q(W) > 0`; no candidate was found
  there (only covers of `P^2` branched along the nine lines were considered).
- §2.4: a numerical argument that `Ṽ` is not the minimal resolution of a diagonal quotient `(C × D)/G` with
  canonical singularities (`K² = 576` and `e = 768` force incompatible values 72 and 96 of
  `(g_C − 1)(g_D − 1)/|G|`); the formulas are marked "from memory". Non-canonical quotients, mixed quotients and
  "dominated by a product" are listed as not excluded; by a criterion attributed to Serrano (from memory) the
  first two are equivalent to the existence of an isotrivial fibration.
- §2.4 (Hodge): the characters of `(Z/2)^8` correspond to even subsets of the nine lines; `H^{2,0}` is the sum of
  84 pieces from double planes branched on six lines (K3) and 9 pieces from double planes branched on eight lines
  (`p_g = 3`): `84 + 27 = 111`, agreeing with Auel–Singer.
- §1 and §3: a census of all 76 114 slopes with denominator at most 500 (rank 0 of elliptic factors, Chabauty in
  genus 2, two-cover descent, bielliptic quadratic Chabauty), 45 left open; all rank-0 closures use 22 of the 126
  elliptic factors of a slope curve, all isomorphic over `Q(k)` to pull-backs of the family
  `E_{m,n}: y² = x(x + m²)(x + n²)` (called there the extremal rational elliptic surface `X_4422`), plus two
  families `E^±` from six cells; "Bombieri–Lang for `V`" in explicit form (the rational points are the 256 trivial
  points and the points of 128 conics) is reduced to a statement (Ш′) on specialisation, which is said not to
  follow from any finite list of factors with at most six cells (two slopes, 204/247 and 333/442, have all those
  ranks positive).
- `FABLE_INTEGRAL_POINTS_2026-09-14.md`: finiteness of `S`-integral points (one non-central cell an `S`-unit) by an
  elementary argument; the hypotheses of Corvaja–Zannier and Levin are checked and found not to help.
- `SUMMARY_2026-09-12.md`: the G1 family in parameters `(m, n, p)` is said to coincide with a family of A.
  Wesolowski (multimagie.com, 2019) and with a classical parametrisation; its fibre factor `B(m,n)` is 2-isogenous
  to `E_{m², n²}`; genus formula `1 + 2^{k−1}(k − 2)` for `k` extra squares on a line (5, 17, 49).
- `NOVELTY_CHECK_2026-09-12.md`: their own check; it classes as known the two-complementary-pairs lemma (Boyer,
  Morgenstern), the conic parametrisation (Morgenstern; Pierrat–Thiriet–Zimmermann; Auel–Singer), the genera 0, 1,
  5, 17, 49 (Auel–Singer; Riemann–Hurwitz), and reports that a search of the Auel–Singer source for Chabauty,
  Selmer, descent and Mordell–Weil rank finds nothing.

**Comparison with the brief** (this agent's reading; nothing here was computed).
- Brief item 1 (branch locus as eight graphs of octahedral Möbius maps and four fibres): not in the notes, which
  use a different `P^1 × P^1` (the two corner diagonals) and four irreducible genus-5 branch curves. No source
  found.
- Brief item 2 (invariants): for `V` itself they are published. For `X_exc` no source; see finding 2.
- Brief item 3 (genus 49, Jacobian decomposition by characters): the genus and the decomposition method are in the
  notes and in Auel–Singer's Proposition 3.1 (the 16 components of genus 49 of the degenerate locus are curves of
  the same genus; whether they are the same kind of cover was not checked). The brief's pair curves are of the
  shape `y² = x(x − a²)(x − c²)`, the shape of `E_{m,n}`; the brief's "six `I_4` fibres" K3 is consistent with a
  quadratic base change of `X_4422` (from memory, not checked).
- Brief item 4 (pencils of `(1,1)`-curves through two branch graphs): to be compared with the 21 line pencils of
  the notes before anything is called new.
- Brief item 5 (`q = 0` for quotients, no maps to curves of genus ≥ 1): for `V` and its quotients this is the
  notes' Theorem A plus Auel–Singer's `q = 0`. For `X_exc`, which is a cover and not a quotient, it does not
  follow; this is exactly the loophole the notes name.

### 1.6 Other unrefereed or peripheral items

- `dzoba/magic-squares-of-squares` (GitHub): **could not be opened** (page fetch failed; clone asks for
  credentials). `REFERENCES.md` records, second-hand, a symmetric-differential route and a count of elliptic
  quotients of a genus-5 pencil.
- thyrgle, blog post of 16 May 2026: an elementary sieve on the centre; no geometry.
- arXiv listing search: **the arXiv search pages refuse automated fetches**, so the 2024–2026 listing was searched
  only through the web search engine. Found: Auel–Singer (2609.09351); Rome–Yamagishi (2406.09364, `n ≥ 4` by the
  circle method); Hill (2510.08286, a claimed proof, see `HILL_NOTE.md`); Kominers (2607.19416) and Müller
  (2504.16260) on Euler magic matrices; an arXiv paper 2604.05459 on Hilbert cubes in the squares (title only);
  2512.09170 ("Magic Gems", polyhedral, title only). No 2024–2026 preprint on the geometry of the 3×3 surface other
  than Auel–Singer was found.

---

## 2. Curves and descent on this problem

- J. P. Robertson, *Magic squares of squares*, Math. Mag. 69 (1996), 289–293: **not opened** (no free copy found).
  Second-hand (Wikipedia's article; Auel–Singer Propositions 3.3–3.4 cite it for the congruent-number link): the
  problem is equivalent to three three-term progressions of squares with a common difference whose middle terms
  are in progression, to three rational right triangles of equal area with hypotenuse squares in progression, and
  to a condition on points of a congruent-number curve. The Lean library of this repository contains these
  reformulations.
- Bremner 2001 (opened): sixteen configurations of six square entries up to symmetry, each with a one-parameter
  family; elliptic curves over `Q(λ)` of rank 1 (torsion `Z/4`) and rank 2 for two configurations; the surface of
  configuration III is a smooth K3 of Picard number 20, with 24 conics and 32 lines, all rational curves of even
  degree, Néron–Severi group generated by 20 divisors (12 over `Q`); a seventh square was found only at the known
  example; an infinite family with eight squares over `Q(√3)`; for one family a rank-0 curve of conductor 48
  closes the question, and for another a curve of genus 3 has finitely many points which are believed, not proved,
  to be the two obvious ones. Heights and Kuwata's theorem give the ranks; no Chabauty.
- Seven squares: Auel–Singer (§4.2, as read in Kepler71's note and by the reader) place the known example in a
  fibre over a rational point of the rank-19 octic K3 and call the seventh square a coincidence there. Buell's
  hourglass search is cited by Bremner 2001 (the bound was garbled by the reader and is not reproduced). Chaffin's
  and Morgenstern's bounds are in `REFERENCES.md`.
- Rank conditions on a hypothetical solution: Kepler71 `RESULT_RANK_TWO_NECESSARY` and rheard (already in
  `REFERENCES.md`).
- Chabauty, descent, Mordell–Weil sieve on the nine-square problem: found only in the Kepler71 notes (elliptic
  Chabauty on edge sections, Chabauty and Bruin–Stoll two-cover descent on genus-2 factors, bielliptic quadratic
  Chabauty for `(15, 8)`, a joint sieve, Cassels–Tate pairings on 2-Selmer groups) and in this repository. No
  refereed or arXiv paper found.
- Brauer–Manin on this problem: only the programme in Auel–Singer's introduction. No computation found.
- The curves that occur are multi-quadratic covers of the line. The closest refereed work is on "diagonal" curves
  of genus 5 (intersections of three diagonal quadrics in `P^4`, i.e. `(Z/2)^4`-covers of `P^1` branched at five
  points, Jacobian isogenous to a product of five elliptic curves): E. González-Jiménez, X. Xarles, *Five squares
  in arithmetic progression over quadratic fields*, arXiv:0909.1663 (title seen in search only);
  E. González-Jiménez, *Covering techniques and rational points on some genus 5 curves*, Contemp. Math. 649,
  arXiv:1311.5759 (abstract only); M. Stoll, *Diagonal genus 5 curves, elliptic curves over `Q(t)`, and rational
  diophantine quintuples*, Acta Arith. (DOI 10.4064/aa180416-4-10), arXiv:1711.00500 (abstract only). The 32
  genus-5 components of Auel–Singer's `Z_5` are of this kind (this agent's inference from genus and degree, not
  checked). No paper was found treating the genus-17 or genus-49 analogues.
- Semi-magic and bimagic: Lucas (1891) proved there is no 3×3 bimagic square, as cited by Auel–Singer; the Parker
  square is semi-magic with repeated entries (Wikipedia). Nothing on descent for these was found or looked for
  beyond that.
- Boyer's survey (Math. Intelligencer 27 (2005)), Guy's D15, Sallows, Gardner: not opened in this session; they are
  expository and are listed with their statuses in `REFERENCES.md`. They are not expected to contain geometry, but
  that is not verified.

---

## 3. Theory the project wants to lean on

### (a) Stoll, *Finite descent obstructions and rational points on curves*, Algebra Number Theory 1 (2007), 349–391, arXiv:math/0606465

(arXiv PDF opened in two passes; journal data from memory.) Throughout `k` is a number field.

- Definitions (§5, Definition 6.1): `X(A_k)^{f-cov}`, `^{f-sol}`, `^{f-ab}` are the adelic points (with connected
  components collapsed at the infinite places, the "bullet" version) that survive all torsors under finite étale,
  finite solvable, finite abelian group schemes. `X` is "good" if the closure of `X(k)` is the first set, "very
  good" if it is the third; "excellent with respect to" a class of coverings if `X(k)` equals the corresponding
  set.
- Corollary 7.3: for a curve `C`, the Brauer set equals the finite-abelian-descent set.
- Corollary 8.1: `C` of genus ≥ 1 with Jacobian `J`, `J(k)` finite and `Sha(k, J)_div = 0`: `C` is excellent with
  respect to abelian coverings; if `C(k)` is empty this is explained by the Brauer–Manin obstruction.
- Proposition 8.5: if `C → X` is a non-constant morphism from a curve to a variety that is excellent with respect
  to all, solvable or abelian coverings, then so is `C`.
- **Theorem 8.6**: if `C → A` is a non-constant morphism over `k` to an abelian variety with `A(k)` finite and
  `Sha(k, A)_div = 0`, then `C` is excellent with respect to abelian coverings: `C(A_k)^{f-ab}_• = C(k)`. Example
  given: `k = Q` and `A` modular of analytic rank 0 (there both hypotheses are theorems). Corollary 8.8: the
  modular curves `X_0(N)`, `X_1(N)`, `X(N)` of positive genus over `Q`.
- Theorem 8.2: for a finite subscheme `Z ⊂ C`, an adelic point in the finite-abelian set that lies in `Z` at a set
  of places of density 1 is a rational point of `Z`.
- Proposition 8.4: if all twists of one covering of `C` are excellent, `C` is excellent with respect to all (or
  solvable) coverings.
- Conjecture 9.1 (the main conjecture): every smooth projective geometrically connected curve over a number field
  is very good. In genus ≥ 2 this is excellence with respect to abelian coverings, and it implies that the
  Brauer–Manin obstruction is the only obstruction to rational points on curves.

Bearing here. Each pair curve is an elliptic curve over `Q`, hence modular, so on a fibre where one pair curve has
`L(E, 1) ≠ 0` (which is more than algebraic rank 0 found by descent) Theorem 8.6 applies unconditionally to the genus-49 fibre and to every quotient mapping to that curve: its rational
points are exactly the adelic points that survive finite abelian descent. That is a statement that an obstruction
exists in principle, fibre by fibre; it gives no algorithm with a bound and nothing uniform in the ratio. The
theorem says nothing about surfaces. For a surface, the equality of the descent obstruction and the étale
Brauer–Manin obstruction (Skorobogatov; Demarche; 2009) and Poonen's example where it is insufficient (Ann. of
Math. 2010) are recalled from memory and were not opened.

### (b) Bruin–Stoll

- *Two-cover descent on hyperelliptic curves*, Math. Comp. 78 (2009), arXiv:0803.2052 (abstract only): an algorithm
  producing a finite set of unramified covers of a hyperelliptic curve such that every rational point lifts to one
  of them; an empty set proves there are no rational points. It is the "fake 2-Selmer set" computation.
- *The Mordell–Weil sieve: proving non-existence of rational points on curves*, DOI 10.1112/S1461157009000187
  (LMS J. Comput. Math., inferred from the DOI), arXiv:0906.1934 (abstract only): the sieve as a general method; for genus 2, local information also at bad
  primes. That it needs generators of a finite-index subgroup of the Mordell–Weil group is from memory, not from
  the abstract. Stoll 2007, §9, reports the experiment on small genus-2 curves in which the sieve succeeded on all
  1 492 curves left by 2-descent (conditionally for 42).
- Related, already in `REFERENCES.md`: Creutz–Viray–Voloch (arXiv:1602.04097), Bruin's elliptic Chabauty,
  Flynn–Wetherell covering collections.

### (c) Abelian descent for `(Z/2)^k`-covers of `P^1`

No general theorem specific to multi-quadratic covers of the line was found in the one search made. What exists:
Stoll's Proposition 8.4–8.5 and Theorem 8.6 apply (a multi-quadratic cover maps to each of its hyperelliptic and
elliptic quotients); the worked literature is the genus-5 diagonal case of section 2 (covering collections, then
elliptic Chabauty over a multi-quadratic field); and the two-cover descent of (b) is itself a descent through a
`(Z/2)^k`-cover. A search for Brauer–Manin computations on such curves returned only those papers and unrelated
ones. The classical work on intersections of two quadrics and Châtelet surfaces (Colliot-Thélène, Sansuc,
Swinnerton-Dyer) concerns surfaces of negative Kodaira dimension and is recalled from memory only.

### (d) Uniform Chabauty

- M. Stoll, *Uniform bounds for the number of rational points on hyperelliptic curves of small Mordell–Weil rank*,
  arXiv:1307.1773v6 (PDF opened; J. Eur. Math. Soc. 21 (2019), from memory). Theorem 9.1 (also stated as 1.4, as
  returned): `C` hyperelliptic of genus `g ≥ 3` over `Q`, rank `r ≤ g − 3`. Then `#C(Q) ≤ 33(g − 1) + 1` if `r = 0`
  and `#C(Q) ≤ 8rg + 33(g − 1) − 1` if `r ≥ 1` (the abstract prints `+ 1` in the second bound; the reader noted the
  difference and it was not resolved here). Over a number field of degree `d` a bound depending on `d, g, r`
  exists. Corollary 9.4: a rational torsion packet has at most `33(g − 1) + 1` points.
- E. Katz, J. Rabinoff, D. Zureick-Brown, *Uniform bounds for the number of rational points on curves of small
  Mordell–Weil rank*, DOI 10.1215/00127094-3673558 (Duke Math. J., inferred from the DOI), arXiv:1504.00694v3
  (PDF opened).
  Theorem 1.1: any smooth proper geometrically connected curve of genus `g ≥ 3` over a number field of degree `d`
  with rank at most `g − 3` has at most `N(g, d)` rational points; `N(g, 1) = 84g² − 98g + 28`. Theorem 1.2: the
  same bound for the rational points of a torsion packet, with no rank hypothesis.
- What they would give here. Genus-3 hyperelliptic quotient of rank 0: at most 67 points (Stoll), 490 (KRZB).
  Genus-4 hyperelliptic quotient of rank ≤ 1: at most 100 (rank 0) or 130 or 132 (rank 1) by Stoll, 980 by KRZB.
  The genus-49 fibre itself, if its Jacobian had rank ≤ 46: at most 196 910. Three cautions: (i) these bound the
  number of points and do not show that the known degenerate points are all of them; (ii) the rank hypothesis has
  to hold on every fibre, and ranks vary; (iii) when a quotient has rank 0 its points map to torsion and can be
  found directly, so the uniform bound adds nothing there. Dimitrov–Gao–Habegger (in `REFERENCES.md`) removes the
  rank hypothesis at the price of a non-explicit constant depending on the rank.

### (e) Bombieri–Lang for surfaces, and the known cases

- Statement (Wikipedia's article opened; Várilly-Alvarado's survey §4.2; Auel–Singer cite Hindry–Silverman): on a
  surface of general type over a number field the rational points are not Zariski dense; in Lang's refined form the
  exceptional set is the union of the curves of genus 0 and 1.
- Known cases (from memory unless a source is named):
  - a surface with a dominant map to a curve of genus ≥ 2: the points lie on finitely many fibres (Faltings 1983);
  - subvarieties of abelian varieties: G. Faltings, *Diophantine approximation on abelian varieties*, Ann. of Math.
    133 (1991), and *The general case of S. Lang's conjecture*, Barsotti Symposium, Perspect. Math. 15 (1994),
    175–182 (the second reference is confirmed from Stoll–Testa's bibliography): the rational points of
    `X ⊂ A` lie on finitely many translates of abelian subvarieties contained in `X`. Consequence: if the Albanese
    map of a surface is generically finite onto its image and `q ≥ 3`, the image is a surface in an abelian variety
    of larger dimension that is not a translate of an abelian surface, so its rational points lie on finitely many
    curves (translates of elliptic curves) and points, and the rational points of the surface are not dense. With
    `q = 2` and a surjective Albanese map nothing follows. With `q = 1` one gets a map to an elliptic curve only.
  - Neither applies to `Ṽ` (`q = 0`, simply connected): stated by Auel–Singer (end of §2 and introduction) and by
    the Kepler71 notes; Stoll–Testa say the same of the cuboid surface.
- Chevalley–Weil would transport either case through an étale cover; `Ṽ` has none. For a cover that is étale only
  away from a closed set (nodes, or the degenerate curves), rational points lift to infinitely many twists unless
  integrality bounds them; this is said in the Kepler71 notes and is the content of the cuboid example.

---

## 4. One page: what is known, what the X_exc reduction adds, what could be claimed

**Already known (published or public).**
- `V` is a surface, a complete intersection of six quadrics in `P^8` (Bremner 2001), with 256 nodes, of general
  type (Várilly-Alvarado's survey; Auel–Singer Lemma 1.1), algebraically quasi-hyperbolic
  (Bruin–Thomas–Várilly-Alvarado, Theorem 1.5), with `q = 0`, `π_1 = 1`, `p_g = 111`, `K² = 576`, `c_2 = 768`,
  automorphism group of order 2048, `518 ≤ ρ ≤ 544` (Auel–Singer, Theorems 1–3, unrefereed preprint).
- Its degenerate curves have genus 0, 5, 49 (and 1, 17 in special sections); the only known curves of genus ≤ 1
  carry degenerate squares or centre zero (Auel–Singer §3).
- Bombieri–Lang is named as the expected explanation by Várilly-Alvarado and by Auel–Singer; nobody proves any
  case of it for `V`, and Auel–Singer point out that it would not by itself settle the problem.
- In public notes that are unrefereed and written with AI models (Kepler71): `V` as a `(Z/2)^4`-cover of a nodal
  del Pezzo surface; 21 fibrations by pencils of lines including eight of genus 49; no dominant map from `V` or a
  quotient to a curve of genus ≥ 1; partial exclusion of a product-quotient structure; a census of the slope
  fibration; the family the repository calls G1, with its five-form local test.
- For the cuboid surface, the analogous programme is complete on the geometric side (Stoll–Testa: Picard group,
  trivial algebraic Brauer–Manin obstruction, low-degree curves; Beauville: product structure of a node-branched
  double cover) and the arithmetic problem is still open.
- The theory: Stoll's Theorem 8.6 for single curves; uniform Chabauty for rank ≤ g − 3; Faltings for subvarieties
  of abelian varieties.

**What the X_exc reduction adds, if its inputs hold** (none of this was verified by this agent).
- A conditional localisation: under the pairing conjecture every solution lies on one explicit surface `X_exc`,
  on which the exchange and partner maps act. No source found for the conjecture, for the localisation or for
  `X_exc`.
- An explicit description of the five-form surface as a `(Z/2)^5`-cover of `P^1 × P^1` branched on eight graphs of
  octahedral Möbius maps and four fibres. No source found. Since Auel–Singer determine the whole automorphism
  group, the exchange and partner maps are, if `X5` is birational to `V`, elements of a known group; only their
  description in these coordinates would be new.
- The reading in finding 2: `X_exc → X5` is unramified in codimension one, so the pairing conjecture is a
  statement about which quadratic twists of a node-branched double cover of `V` have rational points. This is the
  kind of cover that Auel–Singer's introduction and the Kepler71 notes say any étale-type obstruction on `V` must
  use, and the kind that gives `q = 4` for the cuboid surface. No source found that constructs such a cover of
  `V`. Whether `q(X_exc) = 0`, as the brief's count suggests, is then the first thing to settle, because the
  analogy with cuboids suggests the opposite and the count ignores the singular points of the branch locus.

**What could be claimed as new, conservatively.**
- "No source was found, in the searches listed in `NOTES.md`, for the surface `X_exc`, for the pairing conjecture,
  for the statement that it confines all solutions to `X_exc`, or for the octahedral description of the branch
  locus." That sentence is the strongest that the search supports. The search was one session of web queries by an
  AI model; arXiv's own search could not be used; Bremner 1999, Robertson 1996, Boyer 2005, van Luijk's thesis and
  the dzoba repository were not opened.
- Not to be claimed as new: the invariants or general type of `V`; `q = 0` and its consequence for maps to curves;
  the genus 49 of the fibres and the method of decomposing their Jacobians; fibrations of `V` by curves of genus
  49; the elliptic factors of the shape `y² = x(x − a²)(x − c²)`; the G1 family; the idea that only ramified covers
  can carry an obstruction; the comparison with Bombieri–Lang.
- To be compared before any claim: the brief's pencils of `(1,1)`-curves against the 21 line pencils of the
  Kepler71 notes; the brief's fibre (a `(Z/2)^5`-cover with ten branch points) against their fibre (a
  `(Z/2)^6`-cover with seven branch points), both of genus 49; the invariants of `X_exc`, once corrected, against
  `2χ(V) − k/4` for a double cover branched at `k` nodes (with `χ(V) = 112` this is `224 − k/4`; the brief's bound
  `p_g ≤ 207` with `q = 0` would need `k ≥ 64`; this arithmetic is this agent's and was not checked against a
  model of the surface).

**What was not done.** No computation. No verification of any cited theorem beyond reading. The Auel–Singer paper
was read through a summarising reader and through another AI's notes, not page by page. The claims attributed to
the Kepler71 notes are their authors' claims with their own status labels; none was re-derived.

---

## 5. Added at the coordinator's request: unit equations and the centre of the square

**The statement asked about** (the coordinator's, of this evening; not verified by this agent). In Lucas form with
centre `c = e²`, for `x ∈ {a, b, a+b, a−b}` the Gaussian integer `g_x = t + is` (with `e² − x = s²`, `e² + x = t²`)
has norm `2e²`, and `y_x = g_x²/(2e²)` is a rational point of the unit circle with real part `x/e²`. The relation
`a + b = (a+b)` becomes a six-term linear relation among `y_a^{±1}, y_b^{±1}, y_{a+b}^{±1}`, whose terms are
supported on the Gaussian primes dividing `e`. If every proper vanishing subsum is degenerate, the theorem of
Evertse, Schlickewei and Schmidt gives: the number of primitive squares of nine distinct squares (or of the
seven-square configurations `c, c ± a, c ± b, c ± (a+b)`) whose centre is divisible only by a given set of `r` primes
`≡ 1 (mod 4)` is finite and bounded in terms of `r` alone.

### 5.1 The theorem, from a page that opened

J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, *Linear equations in variables which lie in a multiplicative
group*, Ann. of Math. 155 (2002), no. 3 (the Annals page appears in the search results; the text read is the arXiv
copy, arXiv:math/0409604, which carries no journal line). Theorem 1.1, as returned by the reader:

- `K` an algebraically closed field of characteristic 0; `Γ` a subgroup of `(K*)^n` of finite rank `r` (it has a
  finitely generated subgroup of rank `r` with torsion quotient); `a_1, …, a_n ∈ K*`.
- The equation `a_1x_1 + … + a_nx_n = 1` has at most `A(n, r) = exp((6n)^{3n}(r + 1))` solutions `x ∈ Γ` that are
  non-degenerate, meaning that no non-empty subsum `Σ_{i∈I} a_ix_i` vanishes.
- The bound depends on `n` and `r` only, not on the coefficients or the field.
- A remark in the paper: with a result of David and Philippon the bound improves to `exp((r + 1)·exp(c_1 n))` for
  an absolute constant `c_1`.

So the formula in the coordinator's message is confirmed, with `r` the rank of the subgroup of `(K*)^n`, not of a
subgroup of `K*`.

Two remarks of this agent on applying it (arithmetic, not checked against the coordinator's derivation). (i) The
relation is homogeneous with six terms; dividing by one term gives the theorem's shape with `n = 5`. (ii) The
points `y_x` lie in the group of rational points of the unit circle supported at the primes of `e`, which has rank
`r` (one generator for each prime `≡ 1 (mod 4)`, torsion of order 4: L. Tan, *The group of rational points on the
unit circle*, Math. Mag. 69 (1996), 163–171, as cited on Wikipedia's page of that name; the paper itself was not
opened). Three such points give a subgroup of `(K*)^5` of rank at most `3r`, so the bound would read
`exp(30^{15}(3r + 1))`. The theorem counts non-degenerate solutions only; the claim about vanishing subsums is the
coordinator's and was not checked here.

### 5.2 What exists that is close

- **Kepler71 notes** (unrefereed, AI-written; read directly). These contain finiteness statements by unit
  equations, with a different hypothesis and without a bound uniform in the number of primes.
  - `THEOREM_INFINITY_CONSTRAINTS_2026-09-14_FROM_CODEX.md`, §3 part C: for a finite set `S` of primes, only
    finitely many normalised squares (centre 1, cells `1 ± p`, …, nine distinct squares) have both cells of an
    opposite pair `1 + p`, `1 − p` equal to `S`-units. Proof: the two-term unit equation `U + V = 1` with
    `U = (1+p)/2`, `V = (1−p)/2`, then Faltings on a genus-5 curve for each `p`. The note remarks that for an
    integer square the hypothesis holds when the primes of the centre's root and of the roots of that pair lie in
    `S`.
  - `FABLE_INTEGRAL_POINTS_2026-09-14.md`, Lemma 1, Theorems 1 and 2: if `c` and `2 − c` are rational squares and
    `c` is an `S`-unit, then `c` lies in a finite effectively computable set; the proof takes `α = X + iZ` of norm
    2 in `Q(i)` (the same Gaussian element as `g_x/e`) and a two-term unit equation over `Q(i)`. Hence one
    non-central cell an `S`-unit gives finiteness (through Faltings, ineffective), and two independent cells give
    effective finiteness. §3 of the same note checks the hypotheses of Corvaja–Zannier and Levin on `P²` minus the
    nine lines, on a quadric and on `V`, and mentions a three-term unit equation
    `(1+p) + (1+q) − (1+p+q) = 1` (citing Evertse and van der Poorten–Schlickewei from memory). §4 says that this
    constrains a hypothetical infinite family and is not a global result.
  - Difference from the statement asked about: there the hypothesis is on a cell divided by the centre (so on the
    primes of an entry and of the centre together); here it is on the centre alone, the equation has six terms in
    unit-circle points, and the bound is uniform in `r`. Neither the six-term relation, nor a hypothesis on the
    centre alone, nor the Evertse–Schlickewei–Schmidt bound appears in the notes (keyword searches listed in
    `NOTES.md`).
- **K. Brown, MathPages "Magic Square of Squares"** (kmath417; opened): the centre `e²` makes `2e²` a sum of two
  squares in four ways; Proposition 1 there, as returned, concludes that the root of the centre has more than two
  distinct prime factors `≡ 1 (mod 4)`. That is a lower bound on `r`; no finiteness statement, no unit equation,
  no Gaussian integers.
- **O. Cain, arXiv:1908.03236** (PDF opened): the hourglass conditions as three representations of `2e²`
  (Corollary 2.1), a complex parametrisation (Lemma 3.1), and a reformulation by Gaussian integers in which the
  magic condition is the vanishing of a sum of imaginary parts of fourth powers (Theorems 3.2, 4.1). No unit
  circle, no unit equation, no finiteness result.
- Seen in search results, not opened: J. Cilleruelo, A. Granville, *Lattice points on circles, squares in
  arithmetic progressions and sumsets of squares*, arXiv:math/0608109; V. Ziegler, *On the number of solutions to
  S-unit equations*, arXiv:2609.15487 (abstract only: an effective bound linear in `|S|` for the three-term
  equation when the height of the constant term is large; three terms only, so not applicable as it stands).

### 5.3 Outcome

No source found, in the searches listed in `NOTES.md` (six web queries, five pages, and keyword searches of the
Kepler71 notes and of this repository), for any of: a unit or `S`-unit equation with more than two terms applied to
magic squares of squares; finiteness of magic squares of squares, or of the seven-square configurations, with
centre supported on a fixed set of primes; a bound depending only on the number of primes of the centre; the
formulation by rational points of the unit circle with a linear relation among them; Laurent's theorem or
Mordell–Lang for tori applied to this problem; the surface of magic squares viewed inside a torus; linear relations
among cosines of Pythagorean angles in this context (the search returned only work on rational multiples of `π`,
which is the torsion case). What does exist is the weaker, differently hypothesised finiteness in the Kepler71
notes, which should be cited next to any statement of this kind.

Not done: the coordinator's derivation was not checked; Evertse–Schlickewei–Schmidt was read through the
summarising reader, not page by page; Tan's paper, the Annals page itself, and the literature on unit equations
beyond these searches (Evertse–Győry's book, Amoroso–Viada's later bounds) were not opened.
