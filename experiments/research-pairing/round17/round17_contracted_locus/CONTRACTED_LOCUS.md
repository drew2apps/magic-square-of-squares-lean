Written by an AI model, not read by a person.

# The contracted locus of the degree-24 tensors on random lines (round 17, sub-agent g1z)

30 November 2026. Tier D: unreviewed; computed and written by an AI model in one session. No novelty or priority
claim; no literature search was made for this lane (it is a computation on objects of this session). Statement
prefix `G1Z-`. The input data (14 symmetric 24-differentials modulo `p = 67108763`, 9 of them also modulo
`p' = 67108859`) come from the sibling folder `round17_tensor_scan` and are **unreviewed and not lifted to `ℚ`**.

**Kill test: not triggered.** The decoding is validated (§3). The positive control in the form asked ("the tangent
lift of the centre line lies in `Z'`") is vacuous, because the centre line is a cell line and the whole surface of
`ℙ(T)` over a cell line lies in the rank locus for a trivial reason (G1Z-2); the control in its correct form holds:
all 14 tensors restrict to the centre line as constant multiples of `(ds²/(s³−s))¹²` (rank 1), while on the other
eight cell lines the restrictions have rank 13 or 5 (§3). The elimination itself was controlled on a planted
example (§4) and, on the real data, by loci that a symmetry argument predicts (G1Z-3).

**Outcome in one sentence.** Modulo `p = 67108763`, with the 14 tensors, on 8 pseudo-random lines `L`, the only
points of `ℙ(T)|_L` (direction `dx = 0` included) where the `3 × 14` matrix `(N; a; b)` has rank ≤ 2 are: the 9 fibres
over the points of `L` on the cell lines (degenerate, all `u`), the point over `L ∩ {α = 0}` in the direction of that
line (`N = 0`: base locus, the conics), and one point over each of `L ∩ {α = β}`, `L ∩ {α = −β}` in the direction of the
centre of the reflection (a curve of fixed points, not a tangent lift). **No other point; no candidate curve.**

Notation. `V → ℙ² = {(E : α : β)}` the `(ℤ/2)⁸`-cover branched on the nine cell lines, `Ṽ` its minimal resolution;
chart `x = (E−α)/β`, `y = (E+α)/β`; cell lines `x = c`, `y = c` (`c = 0, ±1`), `x + y = c` (`c = 0, ±2`); `α = 0` is `x = y`,
`α = ±β` is `y = x ± 2`, `β = 0` is the line at infinity. `ℙ(T)` = the projectivised tangent bundle of the plane,
coordinates `(x, y, u)`, `u = dy/dx`. A tensor is `η = Σ_k A_k dx^k dy^(24−k)/Den`, `Den = D¹²`,
`D = (x³−x)(y³−y)((x+y)³−4(x+y))`; `N(x, y, u) = Σ_k A_k u^(24−k)` (so `η = N·dx²⁴/Den`), total degree of the `A_k` in
`(x, y)`: 78 (computed). `W` = the span of the `d` tensors (`d = 14`, or `d = 9` for the Klein eigenspace `(+,+)`).
Rows: `N`, `a = N_x + u N_y`, `b = N_u`. `Z = {rank(N; a; b) ≤ 2} ⊂ ℙ(T)` (closure; at `u = ∞` in the chart
`w = dx/dy`).

---

## 1. Statements

### G1Z-1. Tangent lifts of curves of genus ≤ 1 lie in `Z` (proved; any characteristic ≠ 2 in which the tensors are regular)

> Let `C ⊂ Ṽ` be an irreducible curve of geometric genus ≤ 1 whose image `Γ` in the plane is a curve. Then the
> tangent lift of `Γ` lies in `Z`. If the genus is 0 it lies in the base locus `{N = 0}`.

*Proof.* Let `ν: C̃ → Ṽ` be the normalisation. For `η ∈ W`, `ν^*η` is a regular section of `ω_{C̃}^{⊗24}`: zero if the
genus is 0, a constant `c_η` times `dz²⁴` if it is 1. The cover is Galois of 2-power degree, so `C̃ → Γ̃` is
separable, and `ν^*η` is the pull-back of the rational 24-differential `η|_Γ = N(x, y, u_Γ)·dx²⁴/Den` of `Γ̃`. Hence
along the lift `t ↦ (x(t), y(t), u(t))` (off the cell lines; `t` a separating parameter)
`N_i = λ(t)·c_i` for all `i`, with one function `λ`. Differentiating, with `y' = u x'`:
`x'·a + u'·b = λ'·c`. If `c ≠ 0` this is a multiple of `N` (off the zeros of `λ`); if `c = 0` then `N = 0` and
`x'a + u'b = 0` along the lift. If `x' ≢ 0` the rows `N, a, b` are dependent. If `x' ≡ 0` then `u ≡ ∞`; in the chart `w = 1/u`,
`Ñ = Σ A_k w^k`, the same argument with the direction `(w, 1)` gives rank ≤ 2 for the rows `Ñ`, `ã = Ñ_y + wÑ_x`,
`Ñ_w`; and `det(N, a, b) = −u⁷¹·det(Ñ, ã, Ñ_w)` for every `3 × 3` minor (from `N = u²⁴Ñ`, `a = u²⁵ã`,
`b = 24u²³Ñ − u²²Ñ_w`), so `u = ∞` is a zero of the minors taken with formal degree 71 in `u`. ∎

Remarks. (1) The rank of `(N; a; b)` at a point `Q` is the rank of the 1-jet of the vector of sections restricted
to the contact plane of `ℙ(T)` at `Q` (spanned by `∂_x + u∂_y` and `∂_u`); it does not depend on the trivialisation
(`N → λN` changes the rows by row operations) or on the coordinates. So `Z` is intrinsic, and invariant under
every plane automorphism that preserves `W`. (2) The statement needs neither "ω₄ restricted to `C` is not zero"
(M3 §11.2) nor that `ω₄⁶ ∈ W`: if all tensors vanish on `C` the lift is in the base locus, which is part of `Z` and
is examined too. (3) `Z` is only a necessary condition (the true one is rank ≤ 1 for `(N; a + q b)` with `q` the
curvature of `Γ`).

### G1Z-2. The nine surfaces over the cell lines lie in `Z`; the right test on a cell line (proved, given the divisibilities of the ansatz, which hold by construction and were re-checked in §3 for the direction of the line)

> For a cell line `ℓ = {f = 0}` the surface `π⁻¹(ℓ) ⊂ ℙ(T)` lies in `Z`, and the plane numerators `N` vanish on its
> tangent lift (to order 24 in the direction variable). So, for the plane numerators, `Z` says nothing about the cell lines themselves.

*Proof.* In the frame `(f, s)`, `η = Σ_K B_K df^K ds^(24−K)/Den` with `f^(12−⌊K/2⌋) | B_K` (regularity on the smooth part
of `V`). On `f = 0` only `K = 24` survives: `N|_{f=0} = B_24·t²⁴`, `t = df/ds`; `∂_t N = 24N/t`, so the rows are dependent
(rank is intrinsic, remark (1)); and `N = 0` at `t = 0`, the direction of the line. ∎

The tensors themselves do not vanish there: the restriction of `η` to `ℓ` is `(B_0/f¹²)|_ℓ·ds²⁴/(Den/f¹²)|_ℓ`. **The
correct test for a cell line** is whether these `d` restrictions are proportional with constant ratios (rank 1 of
the `d` polynomials `(B_0/f¹²)|_ℓ`); see G1Z-4 (1).

### G1Z-3. Reflections (proved, given that the reflection preserves `W`; the invariance and the eigen-dimensions are tested modulo `p`, §3)

Let `g` be a reflection of the plane (a harmonic homology with axis `A_g` and centre `c_g`) that preserves `W`, and
`d₋` the dimension of its `(−1)`-eigenspace on `W`. `g` fixes pointwise two curves of `ℙ(T)`: the tangent lift
`Â_g` of the axis, and `K_g = {(P, direction of the line P c_g) : P ∈ A_g}`. `K_g` is **not** a tangent lift.

> At a point of `K_g` where `N ≠ 0`: `rank(N; a; b) ≤ 1 + min(2, d₋)`. At a point of `Â_g` where `N ≠ 0`:
> `rank(N; a; b) ≤ 2 + min(1, d₋)`.

*Proof.* At a fixed point `Q` the odd tensors vanish (24 is even). Divide by an even tensor not vanishing at `Q`:
the ratios `f_i` are even or odd functions near `Q`; `d f_i` kills the `(−1)`-eigenspace `V₋` of `dg` on `T_Q ℙ(T)` if
`f_i` is even, and the `(+1)`-eigenspace if odd. `dg` acts on the fibre direction `F ⊂ T_Q` by the quotient of its
eigenvalues on `T_P/v` and on `v`: `−1` at both curves. The contact plane `D_Q` is invariant and contains `F`. On
`K_g` it maps onto the `(−1)`-eigendirection `v`, so `D_Q ⊂ V₋`: the derivative rows have zero even part, the value
row has zero odd part: rank ≤ 1 + rank of a `2 × d₋` block. On `Â_g`, `D_Q` is the sum of a `(+1)`- and a
`(−1)`-direction: rank ≤ 2 + min(1, d₋). ∎

In the chart: `τ: α ↔ β` has axis `y = x + 2`, centre `(1, −1)`; `τ': α ↔ −β` has axis `y = x − 2`, centre `(−1, 1)`;
`σ: α → −α` has axis `x = y`, centre the point at infinity of direction `u = −1`; `ν: β → −β` has the line at infinity
as axis; `σν` has the centre line as axis. Computed (§3): `d₋ = 1, 1, 4, 4, 2` for `τ, τ', σ, ν, σν` on the 14 tensors,
and `0` for all five on the 9 tensors. So the lemma predicts, and the elimination finds (§5), exactly:

| locus | 14 tensors | 9 tensors |
|---|---|---|
| `K_τ`, `K_τ'` (over `α = ±β`, direction through `(1,−1)` resp. `(−1,1)`) | rank 2 | rank 1 |
| tangent lifts of `α = ±β` | rank 3 (not in `Z`) | rank 2 (in `Z`, forced by the symmetry) |
| `K_σ` (over `α = 0`, `u = −1`) | rank 3 (not in `Z`) | rank 1 |

### G1Z-4. Checks of the data (computed modulo `p`; `cl_checks.py`; counts in §3)

(1) Centre line: the 14 restrictions are constant multiples of `(s³−s)¹²·ds²⁴/(Den/f¹²)`, i.e. of
`(ds²/(s³−s))¹²` (9 non-zero constants, the nine of the eigenspace `(+,+)`); the other eight cell lines: rank 13
(the four lines `x = 0`, `y = 0`, `x + y = ±2`) and rank 5 (`x = ±1`, `y = ±1`). (2) All tensors vanish on the tangent
lift of `α = 0`. (3) `W` is invariant under `τ` (not affine in the chart, and not imposed by the sibling's
construction), `τ'`, `σ`, `ν`, `σν`. (4) `ω₄⁶` and `ω₄ × ⟨ω₄⁵, η₂₀⟩` lie in `W` (ranks at 40 random points). (5) At 20
random points of `ℙ(T)` the rank of `(N; a; b)` is 3 and that of `(N; N_x; N_y; N_u)` is 4; at 5 random points with
`dx = 0` the rank is 3. Items (1)–(4) are necessary conditions for "the 14 vectors span the regular tensors"; they
were not all tested by the sibling for degree 24.

### G1Z-5. The rank locus on a line (computed modulo `p`; exact for each line, given the scripts)

> For each of the lines listed in §5 (8 lines with 14 tensors modulo 67108763; 3 lines with 9 tensors modulo
> each of 67108763 and 67108859) the set of points `(x₀, u₀)`, `x₀ ∈ 𝔽̄_p`, `u₀ ∈ ℙ¹(𝔽̄_p)`, of `ℙ(T)|_L` with
> `rank(N; a; b) ≤ 2` is exactly:
> 1. the nine fibres over the points of `L` on the cell lines (G1Z-2);
> 2. over `L ∩ {α = 0}`: `u₀ = 1` (the tangent lift of `α = 0`), where `N = 0`; with 9 tensors also `u₀ = −1` (`K_σ`, rank 1);
> 3. over `L ∩ {α = β}` and `L ∩ {α = −β}`: the direction through the centre (`K_τ`, `K_τ'`; rank 2 with 14 tensors,
>    rank 1 with 9); with 9 tensors also `u₀ = 1` (the tangent lifts of `α = ±β`; rank 2, `N ≠ 0`).
>
> In particular no point with `u₀ = ∞`, no root `x₀` outside `𝔽_p`, and with 14 tensors **no point of a tangent lift
> with `N ≠ 0` off the cell lines.**

This is what the computation proves modulo `p` (§2 says why it is exhaustive on each line). The gcd of the two
resultants is accounted for completely, with the same multiplicities on every line:

| | degree of `R₀₁`, `R₀₂` | degree of `g` | `x=0, y=0, x+y=±2` | `x=±1, y=±1` | `x+y=0` | `α=0` | `α=β`, `α=−β` |
|---|---|---|---|---|---|---|---|
| 14 tensors, `p` (8 lines) | 30169 | 23654 | 2683 each | 2525 each | 2530 | 290 | 1, 1 |
| 9 tensors, `p` and `p'` (3 + 3 lines) | 30164 | 24262 | 2809 each | 2539 each | 2565 | 295 | 5, 5 |

### G1Z-6. Characteristic `p` (proved given (D), (K), (L) below; so: heuristic as a whole)

The computation is modulo `p`, and it is a statement about the surface in characteristic `p`: no lift to `ℚ` enters.

> Let `k = 𝔽̄_p`, `p = 67108763`. Assume (D) the 14 vectors are symmetric 24-differentials regular on `Ṽ_k` (the
> sibling's computation; unreviewed); (K) the scripts of this folder are correct; (L) the 8 lines are general for
> `Z` (below). Then every irreducible curve of geometric genus ≤ 1 on `Ṽ_k` is one of the 256 exceptional
> curves, the 128 conics over `α = 0`, `β = 0`, or the 16 curves of genus 1 over the centre line.
> The same holds for `p' = 67108859` with the 9 tensors (3 lines).

*Proof.* By G1Z-1 the lift of the image `Γ` lies in `Z`; it is a curve of `Z` whose projection is `Γ`. A line `L` meets
`Γ`; by G1Z-5 the points of `Z` over `L` lie over the 12 points of `L` on the nine cell lines and on `α = 0`, `α = ±β`.
By (L), `Γ` is one of these 12 lines or the line at infinity `β = 0`. The components over these 13 lines have genus
(Riemann–Hurwitz for the `(ℤ/2)^(s−1)`-cover of the line branched at its `s` special points, `g = 1 + 2^(s−3)(s−4)`;
tame; the `s` are counted modulo `p` in `cl_checks.py`, item 6): centre line 1; `x = 0`, `y = 0`, `x + y = ±2`: 17;
`x = ±1`, `y = ±1`: 5; `α = 0`, `β = 0`: 0; `α = ±β`: 5. ∎

(L), precisely: for every irreducible plane curve `Γ` over `k`, not one of the 13 lines, under a curve of `Z`, at
least one of the lines used meets `Γ` in an affine point off the 12 lines. For a line `y = c₁x + c₀` with `(c₁, c₀)`
uniform in `𝔽_p²` this fails with probability at most `13·deg Γ/(p−2)` (the line would have to pass through one of
the ≤ `12 deg Γ` points of `Γ` on the 12 lines, or have one of ≤ `deg Γ` slopes), and `deg Γ ≤ 33086` (the bound for
the degree of the resultants). For 8 independent lines: at most `(13·33086/67108761)⁸ < 10⁻¹⁷` for each `Γ`. The
lines here come from `random.Random` with fixed seeds, so this is a heuristic for the lines actually used, not a
proof. It is **sampled**, not proved.

### G1Z-7. Characteristic 0 (proved given G1Z-6 and (G); what one prime can give)

> Assume G1Z-6 and (G): `Ṽ` has a smooth proper model at `p` with special fibre `Ṽ_k` (expected for every `p ≥ 5`,
> since no further coincidence of the nine lines occurs; not proved here). Let `C ⊂ Ṽ` be a curve of genus ≤ 1
> over `ℚ̄`, not exceptional, with plane image `Γ: F(E, α, β) = 0`, `F` primitive at a prime `𝔭` over `p`. Then
> `F ≡ c·E^i α^j β^l (mod 𝔭)` (`i = 0` if the genus is 0). In particular, if `Γ` is defined over `ℚ` and is not one of
> the lines `E = 0`, `α = 0`, `β = 0`, its primitive integer equation in `(E, α, β)` has a coefficient of absolute
> value at least `67108763`.

*Proof.* The flat limit of `C` at `𝔭` is a curve on `Ṽ_k` whose components have geometric genus at most that of `C`
(semistable reduction), hence are among the 400 curves of G1Z-6; its image is the support of `F mod 𝔭`, which
therefore lies in `Eαβ = 0` (in `αβ = 0` for genus 0). If every coefficient of `F` other than that of the monomial
vanishes, `F` is a monomial, and irreducible only if it is `E`, `α` or `β`; otherwise some coefficient is a non-zero
multiple of `p`. ∎ (With (D) for `p'` as well: also `F ≡` a monomial modulo `p'`.)

This is **evidence, not a proof**, for "the only curves of genus 1 on `Ṽ` are the 16 over the centre line": one
prime cannot exclude a curve whose image degenerates to a union of the three coordinate lines modulo that
prime. For genus 0 the conclusion agrees with M3-12 (theorem), which is a consistency check of the whole chain.

---

## 2. Method: what is exact and what is sampled

For a line `L: y = c₁x + c₀` over `𝔽_p`, the rows `N, a, b` restricted to `L` are vectors of polynomials in `(x, u)`
(`x`-degrees ≤ 78, 77, 78; `u`-degrees 24, 25, 23). With three matrices `C_j ∈ 𝔽_p^(d×3)`,
`M_j = det((N; a; b)·C_j)`, `j = 0, 1, 2`: three `𝔽_p`-combinations of the `3 × 3` minors (Cauchy–Binet), of
`x`-degree ≤ 233 and of `u`-degree 71 (the coefficient of `u⁷²` vanishes identically, see the proof of G1Z-1).
`R₀₁ = Res_u(M₀, M₁)`, `R₀₂ = Res_u(M₀, M₂)` with formal degree 71: polynomials in `x` of degree ≤ `142·233 = 33086`,
computed by evaluation at `x = 0, …, 33672` and Newton interpolation (more points than the bound; at points where a
degree drops the Sylvester determinant with formal degrees is used: this occurred at no point; on every line the
interpolated polynomials agree with direct resultants at 5 further values of `x`). `g = gcd(R₀₁, R₀₂)`.

- *Exact (modulo `p`, given the code):* every point of `Z` over `L`, `u = ∞` included, is a common zero of the three
  `M_j`, so its `x₀` is a root of `g`. `g` is factored; for every irreducible factor the three `M_j(x₀, u)` are formed
  over `𝔽_p[x]/(h)` (PARI), their gcd in `u` is factored, and at every root `u₀` the rank of the full `3 × d` matrix
  and `N = 0` are computed directly. So the list of G1Z-5 is the complete set `Z ∩ π⁻¹(L)`, whatever the `C_j` are
  (random `C_j` only keep the superset small; every root of `g` turned out to carry a point of `Z`, none was an
  artefact).
- *Sampled:* the lines (8, resp. 3 + 3), see (L); the invariance of `W` under the reflections (identity checked at
  10 points beyond the `d` used to solve); the ranks of G1Z-4 (5) (20 + 5 points); the ranks along the mirrors
  (10 points each).
- *Not seen by construction:* components of `Z` inside the fibre of `ℙ(T)` over a point of the plane (not tangent
  lifts); isolated points of `Z`; anything over the line at infinity (`W` is invariant under `τ`, which exchanges
  `β = 0` and `α = 0`, so `Z` near `β = 0` is the image of `Z` near `α = 0`).
- Two-dimensional components: a surface of `Z` dominating the plane would make `R₀₁ ≡ 0` (it is not); a surface
  `π⁻¹(Γ)` shows as a root with "all `u`": only the nine cell lines.

## 3. Checks (`cl_checks.py`, output `cl_checks.txt`; modulo 67108763 with 14 tensors and modulo 67108859 with 9)

- Cell lines: on each of the nine, the coefficients of `f⁰, …, f¹¹` of the numerator in the direction of the line
  vanish for all tensors; rank of the `d` restrictions: centre line 1 (and each is a constant times `(s³−s)¹²`;
  9 of 14, resp. 9 of 9, constants non-zero); `x+y = ±2`, `x = 0`, `y = 0`: 13 (resp. 8); `x = ±1`, `y = ±1`: 5 (resp. 3).
- `N_i(x, x, 1) ≡ 0` for all tensors.
- Ranks at random points: `(3, 4)` at 20 points; 3 at 5 points with `dx = 0`.
- Reflections `τ, τ', σ, ν, σν`: span invariant, `T² = 1`, eigen-dimensions `(13,1), (13,1), (10,4), (10,4), (12,2)`;
  for the 9 tensors `(9,0)` five times.
- Mirrors `α = ±β`, 10 random points each: rank on the tangent lift 3 (9 tensors: 2); in the direction through the
  centre 2 (9 tensors: 1); `N ≠ 0`; rank of `(N; a)` on the tangent lift 2 in both cases (so `Φ` does not contract
  the lines `α = ±β`, in agreement with genus 5).
- Genus over the 13 lines modulo `p`: `s = 4` (centre), 6, 5, 3, 3, 5, 5; genera 1, 17, 5, 0, 0, 5, 5.
- `ω₄⁶`, `ω₄·(two basis vectors of degree 20)` lie in `W`; `ω₄⁵` lies in the plane of degree 20 (40 points).

## 4. Control of the elimination (`cl_toy.py`)

Six polynomials of degree 24 in `u`, `N_i = c_i Q + g²G_i + ghG'_i + h²G''_i` with `g = y − x²`, `h = u − 2x` and random
`Q, G` modulo `p`: the rows are proportional along the tangent lift of the parabola. On 2 lines the elimination
finds exactly the two intersection points with the parabola (once as two rational points, once as a conjugate
pair), with `u₀ = 2x₀`, rank 1, `N ≠ 0`, and nothing else. With six random polynomials (2 lines): `g` is constant.
(An intermediate version of the negative control, which still contained a planted non-lift curve `g = h = 0`,
found that curve: this is how the driver came to distinguish lifts from non-lifts.)

## 5. Runs (`cl_line.py`; outputs `cl_line_p*.txt`)

| tensors | prime | seed | lines | result |
|---|---|---|---|---|
| 14 | 67108763 | 2026113017 | 4 | 9 degenerate fibres, base point (`α = 0`, `u = 1`), `K_τ`, `K_τ'`; unexplained: none |
| 14 | 67108763 | 2026113018 | 4 | the same |
| 9 | 67108763 | 2026113017 | 3 | the same plus `K_σ` and the tangent lifts of `α = ±β` (G1Z-3); unexplained: none |
| 9 | 67108859 | 2026113017 | 3 | the same as the previous row |

Every root of `g` is in `𝔽_p`. The fibres over the lines `x = 0`, `y = 0`, `x + y = ±2` have `N ≡ 0` (rank 0): there the
numerators vanish to higher order than the ansatz requires; over the other five cell lines the rank at a sample
`u` is 2 (9 tensors: 1).

## 6. The degenerate loci, and where each is treated

| locus | why it is in `Z` or invisible | treated by |
|---|---|---|
| the nine cell lines (curves over them) | G1Z-2 | G1Z-4 (1): only the centre line is contracted (rank 1; others 13, 5); M3-16; genera 17, 5 |
| `α = 0` | base locus `N = 0` | M3-12: 64 conics; genus 0 |
| `β = 0` (not in the chart) | image of `α = 0` under `τ` | M3-12: 64 conics; genus 0 |
| `α = ±β` | `K_τ`, `K_τ'` are not tangent lifts; the tangent lifts are in `Z` only for the 9 tensors (G1Z-3) | genus 5 (G1-1 (3) of the sibling note; item 6); `rank(N; a) = 2` on the lifts |
| lines `x = const` | `u = ∞` | seen through the formal degree; none found |
| leaves of the web of `ω₄` | not degenerate for `Z` | nothing needed (remark (2) of G1Z-1); M3 §11.2 in any case |
| fibres of `ℙ(T)` over points; isolated points of `Z` | invisible on a general line | not tangent lifts of curves |
| base locus of `Φ` elsewhere | — | on the lines used the base locus is the lift of `α = 0` only |

## 7. What would make this a proof

1. **(D)** An independent verification that the 14 vectors (or the 9) are regular on `Ṽ` in characteristic `p`
   (the hostile check of the sibling's degree-24 space; the criterion G1X-1 has to be valid in odd
   characteristic). No lift to `ℚ` is needed for G1Z-6 and G1Z-7.
2. **(K)** An independent implementation of §2 (for example the ideal of `3 × 3` minors on `ℙ(T)|_L` in a computer
   algebra system, saturated by the nine points and the base point).
3. **(L)** The elimination on a general line: `c₀` as an indeterminate (bivariate gcd over `𝔽_p`), or a
   deterministic argument replacing the probability estimate.
4. **(G)** Good reduction of `Ṽ` at `p` and the specialisation of curves of genus ≤ 1 (standard; to be written).
5. **From one prime to characteristic 0.** G1Z-7 leaves the curves whose image is a monomial modulo `p`. Closing
   this needs characteristic 0: the tensors lifted to `ℚ` and the elimination over `ℚ` on one rational line. A
   feasible form: `deg gcd` over `ℚ` is at most the degree modulo `p`, so it is enough to prove over `ℚ` that the
   two resultants vanish at the 12 special points of the line to the orders of the table in G1Z-5 (a local
   computation at the degenerate loci; the equality of the multiplicities on all lines and, for the 9 tensors,
   at two primes, suggests that they are the generic ones). Or: the same computation at infinitely many primes
   is not available; a bound for the height of `Γ` is not known.
6. The statement G1Z-3 and the proofs of §1 read by a person.

## 8. Not done, caveats

- Nothing is lifted to `ℚ`; everything rests on the sibling's unreviewed data. The 14 tensors exist for one prime
  only; the 9 for two.
- No literature search for this lane; no novelty claim.
- The multiplicities of the table in G1Z-5 are recorded, not explained.
- The true contraction condition (rank ≤ 1 with the curvature) was not needed and not computed.
- Lines only through pseudo-random coefficients; no line through special points; the line at infinity only
  through the symmetry `τ`.
- The genus formula of G1Z-6 for the 13 lines is a short Riemann–Hurwitz count made here (it reproduces the 16
  curves of genus 1, the 64 + 64 conics and the genus 5 over `α = ±β`); the decomposition of the preimages in
  characteristic `p` is assumed to be the one of characteristic 0.
- `ts_core.py` is a copy of the sibling's file, used only to decode the vectors into the numerators `A_k`.
