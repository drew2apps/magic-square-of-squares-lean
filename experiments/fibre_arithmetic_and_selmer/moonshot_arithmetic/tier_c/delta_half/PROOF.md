Written by an AI model (Claude), not read by a person; proposed tier C pending separate review.
Revised 5 Dec 2026 to address the gaps of the separate AI review r1 (`../../reviews/r1/REVIEW.md`); see `../FIXES.md`.

# Δ = 1/2 for the ratio fibration of the surface of magic squares of squares (MS.md §8.3)

Folder: `tier-promotions/w1/delta_half/`. Programs (Python 3.13 standard library, exact arithmetic; written
from this text, not from the repository's scripts):

| file | what it checks | output | time |
|---|---|---|---|
| `dh_param.py` | I1: the parametrisation of the fibres (P1–P3) | `dh_param.out` | 0.2 s |
| `dh_check.py` | D1–D4: discriminants/resultants, the candidate fibres, the closed points of the fibre over the roots of Q1, Q2 (D2b), the fibre over `x² + 1`, the Galois action | `dh_check.out` | 0.2 s |

"Tier E" marks a result taken from the literature and not reproved here. What is promoted is the computation of
the invariant Δ; the density bound that follows from it stays "a special case of Loughran–Smeets 2016, Thm 1.2
(tier E)".

## 0. Statement

Let `V ⊂ P⁸_Q` (coordinates `a, b, c, d, e, f, g, h, i`, the square roots of the nine cells of a 3×3 magic square
read row by row) be the surface

    b² + h² = d² + f²,  2a² = f² + h²,  2c² = d² + h²,  2e² = b² + h²,  2g² = b² + f²,  2i² = b² + d²,

i.e. the surface of 3×3 magic squares of nine squares (by P1 below these six relations among the cells are
exactly "the cells form a magic square"), and `x = (b + d)/(h + f): V ⇢ P¹` the edge-ratio map.

**Theorem Δ.** Let X be any smooth proper integral Q-variety with a dominant morphism `f: X → P¹_Q` whose generic
fibre is birational over `Q(x)` to the generic fibre of the edge-ratio map of V (for instance `f: Ṽ′ → P¹` of
`MS.md` §8.3: Ṽ the minimal resolution of V, Ṽ′ obtained by blowing up the base points of x). Then the generic
fibre of f is geometrically integral, and in the notation of Loughran–Smeets (GAFA 26 (2016), arXiv:1511.08027,
(1.4) and Thm 1.2)

    δ_D(f) = 1 for every closed point D ≠ (x² + 1),   δ_{(x²+1)}(f) = 1/2,   Δ(f) = Σ_D (1 − δ_D(f)) = 1/2.

**Corollary (given Loughran–Smeets Thm 1.2, tier E).** The number of `x ∈ P¹(Q)` of height ≤ B whose fibre is
everywhere locally soluble is `≪ B²/(log B)^{1/2}`. (This is the "special case of Loughran–Smeets" of `MS.md`
§8.2/§8.3; its proof is theirs.)

**Corrections to `MS.md` §8.3 found on the way (neither changes Δ).** Component counts and multiplicities depend
on the model (δ_D does not: LS Lemma 3.11). The statements below are made on the regular model M of §2–§3, which over
these two points is the minimal regular model over `O_{P¹,D}` (§3, D5); what holds on *every* regular proper model is
said separately (D5).
1. Over a root of `Q1` or `Q2` the fibre of M is reduced but **not irreducible**: `F0F8FLFU(x0, t)` is a constant
   times a square in `κ(D)[t]` (with constant `(2mnS)²`, a square in `κ(D)`), so the fibre has two geometric
   components, both defined over `κ(D)`, crossing transversally at 32 geometric points (D2, D2b); `δ_D = 1` still.
   ("reduced and irreducible ... written argument, not computed" is wrong in the word "irreducible".) On every
   regular proper model the fibre contains the strict transforms of these two components, with multiplicity one;
   "reduced" and "exactly two components" are statements about M only (a blow-up adds components, D5).
2. Over `x² + 1 = 0`, besides `2·C′` (whose reduced curve `C′` has four geometric components, each over `Q(i)`) and
   the 32 multiplicity-one exceptional curves over `(i, ±i)`, the fibre of M contains 16 further exceptional curves,
   over the four "triple points" `t ∈ {1, −1, 0, ∞}` (where two branch curves and the fibre meet); they have
   **multiplicity 2**, so they do not enter `I_D`. On every regular proper model the fibre contains these 16 curves
   (strict transforms, multiplicity 2) and the 32 multiplicity-one curves; that the latter are *all* the
   multiplicity-one components is a statement about M (D5). (Omitted from MS §8.3's text; already recorded in
   REV25-C, `reviews/review_rev25c.md` Decision A, and in `docs/RECONCILE_0.8.5.md` RC-37. An earlier version of this
   file said "missed by REV25-C"; that was wrong, as review r1 pointed out.)

## 1. Inputs

**Tier E.**
- (LS-def) Loughran–Smeets, arXiv:1511.08027, eq. (1.4): for a codimension-one point D of the base, `I_D(f)` is the set
  of geometric irreducible components of multiplicity one of `f^{-1}(D)`, `Γ_D` a finite quotient of
  `Gal(κ(D)‾/κ(D))` through which the action on `I_D` factors, `δ_D = #{γ ∈ Γ_D with a fixed point on I_D}/#Γ_D`
  (0 if `I_D = ∅`; independent of the choice of `Γ_D`).
- (LS-Thm 1.2) X proper smooth over a number field, `f: X → Pⁿ` dominant with geometrically integral generic
  fibre: `Δ(f) = Σ_D (1 − δ_D(f))` and the counting bound above.
- (LS-3.11) Loughran–Smeets §3.3: R a DVR with perfect residue field; `π: X → Spec R` separated of finite type with
  smooth generic fibre is *almost smooth* if for every étale R-algebra R′ every R′-point of X lies in the smooth
  locus. Lemma 3.11: if `X₁, X₂` are proper, almost smooth, integral, and there is a birational map `X₁ ⇢ X₂`
  compatible with the maps to Spec R, then `δ_D(π₁) = δ_D(π₂)` (D the closed point).
  (Definitions and Lemma 3.11 read from the arXiv PDF on 4 Dec 2026 via a text extraction.)
- (BLR) A regular R-scheme of finite type: every point with values in a strict henselisation of R (hence every
  R′-point, R′ étale) factors through the smooth locus (Bosch–Lütkebohmert–Raynaud, *Néron Models*, §3.1,
  Prop. 2, as recalled; not re-read). So **regular ⇒ almost smooth** (for flat, finite type, smooth generic fibre).
  This is the reference Loughran–Smeets themselves give for the same step ([10, Prop. 3.1.2] in their bibliography,
  = BLR 3.1/2; checked in the LS PDF by review r1).
- (Min) Minimal regular models (Lichtenbaum, Shafarevich): a normal, connected, projective curve of arithmetic
  genus ≥ 1 over the fraction field of a DVR has a minimal regular proper model, unique up to unique isomorphism,
  and every regular proper model dominates it (Liu, *Algebraic Geometry and Arithmetic Curves*, Thm 9.3.21; as cited
  by review r1). A birational morphism of regular fibred surfaces is a composite of blow-ups of closed points (Liu,
  Thm 9.2.2), and a regular model is minimal iff its closed fibre contains no exceptional curve (Castelnuovo's
  criterion, Liu §9.3). (Numbering as recalled, not re-read; used only in D5.)
- (Res) Resolution of the rational double point `A₁` over a field of characteristic 0: if the complete local ring
  is `κ[[u, v, w]]/(w² − Q(u, v) + (higher order))` with Q a non-degenerate binary quadratic form (or `w² = uv`), one
  blow-up of the maximal ideal gives a regular scheme whose exceptional divisor is the conic `w² = Q(u, v)` (resp.
  `w² = uv`) over κ, geometrically irreducible when the ternary form `w² − Q` has rank 3. (Standard.)

**I1 (proved here; `dh_param.py`).** The generic fibre of `x: V ⇢ P¹` is birational over `Q(x)` to the curve
`C_η: y_j² = F_j(t)` (`j = 0, 8, L, U, 4`) of `lemma_f/PROOF.md` (with `m = x, n = 1`), which is smooth, projective
and geometrically integral of genus 49 (`lemma_f/PROOF.md` 1.2).
*Proof.* P1 (exact identity): every 3×3 magic square over a field of characteristic 0 is
`E+p, E−p−q, E+q / E−p+q, E, E+p−q / E−q, E+p+q, E−p` (the space is 3-dimensional; these are 3 free parameters and all
eight lines sum to `3E`), and its cells satisfy `B + H = D + F = 2E`, `F + H = 2A`, `D + H = 2C`, `B + F = 2G`,
`B + D = 2I`; conversely, given B, D, F, H with `B + H = D + F` these relations define a magic square (substitute).
With cells = squares of the coordinates this gives the six equations of V. On V, `b² − d² = f² − h²`, i.e.
`(b − d)(b + d) = (f − h)(f + h)`. Where `h + f ≠ 0` and `x = (b + d)/(h + f)`, put `u = h + f`, `v = b − d`; then
`f − h = x v` and `b = (xu + v)/2, d = (xu − v)/2, f = (u + xv)/2, h = (u − xv)/2` (P3 checks these on 4216 integer points;
the derivation is the two lines above). Conversely (P2, exact polynomial identity) these b, d, f, h satisfy
`b² + h² = d² + f²` and the remaining equations become, with `t = u/v`,
`4a² = v²F0(t), 4i² = v²F8(t), 16c² = v²FL(t), 16g² = v²FU(t), 16e² = v²F4(t)`, where
`F0 = x² + t², F8 = 1 + x²t², FL = (x+1)²(t−1)² + (x−1)²(t+1)², FU = (x−1)²(t−1)² + (x+1)²(t+1)², F4 = 2(x²+1)(t²+1)`.
So `(t, y0, y8, yL, yU, y4) = (u/v, 2a/v, 2i/v, 4c/v, 4g/v, 4e/v)` and its inverse identify the open part of the
generic fibre where `v(h + f) ≠ 0` with an open part of `C_η`. ∎ Since Ṽ′ → V is birational and compatible with x, the
same holds for `f: Ṽ′ → P¹`.

**I1′ (V is irreducible; the missing sentence pointed out by review r1).** V is cut out by six quadrics in P⁸, so every
irreducible component of V has dimension ≥ 2. The closed subset `V ∩ {v(h + f) = 0}` has dimension 1: on
`V ∩ {b = d}` the first equation gives `h² = f²`, and then `a, c, e, g, i` are determined up to sign by `(b : f)`
(`a² = f²`, `i² = b²`, `2c² = 2e² = 2g² = b² + f²`); on `V ∩ {h + f = 0}` it gives `b² = d²` and again everything is
determined up to sign by `(b : f)` (`a² = f²`, `i² = b²`, `2c² = 2e² = 2g² = b² + f²`); and `b = d = f = h = 0` forces all
nine coordinates to vanish. So no component of V lies in `{v(h + f) = 0}`, and every component meets the open set
`U = V ∖ {v(h + f) = 0}`. By the computation above U is isomorphic to an open subset of the surface
`S: y_j² = F_j(x, t)` (j = 0, 8, L, U, 4; affine in `x, t`), and S is irreducible: each component of S has dimension
≥ 2 (five equations in seven variables) while every fibre over the x-line is a curve, so every component dominates
the x-line and gives a component of the generic fibre `C_η`, which is integral. Hence U, and so V, is irreducible.

## 2. The normal model and the local analysis

Fix a closed point D of `P¹_Q`, `R = O_{P¹,D}` (a DVR, uniformiser π, residue field `κ(D)`), `L = Q(x)(t)(y_j)` the
function field of `C_η`, and let `N` be the normalisation of `P¹_{R,t}` (the t-line over R) in L. N is integral,
normal, finite over `P¹_R`, proper over R, with generic fibre `C_η`. Its singular points form a finite set of
closed points of the special fibre (N is normal of dimension 2 and `C_η` is smooth). Let `M → N` be a resolution
(Lipman, tier E; explicit in §3 for the one point that matters). M is regular, proper, integral over R, with
generic fibre `C_η`, hence almost smooth by (BLR).

**Lemma 2.1 (reduction to M; proof).** `δ_D(f) = δ_D(M → Spec R)`.
*Proof.* `X_R = X ×_{P¹} Spec R` is regular (X smooth over Q), proper, integral, with smooth generic fibre (char 0),
hence almost smooth (BLR); its special fibre is `f^{-1}(D)`, so `δ_D(X_R) = δ_D(f)`. Its generic fibre is birational
to `C_η` (I1 and the hypothesis), which gives a birational map `X_R ⇢ M` over R. Apply (LS-3.11). ∎

**Lemma 2.2 (generic points of the special fibre; proof).** Let `F̄_j ∈ κ(D)[t]` be the reductions of the five forms
(as binary forms of formal degree 2), `ξ` the generic point of `P¹_{κ(D)}`. Suppose no `F̄_j` is 0. Let
`R_D = {T ⊆ {0,8,L,U,4} : ∏_{j∈T} F̄_j = c_T g_T² with c_T ∈ κ(D)^×, g_T ∈ κ(D)‾[t]}` (a subgroup under symmetric
difference). Then the points of N over ξ are regular points at which the special fibre has multiplicity one; the
geometric irreducible components of `N_D` through them number `|R_D|`, and if every `c_T` (T ∈ R_D) is a square in
`κ(D)` then each of them is defined over `κ(D)`. In that case `δ_D(f) = 1`.
*Proof.* `O_{P¹_R, ξ}` is a DVR with uniformiser π and residue field `κ(D)(t)`; all `F_j` are units in it, so
adjoining their square roots is étale there (characteristic 0), N is étale over `P¹_R` above ξ, hence regular there,
and π remains a uniformiser upstairs (multiplicity one). The fibre over ξ is `Spec κ(D)(t)[y_j]/(y_j² − F̄_j)`; over
`κ(D)‾(t)` this étale algebra is a product of `|R_D|` fields (its Galois group is the quotient of `(Z/2)⁵` dual to
the classes of the `F̄_j` modulo squares, whose kernel is `R_D`), and its factors are labelled by the compatible
choices of `∏_{j∈T} y_j = ±√c_T · g_T` for `T ∈ R_D`. `Gal(κ(D)‾/κ(D))` acts through its action on the `√c_T`; if all
are in `κ(D)` it fixes every factor, i.e. every such component. These components are untouched by `M → N` (an
isomorphism over the regular locus), so they lie in `I_D(M)` and every Galois element has a fixed point: `δ_D(M) = 1`,
and Lemma 2.1 gives `δ_D(f) = 1`. ∎ (If `R_D` is trivial there is one such component, geometrically integral.)

## 3. The fibres

**D1 (`dh_check.py`, exact).** The expansions of FL, FU, F4; their t-discriminants and leading coefficients and the
ten pairwise t-resultants equal non-zero constants times products of `x, x−1, x+1, x²+1, Q1, Q2`, where
`W = x⁸ + 14x⁴ + 1 = Q1·Q2`, `Q1 = x⁴ + 2x³ + 2x² − 2x + 1`, `Q2 = Q1(−x)`, and `Q1, Q2, x² + 1` are irreducible over Q
(Gauss's lemma: no rational root, no factorisation into integer quadratics). At x = ∞ the forms are taken
homogeneous in `(m : n)` with `n = 0`. Hence for D outside the *candidate set*
`{0, ∞, 1, −1, (x²+1), (Q1), (Q2)}` the `F̄_j` are binary quadratic forms with non-zero leading coefficient and
discriminant and pairwise coprime: a product over non-empty T is squarefree of positive degree, so `R_D` is
trivial and **δ_D = 1** by Lemma 2.2.

**D2 (exact).** At `x = 0, ∞, 1, −1` and at the roots of Q1, Q2 no `F̄_j` vanishes; the program computes `R_D` and
the constants `c_T`:
- `x = 0` and `x = ∞`: `R_D` has 16 elements, the 15 non-trivial `c_T` are 1 or 4;
- `x = ±1`: `R_D` has 16 elements, `c_T ∈ {1, 4, 16, 64}`;
- a root of `Q1` (resp. `Q2`), `κ(D) = Q[a]/(Q1(a))` (resp. Q2): `R_D = {∅, {0,8,L,U}}`, and
  `F̄0F̄8F̄LF̄U = c·g²` with the certificate `c = (2mnS)²` (computed in `κ(D)`).
All `c_T` are squares in `κ(D)`; **δ_D = 1** by Lemma 2.2. (This is correction 1 of §0.)

**D2b (reducedness over the roots of Q1, Q2; the argument is review r1's, computed here in `dh_check.py` D2b).**
Lemma 2.2 only looks at the generic points of the closed fibre; that suffices for δ_D, but not for the word "reduced".
Let D be a root of Q1 (Q2 is the same). The program checks, exactly in `κ(D) = Q[a]/(Q1)`: the five leading coefficients
and the five t-discriminants are non-zero (no root at ∞, all roots simple, so no branch curve `F_j = 0` is tangent to
the fibre `π = 0`); the pairs `{0, 8}`, `{L, U}`, `{j, 4}` have no common root; each of the four pairs
`(a, b) ∈ {0, 8} × {L, U}` has exactly one common root `t_ab ∈ κ(D)`, at which the other three forms are non-zero and
`det(∇F_a, ∇F_b) ≠ 0` (gradients in `(x, t)` at `(x0, t_ab)`), so the two branch curves meet transversally; and the four
`t_ab` are distinct. At any other closed point of the fibre N is étale over `P¹_R` or a double cover branched along one
smooth curve transverse to the fibre, so N is regular and the fibre smooth there. At a point P of N over `(x0, t_ab)`
(8 geometric points over each, by the signs of the three unit `y`'s: 32 in all), `(F_a, F_b)` is a regular system of
parameters downstairs, so `(y_a, y_b)` is one of N, and `π ≡ αF_a + βF_b` modulo `m²` with `αβ ≠ 0` (the three linear
forms are pairwise independent); hence `π = α′y_a² + β′y_b² + (order ≥ 3)` with `α′β′ ≠ 0`: N is regular at P and the
fibre has an ordinary double point there. So **N is regular along the whole fibre (M = N there) and the fibre is
reduced**, with 32 ordinary double points. The sign change `y_a ↦ −y_a` (an automorphism of N fixing P) changes the
sign of `y0y8yLyU`, so it swaps the two components `y0y8yLyU = ±(2mnS)g(t)` of D2, and it swaps the two branches at P;
hence each node is a transversal crossing of the two components, and `C₊·C₋ = 32` (geometric count).

**D3, the point `D = (x² + 1)`, `κ(D) = Q(i)` (x ↦ i), π = x² + 1.** Then `F4 = π · 2(t² + 1)`, so `F̄4 = 0`; Lemma 2.2
does not apply and we analyse N at every point of its special fibre. The program checks (exactly, in `Q(i)`):
`F̄0 = t² − 1`, `F̄8 = 1 − t²` (roots `±1`, simple), `F̄L = −8i t`, `F̄U = 8i t` (roots `0` and `∞`, simple), and the values
at `t = ±i`: `(F0, F8, FL, FU)(i, i) = (−2, 2, 8, −8)`, `(i, −i) ↦ (−2, 2, −8, 8)`, all non-zero.

Let Q be a closed point of the special fibre of `P¹_{R,t}` (or of the chart `w = 1/t`) and P a point of N over Q.
Always `y4² = π·2(t² + 1)`.
- (a) Q not a root of `F̄0F̄8F̄LF̄U(t² + 1)`: `y4² = π·unit`, the other `y_j` étale; N is regular at P with parameters
  `(y4, t − t_Q)`, and `ord(π) = 2` along the fibre.
- (b) Q a simple root of exactly one `F̄_j`, `j ∈ {0, 8, L, U}`: `(π, F_j)` is a regular system of parameters at Q
  (simple root), `y4² = π·unit`, `y_j² = F_j·unit`: N is regular at P with parameters `(y4, y_j)`; `ord(π) = 2`.
- (c) Q = `(i, ±1)` (`F0, F8` vanish) or `(i, 0)`, `(i, ∞)` (`FL, FU` vanish) — the four triple points. The program
  computes the linear parts of `l_a, l_b` (the two forms) and π in the parameters `(π, s)`: pairwise independent,
  and `π ≡ α l_a + β l_b` modulo `m_Q²` with `αβ ≠ 0` (α = β = 1/2 at `t = ±1`, 1/4 at `t = 0, ∞`), the remaining forms and
  `t² + 1` units. The double cover in `y_a, y_b` is regular with parameters `(y_a, y_b)` (`l_a = y_a²·unit`,
  `l_b = y_b²·unit`), and then `y4² = π·unit = α′y_a² + β′y_b² + (higher order)` with `α′β′ ≠ 0`: an A₁ point (Res).
  On its blow-up, `y4, y_a, y_b` vanish to order 1 along the exceptional conic E, so `ord_E(π) = ord_E(y4²) = 2`:
  **these exceptional curves have multiplicity 2.** Over each triple point lie 4 geometric points of N (signs
  of the two remaining y's), so 16 such curves in all (correction 2 of §0).
- (d) Q = `(i, ±i)`, i.e. the closed point `(π, t ∓ x)` of the (x, t)-plane: since `t² + 1 = (t − x)(t + x) + π` and
  `t ± x` is a unit at Q, `(π, t² + 1)` is a regular system of parameters at Q (`dh_check.py` D3 checks the linear
  parts), and `y4² = F4 = 2π(t² + 1)` (in the completed local ring with coefficient field `Q(i)` one may write `t ∓ i`
  for `t² + 1` up to a unit), the other four `y_j` units: an A₁ point `w² = uv`. On its blow-up the exceptional conic E has `ord_E(π) = 1` (in the chart
  `v = uv′, w = uw′`: `w′² = v′`, `π = u`), and the strict transform of the fibre has multiplicity 2: **the
  exceptional curves over (i, ±i) have multiplicity 1.** Over each of the two points lie `2⁴ = 16` geometric points
  of N (`y4 = 0`, `y_j = ±√F_j(i, ±i)`, `j = 0, 8, L, U`), so 32 curves.

There are no other points: the roots of `F̄0F̄8` (`±1`), of `F̄LF̄U` (`0, ∞`) and of `t² + 1` (`±i`) are pairwise distinct.
So M (N with the A₁ points of (c), (d) blown up once) is regular, and the multiplicity-one geometric components of
its special fibre are **exactly the 32 exceptional curves of (d)**: the strict transforms of the components of
`N_D` have multiplicity 2 (by (a)), and so have the 16 curves of (c). (The reduced curve `C′` of the components of
`N_D` has `|R_D| = 4` geometric components: `F̄0F̄8 = −(t² − 1)²`, `F̄LF̄U = 64t²`, constants `−1 = i²` and `64`, squares in
`Q(i)`; not needed for Δ.)

**D4, Galois action (exact + two-line proof).** Each of `F0, F8, FL, FU` at `(i, ±i)` is 2 times a square of `Q(i)`
(`−2 = 2·i²`, `2 = 2·1²`, `8 = 2·2²`, `−8 = 2·(2i)²`), and 2 is not a square in `Q(i)` (`(a + bi)² = 2` forces `ab = 0`,
then `a² = 2` or `−b² = 2`). So every one of the 32 points, and its exceptional conic, is defined over
`Q(i, √2) = Q(ζ₈)`, the action of `Gal(Q(i)‾/Q(i))` on `I_D` factors through `Γ_D = Gal(Q(ζ₈)/Q(i)) = {1, γ}`, and γ
(`√2 ↦ −√2`) changes the sign of all four of `y0, y8, yL, yU` (each is `√2` times an element of `Q(i)`), hence fixes no
point over `(i, ±i)` (both points `t = ±i` are `Q(i)`-rational, so γ does not exchange them) and no curve of `I_D`. So
`δ_{(x²+1)}(M) = #{1}/#{1, γ} = 1/2`, and by Lemma 2.1 `δ_{(x²+1)}(f) = 1/2`.

**Conclusion.** `Δ(f) = Σ_D (1 − δ_D(f)) = 1 − 1/2 = 1/2`. Geometric integrality of the generic fibre is
`lemma_f/PROOF.md` 1.2. ∎

**D5 (model dependence of the corrections; supplied by review r1, re-derived here by hand, not by a program).**
δ_D does not depend on the model, but component counts and multiplicities do; the corrections of §0 are first proved
on M and then transferred, as follows. Work over `O_{P¹,D}`; intersection numbers are counted on geometric components
(after base change to the strict henselisation, which is étale).
- *Over a root of Q1 or Q2.* The fibre is `C₊ + C₋` (D2b) with `C₊·C₋ = 32`; from `(C₊ + C₋)·C₊ = 0`, `C₊² = C₋² = −32`.
- *Over `x² + 1`.* The geometric components of M's fibre are the four strict transforms `Z` of the components of `C′`
  (multiplicity 2), the 16 conics `E_c` over the triple points (multiplicity 2) and the 32 conics `E_d` over `(i, ±i)`
  (multiplicity 1). Each exceptional conic of an A₁ point has self-intersection −2. At a triple point the fibre is
  `2·(two lines through the vertex)` of the cone `y4² = α′y_a² + β′y_b²` (by (c)); the two lines lie on the two
  components `Z` that differ in the sign of `y_ay_b`, and their strict transforms meet `E_c` once each
  (check: `F·E_c = 2(−2) + 2(1 + 1) = 0`). At `(i, ±i)` the fibre is `2·L` with `L = {π = y4 = 0}` on `w² = uv`, the total
  transform is `E_d + 2L̃`, `L̃·E_d = 1` (check: `F·E_d = −2 + 2 = 0`), and each of the 16 points lies on exactly one `Z`.
  The `Z` are pairwise disjoint on M (on N they meet only over the triple points, where the blow-up separates them).
  By the symmetry of the sign choices each `Z` meets 8 of the `E_c`-strands (2 over each triple point) and 8 of the
  `E_d`, so `0 = F·Z = 2Z² + 2·8 + 1·8` and `Z² = −12`.
- *So M is minimal over `O_{P¹,D}` for these D.* No geometric component has self-intersection −1 (they are −32, −2,
  −12), so the closed fibre contains no exceptional curve (an exceptional curve would split, over the strict
  henselisation, into disjoint (−1)-curves), and M is the minimal regular model (Min; the generic genus is 49 ≥ 1).
- *Every regular proper model.* Any regular proper model X over `O_{P¹,D}` with generic fibre `C_η` (for instance
  `X_R` of Lemma 2.1) dominates M (Min), and `X → M` is a composite of blow-ups of closed points. So X's closed fibre
  contains the strict transforms of all components of M's fibre, with the same multiplicities: the two components over
  a root of Q1/Q2 (multiplicity one, each over `κ(D)`), and over `x² + 1` the 16 multiplicity-2 curves and the 32
  multiplicity-1 curves. A blow-up can add components (a point on one multiplicity-one component gives a new
  multiplicity-one curve; a point on `C₊ ∩ C₋` gives a multiplicity-2 curve), so "reduced", "exactly two components" and
  "exactly 32 multiplicity-one components" are statements about M (equivalently, the minimal regular model), not about
  every model.
With this, the two corrections of §0 hold as stated (§0 marks which parts are about M).

## 4. Step → how checked

| step | content | how checked |
|---|---|---|
| I1 | magic-square layout; generic fibre of the edge-ratio map birational to `C_η` | `dh_param.py` P1, P2 (exact polynomial identities on a grid exceeding the degrees), P3 (inverse formulas, 4216 points) + prose |
| 2.1 | δ_D(f) computed on any regular proper model | prose, given (LS-3.11), (BLR) — tier E |
| 2.2 | δ_D = 1 when no form vanishes and all `c_T` are squares | prose proof |
| D1 | candidate set; δ_D = 1 elsewhere | `dh_check.py` D1 (exact) + Lemma 2.2 |
| I1′ | V irreducible (no component inside `{v(h+f) = 0}`) | prose (dimension count; added after review r1) |
| D2 | δ_D = 1 at 0, ∞, ±1, roots of Q1, Q2; Q1/Q2 fibre reducible | `dh_check.py` D2 (exact, with square certificate in `κ(D)`) |
| D2b | Q1/Q2 fibre reduced on M, two components crossing at 32 nodes | `dh_check.py` D2b (exact in `κ(D)`: common roots, simple roots, transversality) + prose; argument from review r1 |
| D3 | fibre over `x² + 1`: multiplicity-one components = 32 exceptional curves; 16 more of multiplicity 2 | `dh_check.py` D3 (roots, values, linear parts, exact in `Q(i)`) + prose local analysis, given (Res) |
| D4 | δ = 1/2 at `x² + 1` | `dh_check.py` D4 + prose |
| D5 | self-intersections −32; −2, −2, −12; M minimal; what holds on every regular model | prose (hand computation, from review r1), given (Min) — tier E |
| Δ | `Δ = 1/2` | sum |
| Cor. | counting bound `≪ B²/(log B)^{1/2}` | Loughran–Smeets Thm 1.2 — tier E |

Rerun: `cd delta_half && python3 dh_param.py > dh_param.out && python3 dh_check.py > dh_check.out` (0.2 s each).
