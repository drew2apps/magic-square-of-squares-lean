import LeanRank.M3Identities

/-!
# Theorem M3-12, second Lean pass (K14): Computation 4.1(1) upstairs, on the nine cell lines (K14-B)

Written by an AI model (k14, run 20) on 2 December 2026 (UTC); not read by a person. **Generated** by
`lean_rank/scripts/gen_m3k14.py up` (pure Python, exact arithmetic; CI regenerates this file and compares it byte for
byte); every identity is checked by the Lean kernel (`ring`), so the generator is not trusted.

The paper, cited as [M3] with its own numbering: D. Carlson, "Rational curves on the surface of 3×3 magic squares of
squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source read is
`Carlson_rational_curves_magic_squares_v3.tex`, SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea` (the numbering of `LeanRank.M3Identities`).
Definitions (`Nt`, `NtX`, `denom`, `prodNC`) are those of `LeanRank.M3Identities`: `NtX E α β dE dα dβ` is the
numerator `Ñ(x; x × dx)` of formula (2) and `denom E α β = E² ∏_{c ≠ (0,0)} ℓ_c` its denominator.

**What this file checks** ([M3], Computation 4.1(1), first sentence: "in coordinates `(w, s)` upstairs with
`w² = f` as in Lemma 3.2, the orders in `w` of the coefficients of `(dw)^(4-k)(ds)^k`, `k = 0, …, 4`, are
`[2,1,0,1,0]` (the eight non-central lines) and `[2,1,2,1,0]` (the centre line)").  For each of the nine cell lines
`L_c`, in the chart `ℓ_c' = 1` with `c' = (0,0)` (i.e. `E = 1`; for the centre line `c' = (1,0)`, i.e. `E + α = 1`),
the point `x(w, s)` of `ℙ²` with `ℓ_c(x)/ℓ_c'(x) = w²` and a second coordinate `s` (`α` or `β`) is written down, and
the kernel checks, as polynomial identities in `w, s, dw, ds` over every commutative ring:

* `up_c`: `Ñ(x; dx) = w^v · Σ_k w^(o_k) · M_k(w, s) · dw^(4-k) · ds^k` with `dx = (∂x/∂w) dw + (∂x/∂s) ds`, the
  polynomials `M_k` written out (`upM0_c`, …, `upM4_c`), `o = [2,1,0,1,0]` (`[2,1,2,1,0]` on the centre line);
* `up_c_denom`: `E² ∏_{c ≠ (0,0)} ℓ_c (x) = w^v · U(w, s)` (`v = 2`, resp. `4` on the centre line, `U = upU_c`);
* `up_c_unit`, `up_c_lead`: `U(0, s)` and the five `M_k(0, s)` in factored form (non-zero polynomials in `s`), and
  `up_c_ne`: their values at one integer `s₀` are non-zero; so `U` is a unit at the generic point of each component
  `R` of `π⁻¹(L_c)` and the `w`-orders of the five coefficients are exactly `o`;
* `up_c_eta`: over any field, for `w ≠ 0`, `Ñ(x; dx)/denom(x) = Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k`.

In [M3]: with `w = z_c/z_c'` (so `w² = ℓ_c/ℓ_c'` is the function `f` of Lemma 3.2, and `w ∈ k(V)`), `π^*η₄` is the
pull-back of formula (2) along `(w, s) ↦ x(w, s)`, so these identities give `π^*η₄ = Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k`
with every `o_k ≥ 0`: regular at the generic point of `R`, without the "if" direction of Lemma 3.2 or the change of
`f` after it.

**What it does not check.** That `w` is a uniformiser of the discrete valuation ring `O_(V,R)`, that `dw, ds` is a
basis of `Ω_V` there (the proof of Lemma 3.2, with Lemma 2.2(2)), and that a polynomial in `w², s`
with `U(0, s) ≠ 0` is a unit at the generic point of `R`: these are the paper's, not Lean's.  The choice of `s`
(`α` if `j ≠ 0`, `β` if `j = 0`; `β` on the centre line) is that of `bp/K14_statements.lean.txt`, not necessarily that
of `v1_regularity.py`; the orders agree with the paper's.  Nothing about differentials on `V` is formalised.
-/

namespace LeanRank.M3K14

open LeanRank.M3Identities

variable {R : Type*} [CommRing R]

/-! ## The cell line `L_(-1,-1)` (an edge line); chart `E = 1`, `w² = ℓ_c`, `s = α` -/

/-- `U(w, s)` on `L_(-1,-1)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, s, -w^2 - s + 1)`. -/
def upU_m1_m1 (w s : R) : R := w^10*s^2 + 6*w^8*s^3 - w^10 - 6*w^8*s^2 + 13*w^6*s^4 - 6*w^8*s - 30*w^6*s^3 + 12*w^4*s^5 + 6*w^8 - w^6*s^2 - 52*w^4*s^4 + 4*w^2*s^6 + 30*w^6*s + 36*w^4*s^3 - 36*w^2*s^5 - 12*w^6 + 44*w^4*s^2 + 56*w^2*s^4 - 8*s^6 - 48*w^4*s + 12*w^2*s^3 + 24*s^5 + 8*w^4 - 60*w^2*s^2 - 8*s^4 + 24*w^2*s - 24*s^3 + 16*s^2

/-- `M_0(w, s)` on `L_(-1,-1)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_m1_m1 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(-1,-1)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_m1_m1 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(-1,-1)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_m1_m1 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 + 24*w^2*s + 24*w^2 + 24*s^2 - 24*s

/-- `M_3(w, s)` on `L_(-1,-1)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_m1_m1 (w s : R) : R := -8*w^4*s + 24*w^2*s - 12*w^2 - 16*s + 24

/-- `M_4(w, s)` on `L_(-1,-1)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_m1_m1 (w _s : R) : R := w^6 - 4*w^4 + 2*w^2 + 4

/-- [M3], Computation 4.1(1) upstairs, `L_(-1,-1)`: chart `E = 1`, `w² = ℓ_c`, `s = α`, `x = (1, s, -w^2 - s + 1)`,
`dx = (0, ds, -2*w*dw - ds)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_m1_m1 (w s dw ds : R) :
    NtX (1) (s) (-w^2 - s + 1) (0) (ds) (-2*w*dw - ds)
      = w ^ 2 * (w ^ 2 * upM0_m1_m1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_m1_m1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_m1_m1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_m1_m1 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_m1_m1 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_m1_m1, upM1_m1_m1, upM2_m1_m1, upM3_m1_m1, upM4_m1_m1]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(-1,-1)` is `w^2 · U`. -/
theorem up_m1_m1_denom (w s : R) : denom (1) (s) (-w^2 - s + 1) = w ^ 2 * upU_m1_m1 w s := by
  simp only [denom, prodNC_eq, upU_m1_m1]
  ring

/-- `U(0, s)` on `L_(-1,-1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_m1_m1_unit (s : R) : upU_m1_m1 0 s = -8*s^2*(s + 1)*(s - 1)^2*(s - 2) := by
  simp only [upU_m1_m1]
  ring

/-- The `M_k(0, s)` on `L_(-1,-1)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_m1_m1_lead (s : R) :
    upM0_m1_m1 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_m1_m1 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_m1_m1 0 s = 24*s*(s - 1) ∧
    upM3_m1_m1 0 s = -8*(2*s - 3) ∧
    upM4_m1_m1 0 s = 4 := by
  simp only [upM0_m1_m1, upM1_m1_m1, upM2_m1_m1, upM3_m1_m1, upM4_m1_m1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 3`, `U(0, s)` and the five `M_k(0, s)` on `L_(-1,-1)` are non-zero integers. -/
theorem up_m1_m1_ne : upU_m1_m1 (0 : ℤ) 3 ≠ 0 ∧ upM0_m1_m1 (0 : ℤ) 3 ≠ 0 ∧ upM1_m1_m1 (0 : ℤ) 3 ≠ 0 ∧ upM2_m1_m1 (0 : ℤ) 3 ≠ 0 ∧ upM3_m1_m1 (0 : ℤ) 3 ≠ 0 ∧ upM4_m1_m1 (0 : ℤ) 3 ≠ 0 := by
  simp only [upU_m1_m1, upM0_m1_m1, upM1_m1_m1, upM2_m1_m1, upM3_m1_m1, upM4_m1_m1]
  norm_num

/-- `π^*η₄` on `L_(-1,-1)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_m1_m1_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (s) (-w^2 - s + 1) (0) (ds) (-2*w*dw - ds) / denom (1) (s) (-w^2 - s + 1)
      = w ^ 2 * (upM0_m1_m1 w s / upU_m1_m1 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_m1_m1 w s / upU_m1_m1 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_m1_m1 w s / upU_m1_m1 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_m1_m1 w s / upU_m1_m1 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_m1_m1 w s / upU_m1_m1 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_m1_m1, up_m1_m1_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

/-! ## The cell line `L_(-1,0)` (a corner line); chart `E = 1`, `w² = ℓ_c`, `s = β` -/

/-- `U(w, s)` on `L_(-1,0)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, -w^2 + 1, s)`. -/
def upU_m1_0 (w s : R) : R := w^10*s^2 - w^10 - 6*w^8*s^2 - 2*w^6*s^4 + 6*w^8 + 14*w^6*s^2 + 8*w^4*s^4 + w^2*s^6 - 12*w^6 - 16*w^4*s^2 - 13*w^2*s^4 - 2*s^6 + 8*w^4 + 12*w^2*s^2 + 10*s^4 - 8*s^2

/-- `M_0(w, s)` on `L_(-1,0)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_m1_0 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(-1,0)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_m1_0 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(-1,0)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_m1_0 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 + 24*w^2 + 12*s^2

/-- `M_3(w, s)` on `L_(-1,0)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_m1_0 (w s : R) : R := -8*w^4*s + 24*w^2*s - 16*s

/-- `M_4(w, s)` on `L_(-1,0)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_m1_0 (w _s : R) : R := w^6 - 4*w^4 + 5*w^2 - 2

/-- [M3], Computation 4.1(1) upstairs, `L_(-1,0)`: chart `E = 1`, `w² = ℓ_c`, `s = β`, `x = (1, -w^2 + 1, s)`,
`dx = (0, -2*w*dw, ds)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_m1_0 (w s dw ds : R) :
    NtX (1) (-w^2 + 1) (s) (0) (-2*w*dw) (ds)
      = w ^ 2 * (w ^ 2 * upM0_m1_0 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_m1_0 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_m1_0 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_m1_0 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_m1_0 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_m1_0, upM1_m1_0, upM2_m1_0, upM3_m1_0, upM4_m1_0]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(-1,0)` is `w^2 · U`. -/
theorem up_m1_0_denom (w s : R) : denom (1) (-w^2 + 1) (s) = w ^ 2 * upU_m1_0 w s := by
  simp only [denom, prodNC_eq, upU_m1_0]
  ring

/-- `U(0, s)` on `L_(-1,0)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_m1_0_unit (s : R) : upU_m1_0 0 s = -2*s^2*(s + 2)*(s + 1)*(s - 1)*(s - 2) := by
  simp only [upU_m1_0]
  ring

/-- The `M_k(0, s)` on `L_(-1,0)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_m1_0_lead (s : R) :
    upM0_m1_0 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_m1_0 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_m1_0 0 s = 12*s^2 ∧
    upM3_m1_0 0 s = -16*s ∧
    upM4_m1_0 0 s = -2 := by
  simp only [upM0_m1_0, upM1_m1_0, upM2_m1_0, upM3_m1_0, upM4_m1_0]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 3`, `U(0, s)` and the five `M_k(0, s)` on `L_(-1,0)` are non-zero integers. -/
theorem up_m1_0_ne : upU_m1_0 (0 : ℤ) 3 ≠ 0 ∧ upM0_m1_0 (0 : ℤ) 3 ≠ 0 ∧ upM1_m1_0 (0 : ℤ) 3 ≠ 0 ∧ upM2_m1_0 (0 : ℤ) 3 ≠ 0 ∧ upM3_m1_0 (0 : ℤ) 3 ≠ 0 ∧ upM4_m1_0 (0 : ℤ) 3 ≠ 0 := by
  simp only [upU_m1_0, upM0_m1_0, upM1_m1_0, upM2_m1_0, upM3_m1_0, upM4_m1_0]
  norm_num

/-- `π^*η₄` on `L_(-1,0)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_m1_0_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (-w^2 + 1) (s) (0) (-2*w*dw) (ds) / denom (1) (-w^2 + 1) (s)
      = w ^ 2 * (upM0_m1_0 w s / upU_m1_0 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_m1_0 w s / upU_m1_0 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_m1_0 w s / upU_m1_0 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_m1_0 w s / upU_m1_0 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_m1_0 w s / upU_m1_0 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_m1_0, up_m1_0_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

/-! ## The cell line `L_(-1,1)` (an edge line); chart `E = 1`, `w² = ℓ_c`, `s = α` -/

/-- `U(w, s)` on `L_(-1,1)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, s, w^2 + s - 1)`. -/
def upU_m1_1 (w s : R) : R := w^10*s^2 + 6*w^8*s^3 - w^10 - 6*w^8*s^2 + 13*w^6*s^4 - 6*w^8*s - 30*w^6*s^3 + 12*w^4*s^5 + 6*w^8 - w^6*s^2 - 52*w^4*s^4 + 4*w^2*s^6 + 30*w^6*s + 36*w^4*s^3 - 36*w^2*s^5 - 12*w^6 + 44*w^4*s^2 + 56*w^2*s^4 - 8*s^6 - 48*w^4*s + 12*w^2*s^3 + 24*s^5 + 8*w^4 - 60*w^2*s^2 - 8*s^4 + 24*w^2*s - 24*s^3 + 16*s^2

/-- `M_0(w, s)` on `L_(-1,1)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_m1_1 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(-1,1)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_m1_1 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(-1,1)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_m1_1 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 + 24*w^2*s + 24*w^2 + 24*s^2 - 24*s

/-- `M_3(w, s)` on `L_(-1,1)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_m1_1 (w s : R) : R := -8*w^4*s + 24*w^2*s - 12*w^2 - 16*s + 24

/-- `M_4(w, s)` on `L_(-1,1)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_m1_1 (w _s : R) : R := w^6 - 4*w^4 + 2*w^2 + 4

/-- [M3], Computation 4.1(1) upstairs, `L_(-1,1)`: chart `E = 1`, `w² = ℓ_c`, `s = α`, `x = (1, s, w^2 + s - 1)`,
`dx = (0, ds, 2*w*dw + ds)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_m1_1 (w s dw ds : R) :
    NtX (1) (s) (w^2 + s - 1) (0) (ds) (2*w*dw + ds)
      = w ^ 2 * (w ^ 2 * upM0_m1_1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_m1_1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_m1_1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_m1_1 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_m1_1 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_m1_1, upM1_m1_1, upM2_m1_1, upM3_m1_1, upM4_m1_1]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(-1,1)` is `w^2 · U`. -/
theorem up_m1_1_denom (w s : R) : denom (1) (s) (w^2 + s - 1) = w ^ 2 * upU_m1_1 w s := by
  simp only [denom, prodNC_eq, upU_m1_1]
  ring

/-- `U(0, s)` on `L_(-1,1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_m1_1_unit (s : R) : upU_m1_1 0 s = -8*s^2*(s + 1)*(s - 1)^2*(s - 2) := by
  simp only [upU_m1_1]
  ring

/-- The `M_k(0, s)` on `L_(-1,1)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_m1_1_lead (s : R) :
    upM0_m1_1 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_m1_1 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_m1_1 0 s = 24*s*(s - 1) ∧
    upM3_m1_1 0 s = -8*(2*s - 3) ∧
    upM4_m1_1 0 s = 4 := by
  simp only [upM0_m1_1, upM1_m1_1, upM2_m1_1, upM3_m1_1, upM4_m1_1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 3`, `U(0, s)` and the five `M_k(0, s)` on `L_(-1,1)` are non-zero integers. -/
theorem up_m1_1_ne : upU_m1_1 (0 : ℤ) 3 ≠ 0 ∧ upM0_m1_1 (0 : ℤ) 3 ≠ 0 ∧ upM1_m1_1 (0 : ℤ) 3 ≠ 0 ∧ upM2_m1_1 (0 : ℤ) 3 ≠ 0 ∧ upM3_m1_1 (0 : ℤ) 3 ≠ 0 ∧ upM4_m1_1 (0 : ℤ) 3 ≠ 0 := by
  simp only [upU_m1_1, upM0_m1_1, upM1_m1_1, upM2_m1_1, upM3_m1_1, upM4_m1_1]
  norm_num

/-- `π^*η₄` on `L_(-1,1)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_m1_1_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (s) (w^2 + s - 1) (0) (ds) (2*w*dw + ds) / denom (1) (s) (w^2 + s - 1)
      = w ^ 2 * (upM0_m1_1 w s / upU_m1_1 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_m1_1 w s / upU_m1_1 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_m1_1 w s / upU_m1_1 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_m1_1 w s / upU_m1_1 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_m1_1 w s / upU_m1_1 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_m1_1, up_m1_1_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

/-! ## The cell line `L_(0,-1)` (a corner line); chart `E = 1`, `w² = ℓ_c`, `s = α` -/

/-- `U(w, s)` on `L_(0,-1)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, s, -w^2 + 1)`. -/
def upU_0_m1 (w s : R) : R := w^10*s^2 - w^10 - 6*w^8*s^2 - 2*w^6*s^4 + 6*w^8 + 14*w^6*s^2 + 8*w^4*s^4 + w^2*s^6 - 12*w^6 - 16*w^4*s^2 - 13*w^2*s^4 - 2*s^6 + 8*w^4 + 12*w^2*s^2 + 10*s^4 - 8*s^2

/-- `M_0(w, s)` on `L_(0,-1)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_0_m1 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(0,-1)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_0_m1 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(0,-1)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_0_m1 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 + 24*w^2 + 12*s^2

/-- `M_3(w, s)` on `L_(0,-1)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_0_m1 (w s : R) : R := -8*w^4*s + 24*w^2*s - 16*s

/-- `M_4(w, s)` on `L_(0,-1)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_0_m1 (w _s : R) : R := w^6 - 4*w^4 + 5*w^2 - 2

/-- [M3], Computation 4.1(1) upstairs, `L_(0,-1)`: chart `E = 1`, `w² = ℓ_c`, `s = α`, `x = (1, s, -w^2 + 1)`,
`dx = (0, ds, -2*w*dw)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_0_m1 (w s dw ds : R) :
    NtX (1) (s) (-w^2 + 1) (0) (ds) (-2*w*dw)
      = w ^ 2 * (w ^ 2 * upM0_0_m1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_0_m1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_0_m1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_0_m1 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_0_m1 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_0_m1, upM1_0_m1, upM2_0_m1, upM3_0_m1, upM4_0_m1]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(0,-1)` is `w^2 · U`. -/
theorem up_0_m1_denom (w s : R) : denom (1) (s) (-w^2 + 1) = w ^ 2 * upU_0_m1 w s := by
  simp only [denom, prodNC_eq, upU_0_m1]
  ring

/-- `U(0, s)` on `L_(0,-1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_0_m1_unit (s : R) : upU_0_m1 0 s = -2*s^2*(s + 2)*(s + 1)*(s - 1)*(s - 2) := by
  simp only [upU_0_m1]
  ring

/-- The `M_k(0, s)` on `L_(0,-1)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_0_m1_lead (s : R) :
    upM0_0_m1 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_0_m1 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_0_m1 0 s = 12*s^2 ∧
    upM3_0_m1 0 s = -16*s ∧
    upM4_0_m1 0 s = -2 := by
  simp only [upM0_0_m1, upM1_0_m1, upM2_0_m1, upM3_0_m1, upM4_0_m1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 3`, `U(0, s)` and the five `M_k(0, s)` on `L_(0,-1)` are non-zero integers. -/
theorem up_0_m1_ne : upU_0_m1 (0 : ℤ) 3 ≠ 0 ∧ upM0_0_m1 (0 : ℤ) 3 ≠ 0 ∧ upM1_0_m1 (0 : ℤ) 3 ≠ 0 ∧ upM2_0_m1 (0 : ℤ) 3 ≠ 0 ∧ upM3_0_m1 (0 : ℤ) 3 ≠ 0 ∧ upM4_0_m1 (0 : ℤ) 3 ≠ 0 := by
  simp only [upU_0_m1, upM0_0_m1, upM1_0_m1, upM2_0_m1, upM3_0_m1, upM4_0_m1]
  norm_num

/-- `π^*η₄` on `L_(0,-1)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_0_m1_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (s) (-w^2 + 1) (0) (ds) (-2*w*dw) / denom (1) (s) (-w^2 + 1)
      = w ^ 2 * (upM0_0_m1 w s / upU_0_m1 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_0_m1 w s / upU_0_m1 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_0_m1 w s / upU_0_m1 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_0_m1 w s / upU_0_m1 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_0_m1 w s / upU_0_m1 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_0_m1, up_0_m1_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

/-! ## The cell line `L_(0,0)` (the centre line); chart `ℓ_(1,0) = E + α = 1`, `w² = ℓ_(0,0)/ℓ_(1,0) = E`, `s = β` -/

/-- `U(w, s)` on `L_(0,0)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^4 · U` at `x = (w^2, -w^2 + 1, s)`. -/
def upU_0_0 (w s : R) : R := -8*w^10*s^2 + 8*w^10 + 12*w^8*s^2 + 10*w^6*s^4 - 12*w^8 - 16*w^6*s^2 - 13*w^4*s^4 - 2*w^2*s^6 + 6*w^6 + 14*w^4*s^2 + 8*w^2*s^4 + s^6 - w^4 - 6*w^2*s^2 - 2*s^4 + s^2

/-- `M_0(w, s)` on `L_(0,0)`: the coefficient of `dw^4 ds^0` is `w^4 · w^2 · M_0`. -/
def upM0_0_0 (_w s : R) : R := -32*s^4 + 32*s^2

/-- `M_1(w, s)` on `L_(0,0)`: the coefficient of `dw^3 ds^1` is `w^4 · w^1 · M_1`. -/
def upM1_0_0 (w s : R) : R := 64*w^2*s^3 - 64*w^2*s - 16*s^3 + 16*s

/-- `M_2(w, s)` on `L_(0,0)`: the coefficient of `dw^2 ds^2` is `w^4 · w^2 · M_2`. -/
def upM2_0_0 (w s : R) : R := -48*w^2*s^2 + 24*w^2 + 36*s^2 - 12

/-- `M_3(w, s)` on `L_(0,0)`: the coefficient of `dw^1 ds^3` is `w^4 · w^1 · M_3`. -/
def upM3_0_0 (w s : R) : R := 16*w^4*s - 24*w^2*s + 8*s

/-- `M_4(w, s)` on `L_(0,0)`: the coefficient of `dw^0 ds^4` is `w^4 · w^0 · M_4`. -/
def upM4_0_0 (w _s : R) : R := -2*w^6 + 5*w^4 - 4*w^2 + 1

/-- [M3], Computation 4.1(1) upstairs, `L_(0,0)`: chart `ℓ_(1,0) = E + α = 1`, `w² = ℓ_(0,0)/ℓ_(1,0) = E`, `s = β`, `x = (w^2, -w^2 + 1, s)`,
`dx = (2*w*dw, -2*w*dw, ds)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^4` are `[2, 1, 2, 1, 0]`. -/
theorem up_0_0 (w s dw ds : R) :
    NtX (w^2) (-w^2 + 1) (s) (2*w*dw) (-2*w*dw) (ds)
      = w ^ 4 * (w ^ 2 * upM0_0_0 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_0_0 w s * dw ^ 3 * ds ^ 1 + w ^ 2 * upM2_0_0 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_0_0 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_0_0 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_0_0, upM1_0_0, upM2_0_0, upM3_0_0, upM4_0_0]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(0,0)` is `w^4 · U`. -/
theorem up_0_0_denom (w s : R) : denom (w^2) (-w^2 + 1) (s) = w ^ 4 * upU_0_0 w s := by
  simp only [denom, prodNC_eq, upU_0_0]
  ring

/-- `U(0, s)` on `L_(0,0)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_0_0_unit (s : R) : upU_0_0 0 s = s^2*(s + 1)^2*(s - 1)^2 := by
  simp only [upU_0_0]
  ring

/-- The `M_k(0, s)` on `L_(0,0)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 2, 1, 0]`. -/
theorem up_0_0_lead (s : R) :
    upM0_0_0 0 s = -32*s^2*(s + 1)*(s - 1) ∧
    upM1_0_0 0 s = -16*s*(s + 1)*(s - 1) ∧
    upM2_0_0 0 s = 12*(3*s^2 - 1) ∧
    upM3_0_0 0 s = 8*s ∧
    upM4_0_0 0 s = 1 := by
  simp only [upM0_0_0, upM1_0_0, upM2_0_0, upM3_0_0, upM4_0_0]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` on `L_(0,0)` are non-zero integers. -/
theorem up_0_0_ne : upU_0_0 (0 : ℤ) 2 ≠ 0 ∧ upM0_0_0 (0 : ℤ) 2 ≠ 0 ∧ upM1_0_0 (0 : ℤ) 2 ≠ 0 ∧ upM2_0_0 (0 : ℤ) 2 ≠ 0 ∧ upM3_0_0 (0 : ℤ) 2 ≠ 0 ∧ upM4_0_0 (0 : ℤ) 2 ≠ 0 := by
  simp only [upU_0_0, upM0_0_0, upM1_0_0, upM2_0_0, upM3_0_0, upM4_0_0]
  norm_num

/-- `π^*η₄` on `L_(0,0)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 2, 1, 0]`. -/
theorem up_0_0_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (w^2) (-w^2 + 1) (s) (2*w*dw) (-2*w*dw) (ds) / denom (w^2) (-w^2 + 1) (s)
      = w ^ 2 * (upM0_0_0 w s / upU_0_0 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_0_0 w s / upU_0_0 w s) * dw ^ 3 * ds ^ 1 + w ^ 2 * (upM2_0_0 w s / upU_0_0 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_0_0 w s / upU_0_0 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_0_0 w s / upU_0_0 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_0_0, up_0_0_denom, mul_div_mul_left _ _ (pow_ne_zero 4 hw)]
  ring

/-! ## The cell line `L_(0,1)` (a corner line); chart `E = 1`, `w² = ℓ_c`, `s = α` -/

/-- `U(w, s)` on `L_(0,1)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, s, w^2 - 1)`. -/
def upU_0_1 (w s : R) : R := w^10*s^2 - w^10 - 6*w^8*s^2 - 2*w^6*s^4 + 6*w^8 + 14*w^6*s^2 + 8*w^4*s^4 + w^2*s^6 - 12*w^6 - 16*w^4*s^2 - 13*w^2*s^4 - 2*s^6 + 8*w^4 + 12*w^2*s^2 + 10*s^4 - 8*s^2

/-- `M_0(w, s)` on `L_(0,1)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_0_1 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(0,1)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_0_1 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(0,1)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_0_1 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 + 24*w^2 + 12*s^2

/-- `M_3(w, s)` on `L_(0,1)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_0_1 (w s : R) : R := -8*w^4*s + 24*w^2*s - 16*s

/-- `M_4(w, s)` on `L_(0,1)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_0_1 (w _s : R) : R := w^6 - 4*w^4 + 5*w^2 - 2

/-- [M3], Computation 4.1(1) upstairs, `L_(0,1)`: chart `E = 1`, `w² = ℓ_c`, `s = α`, `x = (1, s, w^2 - 1)`,
`dx = (0, ds, 2*w*dw)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_0_1 (w s dw ds : R) :
    NtX (1) (s) (w^2 - 1) (0) (ds) (2*w*dw)
      = w ^ 2 * (w ^ 2 * upM0_0_1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_0_1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_0_1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_0_1 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_0_1 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_0_1, upM1_0_1, upM2_0_1, upM3_0_1, upM4_0_1]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(0,1)` is `w^2 · U`. -/
theorem up_0_1_denom (w s : R) : denom (1) (s) (w^2 - 1) = w ^ 2 * upU_0_1 w s := by
  simp only [denom, prodNC_eq, upU_0_1]
  ring

/-- `U(0, s)` on `L_(0,1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_0_1_unit (s : R) : upU_0_1 0 s = -2*s^2*(s + 2)*(s + 1)*(s - 1)*(s - 2) := by
  simp only [upU_0_1]
  ring

/-- The `M_k(0, s)` on `L_(0,1)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_0_1_lead (s : R) :
    upM0_0_1 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_0_1 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_0_1 0 s = 12*s^2 ∧
    upM3_0_1 0 s = -16*s ∧
    upM4_0_1 0 s = -2 := by
  simp only [upM0_0_1, upM1_0_1, upM2_0_1, upM3_0_1, upM4_0_1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 3`, `U(0, s)` and the five `M_k(0, s)` on `L_(0,1)` are non-zero integers. -/
theorem up_0_1_ne : upU_0_1 (0 : ℤ) 3 ≠ 0 ∧ upM0_0_1 (0 : ℤ) 3 ≠ 0 ∧ upM1_0_1 (0 : ℤ) 3 ≠ 0 ∧ upM2_0_1 (0 : ℤ) 3 ≠ 0 ∧ upM3_0_1 (0 : ℤ) 3 ≠ 0 ∧ upM4_0_1 (0 : ℤ) 3 ≠ 0 := by
  simp only [upU_0_1, upM0_0_1, upM1_0_1, upM2_0_1, upM3_0_1, upM4_0_1]
  norm_num

/-- `π^*η₄` on `L_(0,1)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_0_1_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (s) (w^2 - 1) (0) (ds) (2*w*dw) / denom (1) (s) (w^2 - 1)
      = w ^ 2 * (upM0_0_1 w s / upU_0_1 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_0_1 w s / upU_0_1 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_0_1 w s / upU_0_1 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_0_1 w s / upU_0_1 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_0_1 w s / upU_0_1 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_0_1, up_0_1_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

/-! ## The cell line `L_(1,-1)` (an edge line); chart `E = 1`, `w² = ℓ_c`, `s = α` -/

/-- `U(w, s)` on `L_(1,-1)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, s, -w^2 + s + 1)`. -/
def upU_1_m1 (w s : R) : R := w^10*s^2 - 6*w^8*s^3 - w^10 - 6*w^8*s^2 + 13*w^6*s^4 + 6*w^8*s + 30*w^6*s^3 - 12*w^4*s^5 + 6*w^8 - w^6*s^2 - 52*w^4*s^4 + 4*w^2*s^6 - 30*w^6*s - 36*w^4*s^3 + 36*w^2*s^5 - 12*w^6 + 44*w^4*s^2 + 56*w^2*s^4 - 8*s^6 + 48*w^4*s - 12*w^2*s^3 - 24*s^5 + 8*w^4 - 60*w^2*s^2 - 8*s^4 - 24*w^2*s + 24*s^3 + 16*s^2

/-- `M_0(w, s)` on `L_(1,-1)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_1_m1 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(1,-1)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_1_m1 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(1,-1)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_1_m1 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 - 24*w^2*s + 24*w^2 + 24*s^2 + 24*s

/-- `M_3(w, s)` on `L_(1,-1)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_1_m1 (w s : R) : R := -8*w^4*s + 24*w^2*s + 12*w^2 - 16*s - 24

/-- `M_4(w, s)` on `L_(1,-1)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_1_m1 (w _s : R) : R := w^6 - 4*w^4 + 2*w^2 + 4

/-- [M3], Computation 4.1(1) upstairs, `L_(1,-1)`: chart `E = 1`, `w² = ℓ_c`, `s = α`, `x = (1, s, -w^2 + s + 1)`,
`dx = (0, ds, -2*w*dw + ds)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_1_m1 (w s dw ds : R) :
    NtX (1) (s) (-w^2 + s + 1) (0) (ds) (-2*w*dw + ds)
      = w ^ 2 * (w ^ 2 * upM0_1_m1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_1_m1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_1_m1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_1_m1 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_1_m1 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_1_m1, upM1_1_m1, upM2_1_m1, upM3_1_m1, upM4_1_m1]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(1,-1)` is `w^2 · U`. -/
theorem up_1_m1_denom (w s : R) : denom (1) (s) (-w^2 + s + 1) = w ^ 2 * upU_1_m1 w s := by
  simp only [denom, prodNC_eq, upU_1_m1]
  ring

/-- `U(0, s)` on `L_(1,-1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_1_m1_unit (s : R) : upU_1_m1 0 s = -8*s^2*(s + 2)*(s + 1)^2*(s - 1) := by
  simp only [upU_1_m1]
  ring

/-- The `M_k(0, s)` on `L_(1,-1)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_1_m1_lead (s : R) :
    upM0_1_m1 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_1_m1 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_1_m1 0 s = 24*s*(s + 1) ∧
    upM3_1_m1 0 s = -8*(2*s + 3) ∧
    upM4_1_m1 0 s = 4 := by
  simp only [upM0_1_m1, upM1_1_m1, upM2_1_m1, upM3_1_m1, upM4_1_m1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` on `L_(1,-1)` are non-zero integers. -/
theorem up_1_m1_ne : upU_1_m1 (0 : ℤ) 2 ≠ 0 ∧ upM0_1_m1 (0 : ℤ) 2 ≠ 0 ∧ upM1_1_m1 (0 : ℤ) 2 ≠ 0 ∧ upM2_1_m1 (0 : ℤ) 2 ≠ 0 ∧ upM3_1_m1 (0 : ℤ) 2 ≠ 0 ∧ upM4_1_m1 (0 : ℤ) 2 ≠ 0 := by
  simp only [upU_1_m1, upM0_1_m1, upM1_1_m1, upM2_1_m1, upM3_1_m1, upM4_1_m1]
  norm_num

/-- `π^*η₄` on `L_(1,-1)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_1_m1_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (s) (-w^2 + s + 1) (0) (ds) (-2*w*dw + ds) / denom (1) (s) (-w^2 + s + 1)
      = w ^ 2 * (upM0_1_m1 w s / upU_1_m1 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_1_m1 w s / upU_1_m1 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_1_m1 w s / upU_1_m1 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_1_m1 w s / upU_1_m1 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_1_m1 w s / upU_1_m1 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_1_m1, up_1_m1_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

/-! ## The cell line `L_(1,0)` (a corner line); chart `E = 1`, `w² = ℓ_c`, `s = β` -/

/-- `U(w, s)` on `L_(1,0)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, w^2 - 1, s)`. -/
def upU_1_0 (w s : R) : R := w^10*s^2 - w^10 - 6*w^8*s^2 - 2*w^6*s^4 + 6*w^8 + 14*w^6*s^2 + 8*w^4*s^4 + w^2*s^6 - 12*w^6 - 16*w^4*s^2 - 13*w^2*s^4 - 2*s^6 + 8*w^4 + 12*w^2*s^2 + 10*s^4 - 8*s^2

/-- `M_0(w, s)` on `L_(1,0)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_1_0 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(1,0)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_1_0 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(1,0)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_1_0 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 + 24*w^2 + 12*s^2

/-- `M_3(w, s)` on `L_(1,0)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_1_0 (w s : R) : R := -8*w^4*s + 24*w^2*s - 16*s

/-- `M_4(w, s)` on `L_(1,0)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_1_0 (w _s : R) : R := w^6 - 4*w^4 + 5*w^2 - 2

/-- [M3], Computation 4.1(1) upstairs, `L_(1,0)`: chart `E = 1`, `w² = ℓ_c`, `s = β`, `x = (1, w^2 - 1, s)`,
`dx = (0, 2*w*dw, ds)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_1_0 (w s dw ds : R) :
    NtX (1) (w^2 - 1) (s) (0) (2*w*dw) (ds)
      = w ^ 2 * (w ^ 2 * upM0_1_0 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_1_0 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_1_0 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_1_0 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_1_0 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_1_0, upM1_1_0, upM2_1_0, upM3_1_0, upM4_1_0]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(1,0)` is `w^2 · U`. -/
theorem up_1_0_denom (w s : R) : denom (1) (w^2 - 1) (s) = w ^ 2 * upU_1_0 w s := by
  simp only [denom, prodNC_eq, upU_1_0]
  ring

/-- `U(0, s)` on `L_(1,0)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_1_0_unit (s : R) : upU_1_0 0 s = -2*s^2*(s + 2)*(s + 1)*(s - 1)*(s - 2) := by
  simp only [upU_1_0]
  ring

/-- The `M_k(0, s)` on `L_(1,0)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_1_0_lead (s : R) :
    upM0_1_0 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_1_0 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_1_0 0 s = 12*s^2 ∧
    upM3_1_0 0 s = -16*s ∧
    upM4_1_0 0 s = -2 := by
  simp only [upM0_1_0, upM1_1_0, upM2_1_0, upM3_1_0, upM4_1_0]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 3`, `U(0, s)` and the five `M_k(0, s)` on `L_(1,0)` are non-zero integers. -/
theorem up_1_0_ne : upU_1_0 (0 : ℤ) 3 ≠ 0 ∧ upM0_1_0 (0 : ℤ) 3 ≠ 0 ∧ upM1_1_0 (0 : ℤ) 3 ≠ 0 ∧ upM2_1_0 (0 : ℤ) 3 ≠ 0 ∧ upM3_1_0 (0 : ℤ) 3 ≠ 0 ∧ upM4_1_0 (0 : ℤ) 3 ≠ 0 := by
  simp only [upU_1_0, upM0_1_0, upM1_1_0, upM2_1_0, upM3_1_0, upM4_1_0]
  norm_num

/-- `π^*η₄` on `L_(1,0)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_1_0_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (w^2 - 1) (s) (0) (2*w*dw) (ds) / denom (1) (w^2 - 1) (s)
      = w ^ 2 * (upM0_1_0 w s / upU_1_0 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_1_0 w s / upU_1_0 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_1_0 w s / upU_1_0 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_1_0 w s / upU_1_0 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_1_0 w s / upU_1_0 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_1_0, up_1_0_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

/-! ## The cell line `L_(1,1)` (an edge line); chart `E = 1`, `w² = ℓ_c`, `s = α` -/

/-- `U(w, s)` on `L_(1,1)`: `E² ∏_{c ≠ (0,0)} ℓ_c = w^2 · U` at `x = (1, s, w^2 - s - 1)`. -/
def upU_1_1 (w s : R) : R := w^10*s^2 - 6*w^8*s^3 - w^10 - 6*w^8*s^2 + 13*w^6*s^4 + 6*w^8*s + 30*w^6*s^3 - 12*w^4*s^5 + 6*w^8 - w^6*s^2 - 52*w^4*s^4 + 4*w^2*s^6 - 30*w^6*s - 36*w^4*s^3 + 36*w^2*s^5 - 12*w^6 + 44*w^4*s^2 + 56*w^2*s^4 - 8*s^6 + 48*w^4*s - 12*w^2*s^3 - 24*s^5 + 8*w^4 - 60*w^2*s^2 - 8*s^4 - 24*w^2*s + 24*s^3 + 16*s^2

/-- `M_0(w, s)` on `L_(1,1)`: the coefficient of `dw^4 ds^0` is `w^2 · w^2 · M_0`. -/
def upM0_1_1 (_w s : R) : R := 16*s^4 - 16*s^2

/-- `M_1(w, s)` on `L_(1,1)`: the coefficient of `dw^3 ds^1` is `w^2 · w^1 · M_1`. -/
def upM1_1_1 (w s : R) : R := -32*w^2*s^3 + 32*w^2*s + 32*s^3 - 32*s

/-- `M_2(w, s)` on `L_(1,1)`: the coefficient of `dw^2 ds^2` is `w^2 · w^0 · M_2`. -/
def upM2_1_1 (w s : R) : R := 24*w^4*s^2 - 12*w^4 - 48*w^2*s^2 - 24*w^2*s + 24*w^2 + 24*s^2 + 24*s

/-- `M_3(w, s)` on `L_(1,1)`: the coefficient of `dw^1 ds^3` is `w^2 · w^1 · M_3`. -/
def upM3_1_1 (w s : R) : R := -8*w^4*s + 24*w^2*s + 12*w^2 - 16*s - 24

/-- `M_4(w, s)` on `L_(1,1)`: the coefficient of `dw^0 ds^4` is `w^2 · w^0 · M_4`. -/
def upM4_1_1 (w _s : R) : R := w^6 - 4*w^4 + 2*w^2 + 4

/-- [M3], Computation 4.1(1) upstairs, `L_(1,1)`: chart `E = 1`, `w² = ℓ_c`, `s = α`, `x = (1, s, w^2 - s - 1)`,
`dx = (0, ds, 2*w*dw - ds)`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the
denominator's `w^2` are `[2, 1, 0, 1, 0]`. -/
theorem up_1_1 (w s dw ds : R) :
    NtX (1) (s) (w^2 - s - 1) (0) (ds) (2*w*dw - ds)
      = w ^ 2 * (w ^ 2 * upM0_1_1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_1_1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_1_1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_1_1 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_1_1 w s * dw ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, upM0_1_1, upM1_1_1, upM2_1_1, upM3_1_1, upM4_1_1]
  ring

/-- The denominator `E² ∏_{c ≠ (0,0)} ℓ_c` of formula (2) at `x(w, s)` on `L_(1,1)` is `w^2 · U`. -/
theorem up_1_1_denom (w s : R) : denom (1) (s) (w^2 - s - 1) = w ^ 2 * upU_1_1 w s := by
  simp only [denom, prodNC_eq, upU_1_1]
  ring

/-- `U(0, s)` on `L_(1,1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/
theorem up_1_1_unit (s : R) : upU_1_1 0 s = -8*s^2*(s + 2)*(s + 1)^2*(s - 1) := by
  simp only [upU_1_1]
  ring

/-- The `M_k(0, s)` on `L_(1,1)`, factored: non-zero polynomials, so the `w`-orders are exactly `[2, 1, 0, 1, 0]`. -/
theorem up_1_1_lead (s : R) :
    upM0_1_1 0 s = 16*s^2*(s + 1)*(s - 1) ∧
    upM1_1_1 0 s = 32*s*(s + 1)*(s - 1) ∧
    upM2_1_1 0 s = 24*s*(s + 1) ∧
    upM3_1_1 0 s = -8*(2*s + 3) ∧
    upM4_1_1 0 s = 4 := by
  simp only [upM0_1_1, upM1_1_1, upM2_1_1, upM3_1_1, upM4_1_1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` on `L_(1,1)` are non-zero integers. -/
theorem up_1_1_ne : upU_1_1 (0 : ℤ) 2 ≠ 0 ∧ upM0_1_1 (0 : ℤ) 2 ≠ 0 ∧ upM1_1_1 (0 : ℤ) 2 ≠ 0 ∧ upM2_1_1 (0 : ℤ) 2 ≠ 0 ∧ upM3_1_1 (0 : ℤ) 2 ≠ 0 ∧ upM4_1_1 (0 : ℤ) 2 ≠ 0 := by
  simp only [upU_1_1, upM0_1_1, upM1_1_1, upM2_1_1, upM3_1_1, upM4_1_1]
  norm_num

/-- `π^*η₄` on `L_(1,1)`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is
`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = [2, 1, 0, 1, 0]`. -/
theorem up_1_1_eta {K : Type*} [Field K] (w s dw ds : K) (hw : w ≠ 0) :
    NtX (1) (s) (w^2 - s - 1) (0) (ds) (2*w*dw - ds) / denom (1) (s) (w^2 - s - 1)
      = w ^ 2 * (upM0_1_1 w s / upU_1_1 w s) * dw ^ 4 * ds ^ 0 + w ^ 1 * (upM1_1_1 w s / upU_1_1 w s) * dw ^ 3 * ds ^ 1 + w ^ 0 * (upM2_1_1 w s / upU_1_1 w s) * dw ^ 2 * ds ^ 2 + w ^ 1 * (upM3_1_1 w s / upU_1_1 w s) * dw ^ 1 * ds ^ 3 + w ^ 0 * (upM4_1_1 w s / upU_1_1 w s) * dw ^ 0 * ds ^ 4 := by
  rw [up_1_1, up_1_1_denom, mul_div_mul_left _ _ (pow_ne_zero 2 hw)]
  ring

end LeanRank.M3K14

#print axioms LeanRank.M3K14.up_m1_m1
#print axioms LeanRank.M3K14.up_m1_m1_denom
#print axioms LeanRank.M3K14.up_m1_m1_unit
#print axioms LeanRank.M3K14.up_m1_m1_lead
#print axioms LeanRank.M3K14.up_m1_m1_ne
#print axioms LeanRank.M3K14.up_m1_m1_eta
#print axioms LeanRank.M3K14.up_m1_0
#print axioms LeanRank.M3K14.up_m1_0_denom
#print axioms LeanRank.M3K14.up_m1_0_unit
#print axioms LeanRank.M3K14.up_m1_0_lead
#print axioms LeanRank.M3K14.up_m1_0_ne
#print axioms LeanRank.M3K14.up_m1_0_eta
#print axioms LeanRank.M3K14.up_m1_1
#print axioms LeanRank.M3K14.up_m1_1_denom
#print axioms LeanRank.M3K14.up_m1_1_unit
#print axioms LeanRank.M3K14.up_m1_1_lead
#print axioms LeanRank.M3K14.up_m1_1_ne
#print axioms LeanRank.M3K14.up_m1_1_eta
#print axioms LeanRank.M3K14.up_0_m1
#print axioms LeanRank.M3K14.up_0_m1_denom
#print axioms LeanRank.M3K14.up_0_m1_unit
#print axioms LeanRank.M3K14.up_0_m1_lead
#print axioms LeanRank.M3K14.up_0_m1_ne
#print axioms LeanRank.M3K14.up_0_m1_eta
#print axioms LeanRank.M3K14.up_0_0
#print axioms LeanRank.M3K14.up_0_0_denom
#print axioms LeanRank.M3K14.up_0_0_unit
#print axioms LeanRank.M3K14.up_0_0_lead
#print axioms LeanRank.M3K14.up_0_0_ne
#print axioms LeanRank.M3K14.up_0_0_eta
#print axioms LeanRank.M3K14.up_0_1
#print axioms LeanRank.M3K14.up_0_1_denom
#print axioms LeanRank.M3K14.up_0_1_unit
#print axioms LeanRank.M3K14.up_0_1_lead
#print axioms LeanRank.M3K14.up_0_1_ne
#print axioms LeanRank.M3K14.up_0_1_eta
#print axioms LeanRank.M3K14.up_1_m1
#print axioms LeanRank.M3K14.up_1_m1_denom
#print axioms LeanRank.M3K14.up_1_m1_unit
#print axioms LeanRank.M3K14.up_1_m1_lead
#print axioms LeanRank.M3K14.up_1_m1_ne
#print axioms LeanRank.M3K14.up_1_m1_eta
#print axioms LeanRank.M3K14.up_1_0
#print axioms LeanRank.M3K14.up_1_0_denom
#print axioms LeanRank.M3K14.up_1_0_unit
#print axioms LeanRank.M3K14.up_1_0_lead
#print axioms LeanRank.M3K14.up_1_0_ne
#print axioms LeanRank.M3K14.up_1_0_eta
#print axioms LeanRank.M3K14.up_1_1
#print axioms LeanRank.M3K14.up_1_1_denom
#print axioms LeanRank.M3K14.up_1_1_unit
#print axioms LeanRank.M3K14.up_1_1_lead
#print axioms LeanRank.M3K14.up_1_1_ne
#print axioms LeanRank.M3K14.up_1_1_eta
