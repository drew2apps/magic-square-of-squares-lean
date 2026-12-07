Written by an AI model, not read by a person.

# Moon shot, lane "wild": ideas from outside the descent programme, each with a kill test

Sub-agent `wild`, round 16, 29-30 November 2026. Tier D throughout (one AI model, no review). No census count
changes. No claim of novelty or priority anywhere; "not found" means "not found in the searches listed in section
P". Status words: **proved** = argument written out here, with what it rests on; **proved given X**; **computed** =
output of a script in this folder; **tested on N**; **dead** = the idea failed its kill test, with the reason;
**obstacle**; **not done**.

Notation. Lucas form: the nine cells are `L_(i,j) = E + i·α + j·β`, `(i, j) ∈ {−1, 0, 1}²` (`E` the centre; the
four lines through the centre are the four lines of the grid through `(0,0)`; the other four collinear triples
of the grid are the relations "twice a corner = sum of the two edge cells not touching it"). So the surface `V` of
Auel and Singer is the `(ℤ/2)⁸`-cover of the plane `ℙ² = {(E : α : β)}` branched on nine lines whose dual points
form a 3×3 grid: 8 triple points, 12 double points, no point on four lines. `α₁ = α`, `α₂ = β`, `α₃ = α + β`,
`α₄ = α − β`; line `k` through the centre is `x_k² = E + α_k`, `E = e²`, `y_k² = E − α_k`.

## Table of verdicts

| | Idea | Kill test | Verdict |
|---|---|---|---|
| W-1 | Frey curves / level lowering | Is any prime removable from the level? Does an invariant couple the four curves? | **Dead** (0 of 23 primes removable for `l = 3, 5, 7`; the natural curve of a line has `j = 1728`, so its mod-`l` data is the 2-descent the repository already does) |
| W-2 | abc through three-term identities | Is there a three-term identity among monomials in the cells with quality above 1? | **Dead, with a statement proved** (W-2a: the only three-term identities are the 8 line relations; their abc quality tends to 2/3) |
| W-3 | Quotients by sign changes | Is there a quotient with accessible points that is not already in the repository or in Auel–Singer? | **Dead for arithmetic**; a classification **computed** (W-3a `p_g = A₆ + 3A₈`; W-3b: the quotients with `p_g = 0` and `K > 0` are exactly `(ℤ/2)³`-covers branched on seven lines, 144 orbits) |
| W-4 | A descent map | Does a rational self-map of degree > 1 exist? Does halving preserve the structure on near misses? | **Dead** (W-4a, proved given Kobayashi–Ochiai; halving: 0 of 28 halves are again doubles) |
| W-5 | S-unit equations in the Gaussian integers | Is the bound trivial compared with what is known? | **Dead as a duplicate**: this is Theorem S of `sunit_theorem/` (bound `2·exp(30¹⁵(3r+1))`; known: none for `r ≤ 2`). Its function-field form is W-6 |
| W-6 | Polynomial (function-field) analogue | none: decide it | **Pursued. Partly decided**: W-6a proved (centre root with at most two distinct roots); W-6b proved given a function-field unit inequality in its strong form, plus a computation (at most three distinct roots); W-6c computed (19,191 type 4-tuples, degree ≤ 6: none). The general case is **not decided** |
| W-7 | Density / probabilistic count | — | Skipped, as the task allows |
| W-8a | Orthogonal 3×3 matrices | Can the signed root matrix be orthogonal up to scale? | **Dead, proved** (W-8a: never over ℚ, because 27 is not a square) |
| W-8b | Siegel mass formula / theta series | Is the solution variety a homogeneous space of a group? | **Dead on arrival** (reason only, no computation) |
| W-8c | Markoff-type group actions, Pila–Wilkie, Brauer–Manin on `V` | see text | **Dead on arrival** (reasons only) |

Pursued further: W-6 (function fields) and W-2/W-3 (the arrangement of nine lines). Everything else got its kill
test and was stopped.

---

## W-1. Frey curves and modularity — dead

**Formulation.** A line of three squares `x², e², y²` (`x² + y² = 2e²`) has the Frey curve
`F: Y² = X(X − x²)(X + y²)`, of discriminant `64(xye)⁴`. Four lines with the same `e` give four curves whose
conductors share the primes of `e`.

**Kill test and result (computed, `w1_w4_w8_small.py`).** Level lowering removes a prime `p` from the level of the
mod-`l` representation only if `l` divides `v_p` of the minimal discriminant. On the 7 lines of three squares in
Bremner's seven-square example and Sallows' near miss, the valuations at the 23 odd primes of `xye` are 4 or 8;
none is divisible by 3, 5 or 7. In general `v_p = 4·v_p(xye)`, so a prime is removable only if `l | v_p(xye)`:
the exponent of the equation is 2, there is no `l`-th power in it. For `l = 2` the representation is trivial (full
2-torsion). So there is no lowered level to compare, for one curve or for four.

**Coupling.** The curve attached canonically to a line is `Y² = (X − x²)(X − e²)(X − y²)`, the twist `E_α` of
`y² = x³ − x` (computed: `j = 1728` on all 7 lines). A magic square is four points `(e², e·x_k·y_k)` on the four
twists `E_{α_k}` with the same abscissa, each a double. That coupling is exactly "four congruent-number-type curves
with a common `X`" (Robertson 1996), and exploiting it is 2-descent on the pair curves, the repository's main
programme. A Frey-type argument would need an exponent ≥ 3 somewhere; none was found.

**Not done.** ℚ-curves over `ℚ(i)` attached to `x + iy`; no reason was found why the exponent problem would go away.

## W-2. abc through three-term identities — dead, with a statement

**Formulation.** abc bounds `c` by `rad(abc)^{1+ε}` for `a + b = c`. To apply it one needs an identity
`c₁M₁ + c₂M₂ = c₃M₃` between monomials in the nine roots; if the monomials have degree `D` in the roots and involve
`N` distinct roots, the quality tends to `D/N`, so one needs `D > N`.

**Statement W-2a (proved, given the Orlik–Solomon/Brieskorn description of the cohomology of an arrangement
complement and the Mason–Stothers theorem, both recalled and not re-read; the enumeration is computed).**
Let `M₁, M₂, M₃` be Laurent monomials in the nine roots `r_(i,j)` with `c₁M₁ + c₂M₂ = c₃M₃` on `V`, `c_i ≠ 0`,
no two of the `M_i` proportional on `V`. Then there are a triple point `{p, q, r}` of the arrangement (one of the 8
collinear triples of the grid) and a Laurent monomial `R` such that `{M₁, M₂, M₃} = {R·L_p, R·L_q, R·L_r}`: the
identity is one of the 8 line relations (`x² + y² = 2e²` and its 7 companions) times a monomial.

*Proof.* (1) Signs. The nine `L`'s are pairwise non-proportional linear forms on the plane, so (unique
factorisation, applied to the squares) two Laurent monomials in the roots that are proportional on `V` are equal;
the hypothesis says the `M_i` are pairwise distinct. Apply the sign change of one root `r`: if the exponents of `r`
in the `M_i` did not all have the same parity, adding or subtracting the two identities would give an identity with
one or two terms, which is impossible. So the three exponent vectors are congruent mod 2, and after dividing by the
product of the roots with odd exponent the `M_i` are monomials in the cells `L`.
(2) Degrees are equal (the forms are homogeneous). So `u = c₁M₁/(c₃M₃)` and `1 − u` are units on the complement
`U` of the nine lines, and `du/u ∧ d(1−u)/(1−u) = 0`. Write `du/u = Σ a_i dlog L_i`, `d(1−u)/(1−u) = Σ b_i dlog L_i`,
`c_i = (a_i, b_i)`. By Brieskorn, `H²(U)` is the direct sum over the multiple points `X` of the local pieces, so the
wedge vanishes iff it vanishes at each `X`. At a double point `{i, j}` this says `c_i ∥ c_j`. At a point `X` on `k ≥ 3`
lines, with the relations `e_i e_j = e_i e_k − e_j e_k`, the coefficient of `e_i e_k` in `a ∧ b` is
`a_i·B − b_i·A` with `A = Σ_X a`, `B = Σ_X b`; so the condition is: `Σ_X c_i = 0`, or the `c_i` (`i ∈ X`) are
pairwise parallel.
(3) Enumeration (**computed**, `w2_resonance_abc.py`): over all 115,463 pairs (support, partition of the support
into at least two classes of parallel vectors), exactly 8 satisfy these conditions, and they are the 8 triple points
with one line in each of three classes. (Combinatorially: two lines of different classes must meet at a triple point
whose third line is in a third class; the grid has no complete quadrilateral among its 8 lines and no (3,3)-net.)
(4) If all `c_i` are parallel, `u` and `1 − u` are multiplicatively dependent modulo constants, so `u` is constant,
excluded. Otherwise `u` and `1 − u` are supported on the three lines through one triple point, i.e. are functions
of `z = L_p/L_r`, units outside three points of the `z`-line; by Mason–Stothers `deg u ≤ 3 − 2 = 1`, so `u` is one
of the six Möbius maps permuting the three points, which is the claim. ∎

**Consequence (kill).** Each line relation has three roots and degree 2: quality → 2/3. **Computed:** on the 7
lines of the two near misses the qualities are 0.68 to 0.96; on 300 random primitive triples of three squares in
arithmetic progression (fixed seed) min 0.67, mean 0.69, max 0.85. All below 1. So abc, applied to any three-term
monomial identity, says nothing about magic squares of squares.

**What is not covered.** Identities with four or more terms (the `n`-term abc conjecture is not standard); identities
on covers of `V` (Gaussian factors `x_k ± i·y_k`: these make things worse, quality 1/2 for
`√2·x_k = P_k² + Q_k²`); Vojta's conjecture for the surface. The conditional statement "Bombieri–Lang implies
finiteness provided the curves of genus ≤ 1 with infinitely many points are degenerate" is already DES-27 of
`docs/NOVELTY.md` and is not repeated.

## W-3. Quotients by sign changes — a classification; dead for arithmetic

**Formulation.** A subgroup `H` of the sign changes corresponds to a binary code `W` of length 9 with all weights
even: `X_W = V/H` is the normalised cover of `ℙ²` given by the square roots of `∏_{i ∈ supp w} L_i`, `w ∈ W`.

**Statement W-3a (proved, given the standard formula for double planes and that quotient singularities are
rational).** `q(X_W) = 0` and `p_g(X_W) = A₆(W) + 3·A₈(W)`, `A_w` = number of words of weight `w`.
*Proof.* `H⁰(K)` of a resolution splits into eigenspaces of the dual group `W`; the part for `{0, w}` is `H⁰(K)` of
the double plane branched on the `|w|` lines of `w`. No four of the nine lines are concurrent, so that branch curve
has only ordinary double and triple points, the double plane has rational double points (`A₁`, `D₄`), and
`p_g = C(|w|/2 − 1, 2)` = 0, 0, 1, 3 for weight 2, 4, 6, 8; `q = 0` likewise. ∎
**Checks (computed, `w3_sign_quotients.py`):** the full code gives 84 + 27 = 111 = `h⁰(O(3)) − 6·9` for the complete
intersection `V`; the projections to 5, 6, 7, 8 cells give 0, 1, 7, 31, the values for intersections of 2, 3, 4, 5
quadrics.

**Statement W-3b (computed).** There are 10,356 codes with `p_g = 0` (1,444 orbits under the dihedral group of the
grid). With `s` the number of cells involved and `K ≡ π*((s/2 − 3)H)` on the normal cover:
`s ≤ 5`: `K < 0` (rational surfaces; 500 orbits); `s = 6`: `K ≡ 0` (800 orbits: Enriques-type quotients of the K3
projections, and rational ones when the cover has a non-canonical point); `s = 7`: `K > 0`, **144 orbits, all of
them `(ℤ/2)³`-covers branched on seven lines with all seven non-zero words of weight 4** (the simplex code);
71 of the 144 have only rational double points and then `p_g = q = 0`, `K² = 2`, the invariants of a numerical
Campedelli surface (classically: `(ℤ/2)³`-covers of the plane branched on seven lines). No code with `p_g = 0`
involves 8 or 9 cells. The 84 words of weight 6 (K3 double planes) fall into 16 orbits.

**Kill test.** (i) No quotient maps onto a curve of genus ≥ 1 (`q = 0`; already DES-24). (ii) The quotients with
`K ≤ 0`, where rational points can be expected to be dense or parametrised, involve at most six cells: they are
intermediate covers of the del Pezzo, K3 and Enriques coordinate projections of Auel–Singer (abstract of
arXiv:2609.09351) and of the repository's pair-curve K3 surfaces. (iii) Every quotient involving seven or more
cells has `K > 0` on its normal model; the smallest ones are the Campedelli-type quotients of the seven-cell
surfaces. For those, as for `V`, only Bombieri–Lang applies. **Verdict: dead** — no quotient was found on which
points are accessible and which is not already a quotient of a known projection. The Campedelli-type quotients
are recorded as the simplest general-type surfaces through which the seven-square problem factors; nothing is
proved about their points.

**Not done.** Kodaira dimension of the 73 + 107 + 169 + 23 + … orbits with a non-canonical point `(1/4)(1,1)`;
quotients by groups that also permute cells; whether "Campedelli" (not only "numerical invariants of") holds, i.e.
minimality and the fundamental group; comparison with the body of Auel–Singer (only the abstract was read).

## W-4. A descent map — dead

**Statement W-4a (proved, given the Kobayashi–Ochiai theorem and that `V` is of general type, both recalled).**
There is no dominant rational self-map of `V` of degree > 1. *Proof.* A resolution of `V` is of general type
(`K = O(3)` on a complete intersection with nodes); dominant rational self-maps of a variety of general type are
birational. ∎ So any map from magic squares to magic squares is an automorphism (Auel–Singer compute the group;
its elements permute and change signs of the roots, per the repository's reading), and preserves the height. A
descent "from a solution to a smaller solution" can therefore only be a correspondence (a covering, as in Fermat's
proof for four squares in arithmetic progression), not a map; that is what the repository's 2-descents are.

**Kill test on a candidate (computed, `w1_w4_w8_small.py`).** The point `(e², e·x·y)` on `E_α: Y² = X³ − α²X` is
the double of the four points with `X = (e ± x)(e ± y)` (checked exactly on 7 lines). A second halving would give a
smaller line with the same `α`. On the 7 lines of the two near misses: 0 of 28 halves are again doubles. The Markoff
analogy fails for the same reason: the equations are diagonal, so the Vieta involution of each variable is a sign
change, and the group generated is finite.

## W-5. S-unit equations — dead as a duplicate

In `ℤ[i]`, `z_k = x_k + i·y_k` has norm `2e²`; with `w_k = z_k/z̄_k` (norm 1; `w_k = e^{iθ_k}`, `cos θ_k = α_k/E`
up to the labelling of `x_k, y_k`) the magic conditions read

    w₁ + w₁⁻¹ + w₂ + w₂⁻¹ = w₃ + w₃⁻¹,     w₁ + w₁⁻¹ − w₂ − w₂⁻¹ = w₄ + w₄⁻¹,

two six-term unit equations in the group generated by `i` and `π/π̄` for the primes `p = ππ̄` of `e`. The first
equation alone is Theorem S of `sunit_theorem/SUNIT_THEOREM.md` (Evertse–Schlickewei–Schmidt; bound
`2·exp(30¹⁵(3r + 1))`). **Kill test:** for `r ≤ 2` the repository and the cited prior art already have "none", so
the bound is trivial compared with what is known. **Dead.** The only thing added here is the function-field form of
the same equation, where the unit inequality is sharp enough to prove something (W-6).

## W-6. The polynomial analogue — pursued; partly decided

**Question.** Are there binary forms `r_(i,j) ∈ ℂ[s, t]` of one degree `d`, without common factor, not all
proportional, with `r_(i,j)² = E + iα + jβ`? Over ℚ a solution with nine distinct cells would give infinitely many
magic squares of squares. Geometrically: a rational curve on `V`. Bruin–Thomas–Várilly-Alvarado prove that `V`
is algebraically quasi-hyperbolic (abstract of arXiv:1912.08908, read through a summarising tool; the abstract does
not say that the finitely many curves of genus ≤ 1 are determined), so the question is not answered there.

**Reduction (proved here).** `A_k = x_k + i·y_k`, `B_k = x_k − i·y_k` are forms of degree `d` with
`A_k·B_k = 2e²`, and `α_k = x_k² − e² = (A_k² + B_k²)/4`. So a solution is the same as four factorisations
`2e² = A_k·B_k` with

    (1)  A₁² + B₁² + A₂² + B₂² = A₃² + B₃²,        (2)  A₁² + B₁² − A₂² − B₂² = A₄² + B₄².

Write `A_k = c_k·M_k` with `M_k` monic dividing `e²`, `M_k' = e²/M_k`; then `α_k = p_k M_k² + q_k M_k'²` with
`p_k q_k = 1/4`. The *type* of line `k` is the unordered pair `{M_k, M_k'}`; it is self-dual if `M_k = e`, and then
`α_k` is a constant times `e²`. Primitivity gives: **no linear form divides `M_k` and `M_k'` for three values of
`k`** (it would divide `e`, three of the `α_k`, hence the fourth, hence all nine roots).
A solution is *constant* if all types are self-dual (all cells proportional to `e²`).

**Statement W-6a (proved by hand; centre root with at most two distinct roots).** If `e = s^a·t^b`, every solution
of (1), (2) with all `α_k ≠ 0` is constant. *Proof.* `M_k = s^{a+δ_k}t^{b−δ_k}` up to duality, so
`α_k = P_k·s^{2(a+δ_k)}t^{2(b−δ_k)} + Q_k·s^{2(a−δ_k)}t^{2(b+δ_k)}`, `P_kQ_k = 1/4`, `δ_k ≥ 0` (one monomial
`κ_k e²` if `δ_k = 0`). Distinct monomials are independent, so in (1) the levels `δ₁, δ₂, δ₃` must agree (a level
present once cannot cancel; if `δ₁ = δ₂ ≠ δ₃` then `α₃ = 0`), and likewise `δ₄` in (2). If the common level is 0
the solution is constant. Otherwise `P₁ + P₂ = P₃`, `1/P₁ + 1/P₂ = 1/P₃` give `P₁² + P₁P₂ + P₂² = 0`, and (2) gives
`P₁² − P₁P₂ + P₂² = 0`; so `P₁P₂ = 0`, a contradiction. ∎
This is the function-field counterpart of "no nine squares with a centre root `p^k q^l`" (NSQ-04/05 and the prior
art named there).

**Statement W-6b (proved given the unit inequality (BM) below in its strong form, and given the computation
W-6c for `d ≤ 5`; centre root with at most three distinct roots).** If `e = s^a t^b (s+t)^c`, every solution of
(1), (2) with all `α_k ≠ 0` is constant. Since any three points of the line are projectively equivalent, this says:
**in a non-constant primitive polynomial solution with `α, β, α ± β ≠ 0`, the centre root has at least four
distinct roots.**

(BM), strong form, *recalled and not re-read in this session*: if `u₁ + … + u_n = 0` with `S`-units `u_i` of
`ℂ(t)` and no proper subsum vanishes, then the projective height `H(u₁ : … : u_n) ≤ ½(n−1)(n−2)(|S| − 2)`
(Brownawell–Masser 1986, Theorem B; Voloch 1985; for `n = 3` it is Mason–Stothers). **What was confirmed in this
session** (arXiv:2111.05085, Theorem 5, through a summarising reader) is only the weaker
`max_i H(u_i) ≤ C(k, 2)·(|S| + max(0, 2g − 2))` for `1 + u₁ + … + u_k = 0`. With the weak form the argument below
gives `d ≤ 45` instead of `d ≤ 5` (and a 4-term step of reduced degree ≤ 13 instead of ≤ 1), which the computation
does **not** cover. So W-6b stands or falls with the strong form; a reader should check the constant.

*Proof given (BM).* The six terms of (1) are non-zero `S`-units for `S` = the three roots of `e`; their gcd is 1 by
primitivity. Split (1) into minimal vanishing subsums (blocks). One block of six: `2d ≤ 10(3 − 2)`, so `d ≤ 5`,
covered by W-6c. Otherwise the blocks have 2, 3 or 4 terms, and in each, after removing the gcd (a square), the
terms are squares of monomials of reduced degree `d'` with `2d' ≤ 0`, `1`, `3` respectively; so `d' = 0`, or
`d' = 1` in a 4-block, where the terms would be among `s², t², (s+t)²`, which are linearly independent, forcing a
proper vanishing subsum. Hence in every block all monomials are equal: grouping the six terms by monomial, each
group has at least two terms and coefficient sum zero. If type 3 is not self-dual, `M₃²` must equal a term of line
1 or 2, so type 3 = type 1, say; then if type 2 differed, the group of `M₂²` would consist of terms of line 2 only,
forcing `M₂ = M₂'` and `p₂ + q₂ = 0`, i.e. `α₂ = 0`. If type 3 is self-dual, the group of `e²` forces types 1 and 2
self-dual in the same way. So the three types of (1) are equal; the same for (2) when `d ≥ 6`. All four types
equal and not self-dual is impossible by the computation in W-6a (`P₁P₂ = 0`); all self-dual is the constant
solution. ∎

**Statement W-6c (computed, `w6_function_field.py`, exact arithmetic).** For every `e = s^a t^b (s+t)^c` with
`a ≥ b ≥ c ≥ 0` and `1 ≤ a + b + c ≤ 6` (22 exponent patterns) and every 4-tuple of types not all self-dual
(19,191 4-tuples in total), the system (1), (2), `p_kq_k = 1/4`, `α_k ≠ 0` has no solution over ℂ (null space of the
linear system over ℚ, then a Gröbner basis equal to {1}). This needs no unit inequality; it covers `d ≤ 6`, one
more than W-6b needs. **Control:** for (1) alone (seven squares: three lines through the centre) the script finds
a solution for each of the 51 triples of equal non-self-dual types and for no other triple.

**By-product: the hexagon conic (proved by direct substitution; seven squares only).** For (1) alone with three
equal types the solutions are `P₂ = ω·P₁` (`ω` a primitive cube root of unity). All of them lie over one conic
of the plane, `α² + αβ + β² = ¾E²`, parametrised by `f = M/M'` as `(E : α : β) = (f : (f²+1)/2 : (ωf² + ω̄)/2)`;
it is the conic tangent to the six lines `E ± α`, `E ± β`, `E ± (α+β)` (its dual passes through the hexagon of the
grid), and on it `E ± (α − β)` are not squares (discriminant −8), in agreement with W-6a. On real points it is
`cos θ + cos(θ + 2π/3) + cos(θ + 4π/3) = 0`. Over ℚ the conic has the point `(2 : 1 : 1)`, where `E + α = 3`,
`E − α = 1`: the six tangent lines restrict to constants times squares with the classes 3 and 1 mixed, so this conic
carries no family of seven rational squares (it does over `ℚ(√2, √3)` after clearing the constant 2; not checked
further). Whether this conic is in the repository's seven-square folders was not checked beyond a keyword search.

**Small degrees for all `e` (proved by hand).** Roots of degree 1 (cells of degree 2): the image in the plane is a
conic tangent to all nine lines (impossible: its dual would pass through three collinear points of the grid) or a
doubly covered line (at most two branch points, each on at most three of the nine lines). So there is none. Roots of
degree 2 follow from W-6a (the centre root has at most two roots).

**What is not decided.** Centre roots with four or more distinct roots (degree ≥ 4): the positions of the roots
are moduli and the six-term unit inequality only gives `d ≤ 5(r − 2)` for the unsplit case; split cases contain
genuine conic identities when `r ≥ 4`. The same method would run for `r = 4` (one modulus) with resultants; not done.
The repository's arithmetic theorems on the primes of the centre root (three primes `≡ 1 (mod 4)`, …) have the
same shape, and W-6a, W-6b are their function-field counterparts with every exponent pattern allowed.

## W-8a. Orthogonal matrices — dead, proved

Rows and columns of the root matrix `R` have norm `3e²`. **Statement W-8a (proved).** For no choice of signs is `R`
orthogonal up to scale when the roots are rational and `e ≠ 0`: `R·Rᵀ = 3e²·I` would give `det(R)² = 27e⁶`, and 27
is not a square. (In the language of doubly stochastic matrices: the matrix of cells divided by `3e²` is never
orthostochastic through rational roots.) **Computed:** the degeneracy polynomial of the "unitarity triangle" of two
rows, `4p₁p₂ − (p₃ − p₁ − p₂)²` with `p_k` the products of cells, is the same for all three pairs of rows and all
three pairs of columns, `J = 3E⁴ − 6E²(α² + β²) − (α² − β²)²`; orthogonality of two rows for some signs is `J = 0`.
So the reformulation cuts out a quartic curve of the plane, not the surface, and over ℚ nothing lies on it in the
orthogonal sense. Not shown: that `J = 0` has no rational point of `V` above it for other reasons (two rows
orthogonal without the whole matrix being so).

## W-8b, W-8c. Dead on arrival (reasons, no computation)

- **Siegel mass formula / theta correspondence.** These count representations of one quadratic form by another
  (a dual pair `O × Sp`). Here the conditions are six independent diagonal quadrics in nine variables whose common
  zero set is a surface of general type with finite automorphism group: there is no group acting with an open orbit,
  hence no Siegel–Weil average. The count of `(α, β)` for a given centre is a circle-method problem with six
  quadrics in nine variables, far outside its range.
- **Pila–Wilkie / determinant method.** The surface is algebraic, so the "transcendental part" is empty and
  Pila–Wilkie says nothing; the determinant method gives upper bounds for the number of points of bounded height,
  never zero.
- **Brauer–Manin on `V`.** `V(ℚ)` is not empty (degenerate squares), so there is no obstruction to the existence of
  points; and classes of the Brauer group of the open set of non-degenerate squares that ramify along the
  degenerate locus give no obstruction for rational points (Harari's formal lemma, recalled, not re-read). An
  obstruction can only live on something with finitely many points to exclude: the curves of the fibrations, which
  is where the repository works.

## P. Prior art searched (this session), and what was not searched

Opened: arXiv:2609.09351 (Auel–Singer; abstract only, through a summarising reader: automorphism group, Hodge
diamond, Picard sublattice of rank 518, del Pezzo/K3/Enriques coordinate projections; no mention of sign
quotients beyond those, of Campedelli surfaces, of rational curves or of polynomial solutions in the abstract);
arXiv:1912.08908 (Bruin–Thomas–Várilly-Alvarado; abstract only: quasi-hyperbolicity of the surface);
arXiv:2111.05085 (for the quoted form of Brownawell–Masser). One web search for polynomial / function-field magic
squares of squares (10 results: arXiv:1506.06621, 1610.03430, 1908.03236, 2510.08286, Wikipedia, MathWorld,
MathPages kmath417; titles only, none about polynomial solutions). Repository: keyword searches for octahedral,
Campedelli (none), resonance/multinet (none), Mason/Brownawell (none relevant), function field / polynomial solution
(none), orthogonal/orthostochastic (none); `docs/NOVELTY.md` DES-24, DES-27, `sunit_theorem/`, `xexc_curves/`,
`xexc_geometry/` read in part.
**Not searched:** Zenodo, GitHub (uwe-schwarz, Kepler71, others), multimagie.com, MathPages beyond the title,
the bodies of the three arXiv papers, the literature on Campedelli surfaces and on arrangements (Falk–Yuzvinsky on
multinets is cited from memory). So every statement above may be known; in particular W-3a/W-3b may be in the body
of Auel–Singer, and W-6a/W-6b may follow from the explicit symmetric differentials of Bruin et al.

## What was not done (summary)

W-6 for four or more roots; verification of the strong form of (BM); Kodaira dimensions of the quotients with
non-canonical points; ℚ-curve variants in W-1; identities with more than three terms in W-2; W-7 entirely; no Lean;
no review by a second agent.
