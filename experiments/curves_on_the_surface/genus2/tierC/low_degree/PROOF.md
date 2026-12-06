Written by an AI model (Claude), not read by a person; proposed tier C. Revised on 5 December 2026 after the separate AI
review r3 (gaps G1–G4; see `../FIXES.md`).

# Curves of genus 2, 3, 4 on `Ṽ` over plane curves of low degree

Session w3, 4 December 2026. Written for the repository `magic-square-of-squares-lean` at `081e699` (branch `tierwork`,
`2b489fc`). It re-proves, in a smaller and self-contained form, the item "Genus 2–4 not over plane curves of degree
≤ 3; genus 2 and 4 not over rational plane curves of degree ≤ 5" of `experiments/genus2/G2.md` §2 and §4. The programs
named here were written from this text and from the prose of G2.md; they do not import, copy or adapt any program of
the repository. Everything they decide is decided in exact arithmetic (Python `fractions`, integers).

## 0. Statement

Let `V`, `π : V → ℙ²`, `Ṽ`, `ρ : Ṽ → V` be as in §1. Let `C ⊂ Ṽ` be an irreducible curve that is not one of the 256
exceptional curves of `ρ`, `g` its geometric genus, `Γ = π(ρ(C)) ⊂ ℙ²` its plane image (an irreducible curve),
`d = deg Γ` and `h` the geometric genus of `Γ`.

**Theorem.**
1. If `d ≤ 3`, then `g ∉ {2, 3, 4}`.
2. If `d ∈ {4, 5}` and `h = 0` (`Γ` rational), then `g ∉ {2, 4}`.

Equivalently: genus 2, 3, 4 do not occur over plane curves of degree `≤ 3`, and genus 2 and 4 do not occur over
rational plane curves of degree `≤ 5`. Not claimed: genus 3 over rational quartics and quintics, and `h ≥ 1` for
`d = 4, 5` (both open in G2.md §4.2 as well).

The proof is §§1–4. It uses two programs, `conics_d2.py` (for `d = 2`) and `cubic_d3.py` (for rational cubics); §5 is
a cross-check that is not used by the proof (an independent enumeration of G2.md's configurations, with written
proofs of the conditions N1–N7 that G2.md uses). Section 6 is the table "step → how checked", section 7 the inputs.

## 1. Set-up

**1.1.** `ℙ² = {(E : α : β)}`. The nine *cells* are `c = (i, j) ∈ {−1, 0, 1}²`, the *cell lines* are
`ℓ_c = {l_c = 0}`, `l_c = E + iα + jβ`. A *progression* is one of the eight lines of the `3 × 3` grid: the three
rows `{i = const}`, the three columns `{j = const}`, the diagonals `{i = j}` and `{i = −j}`. `V ⊂ ℙ⁸ = {(z_c)}` is
the surface of points `z` for which `(z_c²)_c = (l_c(x))_c` for some `x ∈ ℙ²` (up to a common factor), `π(z) = x`;
`π` is finite of degree `2⁸`, the Galois group being the sign changes `G = {±1}⁹/±1`. `Ṽ` is the minimal resolution of
the 256 nodes of `V` (they lie over the 8 triple points below; their number is not used here), `ρ : Ṽ → V`, and the
exceptional curves are the curves `ρ⁻¹(node)`. The group `D4` of the square acts on the cells by
`(i, j) ↦ (±i, ±j), (j, i)` and on `ℙ²` by `α ↦ ±α, β ↦ ±β`, `α ↔ β`; it permutes the cell lines and lifts to `V`
(permute and keep the `z_c`), so every statement below is invariant under it.

**Lemma 1.1 (the arrangement).** (a) The nine cell lines are distinct. Three of them are concurrent iff their cells
form a progression; no four are concurrent. For a progression `(a, m, b)` with middle cell `m`,
`l_a + l_b = 2 l_m`. (b) Hence the points where two or more cell lines meet are the 8 *triple points* (one per
progression) and `36 − 8·3 = 12` *double points*: 20 *special points*. (c) Two distinct cells lie on at most one
common progression, and at most 7 (in fact 6) of the 8 progressions pass through one of two given cells, so one
progression avoids both; so any 7 cells contain a progression (the two cells outside them are avoided by some
progression). [Wording of (c) from review r3, G1.]

*Proof.* `l_c` corresponds to the point `(1, i, j)` of the dual plane. Three lines are concurrent iff the three
points are collinear, i.e. iff the three cells are collinear in the affine plane `ℝ²`. The lines of `ℝ²` with three
points of `{−1, 0, 1}²` are the eight progressions (a line with three grid points has a direction `(1, 0)`, `(0, 1)`,
`(1, ±1)` and passes through the middle point of the three), and no line has four. For a progression the middle cell
is the average of the outer ones, so `(1, a) + (1, b) = 2(1, m)`. (c) Two points determine a line. The centre lies on
4 progressions, a cell `(±1, ±1)` on 3, a cell `(±1, 0)`, `(0, ±1)` on 2; so two distinct cells lie on at most
`4 + 3 = 7` of the 8 progressions (in fact at most 6, since two cells lying on 4 + 3 or 3 + 3 progressions share
one: the centre lies on a common progression with every cell, and two cells `(±1, ±1)` that are not opposite share an
edge row or column, opposite ones a diagonal), and a progression through neither of them lies in the other 7 cells. □

(`enum_configs.py` and `conics_d2.py` recompute the 20 special points by exact cross products; `cubic_d3.py` lists
the progressions.)

**1.2. Notation along a curve.** Let `Γ ⊂ ℙ²` be an irreducible curve that is not a cell line, `f : Γ̃ → Γ` its
normalisation, `K = ℂ(Γ̃)`. For every cell `c`, `f*l_c` is a non-zero section of `f*O(1)` (degree `d`); for
`P ∈ Γ̃` let `v_P(c) ≥ 0` be its order at `P`. A point `P` is *odd* if some `v_P(c)` is odd; `B` is the set of odd
points, `b = |B|`; `u_c = {P : v_P(c) odd}`, `v_P = {c : v_P(c) odd}`.

**Lemma 1.2.** (a) `|u_c| ≤ d` and `|u_c| ≡ d (mod 2)`. (b) `Σ_c |u_c| = Σ_P |v_P|`. (c) The cells of `v_P` are
cells whose lines pass through `f(P)`; so `|v_P| ≤ 3`, and `|v_P| = 3` only if `f(P)` is a triple point and `v_P` its
progression; if `|v_P| ≥ 2`, `f(P)` is the special point where the lines of `v_P` meet. (d) At every `P`, at least six
of the nine `v_P(c)` are 0.

*Proof.* (a) `Σ_P v_P(c) = d`, and the points of `u_c` contribute at least 1 each and an odd number each. (b) Both
count the pairs `(c, P)` with `v_P(c)` odd. (c), (d): `v_P(c) > 0` iff `f(P) ∈ ℓ_c`; Lemma 1.1. □

## 2. The genus formula

**Lemma 2.1 (Lemma A, any `h`).** Let `Γ` be as in 1.2. Fix a cell `c₀` and put `L_c = f*l_c / f*l_{c₀} ∈ K*`.
Let `M ⊂ K*/K*²` be the subgroup generated by the classes `[L_c]`, `r = dim_{𝔽₂} M`. Then:

(a) every irreducible component `D` of `π⁻¹(Γ)` has a normalisation `D̃ → Γ̃` that is a Galois cover with group
`(ℤ/2)^r`, branched exactly over the odd points, with ramification index 2 at every point over an odd point; so
`2g(D̃) − 2 = 2^r (2h − 2) + 2^{r−1} b`;

(b) if `C ⊂ Ṽ` is an irreducible non-exceptional curve with `π(ρ(C)) = Γ`, then `ρ(C)` is a component of
`π⁻¹(Γ)` and `g(C) = g(D̃)` for `D = ρ(C)`;

(c) call `c, c'` in one *class* if `[L_c] = [L_{c'}]` (i.e. `l_c/l_{c'} ∘ f` is a square in `K`); the classes are the
fibres of `c ↦ [L_c] ∈ M`, so there are at most `2^r` of them;

(d) if `h = 0`: `c, c'` are in one class iff `u_c = u_{c'}`, and `r` is the affine `𝔽₂`-rank of the vectors
`u_c ∈ 𝔽₂^B`.

*Proof.* (a) Over `ℓ_{c₀}`'s complement, `V` is the affine scheme `{(x, y) : y_c² = l_c(x)/l_{c₀}(x), c ≠ c₀}`
(`y_c = z_c/z_{c₀}`). Its fibre over the generic point of `Γ` is `Spec A`, `A = ⊗_{c ≠ c₀} K[y]/(y² − L_c)`. As
`K ⊃ ℂ` has characteristic 0, Kummer theory gives `A ≅ L^{2^{8−r}}` with `L = K(√L_c : c)` a field, Galois over `K`
with group `Hom(M, μ₂) ≅ (ℤ/2)^r` (induction on the generators: `K'[y]/(y² − a)` is `K' × K'` if `a` is a square in
`K'` and a field otherwise). `π` is finite, so every component of `π⁻¹(Γ)` dominates `Γ`, and the components
correspond to the factors of `A`: each has function field `L`, and its normalisation is the smooth projective curve
`D̃` with function field `L`. Ramification at `P ∈ Γ̃`: in the completion `K_P = ℂ((τ))`, `K_P*/K_P*² = {1, [τ]}`, so
`L ⊗ K_P` is a product of copies of `K_P(√M)`, which is `K_P` or the totally ramified `ℂ((τ^{1/2}))` according as the
homomorphism `M → 𝔽₂`, `m ↦ v_P(m) mod 2`, is zero or not. It is non-zero iff some `v_P(L_c) = v_P(c) − v_P(c₀)` is
odd, i.e. iff the parities of the nine `v_P(c)` are not all equal; by Lemma 1.2 (d) some `v_P(c)` is 0, so this holds
iff some `v_P(c)` is odd, i.e. iff `P` is odd. So over each odd point lie `2^{r−1}` points with index 2 and elsewhere
the cover is unramified, and Riemann–Hurwitz gives the formula.
(b) `ρ` is an isomorphism off the exceptional curves, so `ρ(C)` is an irreducible curve, birational to `C`, contained
in `π⁻¹(Γ)`, which is a curve (`π` finite); hence a component, and the geometric genera agree.
(c) is the definition.
(d) For `K = ℂ(ℙ¹)`, `φ ∈ K*` is a square iff its divisor is even (a degree-0 divisor `D` with `2D = div φ` is
principal, `φ/ψ²` is then a constant, and constants are squares). The divisor of `L_c` is `div f*l_c − div f*l_{c₀}`,
which modulo 2 is the indicator of `u_c + u_{c₀}`. So `[L_c] ↦ u_c + u_{c₀}` is an injective homomorphism
`M → 𝔽₂^B`; its image is spanned by the `u_c + u_{c₀}`, whose dimension is the affine rank of `{u_c}`; and
`[L_c] = [L_{c'}]` iff `u_c = u_{c'}`. □

The *configuration* of `Γ` is the multiset `{v_P : P ∈ B}`; for `h = 0` it determines `b`, the `u_c`, `r` and the
classes.

**Lemma 2.2 (cell lines).** Over the cell line `ℓ_{c₀}` the components of `π⁻¹(ℓ_{c₀})` have genus 1 for
`c₀ = (0, 0)`, 5 for `c₀ = (±1, ±1)`, 17 for `c₀ ∈ {(±1, 0), (0, ±1)}`.

*Proof.* On `ℓ_{c₀}` we have `z_{c₀} = 0`, and the reduced curve over `ℓ_{c₀}` is `{z_c² = l_c, c ≠ c₀}`: the proof
of Lemma 2.1 applies verbatim with the eight other cells (reference cell `c₁ ≠ c₀`). On `ℓ_{c₀} ≅ ℙ¹` each `l_c`,
`c ≠ c₀`, is a non-zero linear form (Lemma 1.1 (a)) with one simple zero, at `ℓ_c ∩ ℓ_{c₀}`. So the odd points are the
points of `ℓ_{c₀}` on another cell line, every `u_c` is one of them, every one of them is some `u_c`, `r = b − 1`, `h =
0` and `g = 1 + 2^{r−2}(b − 4) = 1 + 2^{b−3}(b − 4)`. `b` = (number of triple points on `ℓ_{c₀}`) + (number of double
points on it); the triple points account for two other cells each, so `b = 4` (centre: 4 progressions), `b = 3 + 2`
(cells `(±1, ±1)`: 3 progressions, 2 cells left), `b = 2 + 4` (cells `(±1, 0)`, `(0, ±1)`). □

(This agrees with the repository's H1 Proposition 2.2, tier C, which names `l_(±1,±1)` "edge" and `l_(±1,0)`,
`l_(0,±1)` "corner"; G2.md §3 uses the same names. G1B_NOTE §1 calls `(±1, ±1)` "corner". Only names differ.)

**Lemma 2.3 (targets).** If `h ≤ 1` and `g ∈ {2, 3, 4}`, then `1 ≤ r ≤ 3`, and

| `h` | `g = 2` | `g = 3` | `g = 4` |
|---|---|---|---|
| 0 | `(b, r) = (5, 2), (6, 1)` | `(5, 3), (6, 2), (8, 1)` | `(7, 2), (10, 1)` |
| 1 | `(2, 1)`, `(1, 2)`* | `(4, 1), (2, 2), (1, 3)`* | `(6, 1), (3, 2)` |

\* The entries with `b = 1`, `(1, 2)` and `(1, 3)`: G2.md shows that `b = 1` is impossible; they are kept here as a
superset (harmless: the table only lists what has to be excluded). [Note placed at the table per review r3, G3.]

*Proof.* Lemma 2.1 (a): `g − 1 = 2^{r−2}(b − 4)` for `h = 0`, `g − 1 = 2^{r−2} b` for `h = 1`. `r = 0` forces
`b = 0` and `g ∈ {0, 1}`. For `h = 0`, `g ≥ 2` needs `b ≥ 5`, and then `r ≥ 4` gives `g − 1 ≥ 4`; solve
`2^{r−2}(b − 4) ∈ {1, 2, 3}` for `r = 1, 2, 3`. For `h = 1`, `b ≥ 1` and `r ≥ 4` give `g − 1 ≥ 4`; solve
`2^{r−2} b ∈ {1, 2, 3}`. □

(G2.md shows that `b = 1` is impossible; this is not needed here, see the note at the table.)

## 3. Two lemmas on classes

**Lemma 3.1 (projection; G2.md Lemma P).** Let `Γ` be as in 1.2, `c ≠ c'` in one class, `Q = ℓ_c ∩ ℓ_{c'}`, and
suppose `Γ` is not a line through `Q`. Then `p = (f*l_c : f*l_{c'}) : Γ̃ → ℙ¹` is a non-constant morphism of degree
`d − m_Q`, `m_Q` the multiplicity of `Γ` at `Q` (0 if `Q ∉ Γ`), and `p = sq ∘ φ` with `sq(z) = z²` and
`φ : Γ̃ → ℙ¹` non-constant; so `d − m_Q = 2 deg φ` is even and positive.

*Proof.* `p` is the projection from `Q` composed with `f`; it is constant only if `Γ` lies in a line through `Q`. Its
degree: for a general line `N` through `Q`, `f*N` has degree `d` and its part over `Q` has degree `m_Q` (the
multiplicity of a point is the intersection number with a general line through it, summed over the branches), so the
fibre of `p` over the point `N` has `d − m_Q` points. As `c, c'` are in one class, `L_c/L_{c'} = φ²` with `φ ∈ K`
(constants are squares), and `p = (φ² : 1)`. □

**Lemma 3.2 (Lemma C; `h = 0`, `d ≥ 2`).** Let `Γ` be rational, not a line, not a cell line.
(a) Two cells with the same odd set `u`, `|u| = k`, need `d ≥ k + 2`.
(b) Three cells with the same non-empty `u` form a progression; three cells of a progression with the same `u`
(empty or not), `|u| = k`, need `d ≥ k + 4`. Four cells never have the same non-empty `u`.
(c) If `d = 4`, at most 4 cells have `u_c = ∅`.

*Proof.* Take coordinates `(s : t)` on `Γ̃ = ℙ¹`; then `f*l_c` is a binary form of degree `d`. If `u_c = u`, then
`f*l_c = o · s_c²` with `o` the product of the linear forms vanishing at the points of `u` (each once) and `s_c` a
binary form of degree `(d − k)/2` (constants absorbed into `s_c`, `ℂ` being algebraically closed).
(a) If `u_c = u_{c'} = u`, `(f*l_c : f*l_{c'}) = (s_c² : s_{c'}²)`; by Lemma 3.1 (`Γ` is not a line) it is
non-constant, so `deg s_c ≥ 1`.
(b) A point `P ∈ u` has `f(P)` on the three lines (Lemma 1.2 (c)), so they are concurrent: a progression (Lemma 1.1);
for four cells the four lines would be concurrent, which Lemma 1.1 excludes. Let `(a, m, b)` be a progression with
`u_a = u_m = u_b = u`. From `l_a + l_b = 2l_m`: `o(s_a² + s_b² − 2s_m²) = 0`, so `σ = (s_a : s_b : s_m)` maps
`ℙ¹` to the smooth conic `X² + Y² = 2Z²`. It is non-constant (otherwise `(l_a : l_b)` would be constant on `Γ`,
which would lie in a line through the triple point). Write `(s_a, s_b, s_m) = e · (σ_a, σ_b, σ_m)` with `e` the gcd
and `σ_*` coprime of degree `n`; then `n = deg σ*O(1) = 2 · deg(σ : ℙ¹ → conic)` because `O(1)` restricts to a
degree-2 line bundle on the conic. So `n ≥ 2`, `deg s_a ≥ 2`, `d − k ≥ 4`.
(c) `d = 4`. Let `W ⊂ S⁴` (binary quartics, dimension 5) be the span of `f*E, f*α, f*β`; `dim W = 3` since `Γ` is not
in a line, and `l ↦ f*l` is injective on linear forms. Write `W = ker h₁ ∩ ker h₂` with `h₁, h₂` independent linear
forms on `S⁴`. A cell with `u_c = ∅` has `f*l_c = q_c²`, `q_c ∈ S²` (binary quadrics), and distinct cells give distinct
points `[q_c] ∈ ℙ(S²) = ℙ²` (the `l_c` are pairwise non-proportional, and `q²` determines `[q]`). These points lie on
both conics `Q_i = {[q] : h_i(q²) = 0}`, `i = 1, 2`. Neither `Q_i` is all of `ℙ²`: the squares `q²` span `S⁴` (already
the fourth powers of linear forms do), so `h_i(q²) ≡ 0` would force `h_i = 0`. If `Q₁, Q₂` had a common component,
then either they would be the same conic, `h₁ − λh₂` would vanish on all squares and so be 0, contradicting
independence; or they would share a line `{x q₀ + y q₁}` with `q₀, q₁` independent, and then `W` would contain the
span of `(x q₀ + y q₁)²`, i.e. `⟨q₀², q₀q₁, q₁²⟩`, which has dimension 3 (a relation `a q₀² + b q₀q₁ + c q₁² = 0`
factors into two linear combinations of `q₀, q₁`, one of them zero), so `W = ⟨q₀², q₀q₁, q₁²⟩`; then `f` is the
conic map `(x : y) ↦ (x² : xy : y²)` (followed by a linear map) composed with `(q₀ : q₁)`, so `Γ` is a conic,
contradicting `d = 4`. So the two conics have no common component and by Bezout meet in at most 4 points. □

(G2.md states (c) as "at most `2^{d/2}` cells, `d ≥ 3`"; only `d = 4` is used for `d ≤ 5`, and only `d = 4` is proved
here. The general case would rest on a refined Bezout theorem, not checked here.)

## 4. The cases

Throughout, `Γ` is irreducible of degree `d`, and Lemma 2.3 lists the possible `(b, r)`. If `Γ` is a cell line, Lemma
2.2 gives `g ∈ {1, 5, 17}`; so assume it is not.

**Proposition 4.1 (`d = 1`).** `g ∉ {2, 3, 4}`.
*Proof.* Each `f*l_c` is a non-zero linear form on `Γ ≅ ℙ¹` with one simple zero. Every point of `Γ` on a cell line is
odd, every `u_c` is a single point and every odd point is some `u_c`: `r = b − 1`,
`g = 1 + 2^{b−3}(b − 4)`. By Lemma 1.1 at most three cell lines pass through a point, so `b ≥ 3`; for `b = 3, …, 9`,
`g = 0, 1, 5, 17, 49, 129, 321`. □

**Proposition 4.2 (`d = 2`).** `g ∉ {2, 3, 4}`.
*Proof.* `Γ` is a smooth conic, `h = 0`. A cell line is tangent to `Γ` (`u_c = ∅`) or meets it in two distinct
points (`u_c = {x, y}`). Let `E₀` be the set of tangent cells, `n_t = |E₀|`.
(i) Through a point pass at most two tangent lines of a smooth conic, so `E₀` contains no three concurrent lines, no
progression, and (Lemma 1.1 (c)) `n_t ≤ 6`. By Lemma 3.2 (a) (`k = 2 > d − 2`) two non-tangent cells are never in one
class; so the classes are the singletons of non-tangent cells and, if `n_t > 0`, `E₀`.
(ii) `r = 1`: at most 2 classes, so `n_t ≥ 8`: impossible.
(iii) `r = 2`: at most 4 classes, so `n_t ≥ 6`, `n_t = 6`, and the three non-tangent cells have distinct non-zero
`u₁, u₂, u₃`, and `∅` is one of the values (the class of the tangent cells): the linear span of `u₁, u₂, u₃` has dimension 2, so `u₃ = u₁ + u₂`, and three sets of
size 2 with this relation are the edges of a triangle: `b = 3`. Not a target (`r = 2` needs `b ∈ {5, 6, 7}`).
(iv) `r = 3`: the target is `(b, r) = (5, 3)`. `n_t ≥ 1` (nine classes would need `r ≥ 4`). Consider the graph with
vertex set `B` and one edge `u_c` for each non-tangent cell (distinct edges, by (i)); every vertex lies on an edge.
`r` is the rank over `𝔽₂` of the edge vectors, which is `b − (number of connected components)`. So the graph on 5
vertices has 2 components without isolated vertices, of sizes 2 and 3, hence at most `1 + 3 = 4` edges: `n_t ≥ 5`.
Choose five tangent cells. By (i) they contain no progression, so their dual points `(1, i, j)` have no three
collinear and lie on exactly one conic, which is smooth; the dual conic `Γ*` passes through them, so `Γ*` is that
conic and `Γ` is its dual. `conics_d2.py` runs over all 5-subsets of cells without a progression, computes these
conics exactly (18 distinct ones), and for each the tangent cells, the intersection pattern of the non-tangent cell
lines (a common point of two non-tangent cell lines on `Γ` is a special point on `Γ`), `b` and `r`. Result:
`(n_t, b, r, g) ∈ {(5, 7, 4, 13), (5, 8, 4, 17), (6, 6, 3, 5)}`; no conic has `(b, r) = (5, 3)`. (The two with
`n_t = 6` are `3E² − 4α² − 4β² ± 4αβ = 0`, G2.md's `Γ±`.) □

**Proposition 4.3 (`d = 3`).** `g ∉ {2, 3, 4}`.
*Proof.* *Smooth cubics (`h = 1`).* By Lemma 2.3, `r ≤ 3`, so at most 8 classes, and two cells `c ≠ c'` are in one
class. Lemma 3.1: `3 − m_Q` is even and positive, `m_Q ≤ 1` (smooth), so `m_Q = 1` and `deg φ = 1`: `φ` is an
isomorphism of the genus-1 curve `Γ̃` with `ℙ¹`, impossible.

*Rational cubics (`h = 0`).*
(i) `|u_c|` is 1 or 3 (Lemma 1.2 (a)). By Lemma 3.2 (a), cells with `|u_c| = 3` are alone in their class and two
cells with the same `u` have `|u| = 1`; by Lemma 3.2 (b) (`d < 1 + 4`) no three cells have the same `u`. So every class
has at most 2 cells, there are at least 5 classes, `2^r ≥ 5`, and with Lemma 2.3 `r = 3`, `(b, r) = (5, 3)`.
(ii) Let `n₁, n₃` be the numbers of cells with `|u_c| = 1, 3`. By Lemma 1.2 (b), (c),
`n₁ + 3n₃ = Σ|v_P| ≤ 15` and `n₁ + n₃ = 9`, so `n₃ ≤ 3`, `n₁ ≥ 6`. At most three distinct singletons occur among the
`u_c`: four distinct singletons `{x₁}, …, {x₄}` are affinely independent, so their affine span (the sets of odd size
inside `{x₁, …, x₄}`) would contain all `u_c` (`r = 3`), and the fifth odd point would lie in no `u_c`. With classes
of size `≤ 2` and `n₁ ≥ 6`, exactly three singletons `{x₁}, {x₂}, {x₃}` occur, each for exactly two cells `c_k, c_k'`;
`n₁ = 6`, `n₃ = 3`. Then `Σ|v_P| = 15`, so `|v_P| = 3` for all five odd points. The two odd points `y, z` other than
the `x_k` lie only in sets of size 3, so each of the three cells `d₁, d₂, d₃` with `|u| = 3` has `y, z ∈ u_{d_k}`; these
three sets are distinct (single-cell classes), so after renumbering `u_{d_k} = {y, z, x_k}`.
(iii) By Lemma 1.2 (c): `v_y = v_z = {d₁, d₂, d₃}` is a progression `P₀` and `f(y) = f(z) = T`, its triple point; so
`T` is a singular point of `Γ`. `v_{x_k} = {c_k, c_k', d_k}` is a progression `P_k` with triple point `T_k = f(x_k)`.
`P₁, P₂, P₃` are pairwise disjoint (their nine cells are distinct) and `P₀ ∩ P_k = {d_k}`. A partition of the nine
cells into three progressions is the three rows or the three columns: exactly one part contains the centre; the
progressions avoiding the centre are `{i = ±1}`, `{j = ±1}`, and each of them contains a cell of each diagonal and a
cell of the middle column resp. middle row (`{i = 1} ∋ (1, 0)`, `{j = 1} ∋ (0, 1)`); so if the centre's part is a
diagonal no other part fits, if it is `{i = 0}` the others are `{i = ±1}`, if it is `{j = 0}` the others are
`{j = ±1}`. Up to the transposition `(i, j) ↦ (j, i)` the `P_k` are the rows; renumber so that `P_k = {i = k}`,
`k ∈ {−1, 0, 1}` (and `x_k`, `c_k`, `c_k'`, `d_k = P₀ ∩ P_k` with it). `P₀` meets each row once: it is a column or a
diagonal. Up to the symmetries
`(i, j) ↦ (±i, ±j)` that keep the rows, three cases remain: **A** `P₀ = {j = 0}`, **B** `P₀ = {j = 1}`,
**C** `P₀ = {i = j}` (`cubic_d3.py`, Part 1: 10 such pairs `(P₀, partition)`, 3 orbits under `D4`, represented by A,
B, C).
(iv) Coordinates: A `X = E, Y = α, Z = β`; B `X = E + β, Y = α, Z = β`; C `X = E, Y = α + β, Z = β`. In each case
`T = (0 : 0 : 1)`, the triple point of the row `{i = k}` (where `β = 0`, `E + kα = 0`) is `T_k = (−k : 1 : 0)`, and
`l_{(i,j)} = X + iY + μ Z` with `μ = j` (A), `j − 1` (B), `j − i` (C) (`cubic_d3.py` checks all three facts). An
irreducible rational cubic has exactly one singular point, a double point (a triple point would make it a union of
lines through that point); so `T` is a double point and `Γ = {Z·Q(X, Y) + K(X, Y) = 0}` with `Q ≠ 0` a binary quadric,
`K` a binary cubic, `Q, K` coprime (a common factor would split off a line). The map
`(s : t) ↦ (sQ(s, t) : tQ(s, t) : −K(s, t))` is the normalisation `f` (its inverse is the projection from `T`), and
`f⁻¹(T) = {Q = 0} = {y, z}`. A point `(s : t)` maps to `T_k` iff `K(s, t) = 0` and `(s : t) = (−k : 1)`; as `Γ` passes
through `T_{−1}, T_0, T_1`, `K` has the three distinct roots `(−k : 1)`, so `K = κ · s(s − t)(s + t)` with `κ ≠ 0`, and
`x_k = (−k : 1)`, the zero of `s + kt`.
(v) For a cell `c = (i, j) ∉ P₀`: `f*l_c = (s + it)Q − μκ s(s² − t²) = (s + it)(Q + λR_i)`, `λ = −μκ`,
`R_0 = s² − t²`, `R_1 = s² − st`, `R_{−1} = s² + st`. Since `u_c = {x_i}`, all zeros of `Q + λR_i` other than `x_i`
have even order; a binary quadric with this property has a double root (if `x_i` is not a root, its two roots coincide;
if it is, the cofactor's root must also be `x_i`) or is 0, so its discriminant `D_c` vanishes. With
`Q = q₀s² + q₁st + q₂t²` (named `a, b, c` in the program's output, and `κ` named `k`):
`D_c = q₁² − 4q₀q₂ + 4λ(q₀ − q₂) + 4λ²` (`i = 0`), `q₁² − 4q₀q₂ − 2λq₁ − 4λq₂ + λ²` (`i = 1`),
`q₁² − 4q₀q₂ + 2λq₁ − 4λq₂ + λ²` (`i = −1`). With `λ = −jκ` (A), `(1 − j)κ` (B), `(i − j)κ` (C) one has the identities

- A: `D_(0,−1) + D_(0,1) − D_(−1,−1) − D_(−1,1) = 6κ²`;
- B: `−D_(−1,−1) + 2D_(−1,0) + D_(0,−1) − 2D_(0,0) = 6κ²`;
- C: `−4D_(−1,0) + 2D_(−1,1) + D_(0,−1) + D_(0,1) = 12κ²`

(A by hand: the left side is `[2(q₁² − 4q₀q₂) + 8κ²] − [2(q₁² − 4q₀q₂) + 2κ²]`; all three were found and verified by
`cubic_d3.py`, which computes every `f*l_c` from the parametrisation, divides by `s + it` exactly, forms the
discriminants and verifies `Σ g_c D_c = κ⁴` with `g_c` the above coefficients times `κ²/6` resp. `κ²/12`, by
expansion). So `κ = 0`, a contradiction. □

**Proposition 4.4 (`d = 4`, `h = 0`).** `g ∉ {2, 4}`.
*Proof.* Targets (Lemma 2.3): `r ∈ {1, 2}` and, for `r = 2`, `b ∈ {5, 7}`. `|u_c| ∈ {0, 2, 4}`. Class sizes
(Lemma 3.2): `u = ∅`: at most 4 (c); `|u| = 2`: at most 2 (b), as `2 + 4 > 4`; `|u| = 4`: 1 (a). `r = 1`: two classes
hold at most `4 + 2 = 6 < 9` cells. `r = 2`: at most four classes. Without the class `∅` they hold at most 8 cells; so
`∅` is a class (`≤ 4` cells). With the class `∅` and at most two other classes there are at most `4 + 2 + 2 = 8` cells
(review r3, G2), so there are three classes with non-empty `u₁, u₂, u₃`, holding at least 5 cells, so at least
two of them have 2 cells, hence `|u| = 2`; say `|u₁| = |u₂| = 2`. As `∅` is a value, `r = dim⟨u₁, u₂, u₃⟩ = 2`, so
`u₃ = u₁ + u₂` and `b = |u₁ ∪ u₂ ∪ u₃| = |u₁ ∪ u₂| ≤ 4`: not a target. □

**Proposition 4.5 (`d = 5`, `h = 0`).** `g ∉ {2, 4}`.
*Proof.* Targets: `r ∈ {1, 2}`; for `r = 2`, `b ∈ {5, 7}`. `|u_c| ∈ {1, 3, 5}`, never empty. Class sizes (Lemma 3.2):
`|u| = 1`: at most 3 (b); `|u| = 3`: at most 2 (b: `3 + 4 > 5`); `|u| = 5`: 1 (a). `r = 1`: at most `3 + 3 = 6` cells.
`r = 2`: at most four classes of sizes `≤ 3` with sum 9: sizes `(3, 3, 3)`, `(3, 3, 2, 1)` or `(3, 2, 2, 2)`; a class
of 3 has a singleton `u`.
- `(3, 3, 3)`: `u`'s `{x}, {y}, {z}`, so `b = 3`: not a target.
- `(3, 3, 2, 1)`: `u`'s `{x}, {y}, u₃, u₄`, four distinct points of an affine plane over `𝔽₂`, so
  `u₃ + u₄ = {x} + {y}`: `u₃` and `u₄` agree off `{x, y}`. `b ≥ 5` needs `S = u₃ ∖ {x, y}` of size `≥ 3`; `|u₃| ≤ 3`
  (a class of 2), so `u₃ = S`, `u₄ = S ∪ {x, y}`. Then `v_x` contains the three cells of class `{x}` and the cell of
  `u₄`: `|v_x| ≥ 4`, contradicting Lemma 1.2 (c).
- `(3, 2, 2, 2)`: `u₁ = {x}` and `u₂ + u₃ + u₄ = {x}`, so `x` lies in an odd number of `u₂, u₃, u₄`, each held by
  two cells: `|v_x| ≥ 3 + 2 = 5`. Contradiction. □

*Proof of the Theorem.* Lemma 2.1 (b) reduces it to the genus of the components over `Γ`; Lemma 2.2 and Propositions
4.1–4.5 cover `d ≤ 3` (every irreducible conic is smooth and every irreducible cubic is smooth or rational) and
`d = 4, 5` with `h = 0`. □

## 5. Cross-check (not used above): an independent enumeration of the configurations

G2.md §4.1 counts the configurations of rational `Γ` of degree `d` with `(b, r)` a target, up to `D4` and relabelling
of the points, under its conditions N1–N7. `enum_configs.py` re-implements this from the prose. A configuration is a
multiset of `b` *types* `v_P`; by Lemma 1.2 (c) a type is one cell, two cells, or a progression (53 types).

**5.1 The conditions and their proofs** (for a rational `Γ`, not a cell line, of degree `d ≥ 2`):

- **N1** `|u_c| ≤ d`, `|u_c| ≡ d (mod 2)`: Lemma 1.2 (a).
- **N2** for every cell `c`, `|u_c| + 2·#{P : v_P = {a, b}, {a, b, c} a progression} ≤ d`. Proof: for such `P`,
  `f(P)` is the triple point of `{a, b, c}` (Lemma 1.2 (c)), on `ℓ_c`, and `c ∉ v_P`, so `v_P(c)` is even and
  positive, at least 2; these `P` are not in `u_c`; sum the orders: `Σ_P v_P(c) = d`.
- **N3** (`d = 4`; the only even `d ≥ 4` up to 5) at most 4 cells with `u_c = ∅`: Lemma 3.2 (c). (The program applies
  `2^{d/2}` for even `d ≥ 4`; for `d ≤ 5` this is `d = 4`.)
- **N5** two cells with the same `u`, `|u| = k`, need `k ≤ d − 2`; three cells with the same non-empty `u` form a
  progression, never four; three cells of a progression with the same `u` need `k ≤ d − 4`: Lemma 3.2 (a), (b).
- **N6** for each of the 60 lines `N` through `≥ 2` special points that are not cell lines,
  `#{P : |v_P| ≥ 2, the special point of v_P on N} ≤ d`. Proof: such `P` satisfy `f(P) ∈ N` (Lemma 1.2 (c)), they are
  distinct points of `Γ̃`, and `f*N` is a non-zero section of degree `d` (`Γ ≠ N` as `d ≥ 2`) vanishing at each.
- **N7** `Σ_Q n_Q(n_Q − 1)/2 ≤ (d − 1)(d − 2)/2`, `n_Q = #{P : |v_P| ≥ 2, f(P) = Q}` for the special points `Q`.
  Proof: `n_Q` distinct points of `Γ̃` over `Q` are `n_Q` branches of `Γ` at `Q`, so the delta invariant
  `δ_Q ≥ n_Q(n_Q − 1)/2` (each pair of branches contributes its intersection number `≥ 1`), and
  `Σ_Q δ_Q = (d − 1)(d − 2)/2 − h ≤ (d − 1)(d − 2)/2`.

(There is no N4 in G2.md.) G2.md's "without lemmas" count is N1–N3.

**5.2 Method of `enum_configs.py`.** The row space of the `b × 9` incidence matrix together with the all-ones vector
has dimension `r + 1 ≤ 4`; the program runs over the subspaces `W` spanned by the all-ones vector and `r` types,
takes the multisets of `b` types lying in `W` whose span is `W`, keeps those with affine rank of the columns `u_c`
equal to `r` and satisfying N1–N3, and reduces them to a canonical form under `D4` and relabelling. Then N5, N6, N7
are applied.

**5.3 Results** (`enum_configs_out.txt`, 5 s), compared with G2.md §4.1:

| `d` | N1–N3 (G2.md "without N5–N7") | N1–N7 (G2.md "with N1–N7") | `(b, r, g)` |
|---|---|---|---|
| 2 | 139 (139) | 10 (10) | N1–N3: 138 × (5,3,3), 1 × (6,2,3); N1–N7: all (5,3,3) |
| 3 | 14 (14) | 3 (3) | N1–N3: (5,2,2) × 2, (5,3,3) × 10, (7,2,4) × 2; N1–N7: (5,3,3) × 3 |
| 4 | 261 (261) | 176 (176) | N1–N3: (5,3,3) × 239, (6,2,3) × 22; N1–N7: (5,3,3) × 176 |
| 5 | 26 (26) | 20 (20) | N1–N3: (5,2,2) × 2, (5,3,3) × 20, (7,2,4) × 4; N1–N7: (5,3,3) × 20 |

All eight counts agree with the repository. The enumeration agrees with §4: no genus-2 or genus-4 configuration
survives N1–N3 and N5 for `d = 2, …, 5`; at `d = 3` the three survivors are exactly the cases A, B, C of
Proposition 4.3 (iii); at `d = 2` the ten survivors have five tangent cells and a graph with components of sizes 2 and
3, as in Proposition 4.2 (iv). (G2.md's table row `d = 2`, "all (5, 3, 3) except one (6, 2, 3)", describes the 139,
not the 10.)

## 6. Step → how checked

| Step | How checked |
|---|---|
| Lemma 1.1 (arrangement; 20 special points, 69 lines through two of them, 9 of them cell lines) | hand proof; exact recomputation in `enum_configs.py` (first output line) and `conics_d2.py` (assertion) |
| Lemma 1.2 | hand proof |
| Lemma 2.1 (genus formula, any `h`; classes; `h = 0` description) | hand proof from Kummer theory and Riemann–Hurwitz |
| Lemma 2.2 (cell lines: genera 1, 5, 17) | hand proof; agrees with H1 Prop. 2.2 (repository, tier C) |
| Lemma 2.3 (targets) | hand computation |
| Lemma 3.1 (projection) | hand proof |
| Lemma 3.2 (a), (b), (c for `d = 4`) | hand proofs |
| Prop. 4.1 (`d = 1`) | hand proof |
| Prop. 4.2 (`d = 2`), steps (i)–(iii) and the graph bound in (iv) | hand proof |
| Prop. 4.2 (iv), the conics tangent to `≥ 5` cell lines | `conics_d2.py`, exact over `ℚ` (`conics_d2_out.txt`, CHECK PASS, < 1 s) |
| Prop. 4.3, smooth cubics | hand proof |
| Prop. 4.3 (i)–(iii), the configuration | hand proof; reduction to A, B, C also by `cubic_d3.py` Part 1 |
| Prop. 4.3 (iv)–(v), coordinates, parametrisation, discriminants, `κ = 0` | hand derivation; `cubic_d3.py` Part 2, exact over `ℚ` (`cubic_d3_out.txt`, CHECK PASS, < 1 s) |
| Props. 4.4, 4.5 (`d = 4, 5`, `h = 0`, `g = 2, 4`) | hand proofs |
| N1–N7 | hand proofs (§5.1) |
| Counts 139/14/261/26 and 10/3/176/20 | `enum_configs.py` (`enum_configs_out.txt`, 5 s); equal to G2.md §4.1; a cross-check, not used by the proof |

## 7. What the proof rests on

No theorem of another author specific to this problem; no Miyaoka (Remark G) and no M3-12 result. Standard facts,
used as such (tier E in the repository's sense only if a reviewer wants them listed): Kummer theory for
`(ℤ/2)^r`-extensions of a function field in characteristic 0 and its ramification (tame, via completions); the
Riemann–Hurwitz formula; normalisation of plane curves; multiplicity of a point as the intersection number with a
general line through it (Lemma 3.1); Bezout for two plane conics without common component (Lemma 3.2 (c)); duality of
smooth plane conics and the fact that five points with no three collinear lie on exactly one conic, which is smooth
(Prop. 4.2); the singular point of an irreducible rational plane cubic is a unique double point (Prop. 4.3); for
§5 only, `δ_Q ≥ n(n − 1)/2` for `n` branches and the genus formula for plane curves (N7).

Not done here: genus 3 over rational quartics and quintics, `h ≥ 1` at `d = 4, 5`, Lemma 3.2 (c) for `d ≥ 6`; the
repository's `verify.py`, `verify3.py` (Singular, Magma) were not rerun (neither is installed here, and §4 does not
need them).

**Scope (review r3, G3–G4).** The Gröbner/Magma verdicts of G2.md §4 (its `verify.py`, `verify3.py` and Magma runs of
§4.1) are **not used** by this proof, and neither is G2.md's Lemma C (c) for `d ≥ 6`; they are not part of this item
and stay tier D. The proof of `d = 4, 5` is Props. 4.4 and 4.5; the enumeration of §5 (counts 139/14/261/26 and
10/3/176/20) is a cross-check only and stays one.

**Independent checks (review r3, 4 December 2026).** The separate AI review r3 recomputed, with its own programs
(`reviews/r3/scripts/`, SymPy and exact arithmetic): the 18 conics tangent to five cell lines of Prop. 4.2 (iv),
conic by conic; the configuration of Prop. 4.3 (i)–(iii) and the three discriminant identities of Prop. 4.3 (v), from
the parametrisation and not from the formulas of `cubic_d3.py`; and the counts of §5 by a different enumeration
algorithm. All agree with the outputs here.
