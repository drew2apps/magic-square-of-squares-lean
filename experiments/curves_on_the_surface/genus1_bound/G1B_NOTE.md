Written with Claude (an AI model) for this project (agent g1f). 2 December 2026 (UTC). Status: **tier D** (one AI agent wrote it;
an earlier AI agent, g1c, found the argument and a hostile AI review, REFG1B, re-derived it; no person has checked any
of it). The theorem is **conditional on Miyaoka's Remark G** (Publ. RIMS 44 (2008), p. 408), read only through
page-summarising readers. Every number below is recomputed exactly by `g1f/g1b_note_check.py` (output
`g1b_note_check.txt`, 28 checks, "ALL CHECKS PASS").

Corrected after the separate review REF20A ([reviews/review_ref20a.md](../../../reviews/review_ref20a.md)) by the
integrator i20 (an AI model, run 20, 2 December 2026): its S-1 (the pages of Miyaoka 2008 a person must read, §4 and §7)
and two nits (the letter `t` in §0; Remark G's lost summation sign, §4); each change is listed in
[README.md](README.md). No number changes.

# A degree bound for curves of genus 1 on the surface of 3×3 magic squares of squares (G1-B)

## 0. Statement

Let `ℓ_c = E + iα + jβ` for the nine cells `c = (i, j) ∈ {−1, 0, 1}²` ("cell lines" in `ℙ²` with coordinates
`(E : α : β)`). Let `V ⊂ ℙ⁸` (coordinates `z_c`) be the surface `{z : (z_c²)_c = (ℓ_c(p))_c for some p ∈ ℙ²}`, i.e. the
complete intersection of the six quadrics `Σ_c λ_c z_c² = 0` for the six independent linear relations `Σ_c λ_c ℓ_c = 0`;
`π : V → ℙ²` the projection, a Galois cover with group `G = (ℤ/2)⁹/⟨−1⟩ ≅ (ℤ/2)⁸` (sign changes), branched with index 2
along the nine lines; `ρ : Ṽ → V` the minimal resolution, `E_x` its exceptional curves.

**Theorem G1-B (given Remark G).** Let `C ⊂ Ṽ` be an irreducible curve of geometric genus 1, and let `Γ = π(ρ(C)) ⊂ ℙ²`
(a curve: the `E_x` are rational) of degree `d`. Then `d ≤ 152`. Moreover `d ≤ D(S1)`, where
`S1 = Σ_P mult_P(Γ)` over the 8 triple points of the arrangement and `D(0), D(1), …, D(12) = 4, 5, 6, 7, 7, 8, 9, 10,
11, 12, 12, 13, 14`; in particular `d ≤ 4` if `C` meets no `E_x`.

(The 16 known curves of genus 1 lie over the centre line `E = 0`, so `d = 1`; the theorem says nothing new about them.)

Plane degree `d` means degree `2^{t−1}d ≤ 2^{t−1}·152` for the image of `C` in `ℙ⁸`, where `2^t` is the degree of
`C → Γ̃`. (Letter `t` here, not `r`: in §4 `r` counts branch points; renamed by the integrator i20 after the review
REF20A, nit.)

## 1. The arrangement, `V`, `Ṽ` (`g1b_note_check.py` §1)

1. *Special points.* Two cell lines meet in 36 pairs; the intersection points are 8 triple points and 12 double points,
   no point lies on four lines. The triple points are exactly the 8 three-term progressions `(i, m, k)` of the `3×3`
   grid (rows, columns, diagonals), and there `ℓ_i + ℓ_k = 2ℓ_m` (`m` the middle cell). Per line: the centre line
   carries 4 triple points and no double point, each corner line 3 + 2, each edge line 2 + 4.
2. *Singularities of `V`.* Over a point on no line `π` is étale; over a simple point of `ℓ_c`, `z_c² = ℓ_c` (smooth);
   over a double point `ℓ_a, ℓ_b` are local coordinates and `z_a² = ℓ_a, z_b² = ℓ_b` (smooth); over a triple point
   `(i, m, k)`, `u = ℓ_i, v = ℓ_k` are local coordinates, `z_i² = u, z_k² = v, 2z_m² = u + v`, so the local ring is
   `ℂ{z_i, z_m, z_k}/(z_i² + z_k² − 2z_m²)`: an `A₁` point. The other six coordinates are units; the fibre over a triple
   point has `2⁶/2 = 32` points (stabiliser: the 8 sign changes of `z_i, z_m, z_k`). So `V` has exactly `8·32 = 256`
   nodes and is smooth elsewhere.
3. *Euler number.* `e(ℙ² ∖ ∪ℓ) = 3 − (18 − 28) = 13`, `Σ_ℓ e(ℓ ∖ special points) = 18 − 48 = −30`, fibre sizes
   256, 128, 64, 32 over the strata, so `e(V) = 256·13 − 128·30 + 64·12 + 32·8 = 512`, `e(Ṽ) = 512 + 256 = 768`.
4. *Canonical class.* By Hurwitz, `K_V = π*(K_{ℙ²} + ½Σℓ) = π*O(−3 + 9/2) = π*O(3/2)` (a Cartier divisor; `A₁` points are
   canonical), `K_V² = 256·9/4 = 576`, `K_Ṽ = ρ*K_V`, `K_Ṽ² = 576`, `c₂(Ṽ) = 768`, `χ(O_Ṽ) = 112`. `K_V` is ample, so
   `Ṽ` is of general type (Kodaira dimension 2).

## 2. Lemma G1-Z: a smooth double cover of `V` branched exactly at the nodes (`g1b_note_check.py` §2; `z_explicit.py`)

For a progression `P = (i, m, k)`: on `V`, `(z_i + √−1 z_k)(z_i − √−1 z_k) = z_i² + z_k² = ℓ_i + ℓ_k = 2ℓ_m = 2z_m²`. Put

    F = Π_P (z_{i_P} + √−1 z_{k_P}) / z_{00}⁸        (8 factors of degree 1 over degree 8: a rational function on V),

(for each `P` one fixed choice of which outer cell is `i_P`) and let `ψ_Z : Z → V` be the normalisation of `V` in
`ℂ(V)(√F)`.

*(a) `div F` is even.* `R_m := div(z_m) = π⁻¹(ℓ_m)` (reduced: `z_m² = ℓ_m` vanishes to order 2 along it). Off `R_m` both
factors `z_i ± √−1 z_k` are nonzero (their product is `2z_m²`). On `R_m`, `z_i = ±√−1 z_k`; let `R_m⁻` be the union of the
components where `z_i = −√−1 z_k` (generically `z_i ≠ 0` there). At a generic point of `R_m⁻` the other factor
`z_i − √−1 z_k = 2z_i` is a unit, so `z_i + √−1 z_k` vanishes to order `2·ord(z_m) = 2`. Hence
`div(z_{i_P} + √−1 z_{k_P}) = 2R_{m_P}⁻`, `div z_{00} = R_{00}` and `div F = 2(Σ_P R_{m_P}⁻ − 4R_{00})`. On the smooth
locus every Weil divisor is Cartier, so locally `F = (unit)·h²` and `ψ_Z` is étale there.

*(b) At a node.* Let `x` be a node over `P = (i, m, k)`. The chart `z_i + √−1 z_k = 2ξ₁²`, `z_i − √−1 z_k = 2ξ₂²`,
`z_m = √2 ξ₁ξ₂` (i.e. `z_i = ξ₁² + ξ₂²`, `z_k = −√−1(ξ₁² − ξ₂²)`) identifies the germ of `V` at `x` with `(ℂ², 0)/±1`
(`ξ ↦ −ξ`); all three are even functions of `ξ` and satisfy `z_i² + z_k² = 2z_m²`. In `F`:
- the factor of `P` is `2ξ₁²`;
- for a progression `Q ≠ P`, either the middle cell of `Q` is not a cell of `P`: then `z_{m_Q}(x) ≠ 0`, the product of
  the two factors of `Q` is `2z_{m_Q}² ≠ 0` at `x`, so the factor of `Q` is a unit; or neither outer cell of `Q` is a
  cell of `P` (the remaining case, "middle cell of `Q` in `P` and an outer cell of `Q` in `P`", would make `P, Q` share two
  cells, impossible: two lines of the grid share at most one cell): then `z_{i_Q}(x), z_{k_Q}(x) ≠ 0`, so at most one of
  `z_{i_Q} ± √−1 z_{k_Q}` vanishes at `x`, and the factor of `Q` is a unit or `2z_{m_Q}²/(unit)`, where `z_{m_Q} ∈
  {z_i, z_m, z_k}` is an even function of `ξ`;
- `z_{00}` is a unit at `x` unless `00` is a cell of `P`, and then `00 = m` (the centre cell is the middle cell of 4
  progressions and an outer cell of none), so `z_{00}⁸ = (z_m⁴)²` with `z_m⁴` even.

So `F = ξ₁²·u·h²` with `u` an even unit (constants absorbed) and `h` even (`h ≢ 0`); `√u` is holomorphic and even near
`0` (`u(0) ≠ 0`), so `√F = ξ₁·√u·h` is a holomorphic odd function of `ξ`, and the normalisation of the local ring `ℂ{ξ}^{even}` in its extension by `√F` is `ℂ{ξ₁, ξ₂}`. Hence `Z` is smooth
over `x`, with one point over `x`, and `ψ_Z` is the quotient by `ξ ↦ −ξ` there. `Z` is irreducible (`F` is not a square:
the cover is connected over a node).

*(c) Invariants.* `ψ_Z` is étale in codimension 1, so `K_Z = ψ_Z*K_V = Ψ*O(3/2)` (`Ψ = π∘ψ_Z`, degree 512), which is
ample: `Z` is minimal of general type. `K_Z² = 2·576 = 1152`, `e(Z) = 2·512 − 256 = 768`, `χ(O_Z) = (1152 + 768)/12 =
160`. (Check: `e_orb(ℙ², ½Σℓ) = 13 − 30/2 + 12/4 + 8/16 = 3/2` and `512·3/2 = 768`.)

*(d) `Z'` and `Ṽ`.* Let `σ : Z' → Z` be the blow-up of the 256 points `y_x` over the nodes, `e_x` the exceptional curves.
`K_{Z'}² = 896`, `c₂(Z') = 1024`, `χ = 160`, Kodaira dimension 2. Locally `Bl₀(ℂ²)/±1` is the minimal resolution of the
`A₁` point (the total space of `O(−2)`), so the involution lifts and `φ : Z' → Ṽ` is a double cover branched exactly along
`∪E_x`, with `φ(e_x) = E_x`, `φ*E_x = 2e_x` (`(2e_x)² = −4 = 2E_x²`), `K_{Z'} = φ*K_Ṽ + Σ_x e_x`.

*(Remark, not used.)* `Z → ℙ²` is Galois with group the extraspecial group `2^{1+8}`; g1c's construction of `Z` from the
orbifold fundamental group (`h_group.py`) uses Randell's presentation (Invent. Math. 69 (1982) 103–108; correction 80
(1985) 467–468). The explicit equation above makes that unnecessary.

## 3. Lemma G1-n: `D·E_x = 4·mult_P(Γ)` (`g1b_note_check.py` §3)

Let `C` be as in the theorem and assume `Γ` is not a cell line (otherwise `d = 1` and there is nothing to prove). Let
`D ⊂ Ṽ` be the strict transform of `π⁻¹(Γ)`: since `π` is Galois, `D = Σ_{g ∈ G/Stab(C)} gC`, a reduced curve all of whose
components are isomorphic to `C` (geometric genus 1). For a node `x` over a triple point `P` put `n_x = D·E_x`,
`m_P = mult_P(Γ)`.

**Lemma.** `n_x = 4m_P`.

*Proof.* Let `D' = φ⁻¹(D) ⊂ Z'` (reduced: `φ` is étale off `∪E_x`, and no component of `D` is an `E_x`); `D'` is the strict
transform of `D_Z := Ψ⁻¹(Γ)`. By the projection formula `D'·φ*E_x = 2D·E_x`, i.e. `D'·e_x = n_x`. On the other hand
`D'·e_x = mult_{y_x}(D_Z)`. Near `y_x`, `Ψ` is `ξ ↦ (u, v) = (z_i², z_k²)` (local coordinates `u = ℓ_i, v = ℓ_k` at `P`),
two quartic forms in `ξ` that are algebraically independent. If `h(u, v) = 0` defines `Γ` at `P` with leading form `h_m`
of degree `m = m_P`, then `D_Z` is defined by `h(u(ξ), v(ξ))`, whose leading form `h_m(u(ξ), v(ξ))` has degree `4m` and is
nonzero. So `mult_{y_x}(D_Z) = 4m_P`. ∎

Consequences: `N1 := Σ_x n_x = 32·Σ_P 4m_P = 128·S1` and `N2 := Σ_x n_x² = 512·S2` with `S1 = Σ_P m_P`, `S2 = Σ_P m_P²`
(integers); `S2 ≥ S1²/8` (Cauchy–Schwarz over 8 points); `S1 ≤ 3d` (Bézout on each cell line, `Σ_{P ∈ ℓ} m_P ≤ d`,
summed over the 9 lines, each triple point lying on 3). Also `C ∩ ∪E_x = ∅` iff `S1 = 0`.

## 4. The three inequalities (`g1b_note_check.py` §4)

**Miyaoka, Theorem 1.3 (i)** (Publ. RIMS 44 (2008), p. 404; conventions p. 408: surfaces are smooth projective, the
genus of an irreducible curve is that of its normalisation). Let `X` be a surface of non-negative Kodaira dimension and
`C` an irreducible curve of genus `g` on it. For real `0 ≤ α ≤ 1`:

    M(α) := (α²/2)(C² + 3C·K_X − 6g + 6) − 2α(C·K_X − 3g + 3) + 3c₂(X) − K_X² ≥ 0.

**Remark G** (p. 408, as extracted by page readers): "In the subsequent proof, we do not use the irreducibility of C."
Theorem 1.3 (i) stays true for a reduced reducible curve `C = ΣC_i` with `g(C) − 1 := Σ(g(C_i) − 1)` (as extracted;
the summation sign of the second sentence is lost in every extraction).

*Hypotheses, checked.* `Ṽ`, `Z`, `Z'` are smooth projective of Kodaira dimension 2 (§1.4, §2(c), (d)); no minimality or
nefness is needed for (i) (they enter only in (iii)). The curves are reduced (below), reducible and possibly
disconnected — this is where Remark G is used; Theorem 1.3 as stated (irreducible `C`) does not suffice. Remark G as
extracted does not ask for connectedness; a reader should confirm that the proof (§§2–3, pp. 408–416) does not use it
either (REFG1B's reading, and REF20A's page-reader check of pp. 411–412: it does not). Only rational `α` are used below
(`α = c/d` with rational `c`; the minimising `α` of a quadratic with rational coefficients is rational), so the passage
from rational to real `α` in Miyaoka's proof is not needed (Miyaoka's §3 itself fixes `α ∈ [0, 1] ∩ ℚ`, p. 411).

| surface | `K²`, `c₂`, `3c₂ − K²` | curve | `C²` | `C·K` | `g − 1` |
|---|---|---|---|---|---|
| `Ṽ` | 576, 768, 1728 | `D` | `256d² − N2/2` | `384d` | `0` |
| `Z` | 1152, 768, 1152 | `D_Z = Ψ⁻¹Γ` | `512d²` | `768d` | `r/2` |
| `Z'` | 896, 1024, 2176 | `D'` | `512d² − N2` | `768d + N1` | `r/2` |

*Proofs of the entries.*
- `Ṽ`: `π*Γ` is Cartier on `V`, `ρ*π*Γ = D + Σ a_x E_x` with `0 = ρ*π*Γ·E_x = n_x − 2a_x`, so
  `D² = (π*Γ)² − 2Σa_x² = 256d² − N2/2`; `K_Ṽ·D = ρ*K_V·D = K_V·π*Γ = 256·(3/2)·d`. Each component of `D` has genus 1.
- `Z`: `D_Z = Ψ*Γ` is reduced (`Ψ` is étale over the generic point of `Γ`, which is not a cell line),
  `D_Z² = 512d²`, `K_Z·D_Z = 512·(3/2)·d`. The normalisation of `D_Z` (= of `D'`) is a double cover of the normalisation
  of `D` (split or not on each component), branched only at points over branches of `D` through nodes, at most one per
  branch, and the number of branches of `D` meeting `E_x` is at most `D·E_x = n_x`. By Riemann–Hurwitz
  `g(D_Z) − 1 = Σ(g_i − 1) = r/2` with `0 ≤ r ≤ N1` (each component of `D` has `e = 0`).
- `Z'`: `D' = σ*D_Z − Σ_x μ_x e_x`, `μ_x = D'·e_x = n_x` (§3), so `D'² = 512d² − N2`, `K_{Z'}·D' = 768d + N1`.

`∂M/∂(g − 1) = 3α(2 − α) ≥ 0` on `[0, 1]`, so `r = N1` is the worst case. Substituting and dividing by 256, 512, 512:

    F_Ṽ  = 27/4 − 3αd + α²(d²/2 + 9d/4) − α²·S2/2
    F_Z  =  9/4 − 3αd + (3/4)α·S1 + α²(d²/2 + 9d/4 − (3/8)S1)
    F_Z' = 17/4 − 3αd + (1/4)α·S1 + α²(d²/2 + 9d/4 − S2/2)

**Each must be `≥ 0` for every `α ∈ [0, 1]`** if `C` exists. `F_Ṽ`, `F_Z'` decrease as `S2` grows; `F_Z` does not
involve `S2`. So the case `S2 = S1²/8` is the worst one; a triple `(d, S1, S2)` that violates an inequality with
`S2 = S1²/8` violates it for every admissible `S2`.

## 5. The bound (`g1b_note_check.py` §5)

*Large `d`.* Put `α = c/d`, `S1 = σd`, `S2 = σ²d²/8` (`σ ∈ [0, 3]`). As functions of `d` for fixed `(c, σ)`:
`∂G_Ṽ/∂d = −9c²/(4d²)`, `∂G_Z/∂d = 3c²(σ − 6)/(8d²)`, `∂G_Z'/∂d = −9c²/(4d²)`, all `≤ 0` for `σ ≤ 3`. At `d₀ = 154`
three exact pieces cover `σ ∈ [0, 3]`:

| function | `c` | `σ`-interval | max on the interval (exact, negative) |
|---|---|---|---|
| `G_Z` | 5113/2000 | [0, 21627/20000] | ≈ −2.09·10⁻⁵ |
| `G_Z` | 21017/10000 | [21627/20000, 4553/4000] | ≈ −4.04·10⁻⁵ |
| `G_Z'` | 3131/1000 | [4553/4000, 3] | ≈ −1.05·10⁻³ |

(each `G` is a quadratic in `σ`; checked at the endpoints and at the vertex; `α = c/d ≤ 1` for `d ≥ 154`). By the
monotonicity, for every `d ≥ 154` and every real `S1 ∈ [0, 3d]`, some `F` is negative at some `α ∈ (0, 1]`.

*Small `d`.* For `d ≤ 153` and every `S1 ∈ ¼ℤ ∩ [0, 3d]` (a superset of the integers), `S2 = S1²/8`, the minimum of
each quadratic over `α ∈ [0, 1]` is computed exactly. Survivors with `d ≥ 150` and integer `S1`: `(150, 171)`,
`(151, 172)`, `(152, 173)`; none at `d = 153`. The largest surviving `d` for `S1 = 0, …, 12` is the table `D` of §0.
Hence `d ≤ 152`, and `d ≤ 4` when `S1 = 0`. ∎

*Margins.* The certificate's margins are small (`10⁻⁵`) but exact (rational arithmetic). The bound is not expected to
be sharp: no inequality used sees the arithmetic of the curves.

## 6. Tests (`g1b_note_check.py` §6; REFG1B; g1c)

- Positive controls: the three inequalities hold for known curves of genus 0 (the 64 conics over `α = 0`), 5 (over
  `α = β`) and 49 (over `a + b = √3`), with their own intersection data (minima 1088 … 2176).
- Negative controls: `(d, S1) = (153, 174)` and `(154, 175)` fail, `(152, 173)` survives.
- Mutations: without `F_Z'`, or without `F_Z`, survivors exist up to the end of the scan (`d = 399`): both inequalities
  are needed; `r = 0` in `F_Z` (forgetting the genus of `D_Z`) would give `d ≤ 4`, so the `r`-term matters.
- Independent recomputations: g1c's `g1_degree_bound.py`, REFG1B's `my_bound.py`/`my_cert.py` (own code), and
  `g1b_note_check.py` (written from scratch) agree on the invariants, the three forms, the certificate and the lattice
  scan. For one nodal curve the polynomial `M` agrees identically with a derivation from Langer's orbifold
  Bogomolov–Miyaoka–Yau inequality (g1c, `bmy_bound.py` Part 5).
- What would falsify G1-B: a misreading of Remark G or of Theorem 1.3 (i) (the decisive inputs); a wrong intersection
  number (each is derived twice: here and by REFG1B by hand); an error in Lemma G1-Z (then `Z`, `Z'` and `F_Z`, `F_Z'`
  fall; `F_Ṽ` alone gives no bound).

## 7. Dependency table

| step | statement | computation (exact) | second program / derivation | what a person must read |
|---|---|---|---|---|
| 1 | arrangement, `V` has 256 nodes, `e(V) = 512`, `K_V = π*O(3/2)` | `g1b_note_check.py` §1 | g1c `g1_degree_bound.py` A; REFG1B by hand | §1 (standard) |
| 2 | Lemma G1-Z: `Z` smooth, branched exactly at the nodes; `K_Z² = 1152`, `c₂ = 768`, `χ = 160`; `Z'`, `φ` | `g1b_note_check.py` §2, g1c `z_explicit.py` | g1c `h_group.py` (group-theoretic, via Randell: remark only); REFG1B re-derived by hand | §2 (a)–(d) |
| 3 | Lemma G1-n: `n_x = 4m_P`; `S1 ≤ 3d`, `S2 ≥ S1²/8` | `g1b_note_check.py` §3 | g1c's proof via `Ṽ/G = Bl₈ℙ²`, `ψ*F_P = 2ΣE_x`; REFG1B checked; direct count on the conics over `α = 0` | §3 |
| 4 | Miyaoka 1.3 (i) for reducible reduced curves | — | Ciliberto–Roulleau, arXiv:1406.7478, Thm 2.1 (the same inequality, ×2, for an irreducible curve on a surface with `κ ≥ 0`, attributed there to [Miyaoka 2008, Cor. 1.4]; they do not use reducible curves); Langer's orbifold BMY for nodal curves (g1c `bmy_bound.py`) | **Miyaoka, Publ. RIMS 44 (2008) 403–417: Theorem 1.3 (i), p. 404; Remark G and the conventions, p. 408; the whole proof, §§2–3, pp. 408–416 (in particular the set-up and symbol list of §3, p. 411, where `C` is called irreducible and `α` is rational; the log resolution, p. 412; Proposition 3.2 and Lemma 3.3, p. 414; Proposition 3.5, p. 415; the proof of Theorem 1.3, pp. 415–416) — read with a reduced, reducible, possibly disconnected `C` in mind (REFG1B's reading: the only place `g` enters is the adjunction formula `C² + CK − Σm_i(m_i − 1) = 2g − 2`, valid for reduced reducible `C` with Remark G's `g`; irreducibility and connectedness are not used)** |
| 5 | the table of §4 (intersection numbers, genera) | `g1b_note_check.py` §4 | REFG1B by hand; g1c Part B | §4 |
| 6 | certificate at `d₀ = 154`, monotonicity | `g1b_note_check.py` §5 | g1c `g1_degree_bound.py` E; REFG1B `my_cert.py` | §5 (or run the script) |
| 7 | lattice scan `d ≤ 153`, table `D(S1)` | `g1b_note_check.py` §5 | g1c Part D, `z_table3.py`; REFG1B `my_bound.py` (to `d = 400`) | — |

Page numbers of Miyaoka (2008) were taken on 2 December 2026 from the EMS Press file of the article through a
page-summarising reader (not from the printed page); Remark G's quoted sentence was extracted the same way by g1c (four
times), REFG1B (three times) and g1f (once).

## 8. What this note does not do

- It does not remove the dependence on Remark G. Without it (Theorem 1.3 for one irreducible component only, plus the
  Hodge index theorem on `Z`) one gets only G1-B0: `d ≤ max(2304, B(σ))` for `σ = S1/d < 4 − 2√2`,
  `B(σ) = 1152(9 − 1.5σ)/(2(3 − 0.75σ)² − 9)`, and nothing for larger `σ` (`G1C.md` §10.1, corrected by g1f).
- It does not classify the curves of degree `6 ≤ d ≤ 152` (degrees `≤ 5`: G1-Q4, G1-Q5 and M3-16/17, separately).
- Nothing here is formalised in Lean.
