Written by an AI model, not read by a person.

# The residual cone supports as curves in a torus: models, genus, quotients, points

Sub-agent "conegeo", round 14, 29 November 2026. Tier D: nothing here has been read by a person or by a reviewer.
No priority is claimed; §9 lists what was searched. Statement names carry the prefix 7H-G-.
Depends on: `../seven_two_primes/SEVEN_TWO_PRIMES.md` §1 (relation (E)), `../sunit_r2/SUNIT_R2.md` §0 (set-up),
the list `../seven_goal_eliminations/residual_k6_l6_round13b.txt`. Results of the sibling agents (the six separable
supports) and of the conductor's agents are not available here; nothing below uses them.

Status words: **proved** = argument written out below (dependencies named); **computed** = exact computation by a
script of this folder (PARI or Singular named); **tested** = experiment with its count; **cited** = a theorem
from the literature, quoted from memory and not re-read in this session (said each time).

**The two-prime problem for seven squares is not solved here, and no support is closed.** What is established:
the 88 open sign patterns of the 28 non-separable supports are 12 curves over ℚ up to isomorphism, smooth in
their torus, of genus 35 to 99, with visible automorphism group of order 2 or 4 and smallest visible quotient of
genus 10 to 49, none hyperelliptic; no structure was found on which a descent is feasible; and a bounded exact
search finds only the trivial points.

## 0. Summary of statements

| name | statement | status |
|---|---|---|
| 7H-G-1 | counts 34 = 9 + 25 supports, 112 open patterns; (C) is (E)/(2i e²); sign convention of the list | proved + tested (672 exact evaluations; 34 mirror pairs) |
| 7H-G-2 | lattice reduction: the curve depends only on the primitive triple `m` of minors and signs `η`; 88 patterns → 36 invariants → 12 curves `C_Λ` over ℚ | proved (identities checked by script) |
| 7H-G-3 | each of the 36 is non-degenerate for its Newton polygon, hence irreducible over ℚ̄ of genus = number of interior lattice points: 35, 39, 45, 55, 63, 77, 99; 34 of the 36 models are smooth curves of bidegree `(2A, 2B)` on `ℙ¹ × ℙ¹` over ℚ | computed twice, exactly (PARI): toric non-degeneracy + cited theorem (36 of 36); no singular point on `ℙ¹ × ℙ¹` + adjunction (34 of 36); Singular for the smaller ones |
| 7H-G-4 | trivial rational points = torsion points; a non-torsion rational point of the block-level curve is a seven-square configuration | proved |
| 7H-G-5 | visible automorphisms `ι` (always) and `σ₀` (iff `m₁+m₂+m₃` even); quotient genera by Riemann–Hurwitz; all quotients non-hyperelliptic | proved given 7H-G-3; non-hyperelliptic: computed, exact, for all 30 quotient curves |
| 7H-G-6 | an (R2)-type separation exists iff two minors have equal absolute value or one is zero; none for the 28 | proved (for that mechanism only) |
| 7H-G-7 | first step of SEVEN_CYCLO = reduction to a boundary point of the toric model; the block-level curve is ramified over `C_Λ` exactly at the boundary; the twists of the torus covers are indexed by the block primes | proved as stated; ramification numbers computed |
| 7H-G-8 | negative statement on descent (what a 2-descent would need) | result with its evidence, §6 |
| 7H-G-9 | no non-torsion rational point on the 12 curves with a circle parameter of height ≤ 10⁴; none on the 88 block-level curves with a block of coordinates ≤ 3000 | computed (exact sieve + exact roots; 20 planted controls found) |
| 7H-G-10 | for each of the 88 patterns only finitely many pairs of blocks (Faltings) | proved given 7H-G-3 and cited theorems; ineffective |

## 1. The curve (7H-G-1)

Blocks: Gaussian integers `a, b` (in the application `a = π`, `b = σ`). `e = N(a)^k N(b)^l`,
`G_x = a^{k+α_x} ā^{k−α_x} b^{l+β_x} b̄^{l−β_x}`, `|G_x|² = e²`. With

    Z = (a/ā)²,   W = (b/b̄)²        (norm-one elements of ℚ(i))

one has `G_x²/e² = Z^{α_x} W^{β_x}`, so relation (E) of SEVEN_TWO_PRIMES §1, `Σ ε_x (G_x² − Ḡ_x²) = 0`, divided by `2i e²` is

    ε₁ Im(Z^{α₁}W^{β₁}) + ε₂ Im(Z^{α₂}W^{β₂}) + ε₃ Im(Z^{α₃}W^{β₃}) = 0.                                  (C)

*Proved* (one line, above); *tested* exactly on 672 cases (112 patterns × 6 pairs `(a, b)` with entries in −9..9;
`conegeo_classify.py` Part B).

**List conventions.** A line of the list is `k l | v₁ v₂ v₃ | shape | (1, e₂, e₃): status; …`; the signs refer to the
vectors in the listed order (this is the convention of `../seven_cyclotomic/cyc7.py`, line 8 of its docstring).
Test of the convention: the exchange of the two primes (swap of coordinates, vectors re-normalised to `α ≥ 0`,
global sign) maps each of the 34 supports to a support of the list and its set of OPEN[cone] patterns onto the
set of OPEN[cone] patterns of the image (34 of 34). This is a consistency test of the reading used here, not a
proof that the list was produced with it.

**Counts (computed).** 54 lines; 34 have at least one `OPEN[cone]` pattern: 9 of shape "2a interior" and 25 of
shape 2b; 112 `OPEN[cone]` patterns. By family: 3 diagonal supports (12 patterns), 3 symmetric (12 patterns),
**28 others (88 patterns)**: 22 of shape 2b and 6 of shape 2a. Up to the exchange of the primes the 28 are 14.

**Three levels.** Write `U` for the circle group (norm-one torus of ℚ(i)/ℚ; `U(ℚ)` = norm-one elements of ℚ(i),
parametrised by `t ∈ ℙ¹(ℚ)`, `(1+it)/(1−it)`).
- block level: `(a/ā, b/b̄) ∈ U²`, parameters `τ = Im a/Re a`, `ρ = Im b/Re b`; curve `C̃` (what the problem needs);
- `(Z, W)` level: `T = U²`, `Z = (a/ā)²`, `W = (b/b̄)²`; the curve (C);
- lattice level: `T_Λ` (§2), curve `C_Λ`.
`C̃ → (C) → C_Λ` are restrictions of isogenies of tori of degrees 4 and `g` (the index of §2).

## 2. Lattice reduction and the invariant (7H-G-2)

Let `v₁, v₂, v₃ ∈ ℤ²` be pairwise non-proportional, `c = (det(v₂,v₃), det(v₃,v₁), det(v₁,v₂))`, `g = gcd(c)`,
`Λ = ℤv₁ + ℤv₂ + ℤv₃` (index `g` in ℤ²).

**Statement 7H-G-2 (proved).**
(a) The kernel of `ℤ³ → Λ`, `e_j ↦ v_j`, is `ℤ·c/g` (the identity `c₁v₁ + c₂v₂ + c₃v₃ = 0`, and `c/g` is primitive). Hence
the torus `T_Λ` with character lattice `Λ` (and the Galois action of the circle: conjugation of ℚ(i) acts by
`x ↦ 1/x̄`) is `{(x₁, x₂, x₃) ∈ U³ : x₁^{c₁/g} x₂^{c₂/g} x₃^{c₃/g} = 1}`, with `x_j = Z^{α_j}W^{β_j}`, and (C) is the pull-back
under `T → T_Λ` (degree `g`) of

    C_Λ :   Σ_j ε_j Im(x_j) = 0   on T_Λ.

(b) Replacing `x_j` by `1/x_j` changes the signs of `c_j` and of `ε_j`. So after sorting, `C_Λ` depends only on
`m = (m₁ < m₂ < m₃) = |c|/g` (a primitive triple of positive integers) and `η = (η₁, η₂, η₃)`, `η_j = ε_j·sign(c_j)`,
modulo a global sign (normalised to `η₃ = +1`), with `C_Λ = C_Λ(m; η)`:

    C_Λ(m; η) = { x ∈ U³ :  x₁^{m₁} x₂^{m₂} x₃^{m₃} = 1,   η₁ Im x₁ + η₂ Im x₂ + η₃ Im x₃ = 0 }.

(c) Translation by a 2-torsion point `s ∈ {±1}³`, `∏ s_j^{m_j} = 1`, of `T_Λ` (a rational point) maps `C_Λ(m; η)` onto
`C_Λ(m; sη)`. Hence `C_Λ(m; η) ≅ C_Λ(m; η')` over ℚ for all `η, η'` if `m` has one odd entry or three odd entries, and
whenever the products `η_aη_b` of the signs at the two odd entries agree if `m` has exactly two odd entries.

*Proof.* (a) is linear algebra (the lattice spanned by three vectors of ℤ² has index the gcd of the minors); the
Galois action on characters is `−1` through ℚ(i), which is compatible with any lattice. (b), (c): substitute. ∎

*Remark (not examined further).* By (b) every cone curve, for every support, is the section by a subtorus
`x^m = 1` of one of the surfaces `S_η = {x ∈ U³ : η₁ Im x₁ + η₂ Im x₂ + η₃ Im x₃ = 0}`, which parametrise all seven-square
configurations with a given sign pattern and do not depend on the exponents; the supports only enter through `m`.

**Explicit model over ℚ.** `canonical_triple(m)` of `conegeo_lib.py` gives `w₁, w₂, w₃ ∈ ℤ²` spanning ℤ² with
`m₁w₁ + m₂w₂ + m₃w₃ = 0` and small entries (`w_j = (a_j, b_j)`); with coordinates `X, Y ∈ U` of `T_Λ`, `x_j = X^{a_j}Y^{b_j}`,

    Laurent form (over ℚ(i)):   F = Σ_j η_j (X^{a_j}Y^{b_j} − X^{−a_j}Y^{−b_j}) = 0,
    R_{m,η}(t, r) = (1+t²)^A (1+r²)^B · Σ_j η_j Im(X^{a_j}Y^{b_j}) / content ∈ ℤ[t, r],   X = (1+it)/(1−it),  Y = (1+ir)/(1−ir),

`A = max|a_j|`, `B = max|b_j|`, bidegree exactly `(2A, 2B)`. All 48 polynomials (36 non-separable, 12 symmetric)
are printed in `conegeo_models.txt` together with, for each of the 112 patterns, the characters `X = Z^pW^q`,
`Y = Z^{p'}W^{q'}`. *Tested*: the reduced model evaluated at the image of `(Z, W)` equals (C), 504 exact
evaluations (`conegeo_classify.py` Part B); the polynomial against its definition, 240 exact evaluations.
(Convention: `t` is the parameter of `X` itself, `X = (1+it)²/(1+t²)`; the block parameter `τ` of `a` has
`a/ā = (1+iτ)/(1−iτ)`, and `Z = (a/ā)²` has parameter `2τ/(1−τ²)`.)

**Computed.** The 88 patterns give 36 invariants `(m; η)` on 11 triples `m`, and by (c) **12 curves over ℚ** (12
classes; the two classes of `m = (15, 48, 55)` have different point counts modulo most small primes, so they are
not identified here; whether curves of different `m` and equal genus are isomorphic was not examined):

| `m` | parities | supports (k l: support; index g) | patterns | polygon, edge lengths | genus of `C_Λ` |
|---|---|---|---|---|---|
| (6, 20, 21) | e e o | 3 4: (3,4)(3,−3)(2,−4); 4 3: (4,3)(4,−2)(3,−3); g=2: 4 6: (4,6)(4,−4)(3,−6); 6 4: (6,4)(6,−3)(4,−4) | 12 | hexagon 1, 5, 7 | 35 |
| (1, 19, 24) | o o e | g=2: 4 6: (4,−6)(4,6)(3,−5); 6 4: (6,−4)(6,4)(5,−3) | 4 | parallelogram 4, 6 | 39 |
| (7, 25, 27) | o o o | 3 5: (3,5)(3,−4)(2,−5); 5 3: (5,3)(5,−2)(4,−3); g=2: 5 6: (5,6)(5,−4)(4,−6); 6 5: (6,5)(6,−4)(4,−5) | 12 | hexagon 1, 5, 9 | 45 |
| (8, 30, 33) | e e o | 3 6: (3,6)(3,−5)(2,−6); 6 3: (6,3)(6,−2)(5,−3); g=2: 6 6: (6,6)(6,−5)(4,−6); 6 6: (6,6)(6,−4)(5,−6) | 16 | hexagon 1, 5, 11 | 55 |
| (8, 35, 36) | e o e | 4 5: (4,5)(4,−4)(3,−5); 5 4: (5,4)(5,−3)(4,−4) | 8 | hexagon 1, 7, 9 | 63 |
| (11, 32, 35) | o e o | 4 5: (4,5)(4,−3)(3,−5); 5 4: (5,4)(5,−3)(3,−4) | 4 | hexagon 1, 7, 8 | 63 |
| (1, 31, 40) | o o e | 4 5: (4,−5)(4,5)(3,−4); 5 4: (5,−4)(5,4)(4,−3) | 4 | parallelogram 8, 10 | 63 |
| (9, 42, 44) | o e e | 4 6: (4,6)(4,−5)(3,−6); 6 4: (6,4)(6,−3)(5,−4) | 8 | hexagon 1, 7, 11 | 77 |
| (10, 54, 55) | e e o | 5 6: (5,6)(5,−5)(4,−6); 6 5: (6,5)(6,−4)(5,−5) | 8 | hexagon 1, 9, 11 | 99 |
| (15, 48, 55), `η₁η₃ = −1` | o e o | 5 6: (5,6)(5,−5)(3,−6); 6 5: (6,5)(6,−3)(5,−5): two patterns each | 4 | hexagon 1, 8, 11 | 99 |
| (15, 48, 55), `η₁η₃ = +1` | o e o | the same two supports: the other two patterns each | 4 | hexagon 1, 8, 11 | 99 |
| (1, 49, 60) | o o e | 5 6: (5,−6)(5,6)(4,−5); 6 5: (6,−5)(6,5)(5,−4) | 4 | parallelogram 10, 12 | 99 |

(Sum of the pattern column: 88.) The table per support with `g`, `m`, `η` and `(X, Y)` for every pattern, the bidegree
of `R`, and the genera at the three levels is in `conegeo_classify.txt` (34 rows). For the supports with `g = 1`
the reduced coordinates are `(X, Y) = (Z^{±1}, W^{±1})` up to order; for `g = 2`, e.g. `(X, Y) = (W^{−2}, Z^{−1})`.

**The six separable supports (for orientation only; they belong to the sibling agents).** Diagonal family:
`m = (0, 3, 4), (0, 4, 5), (0, 5, 6)` with `g = 8, 10, 12` (a zero minor: `x₁³ = x₃⁴` etc., so `x₂ − 1/x₂` is a function of
one circle point). Symmetric family: `m = (1, 4, 4), (1, 5, 5), (1, 6, 6)` with `g = 7, 9, 11`, reduced coordinates
`(X, Y) = (Z^{g}, (ZW)^{−1})`; *computed*: for all 12 patterns the Laurent polynomial is divisible by `Y − 1` or `Y + 1`
(a coset of a subtorus, `ZW = ±1`, on which `x₁ = ±1`: degenerate configurations), and the residual component is
a double cover of the `Y`-line of genus 6, 8, 10 (branch points counted from the discriminant; not otherwise
checked). This is my own computation, not the siblings'.

## 3. Non-degeneracy, irreducibility, genus (7H-G-3)

The Newton polygon `P` of `F` is the convex hull of `±w₁, ±w₂, ±w₃`. With `m₁ < m₂ < m₃`:
- if `m₃ < m₁ + m₂`: a hexagon of area `m₁+m₂+m₃` (in units of the lattice), edges of lattice length
  `gcd(m₁, m₂−m₃)`, `gcd(m₂, m₁−m₃)`, `gcd(m₃, m₁−m₂)` (each twice), so by Pick
  `I = m₁+m₂+m₃ + 1 − gcd(m₁, m₂−m₃) − gcd(m₂, m₁−m₃) − gcd(m₃, m₁−m₂)` interior lattice points;
- if `m₃ > m₁ + m₂`: the parallelogram `±w₁, ±w₂` (the pair `±w₃` is interior), `I = 2m₃ + 1 − gcd(m₃, m₁+m₂) − gcd(m₃, m₁−m₂)`.
(*Proved*: `Λ ≅ ℤ³/ℤm`, areas are the minors, and `e₁+e₃` is divisible by `d` in `ℤ³/ℤm` iff `d | m₂` and `d | m₁−m₃`.
*Computed*: both formulas agree with a direct count for the 11 triples.) The 2b supports give hexagons, the six
2a supports parallelograms (for `g = 1` the rectangle `[−k, k] × [−l, l]`).

**Statement 7H-G-3 (computed + cited theorem).** For each of the 36 non-separable invariants:
(i) every edge of `P` carries exactly two monomials of `F` (its end points), so the edge polynomials are binomials
`u^ℓ ± 1`, squarefree;
(ii) `F = X∂F/∂X = Y∂F/∂Y = 0` has no solution in the torus `(ℚ̄^*)²` (exact: the two resultants in `Y`, their gcd in `X`,
and for each irreducible factor `h(X) ≠ X` of the gcd the gcd in `Y` of the three polynomials over `ℚ[X]/h`; PARI;
0 singular points in 36 of 36 cases);
(iii) hence `F` is non-degenerate with respect to `P`, and by Khovanskii's theorem (cited from memory: A. G.
Khovanskii, Newton polyhedra and the genus of complete intersections, 1978; see also Castryck–Voight, On
nondegeneracy of curves, 2009) the closure of `C_Λ` in the toric surface of `P` is a smooth complete curve of genus
`I`, which is connected (an ample divisor) and therefore irreducible over ℚ̄.
Genera: **35** (6,20,21), **39** (1,19,24), **45** (7,25,27), **55** (8,30,33), **63** (8,35,36), (11,32,35), (1,31,40),
**77** (9,42,44), **99** (10,54,55), (15,48,55), (1,49,60).

Why no singular point is expected (*proved* reduction, used as a check of the computation, not instead of it):
a singular point has `η_j Re x_j = λ m_j` for one `λ`, so `λ²` is a root of a fixed quadratic in terms of `m`, and then
the `x_j` must also satisfy `∏ x_j^{m_j} = 1`: one more condition than unknowns.

Cross-checks of the genus (all *computed*):
- `R_{m,η}(t, r)` is irreducible over ℚ and over ℚ(i) (PARI `factor`), 36 of 36;
- **second derivation, independent of the toric argument** (`conegeo_classify.py` Part E): for 34 of the 36
  invariants `I = (2A−1)(2B−1)` (the polygon misses no interior point of the rectangle `[−A, A] × [−B, B]`), and for these
  the bihomogeneous `R_{m,η}` has no singular point on `ℙ¹ × ℙ¹` over ℚ̄ (exact, in four charts covering `ℙ¹ × ℙ¹`,
  34 of 34). So there **`R_{m,η}(t, r) = 0` is a smooth curve of bidegree `(2A, 2B)` on `ℙ¹ × ℙ¹` over ℚ**, connected,
  of genus `(2A−1)(2B−1)` by adjunction. The two exceptions are the invariants of `m = (1, 19, 24)` (bidegree (8, 10),
  genus 39 < 63; the same routine finds singular points there, as it must). The singular-point routine itself is
  validated on three controls (a nodal cubic: 1; two conics: 4; the product of two cone curves: 84 = the number
  of their common points in the torus, computed separately);
- for all 28 supports the number of interior points of the polygon of the support in ℤ² is `(2k−1)(2l−1)` (28 of
  28), so the curve (C) in the parameters of `Z` and `W` is a smooth curve of bidegree `(2k, 2l)` on `ℙ¹ × ℙ¹` over ℚ (for
  the 20 supports with `g = 1` this is the previous item; for the 8 supports with `g = 2` it rests on the toric
  argument only); at the block level the bidegree is `(4k, 4l)` and `(4k−1)(4l−1)` minus the genus is 0 for the six
  2a supports, 2 for twelve and 4 for ten of the 2b supports;
- Singular (`Curve(R).genus()` through passagemath, normalisation over ℚ), one model per class, time limit 100 s on
  a loaded machine: 7 of 12 finished, each with genus `I` (35, 45, 55, 39, 63, 63, 63); the 5 models of bidegree
  (8,12) and (10,12) did not finish. Singular also confirms the quotient genera of §5 for 6 models of `C/ι`
  (17, 22, 27, 19, 31, 31; one more did not finish) and 3 models of `C/⟨ι,σ₀⟩` (10, 16, 14) (`conegeo_genus_sage.txt`);
- Max Noether count (§5): the image of `Sym² H⁰(K)` has dimension `3I − 3` for the three curves small enough to be
  computed, and `3γ − 3` for every quotient computed;
- `#C_Λ(𝔽_p)` for the 23 primes `5 ≤ p < 100` satisfies the Weil bound with genus `I` in 12 of 12 classes (a weak
  consistency check; good reduction was not tested).

**The levels above.** An isogeny of tori is étale, the polygon of the pulled-back curve in the larger lattice still
has only the six monomials, so the `(Z, W)`-level curve and the block-level curve `C̃` are again non-degenerate and
irreducible, of genus = number of interior points of `conv(±v_j)` resp. `conv(±2v_j)` in ℤ² (*proved* given
7H-G-3): `(Z, W)` level 35 … 121, **block level 163 … 525** (e.g. 163 for (3,4)(3,−3)(2,−4), 285 for (4,−5)(4,5)(3,−4),
525 for the two (6,6) supports); all values in `conegeo_classify.txt`.

## 4. Trivial points (7H-G-4)

**Statement 7H-G-4 (proved).** Let `(m; η)` have three distinct non-zero entries (the 28 supports).
(a) A point of `C_Λ(ℚ̄)` with some `x_j = ±1` is a torsion point of `T_Λ`. The rational torsion points of `T_Λ` are the
16 points `X, Y ∈ {1, −1, i, −i}`; such a point lies on `C_Λ` iff the three `Im x_j ∈ {0, ±1}` cancel, and then at least
one `x_j = ±1`. The 4 points `X, Y ∈ {±1}` lie on every curve.
(b) A rational point of the block-level curve `C̃` is *trivial* (maps to a torsion point of `T_Λ`) iff
`a/ā, b/b̄ ∈ {±1, ±i}`, i.e. `τ, ρ ∈ {0, ∞, 1, −1}` (each block is real, imaginary, or `(1 ± i)`·real: "unit ratios"). All
16 such points lie on `C̃` (there `Z = W = 1`).
(c) Every other rational point `(τ, ρ)` of `C̃` gives, with the primitive Gaussian integers `a, b` of slopes `τ, ρ`, a
seven-square configuration `e², e² ± x₁, e² ± x₂, e² ± x₃` with `e = N(a)^k N(b)^l`, `x_j = Im(G_j²) ≠ 0` and `±x₁ ± x₂ ± x₃ = 0`
(blocks not assumed prime, coprime or of odd norm).
(d) No point at the boundary of the toric model is rational, so the rational points of the smooth complete
model are exactly the rational points in the torus.

*Proof.* (a) If `x₁ = ±1` then `η₂(x₂ − 1/x₂) + η₃(x₃ − 1/x₃) = 0`, so `x₂ = x₃^δ` or `x₂ = −x₃^{−δ}` (`δ = ±1`), and
`x₁^{m₁}x₂^{m₂}x₃^{m₃} = 1` gives `x₃^{m₃ ± m₂} = ±1` with a non-zero exponent: all `x_j` are roots of unity, and they generate
the characters. A rational norm-one root of unity is in `μ₄`. Three numbers from `{0, ±1}` with sum 0 are all 0
or contain exactly one 0. (b) The kernels of `C̃ → (C) → C_Λ` are finite, so the image is torsion iff `(a/ā, b/b̄)` is
torsion. (c) If no `x_j` is `±1`, all `Im(G_j²) ≠ 0`; `e² ± Im(G_j²) = (Re G_j ± Im G_j)²`; (C) is the linear relation.
(d) Complex conjugation acts on the toric model by `x ↦ 1/x̄`, which exchanges each edge of `P` with the opposite
edge. ∎ The proof of (a) uses `m₂ ≠ m₃`; with two equal `m_j` the exponent can vanish, and that is the coset
component of the symmetric family.

*Computed* (`conegeo_points.txt` Part 1): number of rational torsion points on `C_Λ(m; η)`: 4 for (11,32,35),
(1,49,60) and (15,48,55) with `η₁η₃ = −1`; 6 for (6,20,21), (8,30,33), (8,35,36), (9,42,44), (10,54,55); 8 for (1,19,24),
(1,31,40) and (15,48,55) with `η₁η₃ = +1`; 10 for (7,25,27). The points of order 4 (with their `x_j`) are listed there
per invariant. On `C̃`: exactly 16 for each of the 88 patterns.

## 5. Automorphisms visible from the equation, quotients (7H-G-5)

**Statement 7H-G-5 (proved given 7H-G-3).** On `C_Λ(m; η)`, `m` with three distinct entries:
(a) `ι : x ↦ 1/x` (in parameters `(t, r) ↦ (−t, −r)`) is an automorphism over ℚ with exactly 4 fixed points (the points
`X, Y ∈ {±1}`, which are smooth points; none at the boundary because `ι` exchanges opposite edges). So the genus `I`
is odd and `g(C_Λ/ι) = (I − 1)/2`.
(b) Translation by `σ₀ = (−1, −1, −1)` is defined iff `m₁+m₂+m₃` is even; it maps `F` to `−F`, has no fixed point in the
torus, and fixes the `ℓ_E` boundary points of an edge `E` iff `χ_{d_E}(σ₀) = +1` (`d_E` the primitive direction of `E`).
`ισ₀` has no fixed point (`2P = σ₀` forces all `x_j = ±i`, and three numbers `±1` do not cancel).
(c) No other composition of a translation of `T_Λ` with a lattice automorphism preserves the curve: a lattice
automorphism permuting `{±w_j}` preserves the `m_j`, which are distinct, so it is `±1`; a translation `x_j ↦ c_jx_j`
preserving `F` up to a factor has `c_j = c_j^{−1} = c`.
(d) The holomorphic differentials are `ω_w = χ_w·ω₀`, `w` interior (cited, with 7H-G-3); `ι ω_w = −ω_{−w}`,
`σ₀ ω_w = −χ_w(σ₀) ω_w`. So `g(C_Λ/σ₀)` = number of interior points with `χ_w(σ₀) = −1`, and the Jacobian splits up
to isogeny into the parts of `C_Λ/ι` and its complement, resp. into four parts when `σ₀` exists.

*Computed* (`conegeo_quotients.txt`; Riemann–Hurwitz and the count of differentials agree in every case):

| `m` | `g` | `g(C/ι)` | `σ₀`: fixed boundary points, `g(C/σ₀)` | `g(C/ισ₀)` | `g(C/⟨ι,σ₀⟩)` | smallest |
|---|---|---|---|---|---|---|
| (1, 19, 24) | 39 | 19 | 0, 20 | 20 | **10** | 10 |
| (11, 32, 35) | 63 | 31 | 16, 28 | 32 | 14 | 14 |
| (1, 31, 40) | 63 | 31 | 0, 32 | 32 | 16 | 16 |
| (6, 20, 21) | 35 | 17 | – | – | – | 17 |
| (7, 25, 27) | 45 | 22 | – | – | – | 22 |
| (15, 48, 55), both classes | 99 | 49 | 24, 44 | 50 | 22 | 22 |
| (1, 49, 60) | 99 | 49 | 0, 50 | 50 | 25 | 25 |
| (8, 30, 33) | 55 | 27 | – | – | – | 27 |
| (8, 35, 36) | 63 | 31 | – | – | – | 31 |
| (9, 42, 44) | 77 | 38 | – | – | – | 38 |
| (10, 54, 55) | 99 | 49 | – | – | – | 49 |

Explicit quotient maps: `C/ι` is the plane curve `D(u, v) = (1−u²)P(u, v)² − (1−v²)Q(u, v)² = 0` in `u = Re X`, `v = Re Y`, where
`Σ η_j sin(a_jθ + b_jφ) = sin θ·P(cos θ, cos φ) + sin φ·Q(cos θ, cos φ)` (Chebyshev polynomials; built in
`conegeo_genus_sage.py`); `C/⟨ι, σ₀⟩` is its image under the invariants of `(u, v) ↦ (s_Xu, s_Yv)`; `C/σ₀` is the curve of
`F/χ_{w₁}` in the torus with the index-2 sublattice of characters trivial on `σ₀`. The identity `D(Re X, Re Y) = f(θ, φ)·f(θ, −φ)`
is checked exactly at 5 points for each of the 11 triples, and the model of the genus-10 quotient of (1,19,24),
of bidegree (8, 5) in `(u, v²)`, is printed in full in `conegeo_models.txt`.

**Not hyperelliptic (computed, exact).** For a space `V` of differentials of the form above, the dimension `ρ` of the
image of `Sym² V` in the functions on the curve is `rank(products, F·χ_u (u ∈ U)) − |U|` (linear algebra over ℚ, PARI
`matrank`; `U` = the translates for which the Newton polygon of `F·χ_u` lies in the hull of the products). By Max
Noether's theorem `ρ = 3γ − 3` for a non-hyperelliptic curve of genus `γ ≥ 3` and `ρ = 2γ − 1` for a hyperelliptic one.
Result (`conegeo_canonical.txt`): `ρ = 3γ − 3` in all 33 cases computed: the 12 curves `C/ι`, and for the 6 classes
with `σ₀` the curves `C/σ₀`, `C/ισ₀`, `C/⟨ι,σ₀⟩` (30 quotient curves in all), and `C` itself for (1,19,24), (6,20,21),
(7,25,27); the other 9 curves `C` (more than 1300 products) were skipped. So **every visible quotient is
non-hyperelliptic**, and the genera of the quotients are confirmed independently of Riemann–Hurwitz. (For `C` itself
this is also clear from the model: a smooth curve of bidegree `(d₁, d₂)` on `ℙ¹ × ℙ¹` with `d₁, d₂ ≥ 3` is not
hyperelliptic.)

**Not determined:** the full automorphism group over ℚ̄. A route (not carried out): for a non-degenerate curve whose
interior polygon is two-dimensional and not one of a few small exceptions, the canonical image lies on the
toric surface of the interior polygon and that surface is cut out by the quadrics through the curve (Castryck–Cools;
cited from memory, the precise hypotheses were not read in this session), so automorphisms would come from
automorphisms of that toric surface, and (c) would then cover everything except possible unipotent ones.

## 6. Separations, covers, and what a descent would need (7H-G-6, 7H-G-7, 7H-G-8)

**Statement 7H-G-6 (proved, for this mechanism only).** The sum-to-product identity writes
`ε_a sin(v_a·Θ) + ε_b sin(v_b·Θ) = ±2 sin(u·Θ) cos(u'·Θ)`, `{u, u'} = {(v_a+v_b)/2, (v_a−v_b)/2}`. The relation becomes
"(function of one character) = (function of another)" iff the third vector is proportional to `u` or `u'`, i.e. iff
`|det(v_c, v_a)| = |det(v_c, v_b)|` (two equal `m`), or two vectors are proportional (a zero `m`). The triple `m` is unchanged
by isogenies of the torus. For the 28 supports the `m_j` are distinct and non-zero: **no (R2)-type separation, also not
after an isogeny.** (No statement about other maps to curves of lower genus.)

**Statement 7H-G-7 (proved; numbers computed).** Dictionary with SEVEN_CYCLO §2. For a 2b support with `g = 1`,
`(k, l), (k, β), (α, −l)`, the hexagon has the vertical edge `v₁v₂` (the two lines full at `p`), of length `l − β`, the
horizontal edge `v₃(−v₁)` (the two lines full at `q`), of length `k + α`, and one short edge of length 1; a 2a support
has the rectangle with the two edge pairs of lengths `2l` and `2k`. The restriction of `F` to the vertical edge is
`±Z^k W^β (W^{l−β} ± 1)`, i.e. the first-step binomial at `(σ, σ̄)` of 7C-A; to the horizontal edge the binomial at
`(π, π̄)`. For a two-block point `P`:
- `P` meets the boundary of the toric model only modulo the Gaussian primes dividing `N(a)N(b)`;
- modulo `π̄` (where `Z ↦ ∞`) the point reduces into the edge "full at `p`", to one of its `ℓ_E` boundary points (a root
  of the binomial), and the Galois orbit of that boundary point is the irreducible factor `Ψ_i` of 7C-A; the
  first-step divisibility `p^{2j} | Ψ_i(σ, σ̄)` measures how closely `P` approaches it `π̄`-adically. Same at `σ̄` with the
  other edge. For coprime blocks the short edge of a 2b hexagon (where `Z` and `W` degenerate together) is never met.
So the two-prime problem is: rational points of `C̃` that are integral with respect to the boundary outside a set
of two primes that is **not fixed**.

Covers: `C̃ → C_Λ` has degree `4g`, is étale over the torus and ramified at the boundary, with total ramification
`2g(C̃) − 2 − 4g(2g(C_Λ) − 2)` = 52 … 184 (table in `conegeo_quotients.txt`, 28 rows; positive in every case). For a rational
point `P = (γ_p)_p` of `T_Λ` (a cocharacter `n_p ∈ Λ^∨` for each prime `p ≡ 1 (4)`, plus torsion), the twist of a torus
cover `T' → T_Λ` through which `P` lifts is the class of `(n_p)` in `⊕_p Λ^∨/Λ'^∨`: it is ramified exactly at the block
primes. Hence **the torus covers give a finite set of twists only for a fixed set of primes** (that is the S-unit
setting of the earlier rounds), and for the two-prime problem there is nothing to choose: the points wanted are
those of the single untwisted cover `C̃`. A torus cover that stays unramified at the boundary exists only when the
primitive edge directions span a proper sublattice; *computed*: index 1 for 11 of the 12 classes, index 2 for
(1,19,24), where the unramified double cover is the `(Z, W)`-level curve of genus 77 of the supports (4,∓6)(4,±6)(3,−5)
and its mirror — it is the curve we started from, not a new one.

**Statement 7H-G-8 (negative result, with its evidence).** For the 28 non-separable supports:
1. the curve `C_Λ` is smooth in its torus, irreducible over ℚ̄, of genus ≥ 35 (7H-G-3); the curve `C̃` that carries the
   two-block points has genus ≥ 163;
2. the automorphism group visible from the equation has order 2 (six classes) or 4 (six classes); the quotient by
   it has genus ≥ 10, with equality only for `m = (1, 19, 24)` (supports (4,−6)(4,6)(3,−5) and (6,−4)(6,4)(5,−3), 4
   patterns); the next are 14 (two supports), 16 (two), 17 (four supports, `m = (6,20,21)`);
3. none of the quotients is hyperelliptic, so the 2-descent on hyperelliptic Jacobians asked for in the set-up
   does not apply to any of them; a 2-descent on the Jacobian of a general curve of genus `γ` through its odd theta
   characteristics would work with an étale algebra of degree `2^{γ−1}(2^γ − 1)`, which is 523 776 for `γ = 10`;
4. no elliptic or genus-2 factor of a Jacobian was found, **and none was excluded**. What was computed
   (`conegeo_traces.txt`): the Frobenius traces at the 33 primes `5 ≤ p < 150` of the 36 isotypic pieces of the 12
   Jacobians under the visible group (dimensions 9 to 50), from point counts on the twists; every trace is an
   integer within the Weil bound of its piece (a check of the decomposition of 7H-G-5); any two pieces of one
   curve have different traces at 22 or more of the 33 primes, so no two pieces are isogenous (unless all those
   primes are primes of bad reduction, which was not examined). Detecting a factor of dimension 1 or 2 inside a
   piece needs its L-polynomial, i.e. counts over `𝔽_{p^n}` for `n` up to 9 or more on four twisted forms; not done (for
   `p ≥ 5` about `p^{10} ≥ 10⁷` fibres each with root-finding in `𝔽_{p^{20}}`; for `p = 3` the toric model of (1,19,24) is
   degenerate, its edge binomials `u⁶ ± 1` being cubes modulo 3);
5. no separation of type (R2) (7H-G-6); no torus cover with finitely many twists that is not already the curve
   itself (7H-G-7).
So on these supports no step of the programme "quotient of genus ≤ 3, 2-descent, Chabauty" is available with the
tools at hand. What would change this: a map from one of these curves to a curve of genus ≤ 3 that is not induced
by the torus (none is known; the Jacobian decomposition beyond the pieces of 7H-G-5 (d) is unknown), or a method
for fixed exponent pattern and varying pair of primes that is not a point count on a curve.

**7H-G-10 (finiteness; proved given 7H-G-3 and the cited theorems; ineffective).** `C̃` is an irreducible curve of genus
≥ 163 over ℚ, so by Faltings' theorem `C̃(ℚ)` is finite: for each of the 88 patterns only finitely many pairs of
blocks `(a, b)` up to units and conjugation, in particular finitely many pairs of primes, give a configuration.
(For the side families the repository has the analogous Theorem HgFin; no comparison of generality is claimed.)

## 7. Bounded search (7H-G-9)

Method (exact): a rational point reduces modulo every prime to a point of the bihomogeneous equation, so a value
`t = a/b` for which the equation has no solution `r ∈ ℙ¹(𝔽_p)` for one of 23 primes (29 … 131) is discarded; for the
survivors the polynomial in `r` is formed with integer arithmetic and its rational roots (of any height) are found
with PARI `nfroots`; `r = ∞` through the leading coefficient; negative `t` by `ι`. Then the same with the roles of
`t` and `r` exchanged. Control: 20 planted rational points on weighted curves with the same monomials (one
coordinate of height ≤ 400, the other up to 10⁴) are all returned.

**Statement 7H-G-9 (computed).**
(a) On each of the 12 curves `C_Λ` (one representative per class; translation by 2-torsion preserves heights):
every rational point with `t` or `r` of height ≤ 10 000 is one of the torsion points of 7H-G-4.
(b) On each of the 88 block-level curves `C̃` (bidegree up to (24, 24)): every rational point `(τ, ρ)` with `τ` or `ρ` of
height ≤ 3000 is one of the 16 trivial points. Equivalently: **for the 28 supports and their 88 open sign patterns
there is no seven-square configuration with centre `N(a)^k N(b)^l` in which one of the two blocks has real and
imaginary part of absolute value ≤ 3000, whatever the other block; in particular none with `min(p, q) ≤ 9·10⁶`.**
No non-trivial rational point appeared; so there is no composite-block configuration to report.
(Exact numbers of sieve survivors per curve are in `conegeo_points.txt`.)

## 8. What resists, and why

- The curves are of general type in the strongest sense available: genus 35–99 downstairs, 163–525 where the
  points live, automorphisms only from `±1` and one 2-torsion translation. The (R2) separations of the six other
  supports come from an equality of two minors; here the minors are distinct.
- The arithmetic of rounds 10–13 (first step, second step, cones) is, on the curve, the statement that a point
  reduces to a prescribed boundary point modulo the two primes. This is integrality with respect to a divisor at
  a set of primes that moves with the point; covers of the torus turn it into twists indexed by those primes.
- Nothing here bounds the Mordell–Weil rank of any Jacobian; Chabauty was not attempted (no rank bound, no
  quotient of genus below 10). An observation, *tested* on 33 primes and heuristic only: the traces of the
  `ι`-invariant piece (the Jacobian of `C_Λ/ι`, or its two halves) are negative at most primes (for the six classes
  without `σ₀`: at 25 to 31 of the 33 primes, mean trace −11.0 to −19.3), while the anti-invariant pieces show no
  uniform sign (mean traces from −12.5 to +6.1); the Nagao-type sums `−(1/log 150) Σ t(p) log p / p` are 5.9 to 9.5 for
  these invariant pieces and 4.7 for the genus-10 quotient of (1,19,24). In the usual heuristics this indicates a
  positive Mordell–Weil rank of `J(C_Λ/ι)(ℚ)` of that order (a plausible source: classes of divisors supported on
  the boundary points and on the torsion points, which on these curves need not be torsion). So the rank is
  probably well below the genus, but also far from 0: a proof that a rank is 0 is not to be expected, and a
  Chabauty argument would need a rank bound that no available tool gives at genus ≥ 10.
- Not done: the full automorphism groups; L-polynomials of the Jacobian pieces; any local or Brauer–Manin
  analysis (there are always the trivial rational points, so no local obstruction on the curve itself; an
  obstruction "outside the trivial points" was not formulated); search bounds beyond those stated; the six
  separable supports beyond the orientation remarks of §2.

## 9. Prior art searched (29 November 2026)

Queries (WebSearch): "magic hourglass" squares prime power centre Gaussian integers (arXiv/Zenodo);
uwe-schwarz magic-squares-of-squares hourglass two-block; rational points / three-term sine relation / norm-one
torus / Newton polygon / seven squares; Igkerdouki magic-square-congrua; multimagie.com magic hourglass and
factorisation of the centre; Voronsbekher magic hourglass Zenodo; Samieinejad Wolinski magic square of squares;
Kepler71 / Kantharr magic squares of squares; Castryck–Cools non-degenerate curves.
Pages read (WebFetch): the front page of github.com/uwe-schwarz/magic-squares-of-squares (file list only: it treats
centre roots with two prime factors by prime-support arguments; no curve, genus, Newton polygon or trigonometric
form is mentioned there; the sub-folders were not opened); arXiv:2609.09351 (Auel–Singer, the surface of 3×3 magic
squares of squares as a complete intersection of quadrics; abstract only: no seven-square curves); arXiv:1410.1698
(Castryck–Cools, abstract only).
Not found by these searches: the Zenodo record of Voronsbekher, Igkerdouki/magic-square-congrua, Kantharr,
Samieinejad–Wolinski, Kepler71 (no page could be opened for them in this session, so nothing is said about their
content); MathPages (kmath417), arXiv:1908.03236 (Gaussian integers and the magic square of squares) and
arXiv:2504.16260 appeared in the results but were not opened; no page of multimagie.com was returned or opened.
Nothing found treats the residual supports as curves in a torus or computes their genus; this is a statement
about these searches only.
