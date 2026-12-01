import Mathlib.Tactic
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-!
# Theorem M3-12: some polynomial identities of the proof (those listed below; not the theorem), checked by the Lean kernel

Written by an AI model (k13, run 19) on 1 December 2026 (UTC); not read by a person.

The paper, cited below as [M3] with its own numbering (Lemma 2.1, formula (1), Computation 4.1, ...): D. Carlson, "Rational curves on the surface of 3×3 magic squares of squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source
read is `Carlson_rational_curves_magic_squares_v3.tex` (dated 30 November 2026, file header "v5h"), SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea`; the numbering used here was checked against that
file. The posted aiXiv v1 LaTeX source (https://aixiv.online/src/2612.00004v1, SHA-256 `1211b25ac0b1d0ecc52748a0041d80f9c49b1446bdb5ddf8918e97469da04b98`, the record's content hash) differs from that file only in two LaTeX comment lines at its top; the text, and so the numbering, is the same (compared by diff, 1 December 2026).

**What this file checks.** Each theorem below is a polynomial identity, an ideal-membership certificate, or a short
argument in a field, stated for an arbitrary commutative ring `R` (or a field `K`) and proved by `ring`,
`linear_combination`, `norm_num` or a few lines of field algebra. An identity proved for every commutative ring holds
in particular in the polynomial ring `ℤ[variables]`, so it is the polynomial identity printed in [M3], and the
coefficients it displays (e.g. of `df^k ds^(4-k)`) are the coefficients of that polynomial.

* formula (1) = formula (2) at `E = 1`; `∏_{c ≠ 0} ℓ_c = D`; the weight 10 of numerator and denominator; the
  invariance of `Ñ` under `α ↦ -α` and `α ↔ β`, with `w = x × dx` transformed as in §4, and the permutation of the
  cell forms (`eq1_eq2`, `prodNC_one`, `NtX_weight`, `denom_weight`, `Nt_negAlpha`, `Nt_swap`, `cross_negAlpha`,
  `cross_swap`, `ell_negAlpha`, `ell_swap`, `denom_negAlpha`, `denom_swap`);
* Computation 4.1(1): the five coefficients of `Ñ(x; x × dx)` on the corner line `L_(1,0)`, the edge line `L_(1,1)`
  and the centre line, the printed ones among them, and the divisibility the proof uses (`comp41_corner`, ...); and,
  without the symmetry, the divisibility by `f` of the coefficients of `ds⁴` and `df ds³` on each of the eight
  non-central lines (`comp41_line_*`);
* Lemma 3.5 / Computation 4.1(2): at each of the eight triple points, the expansion of `N = Ñ(X; X × dX)` by total
  degree in the affine coordinates `(u, v)`, with its lowest part, which is the printed one at the three printed
  points (`tp_110`, `tp_001`, `tp_011`, and the five others), so the orders `o`; the cone and Jacobian identities of
  the proof of Lemma 3.5 (`lemma35_cone`, `lemma35_jacobian`). Lemma 3.5 itself (`ν = 4o + 3m - 4e`) is not
  formalised;
* Lemma 5.2: identity (3), the restriction of `Q` to a line, the solution set of the two coefficient equations, the
  vertical lines and the line at infinity (`F_eq`, `Q_on_line`, `line_integral_iff`, `lines_solutions`, ...);
* Lemma 5.3 cleared of denominators, and the step of Proposition 5.5 that uses it: `F = 0` and `u² ≠ 1` give
  `κ' = 0` for any derivation with `a' = 1`, `b' = p` (`kappa_cleared`, `kappa_first_integral`); not the exclusion of
  `u² = 1` and of vertical curves, nor "`κ' = 0` implies `κ` constant";
* Lemma 5.4: the form of `K_λ` in `(p : u : z)`, its base points, `K_0` and `K_∞` (three concurrent lines), the factorisations of `K_{±1}`,
  the absence of singular points for `λ ∉ {0, ±1}` (an ideal-membership certificate), and the smooth conics;
* Proposition 5.5 and Table 1: the dual conics `Γ±` of the conics of `K_{±1}` (polar and adjugate identities),
  `Γ±` are integral curves, `Γ±` are smooth, and the restrictions of the equation of `Γ+` to the nine cell lines
  (tangent to six, two simple points on each of three), and the same for `Γ-` directly.

Polynomial identities are proved over every commutative ring; the statements about solution sets and smoothness
(`line_integral_iff`, `lines_solutions`, `K_singular_affine`, `K_smooth`, `conK_smooth`, `gam_smooth`) over every field
of characteristic 0, and `kappa_first_integral` over every field.

**What it does not check.** Nothing about symmetric differentials, the cover `V → ℙ²`, its resolution, regularity,
normalisations, duality of plane curves, or Riemann–Hurwitz is formalised; the passage from these identities to the
geometric statements of [M3] is the paper's argument, not Lean's. The finite facts (arrangement, parity vectors,
ranks, Table 1 arithmetic) are in `LeanRank.M3Finite`.
-/

namespace LeanRank.M3Identities

variable {R : Type*} [CommRing R]

/-! ## Formulas (1) and (2) -/

/-- The numerator `Ñ(x; w)` of formula (2) of [M3], with `x = (E, α, β)` and `w = (w₀, w₁, w₂)`. -/
def Nt (E α β w₀ w₁ w₂ : R) : R :=
  E ^ 2 * w₀ ^ 4 - α ^ 2 * w₁ ^ 4 - β ^ 2 * w₂ ^ 4 - 3 * (α ^ 2 + β ^ 2) * w₁ ^ 2 * w₂ ^ 2
    - 4 * α * β * w₁ * w₂ * (w₁ ^ 2 + w₂ ^ 2) + 3 * E ^ 2 * w₁ ^ 2 * w₂ ^ 2

/-- The cross product `x × y` of `R³`; `w = x × dx` in formula (2). -/
def cross (x y : R × R × R) : R × R × R :=
  (x.2.1 * y.2.2 - x.2.2 * y.2.1, x.2.2 * y.1 - x.1 * y.2.2, x.1 * y.2.1 - x.2.1 * y.1)

/-- `Ñ(x; x × dx)` for `x = (E, α, β)`, `dx = (dE, dα, dβ)`. -/
def NtX (E α β dE dα dβ : R) : R :=
  Nt E α β (α * dβ - β * dα) (β * dE - E * dβ) (E * dα - α * dE)

/-- `NtX` is `Ñ` evaluated at `w = x × dx`. -/
theorem NtX_eq_cross (E α β dE dα dβ : R) :
    NtX E α β dE dα dβ =
      Nt E α β (cross (E, α, β) (dE, dα, dβ)).1 (cross (E, α, β) (dE, dα, dβ)).2.1
        (cross (E, α, β) (dE, dα, dβ)).2.2 := rfl

/-- The numerator `Q(a, b; da, db)` of formula (1) of [M3] (`u₀ = a db - b da`). -/
def Q (a b da db : R) : R :=
  (a * db - b * da) ^ 4 - a ^ 2 * db ^ 4 - b ^ 2 * da ^ 4 - 3 * (a ^ 2 + b ^ 2) * da ^ 2 * db ^ 2
    + 4 * a * b * da * db * (da ^ 2 + db ^ 2) + 3 * da ^ 2 * db ^ 2

/-- The denominator `D` of formula (1). -/
def D (a b : R) : R := (1 - a ^ 2) * (1 - b ^ 2) * (1 - (a - b) ^ 2) * (1 - (a + b) ^ 2)

/-- The cell form `ℓ_c = E + iα + jβ`, `c = (i, j)`. -/
def ell (c : ℤ × ℤ) (E α β : R) : R := E + (c.1 : R) * α + (c.2 : R) * β

/-- The eight non-central cells. -/
def nonCentre : List (ℤ × ℤ) := [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

/-- `∏_{c ≠ (0,0)} ℓ_c`. -/
def prodNC (E α β : R) : R := (nonCentre.map (fun c => ell c E α β)).prod

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2). -/
def denom (E α β : R) : R := E ^ 2 * prodNC E α β

theorem prodNC_eq (E α β : R) :
    prodNC E α β = (E - α - β) * (E - α) * (E - α + β) * (E - β) * (E + β) * (E + α - β) * (E + α)
      * (E + α + β) := by
  simp only [prodNC, nonCentre, ell, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil]
  push_cast
  ring

/-- [M3], §4: formula (2) restricted to `E = 1` is formula (1): `Ñ(1, a, b; x × dx) = Q(a, b; da, db)` for
`x = (1, a, b)`, `dx = (0, da, db)`. -/
theorem eq1_eq2 (a b da db : R) : NtX 1 a b 0 da db = Q a b da db := by
  simp only [NtX, Nt, Q]
  ring

/-- [M3], §4: at `E = 1` the product of the eight non-central cell forms is `D`, and the denominator of (2) is `D`. -/
theorem prodNC_one (a b : R) : prodNC 1 a b = D a b := by
  rw [prodNC_eq]
  simp only [D]
  ring

theorem denom_one (a b : R) : denom 1 a b = D a b := by
  rw [denom, prodNC_one]
  ring

/-- [M3], §4: "since `(λx) × d(λx) = λ² x × dx`, numerator and denominator have weight 10": with
`d(λx) = λ dx + dλ x`. -/
theorem NtX_weight (l dl E α β dE dα dβ : R) :
    NtX (l * E) (l * α) (l * β) (l * dE + dl * E) (l * dα + dl * α) (l * dβ + dl * β)
      = l ^ 10 * NtX E α β dE dα dβ := by
  simp only [NtX, Nt]
  ring

theorem cross_scale (l dl E α β dE dα dβ : R) :
    cross (l * E, l * α, l * β) (l * dE + dl * E, l * dα + dl * α, l * dβ + dl * β)
      = (l ^ 2 * (cross (E, α, β) (dE, dα, dβ)).1, l ^ 2 * (cross (E, α, β) (dE, dα, dβ)).2.1,
          l ^ 2 * (cross (E, α, β) (dE, dα, dβ)).2.2) := by
  ext <;> simp only [cross] <;> ring

theorem denom_weight (l E α β : R) : denom (l * E) (l * α) (l * β) = l ^ 10 * denom E α β := by
  simp only [denom, prodNC_eq]
  ring

/-! ## The symmetry of order 8 (§4) -/

/-- [M3], §4: `α ↦ -α` sends `w = x × dx` to `(-w₀, w₁, -w₂)`. -/
theorem cross_negAlpha (E α β dE dα dβ : R) :
    cross (E, -α, β) (dE, -dα, dβ)
      = (-(cross (E, α, β) (dE, dα, dβ)).1, (cross (E, α, β) (dE, dα, dβ)).2.1,
          -(cross (E, α, β) (dE, dα, dβ)).2.2) := by
  ext <;> simp only [cross] <;> ring

/-- [M3], §4: `α ↔ β` sends `w = x × dx` to `(-w₀, -w₂, -w₁)`. -/
theorem cross_swap (E α β dE dα dβ : R) :
    cross (E, β, α) (dE, dβ, dα)
      = (-(cross (E, α, β) (dE, dα, dβ)).1, -(cross (E, α, β) (dE, dα, dβ)).2.2,
          -(cross (E, α, β) (dE, dα, dβ)).2.1) := by
  ext <;> simp only [cross] <;> ring

/-- [M3], §4: `Ñ` is fixed by `α ↦ -α` with `w ↦ (-w₀, w₁, -w₂)`. -/
theorem Nt_negAlpha (E α β w₀ w₁ w₂ : R) : Nt E (-α) β (-w₀) w₁ (-w₂) = Nt E α β w₀ w₁ w₂ := by
  simp only [Nt]
  ring

/-- [M3], §4: `Ñ` is fixed by `α ↔ β` with `w ↦ (-w₀, -w₂, -w₁)`. -/
theorem Nt_swap (E α β w₀ w₁ w₂ : R) : Nt E β α (-w₀) (-w₂) (-w₁) = Nt E α β w₀ w₁ w₂ := by
  simp only [Nt]
  ring

/-- [M3], §4: `Ñ` is even in `w`. -/
theorem Nt_neg_w (E α β w₀ w₁ w₂ : R) : Nt E α β (-w₀) (-w₁) (-w₂) = Nt E α β w₀ w₁ w₂ := by
  simp only [Nt]
  ring

/-- The two invariances together, on `Ñ(x; x × dx)`. -/
theorem NtX_negAlpha (E α β dE dα dβ : R) : NtX E (-α) β dE (-dα) dβ = NtX E α β dE dα dβ := by
  simp only [NtX, Nt]
  ring

theorem NtX_swap (E α β dE dα dβ : R) : NtX E β α dE dβ dα = NtX E α β dE dα dβ := by
  simp only [NtX, Nt]
  ring

/-- [M3], §4: `α ↦ -α` permutes the cell forms, `ℓ_(i,j) ↦ ℓ_(-i,j)`. -/
theorem ell_negAlpha (c : ℤ × ℤ) (E α β : R) : ell c E (-α) β = ell (-c.1, c.2) E α β := by
  simp only [ell]
  push_cast
  ring

/-- [M3], §4: `α ↔ β` permutes the cell forms, `ℓ_(i,j) ↦ ℓ_(j,i)`. -/
theorem ell_swap (c : ℤ × ℤ) (E α β : R) : ell c E β α = ell (c.2, c.1) E α β := by
  simp only [ell]
  ring

theorem denom_negAlpha (E α β : R) : denom E (-α) β = denom E α β := by
  simp only [denom, prodNC_eq]
  ring

theorem denom_swap (E α β : R) : denom E β α = denom E α β := by
  simp only [denom, prodNC_eq]
  ring

/-! ## Computation 4.1(1): the cell lines -/

/-- [M3], Computation 4.1(1), corner line `L_(1,0)`: in the chart `β = 1` with `x = (f - s, s, 1)` (so
`f = E + α`), `Ñ(x; x × dx) = Σ_k C_k df^k ds^(4-k)`, with the printed coefficients
`C_0 = -2f(s - f)(f² - 1)` of `ds⁴` and `C_1 = 6f(s - f)(f² - 1)` of `df ds³`. -/
theorem comp41_corner (f s df ds : R) :
    NtX (f - s) s 1 (df - ds) ds 0
      = (-2 * f * (s - f) * (f ^ 2 - 1)) * ds ^ 4 + (6 * f * (s - f) * (f ^ 2 - 1)) * df * ds ^ 3
        + (3 * (s - f) * (-f ^ 3 - 3 * f ^ 2 * s + 2 * f * s ^ 2 + f + s)) * df ^ 2 * ds ^ 2
        + (-2 * s * (s - f) * (-3 * f ^ 2 + 2 * s ^ 2 + 1)) * df ^ 3 * ds
        + (3 * s ^ 2 * (s - f) ^ 2) * df ^ 4 := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), edge line `L_(1,1)`: chart `β = 1`, `x = (f - s - 1, s, 1)` (`f = E + α + β`);
printed: `C_0 = -2f(f - 1)(f - 2)(s + 1 - f)`, `C_1 = 6f(f - 1)(f - 2)(s + 1 - f)`. -/
theorem comp41_edge (f s df ds : R) :
    NtX (f - s - 1) s 1 (df - ds) ds 0
      = (-2 * f * (f - 1) * (f - 2) * (s + 1 - f)) * ds ^ 4
        + (6 * f * (f - 1) * (f - 2) * (s + 1 - f)) * df * ds ^ 3
        + (3 * (s + 1 - f) * (-f ^ 3 - 3 * f ^ 2 * s + 3 * f ^ 2 + 2 * f * s ^ 2 + 6 * f * s - 2 * f
            - 2 * s ^ 2 - 2 * s)) * df ^ 2 * ds ^ 2
        + (-2 * s * (s + 1 - f) * (-3 * f ^ 2 + 6 * f + 2 * s ^ 2 - 2)) * df ^ 3 * ds
        + (3 * s ^ 2 * (s + 1 - f) ^ 2) * df ^ 4 := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1): the pole along `L_c`, `c ≠ (0,0)`, is simple, so Lemma 3.2 asks that the coefficients
of `ds⁴` and `df ds³` vanish on `L_c = {f = 0}`: both are divisible by `f`, on the corner and on the edge line. -/
theorem comp41_corner_edge_dvd (f s : R) :
    f ∣ (-2 * f * (s - f) * (f ^ 2 - 1)) ∧ f ∣ (6 * f * (s - f) * (f ^ 2 - 1)) ∧
    f ∣ (-2 * f * (f - 1) * (f - 2) * (s + 1 - f)) ∧ f ∣ (6 * f * (f - 1) * (f - 2) * (s + 1 - f)) :=
  ⟨⟨-2 * (s - f) * (f ^ 2 - 1), by ring⟩, ⟨6 * (s - f) * (f ^ 2 - 1), by ring⟩,
    ⟨-2 * (f - 1) * (f - 2) * (s + 1 - f), by ring⟩, ⟨6 * (f - 1) * (f - 2) * (s + 1 - f), by ring⟩⟩

/-- [M3], Computation 4.1(1), the cell line `L_(-1,-1)` directly (no symmetry): chart `β = 1`,
`x = (f - (-1)s - (-1), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(2*(f + 1)*(f + 2)*(f + s + 1))` and
`f·(6*(f + 1)*(f + 2)*(f + s + 1))`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_m1_m1 (f s df ds : R) :
    NtX (f + s + 1) s 1 (df + ds) ds 0
      = f * ((2*(f + 1)*(f + 2)*(f + s + 1)) * ds ^ 4 + (6*(f + 1)*(f + 2)*(f + s + 1)) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 + 6*df ^ 2*f*s ^ 3 + 6*df ^ 2*f*s ^ 2 + 3*df ^ 2*s ^ 4 + 6*df ^ 2*s ^ 3 + 3*df ^ 2*s ^ 2 - 6*df*ds*f ^ 3*s - 6*df*ds*f ^ 2*s ^ 2 - 18*df*ds*f ^ 2*s + 4*df*ds*f*s ^ 3 - 12*df*ds*f*s ^ 2 - 16*df*ds*f*s + 4*df*ds*s ^ 4 + 4*df*ds*s ^ 3 - 4*df*ds*s ^ 2 - 4*df*ds*s + 3*ds ^ 2*f ^ 4 - 6*ds ^ 2*f ^ 3*s + 12*ds ^ 2*f ^ 3 - 15*ds ^ 2*f ^ 2*s ^ 2 - 18*ds ^ 2*f ^ 2*s + 15*ds ^ 2*f ^ 2 - 6*ds ^ 2*f*s ^ 3 - 30*ds ^ 2*f*s ^ 2 - 18*ds ^ 2*f*s + 6*ds ^ 2*f - 6*ds ^ 2*s ^ 3 - 12*ds ^ 2*s ^ 2 - 6*ds ^ 2*s) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), the cell line `L_(-1,0)` directly (no symmetry): chart `β = 1`,
`x = (f - (-1)s - (0), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(2*(f - 1)*(f + 1)*(f + s))` and
`f·(6*(f - 1)*(f + 1)*(f + s))`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_m1_0 (f s df ds : R) :
    NtX (f + s) s 1 (df + ds) ds 0
      = f * ((2*(f - 1)*(f + 1)*(f + s)) * ds ^ 4 + (6*(f - 1)*(f + 1)*(f + s)) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 + 6*df ^ 2*f*s ^ 3 + 3*df ^ 2*s ^ 4 - 6*df*ds*f ^ 3*s - 6*df*ds*f ^ 2*s ^ 2 + 4*df*ds*f*s ^ 3 + 2*df*ds*f*s + 4*df*ds*s ^ 4 + 2*df*ds*s ^ 2 + 3*ds ^ 2*f ^ 4 - 6*ds ^ 2*f ^ 3*s - 15*ds ^ 2*f ^ 2*s ^ 2 - 3*ds ^ 2*f ^ 2 - 6*ds ^ 2*f*s ^ 3 + 3*ds ^ 2*s ^ 2) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), the cell line `L_(-1,1)` directly (no symmetry): chart `β = 1`,
`x = (f - (-1)s - (1), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(2*(f - 2)*(f - 1)*(f + s - 1))` and
`f·(6*(f - 2)*(f - 1)*(f + s - 1))`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_m1_1 (f s df ds : R) :
    NtX (f + s - 1) s 1 (df + ds) ds 0
      = f * ((2*(f - 2)*(f - 1)*(f + s - 1)) * ds ^ 4 + (6*(f - 2)*(f - 1)*(f + s - 1)) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 + 6*df ^ 2*f*s ^ 3 - 6*df ^ 2*f*s ^ 2 + 3*df ^ 2*s ^ 4 - 6*df ^ 2*s ^ 3 + 3*df ^ 2*s ^ 2 - 6*df*ds*f ^ 3*s - 6*df*ds*f ^ 2*s ^ 2 + 18*df*ds*f ^ 2*s + 4*df*ds*f*s ^ 3 + 12*df*ds*f*s ^ 2 - 16*df*ds*f*s + 4*df*ds*s ^ 4 - 4*df*ds*s ^ 3 - 4*df*ds*s ^ 2 + 4*df*ds*s + 3*ds ^ 2*f ^ 4 - 6*ds ^ 2*f ^ 3*s - 12*ds ^ 2*f ^ 3 - 15*ds ^ 2*f ^ 2*s ^ 2 + 18*ds ^ 2*f ^ 2*s + 15*ds ^ 2*f ^ 2 - 6*ds ^ 2*f*s ^ 3 + 30*ds ^ 2*f*s ^ 2 - 18*ds ^ 2*f*s - 6*ds ^ 2*f + 6*ds ^ 2*s ^ 3 - 12*ds ^ 2*s ^ 2 + 6*ds ^ 2*s) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), the cell line `L_(0,-1)` directly (no symmetry): chart `β = 1`,
`x = (f - (0)s - (-1), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(-(f + 1) ^ 2*(f + 2))` and
`f·(0)`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_0_m1 (f s df ds : R) :
    NtX (f + 1) s 1 (df) ds 0
      = f * ((-(f + 1) ^ 2*(f + 2)) * ds ^ 4 + (0) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 + 6*df ^ 2*f*s ^ 2 + 3*df ^ 2*s ^ 2 - 6*df*ds*f ^ 3*s - 18*df*ds*f ^ 2*s - 2*df*ds*f*s ^ 3 - 16*df*ds*f*s - 2*df*ds*s ^ 3 - 4*df*ds*s + 3*ds ^ 2*f ^ 4 + 12*ds ^ 2*f ^ 3 + 3*ds ^ 2*f ^ 2*s ^ 2 + 15*ds ^ 2*f ^ 2 + 6*ds ^ 2*f*s ^ 2 + 6*ds ^ 2*f + 3*ds ^ 2*s ^ 2) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), the cell line `L_(0,1)` directly (no symmetry): chart `β = 1`,
`x = (f - (0)s - (1), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(-(f - 2)*(f - 1) ^ 2)` and
`f·(0)`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_0_1 (f s df ds : R) :
    NtX (f - 1) s 1 (df) ds 0
      = f * ((-(f - 2)*(f - 1) ^ 2) * ds ^ 4 + (0) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 - 6*df ^ 2*f*s ^ 2 + 3*df ^ 2*s ^ 2 - 6*df*ds*f ^ 3*s + 18*df*ds*f ^ 2*s - 2*df*ds*f*s ^ 3 - 16*df*ds*f*s + 2*df*ds*s ^ 3 + 4*df*ds*s + 3*ds ^ 2*f ^ 4 - 12*ds ^ 2*f ^ 3 + 3*ds ^ 2*f ^ 2*s ^ 2 + 15*ds ^ 2*f ^ 2 - 6*ds ^ 2*f*s ^ 2 - 6*ds ^ 2*f + 3*ds ^ 2*s ^ 2) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), the cell line `L_(1,-1)` directly (no symmetry): chart `β = 1`,
`x = (f - (1)s - (-1), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(-2*(f + 1)*(f + 2)*(-f + s - 1))` and
`f·(6*(f + 1)*(f + 2)*(-f + s - 1))`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_1_m1 (f s df ds : R) :
    NtX (f - s + 1) s 1 (df - ds) ds 0
      = f * ((-2*(f + 1)*(f + 2)*(-f + s - 1)) * ds ^ 4 + (6*(f + 1)*(f + 2)*(-f + s - 1)) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 - 6*df ^ 2*f*s ^ 3 + 6*df ^ 2*f*s ^ 2 + 3*df ^ 2*s ^ 4 - 6*df ^ 2*s ^ 3 + 3*df ^ 2*s ^ 2 - 6*df*ds*f ^ 3*s + 6*df*ds*f ^ 2*s ^ 2 - 18*df*ds*f ^ 2*s + 4*df*ds*f*s ^ 3 + 12*df*ds*f*s ^ 2 - 16*df*ds*f*s - 4*df*ds*s ^ 4 + 4*df*ds*s ^ 3 + 4*df*ds*s ^ 2 - 4*df*ds*s + 3*ds ^ 2*f ^ 4 + 6*ds ^ 2*f ^ 3*s + 12*ds ^ 2*f ^ 3 - 15*ds ^ 2*f ^ 2*s ^ 2 + 18*ds ^ 2*f ^ 2*s + 15*ds ^ 2*f ^ 2 + 6*ds ^ 2*f*s ^ 3 - 30*ds ^ 2*f*s ^ 2 + 18*ds ^ 2*f*s + 6*ds ^ 2*f + 6*ds ^ 2*s ^ 3 - 12*ds ^ 2*s ^ 2 + 6*ds ^ 2*s) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), the cell line `L_(1,0)` directly (no symmetry): chart `β = 1`,
`x = (f - (1)s - (0), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(-2*(-f + s)*(f - 1)*(f + 1))` and
`f·(6*(-f + s)*(f - 1)*(f + 1))`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_1_0 (f s df ds : R) :
    NtX (f - s) s 1 (df - ds) ds 0
      = f * ((-2*(-f + s)*(f - 1)*(f + 1)) * ds ^ 4 + (6*(-f + s)*(f - 1)*(f + 1)) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 - 6*df ^ 2*f*s ^ 3 + 3*df ^ 2*s ^ 4 - 6*df*ds*f ^ 3*s + 6*df*ds*f ^ 2*s ^ 2 + 4*df*ds*f*s ^ 3 + 2*df*ds*f*s - 4*df*ds*s ^ 4 - 2*df*ds*s ^ 2 + 3*ds ^ 2*f ^ 4 + 6*ds ^ 2*f ^ 3*s - 15*ds ^ 2*f ^ 2*s ^ 2 - 3*ds ^ 2*f ^ 2 + 6*ds ^ 2*f*s ^ 3 + 3*ds ^ 2*s ^ 2) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), the cell line `L_(1,1)` directly (no symmetry): chart `β = 1`,
`x = (f - (1)s - (1), s, 1)`, `f = ℓ_c`; the coefficients of `ds⁴` and `df ds³` are `f·(-2*(f - 2)*(f - 1)*(-f + s + 1))` and
`f·(6*(f - 2)*(f - 1)*(-f + s + 1))`, so Lemma 3.2's condition along this line holds. -/
theorem comp41_line_1_1 (f s df ds : R) :
    NtX (f - s - 1) s 1 (df - ds) ds 0
      = f * ((-2*(f - 2)*(f - 1)*(-f + s + 1)) * ds ^ 4 + (6*(f - 2)*(f - 1)*(-f + s + 1)) * df * ds ^ 3)
        + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 - 6*df ^ 2*f*s ^ 3 - 6*df ^ 2*f*s ^ 2 + 3*df ^ 2*s ^ 4 + 6*df ^ 2*s ^ 3 + 3*df ^ 2*s ^ 2 - 6*df*ds*f ^ 3*s + 6*df*ds*f ^ 2*s ^ 2 + 18*df*ds*f ^ 2*s + 4*df*ds*f*s ^ 3 - 12*df*ds*f*s ^ 2 - 16*df*ds*f*s - 4*df*ds*s ^ 4 - 4*df*ds*s ^ 3 + 4*df*ds*s ^ 2 + 4*df*ds*s + 3*ds ^ 2*f ^ 4 + 6*ds ^ 2*f ^ 3*s - 12*ds ^ 2*f ^ 3 - 15*ds ^ 2*f ^ 2*s ^ 2 - 18*ds ^ 2*f ^ 2*s + 15*ds ^ 2*f ^ 2 + 6*ds ^ 2*f*s ^ 3 + 30*ds ^ 2*f*s ^ 2 + 18*ds ^ 2*f*s - 6*ds ^ 2*f - 6*ds ^ 2*s ^ 3 - 12*ds ^ 2*s ^ 2 - 6*ds ^ 2*s) := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), centre line: chart `α = 1`, `x = (E, 1, γ)`; the coefficients of `dγ⁴`, `dE dγ³`,
`dE² dγ²`, `dE³ dγ`, `dE⁴` are `E²(1 - E²)`, `0`, `3E²(E² + γ² - 1)`, `2γE(1 - γ² - 3E²)`, `3E²γ²`. -/
theorem comp41_centre (E γ dE dγ : R) :
    NtX E 1 γ dE 0 dγ
      = (E ^ 2 * (1 - E ^ 2)) * dγ ^ 4 + 0 * dE * dγ ^ 3 + (3 * E ^ 2 * (E ^ 2 + γ ^ 2 - 1)) * dE ^ 2 * dγ ^ 2
        + (2 * γ * E * (1 - γ ^ 2 - 3 * E ^ 2)) * dE ^ 3 * dγ + (3 * E ^ 2 * γ ^ 2) * dE ^ 4 := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(1), centre line: the five coefficients are divisible by `E², E², E², E, E²` (Lemma 3.2 with
the pole `E²` asks for `E^(2 - ⌊k/2⌋)`, `k` the power of `dE`: `E², E², E, E, 1`). -/
theorem comp41_centre_dvd (E γ : R) :
    E ^ 2 ∣ E ^ 2 * (1 - E ^ 2) ∧ E ^ 2 ∣ (0 : R) ∧ E ^ 2 ∣ 3 * E ^ 2 * (E ^ 2 + γ ^ 2 - 1) ∧
    E ∣ 2 * γ * E * (1 - γ ^ 2 - 3 * E ^ 2) ∧ E ^ 2 ∣ 3 * E ^ 2 * γ ^ 2 :=
  ⟨⟨1 - E ^ 2, by ring⟩, dvd_zero _, ⟨3 * (E ^ 2 + γ ^ 2 - 1), by ring⟩,
    ⟨2 * γ * (1 - γ ^ 2 - 3 * E ^ 2), by ring⟩, ⟨3 * γ ^ 2, by ring⟩⟩

/-! ## Lemma 3.5 and Computation 4.1(2): the triple points

At a triple point `x`, in a chart `L₀ = 1` with affine coordinates `(u, v)` centred at `x`, `N = Ñ(X; X × dX)` is a
polynomial in `u, v, du, dv`, homogeneous of degree 4 in `(du, dv)`. Replacing `(u, v)` by `(tu, tv)` (and keeping
`du, dv`) multiplies its part of total degree `d` in `(u, v)` by `t^d`; so the expansions below, as polynomials in
`t`, give the parts of each degree, and the order `o` of Lemma 3.5 is the least `d` with a non-zero part. -/

/-- The lowest part of `N` at the triple point `(1:1:0)` (see `tp_110`). -/
def low110 (u v du dv : R) : R :=
  2 * u * dv ^ 4 - 6 * u * du ^ 2 * dv ^ 2 + 4 * v * du ^ 3 * dv

/-- The lowest part of `N` at the triple point `(1:-1:0)` (see `tp_m110`). -/
def lowm110 (u v du dv : R) : R :=
  -4 * du^3 * dv * v + 6 * du^2 * dv^2 * u - 2 * dv^4 * u

/-- The lowest part of `N` at the triple point `(1:0:1)` (see `tp_101`). -/
def low101 (u v du dv : R) : R :=
  2 * du^4 * v - 6 * du^2 * dv^2 * v + 4 * du * dv^3 * u

/-- The lowest part of `N` at the triple point `(1:0:-1)` (see `tp_10m1`). -/
def low10m1 (u v du dv : R) : R :=
  -2 * du^4 * v + 6 * du^2 * dv^2 * v - 4 * du * dv^3 * u

/-- The lowest part of `N` at the triple point `(0:0:1)` (see `tp_001`). -/
def low001 (u v du dv : R) : R :=
  u ^ 2 * dv ^ 4 - 3 * u ^ 2 * du ^ 2 * dv ^ 2 + 2 * u * v * du ^ 3 * dv

/-- The lowest part of `N` at the triple point `(0:1:0)` (see `tp_010`). -/
def low010 (u v du dv : R) : R :=
  2 * du^3 * dv * u * v - 3 * du^2 * dv^2 * u^2 + dv^4 * u^2

/-- The lowest part of `N` at the triple point `(0:1:1)` (see `tp_011`). -/
def low011 (u v du dv : R) : R :=
  u ^ 2 * dv ^ 4 - 4 * u * v * du ^ 3 * dv + 3 * u ^ 2 * du ^ 4

/-- The lowest part of `N` at the triple point `(0:1:-1)` (see `tp_01m1`). -/
def low01m1 (u v du dv : R) : R :=
  3 * du^4 * u^2 - 4 * du^3 * dv * u * v + dv^4 * u^2

/-- [M3], Computation 4.1(2), `x = (1:1:0)`, chart `E = 1`, `X = (1, 1 + u, v)`: no part of degree 0, and the
part of degree 1 is the printed `2u dv⁴ - 6u du² dv² + 4v du³ dv`; so `o = 1`. -/
theorem tp_110 (t u v du dv : R) :
    NtX 1 (1 + t * u) (t * v) 0 du dv
      = t ^ 1 * low110 u v du dv
        + t ^ 2 * (-du^4 * v^2 + 4 * du^3 * dv * u * v - 3 * du^2 * dv^2 * u^2 + 3 * du^2 * dv^2 * v^2
            - 8 * du * dv^3 * u * v + 5 * dv^4 * u^2)
        + t ^ 3 * (-4 * du^3 * dv * v^3 + 12 * du^2 * dv^2 * u * v^2 - 12 * du * dv^3 * u^2 * v + 4 * dv^4 * u^3)
        + t ^ 4 * (du^4 * v^4 - 4 * du^3 * dv * u * v^3 + 6 * du^2 * dv^2 * u^2 * v^2 - 4 * du * dv^3 * u^3 * v
            + dv^4 * u^4) := by
  simp only [NtX, Nt, low110]
  ring

/-- [M3], Computation 4.1(2) at `(1:1:0)`: the printed sum of the degree-1 terms of `u₀⁴`, `-a²db⁴`,
`-3(a² + b²)da²db²` and `4ab da db(da² + db²)`. -/
theorem tp_110_display (u v du dv : R) :
    4 * dv ^ 3 * (u * dv - v * du) - 2 * u * dv ^ 4 - 6 * u * du ^ 2 * dv ^ 2
        + 4 * v * du * dv * (du ^ 2 + dv ^ 2)
      = 2 * u * dv ^ 4 - 6 * u * du ^ 2 * dv ^ 2 + 4 * v * du ^ 3 * dv := by
  ring

/-- Computation 4.1(2), `x = (1:-1:0)`, chart `E = 1`, `X = (1, -1 + u, v)`: `o = 1`. -/
theorem tp_m110 (t u v du dv : R) :
    NtX 1 (-1 + t * u) (t * v) 0 du dv
      = t ^ 1 * lowm110 u v du dv
        + t ^ 2 * (-du^4 * v^2 + 4 * du^3 * dv * u * v - 3 * du^2 * dv^2 * u^2 + 3 * du^2 * dv^2 * v^2
            - 8 * du * dv^3 * u * v + 5 * dv^4 * u^2)
        + t ^ 3 * (4 * du^3 * dv * v^3 - 12 * du^2 * dv^2 * u * v^2 + 12 * du * dv^3 * u^2 * v - 4 * dv^4 * u^3)
        + t ^ 4 * (du^4 * v^4 - 4 * du^3 * dv * u * v^3 + 6 * du^2 * dv^2 * u^2 * v^2 - 4 * du * dv^3 * u^3 * v
            + dv^4 * u^4) := by
  simp only [NtX, Nt, lowm110]
  ring

/-- Computation 4.1(2), `x = (1:0:1)`, chart `E = 1`, `X = (1, u, 1 + v)`: `o = 1`. -/
theorem tp_101 (t u v du dv : R) :
    NtX 1 (t * u) (1 + t * v) 0 du dv
      = t ^ 1 * low101 u v du dv
        + t ^ 2 * (5 * du^4 * v^2 - 8 * du^3 * dv * u * v + 3 * du^2 * dv^2 * u^2 - 3 * du^2 * dv^2 * v^2
            + 4 * du * dv^3 * u * v - dv^4 * u^2)
        + t ^ 3 * (4 * du^4 * v^3 - 12 * du^3 * dv * u * v^2 + 12 * du^2 * dv^2 * u^2 * v - 4 * du * dv^3 * u^3)
        + t ^ 4 * (du^4 * v^4 - 4 * du^3 * dv * u * v^3 + 6 * du^2 * dv^2 * u^2 * v^2 - 4 * du * dv^3 * u^3 * v
            + dv^4 * u^4) := by
  simp only [NtX, Nt, low101]
  ring

/-- Computation 4.1(2), `x = (1:0:-1)`, chart `E = 1`, `X = (1, u, -1 + v)`: `o = 1`. -/
theorem tp_10m1 (t u v du dv : R) :
    NtX 1 (t * u) (-1 + t * v) 0 du dv
      = t ^ 1 * low10m1 u v du dv
        + t ^ 2 * (5 * du^4 * v^2 - 8 * du^3 * dv * u * v + 3 * du^2 * dv^2 * u^2 - 3 * du^2 * dv^2 * v^2
            + 4 * du * dv^3 * u * v - dv^4 * u^2)
        + t ^ 3 * (-4 * du^4 * v^3 + 12 * du^3 * dv * u * v^2 - 12 * du^2 * dv^2 * u^2 * v + 4 * du * dv^3 * u^3)
        + t ^ 4 * (du^4 * v^4 - 4 * du^3 * dv * u * v^3 + 6 * du^2 * dv^2 * u^2 * v^2 - 4 * du * dv^3 * u^3 * v
            + dv^4 * u^4) := by
  simp only [NtX, Nt, low10m1]
  ring

/-- [M3], Computation 4.1(2), `x = (0:0:1)`, chart `β = 1`, `X = (u, v, 1)`: no part of degree `< 2`, and the
part of degree 2 is the printed `u² dv⁴ - 3u² du² dv² + 2uv du³ dv`; so `o = 2`. -/
theorem tp_001 (t u v du dv : R) :
    NtX (t * u) (t * v) 1 du dv 0
      = t ^ 2 * low001 u v du dv
        + t ^ 4 * (3 * du^4 * u^2 * v^2 - 6 * du^3 * dv * u^3 * v - 2 * du^3 * dv * u * v^3 + 3 * du^2 * dv^2 * u^4
            + 3 * du^2 * dv^2 * u^2 * v^2 - dv^4 * u^4) := by
  simp only [NtX, Nt, low001]
  ring

/-- [M3], Computation 4.1(2) at `(0:0:1)`: the printed form of `Ñ` with `w = (-dv, du, δ)`, `δ = u dv - v du`. -/
theorem tp_001_display (u v du dv : R) :
    NtX u v 1 du dv 0
      = u ^ 2 * dv ^ 4 - v ^ 2 * du ^ 4 - (u * dv - v * du) ^ 4
        - 3 * (1 + v ^ 2) * du ^ 2 * (u * dv - v * du) ^ 2
        - 4 * v * du * (u * dv - v * du) * (du ^ 2 + (u * dv - v * du) ^ 2)
        + 3 * u ^ 2 * du ^ 2 * (u * dv - v * du) ^ 2 := by
  simp only [NtX, Nt]
  ring

/-- [M3], Computation 4.1(2) at `(0:0:1)`: the printed simplification of the degree-2 terms. -/
theorem tp_001_display2 (u v du dv : R) :
    u ^ 2 * dv ^ 4 - v ^ 2 * du ^ 4 - 3 * du ^ 2 * (u * dv - v * du) ^ 2 - 4 * v * du ^ 3 * (u * dv - v * du)
      = u ^ 2 * dv ^ 4 - 3 * u ^ 2 * du ^ 2 * dv ^ 2 + 2 * u * v * du ^ 3 * dv := by
  ring

/-- Computation 4.1(2), `x = (0:1:0)`, chart `α = 1`, `X = (u, 1, v)`: `o = 2`. -/
theorem tp_010 (t u v du dv : R) :
    NtX (t * u) 1 (t * v) du 0 dv
      = t ^ 2 * low010 u v du dv
        + t ^ 4 * (3 * du^4 * u^2 * v^2 - 6 * du^3 * dv * u^3 * v - 2 * du^3 * dv * u * v^3 + 3 * du^2 * dv^2 * u^4
            + 3 * du^2 * dv^2 * u^2 * v^2 - dv^4 * u^4) := by
  simp only [NtX, Nt, low010]
  ring

/-- [M3], Computation 4.1(2), `x = (0:1:1)`, chart `α = 1`, `X = (u, 1, 1 + v)`: no part of degree `< 2`, and the
part of degree 2 is the printed `u² dv⁴ - 4uv du³ dv + 3u² du⁴`; so `o = 2`. -/
theorem tp_011 (t u v du dv : R) :
    NtX (t * u) 1 (1 + t * v) du 0 dv
      = t ^ 2 * low011 u v du dv
        + t ^ 3 * (6 * du^4 * u^2 * v - 6 * du^3 * dv * u^3 - 6 * du^3 * dv * u * v^2 + 6 * du^2 * dv^2 * u^2 * v)
        + t ^ 4 * (3 * du^4 * u^2 * v^2 - 6 * du^3 * dv * u^3 * v - 2 * du^3 * dv * u * v^3 + 3 * du^2 * dv^2 * u^4
            + 3 * du^2 * dv^2 * u^2 * v^2 - dv^4 * u^4) := by
  simp only [NtX, Nt, low011]
  ring

/-- [M3], Computation 4.1(2) at `(0:1:1)`: `w = (dv, w₁, -du)`, `w₁ = du + δ`, `δ = v du - u dv`; the identity
`w₁⁴ + 6w₁²du² - 4w₁du(w₁² + du²) + du⁴ = (w₁ - du)⁴ = δ⁴`, and the printed expansion by powers of `v`. -/
theorem tp_011_display (u v du dv : R) :
    (du + (v * du - u * dv)) ^ 4 + 6 * (du + (v * du - u * dv)) ^ 2 * du ^ 2
        - 4 * (du + (v * du - u * dv)) * du * ((du + (v * du - u * dv)) ^ 2 + du ^ 2) + du ^ 4
      = (v * du - u * dv) ^ 4 ∧
    NtX u 1 (1 + v) du 0 dv
      = u ^ 2 * dv ^ 4 + 3 * u ^ 2 * (du + (v * du - u * dv)) ^ 2 * du ^ 2 - (v * du - u * dv) ^ 4
        + v * ((du + (v * du - u * dv)) ^ 4 - du ^ 4 - (v * du - u * dv) ^ 4)
        - v ^ 2 * (du ^ 4 + 3 * (du + (v * du - u * dv)) ^ 2 * du ^ 2) := by
  constructor
  · ring
  · simp only [NtX, Nt]
    ring

/-- [M3], Computation 4.1(2) at `(0:1:1)`: the printed simplification of the degree-2 terms. -/
theorem tp_011_display2 (u v du dv : R) :
    u ^ 2 * dv ^ 4 + 3 * u ^ 2 * du ^ 4 + 4 * v * du ^ 3 * (v * du - u * dv) - 4 * v ^ 2 * du ^ 4
      = u ^ 2 * dv ^ 4 - 4 * u * v * du ^ 3 * dv + 3 * u ^ 2 * du ^ 4 := by
  ring

/-- Computation 4.1(2), `x = (0:1:-1)`, chart `α = 1`, `X = (u, 1, -1 + v)`: `o = 2`. -/
theorem tp_01m1 (t u v du dv : R) :
    NtX (t * u) 1 (-1 + t * v) du 0 dv
      = t ^ 2 * low01m1 u v du dv
        + t ^ 3 * (-6 * du^4 * u^2 * v + 6 * du^3 * dv * u^3 + 6 * du^3 * dv * u * v^2 - 6 * du^2 * dv^2 * u^2 * v)
        + t ^ 4 * (3 * du^4 * u^2 * v^2 - 6 * du^3 * dv * u^3 * v - 2 * du^3 * dv * u * v^3 + 3 * du^2 * dv^2 * u^4
            + 3 * du^2 * dv^2 * u^2 * v^2 - dv^4 * u^4) := by
  simp only [NtX, Nt, low01m1]
  ring

/-- The lowest parts are non-zero polynomials: each takes a non-zero integer value at an integer point. With
`tp_110`, ..., `tp_01m1` this gives the orders `o = 1` at `(1:±1:0)`, `(1:0:±1)` and `o = 2` at the four triple
points on `E = 0`. -/
theorem tp_lowest_ne_zero :
    low110 (1 : ℤ) 0 0 1 = 2 ∧ lowm110 (1 : ℤ) 0 0 1 = -2 ∧ low101 (0 : ℤ) 1 1 0 = 2 ∧
    low10m1 (0 : ℤ) 1 1 0 = -2 ∧ low001 (1 : ℤ) 0 0 1 = 1 ∧ low010 (1 : ℤ) 0 0 1 = 1 ∧
    low011 (1 : ℤ) 0 0 1 = 1 ∧ low01m1 (1 : ℤ) 0 0 1 = 1 := by
  norm_num [low110, lowm110, low101, low10m1, low001, low010, low011, low01m1]

/-- [M3], proof of Lemma 3.5 and (R2): the quadratic forms `y_P = ξ₁² - ξ₂² - 2ξ₁ξ₂`, `y_Q = ξ₁² - ξ₂² + 2ξ₁ξ₂`,
`y_M = ξ₁² + ξ₂²` satisfy the cone equation `2y_M² = y_P² + y_Q²`. -/
theorem lemma35_cone (x y : R) :
    2 * (x ^ 2 + y ^ 2) ^ 2 = (x ^ 2 - y ^ 2 - 2 * x * y) ^ 2 + (x ^ 2 - y ^ 2 + 2 * x * y) ^ 2 := by
  ring

/-- The partial derivatives of `y_P`, `y_Q` (the coefficients of `h` in a first-order expansion). -/
theorem lemma35_partials (x y h : R) :
    (x + h) ^ 2 - y ^ 2 - 2 * (x + h) * y = (x ^ 2 - y ^ 2 - 2 * x * y) + h * (2 * x - 2 * y) + h ^ 2 ∧
    x ^ 2 - (y + h) ^ 2 - 2 * x * (y + h) = (x ^ 2 - y ^ 2 - 2 * x * y) + h * (-2 * y - 2 * x) - h ^ 2 ∧
    (x + h) ^ 2 - y ^ 2 + 2 * (x + h) * y = (x ^ 2 - y ^ 2 + 2 * x * y) + h * (2 * x + 2 * y) + h ^ 2 ∧
    x ^ 2 - (y + h) ^ 2 + 2 * x * (y + h) = (x ^ 2 - y ^ 2 + 2 * x * y) + h * (2 * x - 2 * y) - h ^ 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ring

/-- [M3], proof of Lemma 3.5: `det ∂(y_P, y_Q)/∂(ξ₁, ξ₂) = 8y_M`, and the Jacobian determinant of
`Φ = (y_P², y_Q²)` is `4y_P y_Q · 8y_M = 32 y_P y_Q y_M`. -/
theorem lemma35_jacobian (x y : R) :
    (2 * x - 2 * y) * (2 * x - 2 * y) - (-2 * y - 2 * x) * (2 * x + 2 * y) = 8 * (x ^ 2 + y ^ 2) ∧
    (2 * (x ^ 2 - y ^ 2 - 2 * x * y) * (2 * x - 2 * y)) * (2 * (x ^ 2 - y ^ 2 + 2 * x * y) * (2 * x - 2 * y))
      - (2 * (x ^ 2 - y ^ 2 - 2 * x * y) * (-2 * y - 2 * x)) * (2 * (x ^ 2 - y ^ 2 + 2 * x * y) * (2 * x + 2 * y))
      = 32 * (x ^ 2 - y ^ 2 - 2 * x * y) * (x ^ 2 - y ^ 2 + 2 * x * y) * (x ^ 2 + y ^ 2) := by
  constructor <;> ring

/-! ## Lemma 5.2: the line integral curves -/

/-- [M3], identity (3): `F(a, p, u) := Q(a, ap - u; 1, p) = 2apu(p² - 1) + (u² - 1)(u² - 3p²)`. -/
theorem F_eq (a p u : R) :
    Q a (a * p - u) 1 p = 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) := by
  simp only [Q]
  ring

/-- [M3], Lemma 5.2: on the line `b = p₀a - u₀`, `Q = (2p₀u₀(p₀² - 1)a + (u₀² - 1)(u₀² - 3p₀²)) da⁴`. -/
theorem Q_on_line (a p u da : R) :
    Q a (p * a - u) da (p * da)
      = da ^ 4 * (2 * p * u * (p ^ 2 - 1) * a + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2)) := by
  simp only [Q]
  ring

/-- [M3], Lemma 5.2: on the vertical line `a = a₀`, `Q = a₀²(a₀² - 1) db⁴`. -/
theorem Q_vertical (a b db : R) : Q a b 0 db = a ^ 2 * (a ^ 2 - 1) * db ^ 4 := by
  simp only [Q]
  ring

/-- [M3], Lemma 5.2: the line at infinity is the centre line `E = 0`, on which `Ñ = 0` (`x = (0, α, β)`,
`dx = (0, dα, dβ)`). -/
theorem NtX_centre (α β dα dβ : R) : NtX 0 α β 0 dα dβ = 0 := by
  simp only [NtX, Nt]
  ring

/-- [M3], Lemma 5.2: the line `b = pa - u` is an integral curve (`Q` vanishes identically on it) iff
`pu(p² - 1) = 0` and `(u² - 1)(u² - 3p²) = 0`. -/
theorem line_integral_iff {K : Type*} [Field K] [CharZero K] (p u : K) :
    (∀ a : K, Q a (p * a - u) 1 (p * 1) = 0) ↔
      p * u * (p ^ 2 - 1) = 0 ∧ (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0 := by
  constructor
  · intro h
    have h0 := h 0
    have h1 := h 1
    rw [Q_on_line] at h0 h1
    have e0 : (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0 := by linear_combination h0
    refine ⟨?_, e0⟩
    have e1 : 2 * (p * u * (p ^ 2 - 1)) = 0 := by linear_combination h1 - h0
    rcases mul_eq_zero.1 e1 with h2 | h2
    · exact absurd h2 two_ne_zero
    · exact h2
  · rintro ⟨h1, h2⟩ a
    rw [Q_on_line]
    linear_combination (2 * a) * h1 + h2

/-- `x² = 1 ↔ x = 1 ∨ x = -1` in a field. -/
theorem m3_sq_eq_one {K : Type*} [Field K] (x : K) : x ^ 2 - 1 = 0 ↔ x = 1 ∨ x = -1 := by
  have e : x ^ 2 - 1 = (x - 1) * (x + 1) := by ring
  rw [e, mul_eq_zero, sub_eq_zero, add_eq_zero_iff_eq_neg]

/-- [M3], Lemma 5.2: the solutions of `p₀u₀(p₀² - 1) = 0`, `(u₀² - 1)(u₀² - 3p₀²) = 0` over a field of
characteristic 0: `(0,0)`, `(0,±1)`, `(±1,±1)`, `(±1,u)` with `u² = 3`. -/
theorem lines_solutions {K : Type*} [Field K] [CharZero K] (p u : K) :
    (p * u * (p ^ 2 - 1) = 0 ∧ (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0) ↔
      (p = 0 ∧ u = 0) ∨ (p = 0 ∧ (u = 1 ∨ u = -1)) ∨ ((p = 1 ∨ p = -1) ∧ (u = 1 ∨ u = -1)) ∨
        ((p = 1 ∨ p = -1) ∧ u ^ 2 = 3) := by
  constructor
  · rintro ⟨h1, h2⟩
    have hp2 : (p = 1 ∨ p = -1) → p ^ 2 = 1 := by
      rintro (rfl | rfl) <;> norm_num
    rcases mul_eq_zero.1 h1 with h | h
    · rcases mul_eq_zero.1 h with hp | hu
      · -- p = 0
        subst hp
        rcases mul_eq_zero.1 h2 with h3 | h3
        · exact Or.inr (Or.inl ⟨rfl, (m3_sq_eq_one u).1 h3⟩)
        · left
          refine ⟨rfl, ?_⟩
          have : u ^ 2 = 0 := by linear_combination h3
          exact pow_eq_zero_iff (two_ne_zero) |>.1 this
      · -- u = 0
        subst hu
        rcases mul_eq_zero.1 h2 with h3 | h3
        · norm_num at h3
        · left
          refine ⟨?_, rfl⟩
          have : 3 * p ^ 2 = 0 := by linear_combination -h3
          have h3' : p ^ 2 = 0 := by
            rcases mul_eq_zero.1 this with h4 | h4
            · norm_num at h4
            · exact h4
          exact pow_eq_zero_iff (two_ne_zero) |>.1 h3'
    · -- p² = 1
      have hp := (m3_sq_eq_one p).1 h
      have hp1 : p ^ 2 = 1 := hp2 hp
      rcases mul_eq_zero.1 h2 with h3 | h3
      · exact Or.inr (Or.inr (Or.inl ⟨hp, (m3_sq_eq_one u).1 h3⟩))
      · refine Or.inr (Or.inr (Or.inr ⟨hp, ?_⟩))
        linear_combination h3 + 3 * hp1
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl | rfl⟩ | ⟨rfl | rfl, rfl | rfl⟩ | ⟨rfl | rfl, hu⟩)
    all_goals first
      | exact ⟨by ring1, by ring1⟩
      | exact ⟨by ring1, by linear_combination (u ^ 2 - 1) * hu⟩

/-- [M3], Lemma 5.2: on a vertical line `a = a₀`, `Q` vanishes identically iff `a₀ ∈ {0, ±1}`. -/
theorem vertical_iff {K : Type*} [Field K] (a : K) :
    a ^ 2 * (a ^ 2 - 1) = 0 ↔ a = 0 ∨ a = 1 ∨ a = -1 := by
  rw [mul_eq_zero, m3_sq_eq_one, pow_eq_zero_iff two_ne_zero]


/-- [M3], Lemma 5.2: with `s² = 3`, `u² = 3 ↔ u = s ∨ u = -s`; so the solutions of Lemma 5.2 are the eleven pairs
`(0,0)`, `(0,±1)`, `(±1,±1)`, `(±1,±s)`. -/
theorem m3_sq_eq_three {K : Type*} [Field K] (s u : K) (hs : s ^ 2 = 3) : u ^ 2 = 3 ↔ u = s ∨ u = -s := by
  constructor
  · intro h
    have e : (u - s) * (u + s) = 0 := by linear_combination h - hs
    rcases mul_eq_zero.1 e with h1 | h1
    · exact Or.inl (sub_eq_zero.1 h1)
    · exact Or.inr (add_eq_zero_iff_eq_neg.1 h1)
  · rintro (rfl | rfl) <;> linear_combination hs

/-! ## Lemma 5.3 and the first integral -/

/-- The partial derivatives of `P = p(p² - u²)` and `S = u² - 1` (the coefficients of `h` in a first-order
expansion): `P_p = 3p² - u²`, `P_u = -2pu`, `S_u = 2u`. -/
theorem kappa_parts_partials (p u h : R) :
    (p + h) * ((p + h) ^ 2 - u ^ 2) = p * (p ^ 2 - u ^ 2) + h * (3 * p ^ 2 - u ^ 2) + h ^ 2 * (3 * p) + h ^ 3 ∧
    p * (p ^ 2 - (u + h) ^ 2) = p * (p ^ 2 - u ^ 2) + h * (-2 * p * u) + h ^ 2 * (-p) ∧
    (u + h) ^ 2 - 1 = (u ^ 2 - 1) + h * (2 * u) + h ^ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- [M3], Lemma 5.3, cleared of denominators: for `κ = P/S`, `S²(∂κ/∂p + a ∂κ/∂u) = (P_p S - P S_p) + a(P_u S - P S_u)`
with the partials above (`S_p = 0`), and this equals `-F(a, p, u)`. -/
theorem kappa_cleared (a p u : R) :
    ((3 * p ^ 2 - u ^ 2) * (u ^ 2 - 1) - p * (p ^ 2 - u ^ 2) * 0)
        + a * ((-2 * p * u) * (u ^ 2 - 1) - p * (p ^ 2 - u ^ 2) * (2 * u))
      = -(2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2)) := by
  ring

/-- [M3], Proposition 5.5, the step that uses Lemma 5.3, in a commutative ring `K` with a derivation `Dr` over any
`k`: if `Dr a = 1`, `Dr b = p`, `u = ap - b`, `F(a, p, u) = 0`, `κ(u² - 1) = p(p² - u²)` and `(u² - 1)²` is not a
zero divisor, then `Dr κ = 0`. Certificate: `(u² - 1)² Dr κ = (u² - 1)·[Dr(κ(u² - 1)) - Dr(p(p² - u²))]
- 2ua Dr p·[κ(u² - 1) - p(p² - u²)] - Dr p·F`. -/
theorem kappa_first_integral_ring {k K : Type*} [CommRing k] [CommRing K] [Algebra k K]
    (Dr : Derivation k K K) (a b p u κ : K)
    (ha : Dr a = 1) (hb : Dr b = p) (hu : u = a * p - b)
    (hF : 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0)
    (hκ : κ * (u ^ 2 - 1) = p * (p ^ 2 - u ^ 2))
    (hS : ∀ x : K, (u ^ 2 - 1) ^ 2 * x = 0 → x = 0) :
    Dr κ = 0 := by
  have hDu : Dr u = a * Dr p := by
    rw [hu, map_sub, Derivation.leibniz, ha, hb]
    simp only [smul_eq_mul]
    ring
  have hsq : ∀ x : K, Dr (x ^ 2) = 2 * x * Dr x := by
    intro x
    rw [pow_two, Derivation.leibniz]
    simp only [smul_eq_mul]
    ring
  have h1 : Dr (κ * (u ^ 2 - 1)) = Dr (p * (p ^ 2 - u ^ 2)) := by rw [hκ]
  simp only [Derivation.leibniz, map_sub, hsq, hDu, Derivation.map_one_eq_zero, smul_eq_mul] at h1
  apply hS
  linear_combination (u ^ 2 - 1) * h1 - 2 * u * a * Dr p * hκ - Dr p * hF

/-- [M3], Proposition 5.5, first step (in [M3]: `K = k(Γ)`, `Dr = d/da`, `p = b'`, `u = ap - b`): if `F(a, p, u) = 0`
and `u² ≠ 1`, then `κ = p(p² - u²)/(u² - 1)` has `κ' = 0`. -/
theorem kappa_first_integral {k K : Type*} [CommRing k] [Field K] [Algebra k K] (Dr : Derivation k K K)
    (a b p u : K) (ha : Dr a = 1) (hb : Dr b = p) (hu : u = a * p - b)
    (hF : 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0)
    (hS : u ^ 2 - 1 ≠ 0) :
    Dr (p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1)) = 0 :=
  kappa_first_integral_ring Dr a b p u _ ha hb hu hF (div_mul_cancel₀ _ hS)
    (fun _x hx => (mul_eq_zero.1 hx).resolve_left (pow_ne_zero 2 hS))

/-! ## Lemma 5.4: the pencil `K_λ` -/

/-- The cubic `c₁(c₁² - c₀²) - λc₂(c₂² - c₀²)` defining `K_λ` (`l = λ`). -/
def Kc (l c₀ c₁ c₂ : R) : R := c₁ * (c₁ ^ 2 - c₀ ^ 2) - l * (c₂ * (c₂ ^ 2 - c₀ ^ 2))

/-- [M3], §5.3: in the coordinates `(p : u : z) = (-c₁ : c₀ : c₂)`, `K_λ` is `u²(p + λz) = p³ + λz³`. -/
theorem Kc_puz (l p u z : R) : Kc l u (-p) z = u ^ 2 * (p + l * z) - (p ^ 3 + l * z ^ 3) := by
  simp only [Kc]
  ring

/-- [M3], §5.3: the tangent line of a curve with slope `p` at `(1 : a : b)`, `b = pa - u`, is
`(c₀ : c₁ : c₂) = (u : -p : 1)`, and there `c₁(c₁² - c₀²)/(c₂(c₂² - c₀²)) = p(p² - u²)/(u² - 1) = κ`
(cross-multiplied). -/
theorem tangent_line_kappa (a p u : R) :
    u * 1 + (-p) * a + 1 * (p * a - u) = 0 ∧
    (-p) * ((-p) ^ 2 - u ^ 2) * (u ^ 2 - 1) = p * (p ^ 2 - u ^ 2) * (1 * (1 ^ 2 - u ^ 2)) := by
  constructor <;> ring

/-- [M3], §5.3: the nine points `(1 : i : j)`, `i, j ∈ {0, ±1}` (the cell lines, as points of the dual plane), lie on
every `K_λ`. -/
theorem Kc_base (l : R) (i j : ℤ) (hi : i = -1 ∨ i = 0 ∨ i = 1) (hj : j = -1 ∨ j = 0 ∨ j = 1) :
    Kc l 1 (i : R) (j : R) = 0 := by
  rcases hi with rfl | rfl | rfl <;> rcases hj with rfl | rfl | rfl <;>
    simp only [Kc, Int.cast_neg, Int.cast_one, Int.cast_zero] <;> ring

/-- [M3], §5.3: conversely, a common point `(1 : c₁ : c₂)` of two members `K_λ ≠ K_μ` has `c₁, c₂ ∈ {0, ±1}`. -/
theorem Kc_base_converse {K : Type*} [Field K] (c₁ c₂ : K) (h1 : c₁ * (c₁ ^ 2 - 1 ^ 2) = 0)
    (h2 : c₂ * (c₂ ^ 2 - 1 ^ 2) = 0) :
    (c₁ = 0 ∨ c₁ = 1 ∨ c₁ = -1) ∧ (c₂ = 0 ∨ c₂ = 1 ∨ c₂ = -1) := by
  have key : ∀ x : K, x * (x ^ 2 - 1 ^ 2) = 0 → x = 0 ∨ x = 1 ∨ x = -1 := by
    intro x hx
    rw [one_pow, mul_eq_zero, m3_sq_eq_one] at hx
    exact hx
  exact ⟨key c₁ h1, key c₂ h2⟩

/-- [M3], Lemma 5.4: `K_0` (and likewise `K_∞`) is three concurrent lines `c₁ ∈ {0, ±c₀}`. -/
theorem K0_lines (c₀ c₁ c₂ : R) : Kc 0 c₀ c₁ c₂ = c₁ * (c₁ - c₀) * (c₁ + c₀) := by
  simp only [Kc]
  ring

/-- [M3], Lemma 5.4: `K_∞`, the cubic `c₂(c₂² - c₀²)`, is three concurrent lines `c₂ ∈ {0, ±c₀}`. -/
theorem Kinf_lines (c₀ c₂ : R) : c₂ * (c₂ ^ 2 - c₀ ^ 2) = c₂ * (c₂ - c₀) * (c₂ + c₀) := by
  ring

/-- [M3], Lemma 5.4: `K_{+1}` is the line `c₁ = c₂` and the conic `c₁² + c₁c₂ + c₂² = c₀²`. -/
theorem K_plus_one (c₀ c₁ c₂ : R) : Kc 1 c₀ c₁ c₂ = (c₁ - c₂) * (c₁ ^ 2 + c₁ * c₂ + c₂ ^ 2 - c₀ ^ 2) := by
  simp only [Kc]
  ring

/-- [M3], Lemma 5.4: `K_{-1}` is the line `c₁ = -c₂` and the conic `c₁² - c₁c₂ + c₂² = c₀²`. -/
theorem K_minus_one (c₀ c₁ c₂ : R) : Kc (-1) c₀ c₁ c₂ = (c₁ + c₂) * (c₁ ^ 2 - c₁ * c₂ + c₂ ^ 2 - c₀ ^ 2) := by
  simp only [Kc]
  ring

/-- [M3], Lemma 5.4: the line meets the conic where `3c₁² = c₀²` (for `K_{+1}`: `c₂ = c₁`; for `K_{-1}`: `c₂ = -c₁`). -/
theorem K_pm_meet (c₀ c₁ : R) :
    c₁ ^ 2 + c₁ * c₁ + c₁ ^ 2 - c₀ ^ 2 = 3 * c₁ ^ 2 - c₀ ^ 2 ∧
    c₁ ^ 2 - c₁ * (-c₁) + (-c₁) ^ 2 - c₀ ^ 2 = 3 * c₁ ^ 2 - c₀ ^ 2 := by
  constructor <;> ring

/-- The partial derivatives of the cubic of `K_λ` (the coefficients of `h`). -/
theorem Kc_partials (l c₀ c₁ c₂ h : R) :
    Kc l (c₀ + h) c₁ c₂ = Kc l c₀ c₁ c₂ + h * (-2 * c₁ * c₀ + 2 * l * c₂ * c₀) + h ^ 2 * (-c₁ + l * c₂) ∧
    Kc l c₀ (c₁ + h) c₂ = Kc l c₀ c₁ c₂ + h * (3 * c₁ ^ 2 - c₀ ^ 2) + h ^ 2 * (3 * c₁) + h ^ 3 ∧
    Kc l c₀ c₁ (c₂ + h)
      = Kc l c₀ c₁ c₂ + h * (-l * (3 * c₂ ^ 2 - c₀ ^ 2)) + h ^ 2 * (-3 * l * c₂) - l * h ^ 3 := by
  refine ⟨?_, ?_, ?_⟩ <;> simp only [Kc] <;> ring

/-- [M3], Lemma 5.4, as printed (chart `c₀ = 1`, `X = c₁`, `Y = c₂`): a singular point with `λ ≠ 0` has
`3X² = 1`, `3Y² = 1`, and `X³ - X = λ(Y³ - Y)` then forces `λ² = 1`. Ideal-membership certificate:
`2(λ² - 1) = (2 - 3(X + λY)X)(3X² - 1) + (3(X + λY)λY - 2λ²)(3Y² - 1) + 9(X + λY)(X³ - X - λ(Y³ - Y))`. -/
theorem K_singular_affine {K : Type*} [Field K] [CharZero K] (l X Y : K) (h1 : 3 * X ^ 2 = 1)
    (h2 : 3 * Y ^ 2 = 1) (h3 : X ^ 3 - X = l * (Y ^ 3 - Y)) : l ^ 2 = 1 := by
  have e : 2 * (l ^ 2 - 1) = 0 := by
    linear_combination (2 - 3 * (X + l * Y) * X) * h1 + (-2 * l ^ 2 + 3 * (X + l * Y) * l * Y) * h2
      + 9 * (X + l * Y) * h3
  rcases mul_eq_zero.1 e with h | h
  · exact absurd h two_ne_zero
  · linear_combination h

/-- [M3], Lemma 5.4: for `λ ∉ {0, ±1}` the cubic `K_λ` is smooth: a common zero of the cubic and its three partial
derivatives (`Kc_partials`) in `K³` is `0`, i.e. no point of `ℙ²`, at infinity included. Certificate:
`2c₀⁴(1 - λ²) = (3(c₁ + λc₂)c₁ - 2c₀²)(3c₁² - c₀²) + (2λ²c₀² - 3λ(c₁ + λc₂)c₂)(3c₂² - c₀²) - 9(c₁ + λc₂)K`. -/
theorem K_smooth {K : Type*} [Field K] [CharZero K] (l c₀ c₁ c₂ : K) (hl0 : l ≠ 0) (hl1 : l ^ 2 ≠ 1)
    (hK : Kc l c₀ c₁ c₂ = 0) (h1 : 3 * c₁ ^ 2 - c₀ ^ 2 = 0) (h2 : -l * (3 * c₂ ^ 2 - c₀ ^ 2) = 0) :
    c₀ = 0 ∧ c₁ = 0 ∧ c₂ = 0 := by
  have h2' : 3 * c₂ ^ 2 - c₀ ^ 2 = 0 := by
    rcases mul_eq_zero.1 h2 with h | h
    · exact absurd (neg_eq_zero.1 h) hl0
    · exact h
  simp only [Kc] at hK
  have key : 2 * c₀ ^ 4 * (1 - l ^ 2) = 0 := by
    linear_combination (3 * (c₁ + l * c₂) * c₁ - 2 * c₀ ^ 2) * h1
      + (2 * l ^ 2 * c₀ ^ 2 - 3 * l * (c₁ + l * c₂) * c₂) * h2' - 9 * (c₁ + l * c₂) * hK
  have h3 : (1 - l ^ 2) ≠ 0 := fun h => hl1 (by linear_combination -h)
  have h4 : c₀ ^ 4 = 0 := by
    rcases mul_eq_zero.1 key with h | h
    · rcases mul_eq_zero.1 h with h' | h'
      · exact absurd h' two_ne_zero
      · exact h'
    · exact absurd h h3
  have hc0 : c₀ = 0 := (pow_eq_zero_iff (by norm_num)).1 h4
  subst hc0
  have three : (3 : K) ≠ 0 := by norm_num
  have hc1 : c₁ ^ 2 = 0 := by
    have : 3 * c₁ ^ 2 = 0 := by linear_combination h1
    exact (mul_eq_zero.1 this).resolve_left three
  have hc2 : c₂ ^ 2 = 0 := by
    have : 3 * c₂ ^ 2 = 0 := by linear_combination h2'
    exact (mul_eq_zero.1 this).resolve_left three
  exact ⟨rfl, (pow_eq_zero_iff two_ne_zero).1 hc1, (pow_eq_zero_iff two_ne_zero).1 hc2⟩

/-- The conic `c₁² + σc₁c₂ + c₂² - c₀²` of `K_σ`, `σ = ±1`. -/
def conK (σ c₀ c₁ c₂ : R) : R := c₁ ^ 2 + σ * c₁ * c₂ + c₂ ^ 2 - c₀ ^ 2

/-- Its partial derivatives `(-2c₀, 2c₁ + σc₂, σc₁ + 2c₂)` (the coefficient of `h` in the expansion along
`y = (y₀, y₁, y₂)`). -/
theorem conK_taylor (σ c₀ c₁ c₂ y₀ y₁ y₂ h : R) :
    conK σ (c₀ + h * y₀) (c₁ + h * y₁) (c₂ + h * y₂)
      = conK σ c₀ c₁ c₂ + h * ((-2 * c₀) * y₀ + (2 * c₁ + σ * c₂) * y₁ + (σ * c₁ + 2 * c₂) * y₂)
        + h ^ 2 * conK σ y₀ y₁ y₂ := by
  simp only [conK]
  ring

/-- [M3], Lemma 5.4: the conics of `K_{±1}` are smooth (their partial derivatives vanish together only at `0`). -/
theorem conK_smooth {K : Type*} [Field K] [CharZero K] (σ c₀ c₁ c₂ : K) (hσ : σ = 1 ∨ σ = -1)
    (h0 : -2 * c₀ = 0) (h1 : 2 * c₁ + σ * c₂ = 0) (h2 : σ * c₁ + 2 * c₂ = 0) :
    c₀ = 0 ∧ c₁ = 0 ∧ c₂ = 0 := by
  have three : (3 : K) ≠ 0 := by norm_num
  have hc0 : c₀ = 0 := (mul_eq_zero.1 h0).resolve_left (by norm_num)
  rcases hσ with rfl | rfl
  · have a1 : 3 * c₁ = 0 := by linear_combination 2 * h1 - h2
    have a2 : 3 * c₂ = 0 := by linear_combination 2 * h2 - h1
    exact ⟨hc0, (mul_eq_zero.1 a1).resolve_left three, (mul_eq_zero.1 a2).resolve_left three⟩
  · have a1 : 3 * c₁ = 0 := by linear_combination 2 * h1 + h2
    have a2 : 3 * c₂ = 0 := by linear_combination 2 * h2 + h1
    exact ⟨hc0, (mul_eq_zero.1 a1).resolve_left three, (mul_eq_zero.1 a2).resolve_left three⟩

/-! ## Proposition 5.5 and Table 1: the conics `Γ±` -/

/-- The conic `Γ_σ : 4(α² - σαβ + β²) - 3E² = 0`; `Γ+` is `σ = 1`, `Γ-` is `σ = -1`. -/
def gam (σ E α β : R) : R := 4 * (α ^ 2 - σ * α * β + β ^ 2) - 3 * E ^ 2

/-- The tangent line of `Γ_σ` at `x`: the expansion along `y` has linear term `2h (A x)·y` with
`A x = (-3E, 4α - 2σβ, -2σα + 4β)` (half the gradient). -/
theorem gam_taylor (σ E α β e a b h : R) :
    gam σ (E + h * e) (α + h * a) (β + h * b)
      = gam σ E α β + 2 * h * ((-3 * E) * e + (4 * α - 2 * σ * β) * a + (-2 * σ * α + 4 * β) * b)
        + h ^ 2 * gam σ e a b := by
  simp only [gam]
  ring

/-- [M3], Proposition 5.5: the tangent line `A x` of `Γ+` at `x` lies on the conic of `K_{+1}`:
`C₊(Ax) = 3 Γ₊(x)`; and conversely `Γ₊(B c) = 12 C₊(c)` with `B = (2, 0, 0; 0, -2, -1; 0, -1, -2)`, a multiple of
`A⁻¹`. So `Γ+` is the dual conic of `c₁² + c₁c₂ + c₂² = c₀²`. -/
theorem gam_plus_dual (E α β c₀ c₁ c₂ : R) :
    conK 1 (-3 * E) (4 * α - 2 * β) (-2 * α + 4 * β) = 3 * gam 1 E α β ∧
    gam 1 (2 * c₀) (-2 * c₁ - c₂) (-c₁ - 2 * c₂) = 12 * conK 1 c₀ c₁ c₂ := by
  constructor <;> simp only [conK, gam] <;> ring

/-- [M3], Proposition 5.5: the same for `Γ-` and the conic `c₁² - c₁c₂ + c₂² = c₀²` of `K_{-1}`. -/
theorem gam_minus_dual (E α β c₀ c₁ c₂ : R) :
    conK (-1) (-3 * E) (4 * α + 2 * β) (2 * α + 4 * β) = 3 * gam (-1) E α β ∧
    gam (-1) (2 * c₀) (-2 * c₁ + c₂) (c₁ - 2 * c₂) = 12 * conK (-1) c₀ c₁ c₂ := by
  constructor <;> simp only [conK, gam] <;> ring

/-- [M3], Proposition 5.5, the adjugate identity: `M₊ · G₊ = 6 · 1`, where `M₊` is twice the matrix of
`c₁² + c₁c₂ + c₂² - c₀²` and `G₊` the matrix of `4(α² - αβ + β²) - 3E²`; likewise for `-`. -/
theorem gam_adjugate :
    !![(-2 : ℤ), 0, 0; 0, 2, 1; 0, 1, 2] * !![-3, 0, 0; 0, 4, -2; 0, -2, 4] = !![6, 0, 0; 0, 6, 0; 0, 0, 6] ∧
    !![(-2 : ℤ), 0, 0; 0, 2, -1; 0, -1, 2] * !![-3, 0, 0; 0, 4, 2; 0, 2, 4] = !![6, 0, 0; 0, 6, 0; 0, 0, 6] := by
  decide

/-- [M3], Proposition 5.5 ("conversely `Γ±` are integral curves"): `Ñ(x; A x)`, with `A x` the tangent line of
`Γ_σ` at `x`, is a multiple of the equation of `Γ_σ`; so `Ñ(x; T_xΓ) = 0` on `Γ±`. -/
theorem gam_plus_integral (E α β : R) :
    Nt E α β (-3 * E) (4 * α - 2 * β) (-2 * α + 4 * β)
      = (-27 * E ^ 4 - 36 * E ^ 2 * α ^ 2 + 36 * E ^ 2 * α * β - 36 * E ^ 2 * β ^ 2 - 112 * α ^ 4
          + 416 * α ^ 3 * β - 672 * α ^ 2 * β ^ 2 + 416 * α * β ^ 3 - 112 * β ^ 4) * gam 1 E α β := by
  simp only [Nt, gam]
  ring

theorem gam_minus_integral (E α β : R) :
    Nt E α β (-3 * E) (4 * α + 2 * β) (2 * α + 4 * β)
      = (-27 * E ^ 4 - 36 * E ^ 2 * α ^ 2 - 36 * E ^ 2 * α * β - 36 * E ^ 2 * β ^ 2 - 112 * α ^ 4
          - 416 * α ^ 3 * β - 672 * α ^ 2 * β ^ 2 - 416 * α * β ^ 3 - 112 * β ^ 4) * gam (-1) E α β := by
  simp only [Nt, gam]
  ring

/-- `Γ±` are smooth conics (the gradient `2A x` vanishes only at `x = 0`). -/
theorem gam_smooth {K : Type*} [Field K] [CharZero K] (σ E α β : K) (hσ : σ = 1 ∨ σ = -1)
    (h0 : -3 * E = 0) (h1 : 4 * α - 2 * σ * β = 0) (h2 : -2 * σ * α + 4 * β = 0) :
    E = 0 ∧ α = 0 ∧ β = 0 := by
  have hE : E = 0 := (mul_eq_zero.1 h0).resolve_left (by norm_num)
  have twelve : (12 : K) ≠ 0 := by norm_num
  rcases hσ with rfl | rfl
  · have a1 : 12 * α = 0 := by linear_combination 4 * h1 + 2 * h2
    have a2 : 12 * β = 0 := by linear_combination 4 * h2 + 2 * h1
    exact ⟨hE, (mul_eq_zero.1 a1).resolve_left twelve, (mul_eq_zero.1 a2).resolve_left twelve⟩
  · have a1 : 12 * α = 0 := by linear_combination 4 * h1 - 2 * h2
    have a2 : 12 * β = 0 := by linear_combination 4 * h2 - 2 * h1
    exact ⟨hE, (mul_eq_zero.1 a1).resolve_left twelve, (mul_eq_zero.1 a2).resolve_left twelve⟩

/-- [M3], proof of Proposition 6.2 (and Table 1): the restriction of `Γ+` to the nine cell lines. On `a = ±1`,
`b = ±1`, `a - b = ±1` (the cells `(∓1,0)`, `(0,∓1)`, `(∓1,±1)`) it is a square: `Γ+` is tangent there, at
`b = ±1/2`, `a = ±1/2`, `b = ∓1/2`; on `a + b = ±1` (cells `(∓1,∓1)`) it is `12a² ∓ 12a + 1`; on `E = 0` (the centre
cell) it is `4(α² - αβ + β²)`. -/
theorem gam_plus_restrict (a b : R) :
    gam 1 1 1 b = (2 * b - 1) ^ 2 ∧ gam 1 1 (-1) b = (2 * b + 1) ^ 2 ∧
    gam 1 1 a 1 = (2 * a - 1) ^ 2 ∧ gam 1 1 a (-1) = (2 * a + 1) ^ 2 ∧
    gam 1 1 (b + 1) b = (2 * b + 1) ^ 2 ∧ gam 1 1 (b - 1) b = (2 * b - 1) ^ 2 ∧
    gam 1 1 a (1 - a) = 12 * a ^ 2 - 12 * a + 1 ∧ gam 1 1 a (-1 - a) = 12 * a ^ 2 + 12 * a + 1 ∧
    gam 1 0 a b = 4 * (a ^ 2 - a * b + b ^ 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp only [gam] <;> ring

/-- The three non-square restrictions have non-zero discriminant (`96`, `96`, and `-48` for the binary form
`4(α² - αβ + β²)`), shown by completing the square; so each meets `Γ+` in two distinct points, each with
multiplicity 1, over an algebraically closed field of characteristic 0. -/
theorem gam_plus_discriminants (a b : R) :
    48 * (12 * a ^ 2 - 12 * a + 1) = (24 * a - 12) ^ 2 - 96 ∧
    48 * (12 * a ^ 2 + 12 * a + 1) = (24 * a + 12) ^ 2 - 96 ∧
    16 * (4 * (a ^ 2 - a * b + b ^ 2)) = (8 * a - 4 * b) ^ 2 + 48 * b ^ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- [M3], Proposition 6.2, `Γ-` directly: tangent to `a = ±1`, `b = ±1`, `a + b = ±1` (cells `(∓1,0)`, `(0,∓1)`,
`(∓1,∓1)`), two simple points on `a - b = ±1` (cells `(∓1,±1)`) and on `E = 0`. -/
theorem gam_minus_restrict (a b : R) :
    gam (-1) 1 1 b = (2 * b + 1) ^ 2 ∧ gam (-1) 1 (-1) b = (2 * b - 1) ^ 2 ∧
    gam (-1) 1 a 1 = (2 * a + 1) ^ 2 ∧ gam (-1) 1 a (-1) = (2 * a - 1) ^ 2 ∧
    gam (-1) 1 a (1 - a) = (2 * a - 1) ^ 2 ∧ gam (-1) 1 a (-1 - a) = (2 * a + 1) ^ 2 ∧
    gam (-1) 1 (b + 1) b = 12 * b ^ 2 + 12 * b + 1 ∧ gam (-1) 1 (b - 1) b = 12 * b ^ 2 - 12 * b + 1 ∧
    gam (-1) 0 a b = 4 * (a ^ 2 + a * b + b ^ 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp only [gam] <;> ring

/-- `Γ-` is the image of `Γ+` under `β ↦ -β`. -/
theorem gam_minus_eq (E α β : R) : gam (-1) E α β = gam 1 E α (-β) := by
  simp only [gam]
  ring

/-! ## Lemma 2.3: the conics over `α = 0` -/

/-- [M3], §2.4: Bremner's parametrisation: `y₀ = m² + n²`, `y_{∓1} = m² ∓ 2mn - n²` satisfy
`y₋₁² + y₁² = 2y₀²`. -/
theorem bremner (m n : R) :
    (m ^ 2 - 2 * m * n - n ^ 2) ^ 2 + (m ^ 2 + 2 * m * n - n ^ 2) ^ 2 = 2 * (m ^ 2 + n ^ 2) ^ 2 := by
  ring

end LeanRank.M3Identities

#print axioms LeanRank.M3Identities.NtX_eq_cross
#print axioms LeanRank.M3Identities.prodNC_eq
#print axioms LeanRank.M3Identities.eq1_eq2
#print axioms LeanRank.M3Identities.prodNC_one
#print axioms LeanRank.M3Identities.denom_one
#print axioms LeanRank.M3Identities.NtX_weight
#print axioms LeanRank.M3Identities.cross_scale
#print axioms LeanRank.M3Identities.denom_weight
#print axioms LeanRank.M3Identities.cross_negAlpha
#print axioms LeanRank.M3Identities.cross_swap
#print axioms LeanRank.M3Identities.Nt_negAlpha
#print axioms LeanRank.M3Identities.Nt_swap
#print axioms LeanRank.M3Identities.Nt_neg_w
#print axioms LeanRank.M3Identities.NtX_negAlpha
#print axioms LeanRank.M3Identities.NtX_swap
#print axioms LeanRank.M3Identities.ell_negAlpha
#print axioms LeanRank.M3Identities.ell_swap
#print axioms LeanRank.M3Identities.denom_negAlpha
#print axioms LeanRank.M3Identities.denom_swap
#print axioms LeanRank.M3Identities.comp41_corner
#print axioms LeanRank.M3Identities.comp41_edge
#print axioms LeanRank.M3Identities.comp41_corner_edge_dvd
#print axioms LeanRank.M3Identities.comp41_line_m1_m1
#print axioms LeanRank.M3Identities.comp41_line_m1_0
#print axioms LeanRank.M3Identities.comp41_line_m1_1
#print axioms LeanRank.M3Identities.comp41_line_0_m1
#print axioms LeanRank.M3Identities.comp41_line_0_1
#print axioms LeanRank.M3Identities.comp41_line_1_m1
#print axioms LeanRank.M3Identities.comp41_line_1_0
#print axioms LeanRank.M3Identities.comp41_line_1_1
#print axioms LeanRank.M3Identities.comp41_centre
#print axioms LeanRank.M3Identities.comp41_centre_dvd
#print axioms LeanRank.M3Identities.tp_110
#print axioms LeanRank.M3Identities.tp_110_display
#print axioms LeanRank.M3Identities.tp_m110
#print axioms LeanRank.M3Identities.tp_101
#print axioms LeanRank.M3Identities.tp_10m1
#print axioms LeanRank.M3Identities.tp_001
#print axioms LeanRank.M3Identities.tp_001_display
#print axioms LeanRank.M3Identities.tp_001_display2
#print axioms LeanRank.M3Identities.tp_010
#print axioms LeanRank.M3Identities.tp_011
#print axioms LeanRank.M3Identities.tp_011_display
#print axioms LeanRank.M3Identities.tp_011_display2
#print axioms LeanRank.M3Identities.tp_01m1
#print axioms LeanRank.M3Identities.tp_lowest_ne_zero
#print axioms LeanRank.M3Identities.lemma35_cone
#print axioms LeanRank.M3Identities.lemma35_partials
#print axioms LeanRank.M3Identities.lemma35_jacobian
#print axioms LeanRank.M3Identities.F_eq
#print axioms LeanRank.M3Identities.Q_on_line
#print axioms LeanRank.M3Identities.Q_vertical
#print axioms LeanRank.M3Identities.NtX_centre
#print axioms LeanRank.M3Identities.line_integral_iff
#print axioms LeanRank.M3Identities.m3_sq_eq_one
#print axioms LeanRank.M3Identities.lines_solutions
#print axioms LeanRank.M3Identities.vertical_iff
#print axioms LeanRank.M3Identities.m3_sq_eq_three
#print axioms LeanRank.M3Identities.kappa_parts_partials
#print axioms LeanRank.M3Identities.kappa_cleared
#print axioms LeanRank.M3Identities.kappa_first_integral_ring
#print axioms LeanRank.M3Identities.kappa_first_integral
#print axioms LeanRank.M3Identities.Kc_puz
#print axioms LeanRank.M3Identities.tangent_line_kappa
#print axioms LeanRank.M3Identities.Kc_base
#print axioms LeanRank.M3Identities.Kc_base_converse
#print axioms LeanRank.M3Identities.K0_lines
#print axioms LeanRank.M3Identities.Kinf_lines
#print axioms LeanRank.M3Identities.K_plus_one
#print axioms LeanRank.M3Identities.K_minus_one
#print axioms LeanRank.M3Identities.K_pm_meet
#print axioms LeanRank.M3Identities.Kc_partials
#print axioms LeanRank.M3Identities.K_singular_affine
#print axioms LeanRank.M3Identities.K_smooth
#print axioms LeanRank.M3Identities.conK_taylor
#print axioms LeanRank.M3Identities.conK_smooth
#print axioms LeanRank.M3Identities.gam_taylor
#print axioms LeanRank.M3Identities.gam_plus_dual
#print axioms LeanRank.M3Identities.gam_minus_dual
#print axioms LeanRank.M3Identities.gam_adjugate
#print axioms LeanRank.M3Identities.gam_plus_integral
#print axioms LeanRank.M3Identities.gam_minus_integral
#print axioms LeanRank.M3Identities.gam_smooth
#print axioms LeanRank.M3Identities.gam_plus_restrict
#print axioms LeanRank.M3Identities.gam_plus_discriminants
#print axioms LeanRank.M3Identities.gam_minus_restrict
#print axioms LeanRank.M3Identities.gam_minus_eq
#print axioms LeanRank.M3Identities.bremner
