import LeanRank.M3Identities

/-!
# Theorem M3-12, second Lean pass (K14): Computation 4.1(2) in the chart (R1), at the eight triple points (K14-C)

Written by an AI model (k14, run 20) on 2 December 2026 (UTC); not read by a person. **Generated** by
`lean_rank/scripts/gen_m3k14.py r1` (pure Python, exact arithmetic; CI regenerates this file and compares it byte for
byte); every identity is checked by the Lean kernel (`ring`), so the generator is not trusted.

The paper, cited as [M3] with its own numbering: D. Carlson, "Rational curves on the surface of 3×3 magic squares of
squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source read is
`Carlson_rational_curves_magic_squares_v3.tex`, SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea` (the numbering of `LeanRank.M3Identities`).
Definitions (`Nt`, `NtX`, `denom`, `prodNC`) are those of `LeanRank.M3Identities`: `NtX E α β dE dα dβ` is the
numerator `Ñ(x; x × dx)` of formula (2) and `denom E α β = E² ∏_{c ≠ (0,0)} ℓ_c` its denominator.

**What this file checks** ([M3], Computation 4.1(2), the cross-check "at one node over each of the eight triple
points, in the chart (R1), the coefficients of `(dt)^(4-k)(ds)^k` have `t`-orders exactly `[0,1,2,3,4]`", and Appendix
B).  At each triple point `x` of the grid line `{P, M, Q}` (Lemma 2.1; `P < Q` lexicographically), in the chart
`L₀ = 1` (`L₀` the first coordinate not vanishing at `x`), the point `X(t, s)` with `L₀(X) = 1`, `ℓ_P(X) = t²`,
`ℓ_Q(X) = t²s²` is the image of the point `(t, s)` of the chart (R1) (`y_P = t`, `y_Q = ts`, so `A = ℓ_P/L₀ = t²`,
`B = ℓ_Q/L₀ = t²s²`); the files use the representative `2X` (integer coefficients; numerator and denominator of
formula (2) both have weight 10, `NtX_weight` and `denom_weight` with `dl = 0`, so their ratio is unchanged).  The
kernel checks, as polynomial identities in `t, s, dt, ds` over every commutative ring:

* `r1_x`: `Ñ(2X; d(2X)) = t^(2e) · Σ_k t^k · M_k(t, s) · dt^(4-k) · ds^k`, the `M_k` written out (`r1M0_x`, …);
* `r1_x_denom`: `denom(2X) = t^(2e) · U(t, s)` (`e = 4` at the four triple points on `E = 0`, `e = 3` at the other
  four, as in `M3Finite.comp41_e`);
* `r1_x_unit`, `r1_x_lead`, `r1_x_ne`: `U(0, s)` and the `M_k(0, s)` in factored form, non-zero at one integer `s₀`;
* `r1_x_eta`: over any field, for `t ≠ 0`, `Ñ(2X; d(2X))/denom(2X) = Σ_k t^k (M_k/U) dt^(4-k) ds^k`;
* `r1_001_appendixB`: Appendix B's printed coefficients at `(0:0:1)` are these `t^k M_k/U`.

In [M3]: near a point of `𝓔_q` with `r ≠ 0`, `s ≠ ∞` (all but four points), `(t, s)` are local coordinates of `Ṽ`, `𝓔_q =
{t = 0}` and `π∘ρ` is `(t, s) ↦ X(t, s)` ((R1) in §2.3, with Lemma 2.2(3)); all 32 nodes over `x` have these local
formulas (the six other `z_c` do not enter).  So `ω₄ = Σ_k t^k (M_k/U) dt^(4-k) ds^k` with `U` a unit at the generic
point of `𝓔_q`: `ω₄` is regular along every exceptional curve, its coefficients have `t`-orders exactly `[0,1,2,3,4]`,
and `ω₄` does not vanish on `𝓔_q` (`M_0(0, s) ≠ 0`).  [M3] uses the chart (R1) only as a cross-check; its proof of
Proposition 4.2 goes through Lemma 3.5 (with §3.4, Lemma 3.3, Remark 3.6 and the plane computation of Computation
4.1(2)), which these identities, read in (R1), make unnecessary for `ω₄`.

**What it does not check.** That `(t, s)` are local coordinates on the resolution near the generic point of `𝓔_q`,
with `𝓔_q = {t = 0}` and `t` a uniformiser there, and that `π∘ρ` is `(t, s) ↦ X(t, s)` in them ((R1) and Lemma
2.2(3)); that a polynomial with `U(0, s) ≠ 0` is a unit at the generic point of `𝓔_q`; that regularity along `𝓔_q`
is a statement at its generic point.  These are the paper's, not Lean's.
-/

namespace LeanRank.M3K14

open LeanRank.M3Identities

variable {R : Type*} [CommRing R]

/-! ## The triple point `(0:1:0)`: grid line `P = (0, -1), M = (0, 0), Q = (0, 1)`, chart `α = 1`, `e = 4` -/

/-- `U(t, s)` at `(0:1:0)`: `denom(2X) = t^8 · U`. -/
def r1U_010 (t s : R) : R := 64*t^12*s^14 + 256*t^12*s^12 + 384*t^12*s^10 - 64*t^8*s^14 + 256*t^12*s^8 - 256*t^8*s^12 + 64*t^12*s^6 - 704*t^8*s^10 - 1024*t^8*s^8 - 704*t^8*s^6 + 320*t^4*s^10 - 256*t^8*s^4 + 768*t^4*s^8 - 64*t^8*s^2 + 896*t^4*s^6 + 768*t^4*s^4 + 320*t^4*s^2 - 256*s^6 - 512*s^4 - 256*s^2

/-- `M_0(t, s)` at `(0:1:0)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^8 · t^0 · M_0`. -/
def r1M0_010 (_t s : R) : R := -1024*s^10 + 2048*s^6 - 1024*s^2

/-- `M_1(t, s)` at `(0:1:0)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^8 · t^1 · M_1`. -/
def r1M1_010 (_t s : R) : R := -4096*s^9 - 4096*s^7 + 4096*s^5 + 4096*s^3

/-- `M_2(t, s)` at `(0:1:0)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^8 · t^2 · M_2`. -/
def r1M2_010 (t s : R) : R := 3072*t^4*s^8 + 6144*t^4*s^6 + 3072*t^4*s^4 - 6144*s^8 - 9216*s^6 + 3072*s^2

/-- `M_3(t, s)` at `(0:1:0)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^8 · t^3 · M_3`. -/
def r1M3_010 (t s : R) : R := 4096*t^4*s^7 + 6144*t^4*s^5 + 2048*t^4*s^3 - 4096*s^7 - 6144*s^5 - 2048*s^3

/-- `M_4(t, s)` at `(0:1:0)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^8 · t^4 · M_4`. -/
def r1M4_010 (t s : R) : R := 1024*t^4*s^6 + 1024*t^4*s^4 - 1024*s^6 - 1024*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(0:1:0)`: `ℓ_P = ℓ_(0, -1)`, `ℓ_Q = ℓ_(0, 1)`, chart
`α = 1`; `2X = (t^2*s^2 + t^2, 2, t^2*s^2 - t^2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt, 0, 2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)`;
the coefficient of `dt^(4-k) ds^k` is `t^8` (`= t^(2e)`, `e = 4`) times `t^k M_k`. -/
theorem r1_010 (t s dt ds : R) :
    NtX (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)
      = t ^ 8 * (t ^ 0 * r1M0_010 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_010 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_010 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_010 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_010 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_010, r1M1_010, r1M2_010, r1M3_010, r1M4_010]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(0:1:0)` is `t^8 · U` (`t^(2e)`, `e = 4`). -/
theorem r1_010_denom (t s : R) : denom (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2) = t ^ 8 * r1U_010 t s := by
  simp only [denom, prodNC_eq, r1U_010]
  ring

/-- `U(0, s)` at `(0:1:0)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_010_unit (s : R) : r1U_010 0 s = -256*s^2*(s^2 + 1)^2 := by
  simp only [r1U_010]
  ring

/-- The `M_k(0, s)` at `(0:1:0)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_010_lead (s : R) :
    r1M0_010 0 s = -1024*s^2*(s + 1)^2*(s - 1)^2*(s^2 + 1)^2 ∧
    r1M1_010 0 s = -4096*s^3*(s + 1)*(s - 1)*(s^2 + 1)^2 ∧
    r1M2_010 0 s = -3072*s^2*(2*s^2 - 1)*(s^2 + 1)^2 ∧
    r1M3_010 0 s = -2048*s^3*(2*s^2 + 1)*(s^2 + 1) ∧
    r1M4_010 0 s = -1024*s^4*(s^2 + 1) := by
  simp only [r1M0_010, r1M1_010, r1M2_010, r1M3_010, r1M4_010]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(0:1:0)` are non-zero integers. -/
theorem r1_010_ne : r1U_010 (0 : ℤ) 2 ≠ 0 ∧ r1M0_010 (0 : ℤ) 2 ≠ 0 ∧ r1M1_010 (0 : ℤ) 2 ≠ 0 ∧ r1M2_010 (0 : ℤ) 2 ≠ 0 ∧ r1M3_010 (0 : ℤ) 2 ≠ 0 ∧ r1M4_010 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_010, r1M0_010, r1M1_010, r1M2_010, r1M3_010, r1M4_010]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(0:1:0)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_010_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) / denom (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2)
      = t ^ 0 * (r1M0_010 t s / r1U_010 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_010 t s / r1U_010 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_010 t s / r1U_010 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_010 t s / r1U_010 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_010 t s / r1U_010 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_010, r1_010_denom, mul_div_mul_left _ _ (pow_ne_zero 8 ht)]
  ring

/-! ## The triple point `(0:0:1)`: grid line `P = (-1, 0), M = (0, 0), Q = (1, 0)`, chart `β = 1`, `e = 4` -/

/-- `U(t, s)` at `(0:0:1)`: `denom(2X) = t^8 · U`. -/
def r1U_001 (t s : R) : R := 64*t^12*s^14 + 256*t^12*s^12 + 384*t^12*s^10 - 64*t^8*s^14 + 256*t^12*s^8 - 256*t^8*s^12 + 64*t^12*s^6 - 704*t^8*s^10 - 1024*t^8*s^8 - 704*t^8*s^6 + 320*t^4*s^10 - 256*t^8*s^4 + 768*t^4*s^8 - 64*t^8*s^2 + 896*t^4*s^6 + 768*t^4*s^4 + 320*t^4*s^2 - 256*s^6 - 512*s^4 - 256*s^2

/-- `M_0(t, s)` at `(0:0:1)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^8 · t^0 · M_0`. -/
def r1M0_001 (_t s : R) : R := -1024*s^10 + 2048*s^6 - 1024*s^2

/-- `M_1(t, s)` at `(0:0:1)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^8 · t^1 · M_1`. -/
def r1M1_001 (_t s : R) : R := -4096*s^9 - 4096*s^7 + 4096*s^5 + 4096*s^3

/-- `M_2(t, s)` at `(0:0:1)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^8 · t^2 · M_2`. -/
def r1M2_001 (t s : R) : R := 3072*t^4*s^8 + 6144*t^4*s^6 + 3072*t^4*s^4 - 6144*s^8 - 9216*s^6 + 3072*s^2

/-- `M_3(t, s)` at `(0:0:1)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^8 · t^3 · M_3`. -/
def r1M3_001 (t s : R) : R := 4096*t^4*s^7 + 6144*t^4*s^5 + 2048*t^4*s^3 - 4096*s^7 - 6144*s^5 - 2048*s^3

/-- `M_4(t, s)` at `(0:0:1)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^8 · t^4 · M_4`. -/
def r1M4_001 (t s : R) : R := 1024*t^4*s^6 + 1024*t^4*s^4 - 1024*s^6 - 1024*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(0:0:1)`: `ℓ_P = ℓ_(-1, 0)`, `ℓ_Q = ℓ_(1, 0)`, chart
`β = 1`; `2X = (t^2*s^2 + t^2, t^2*s^2 - t^2, 2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt, 2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt, 0)`;
the coefficient of `dt^(4-k) ds^k` is `t^8` (`= t^(2e)`, `e = 4`) times `t^k M_k`. -/
theorem r1_001 (t s dt ds : R) :
    NtX (t^2*s^2 + t^2) (t^2*s^2 - t^2) (2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) (0)
      = t ^ 8 * (t ^ 0 * r1M0_001 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_001 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_001 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_001 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_001 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_001, r1M1_001, r1M2_001, r1M3_001, r1M4_001]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(0:0:1)` is `t^8 · U` (`t^(2e)`, `e = 4`). -/
theorem r1_001_denom (t s : R) : denom (t^2*s^2 + t^2) (t^2*s^2 - t^2) (2) = t ^ 8 * r1U_001 t s := by
  simp only [denom, prodNC_eq, r1U_001]
  ring

/-- `U(0, s)` at `(0:0:1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_001_unit (s : R) : r1U_001 0 s = -256*s^2*(s^2 + 1)^2 := by
  simp only [r1U_001]
  ring

/-- The `M_k(0, s)` at `(0:0:1)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_001_lead (s : R) :
    r1M0_001 0 s = -1024*s^2*(s + 1)^2*(s - 1)^2*(s^2 + 1)^2 ∧
    r1M1_001 0 s = -4096*s^3*(s + 1)*(s - 1)*(s^2 + 1)^2 ∧
    r1M2_001 0 s = -3072*s^2*(2*s^2 - 1)*(s^2 + 1)^2 ∧
    r1M3_001 0 s = -2048*s^3*(2*s^2 + 1)*(s^2 + 1) ∧
    r1M4_001 0 s = -1024*s^4*(s^2 + 1) := by
  simp only [r1M0_001, r1M1_001, r1M2_001, r1M3_001, r1M4_001]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(0:0:1)` are non-zero integers. -/
theorem r1_001_ne : r1U_001 (0 : ℤ) 2 ≠ 0 ∧ r1M0_001 (0 : ℤ) 2 ≠ 0 ∧ r1M1_001 (0 : ℤ) 2 ≠ 0 ∧ r1M2_001 (0 : ℤ) 2 ≠ 0 ∧ r1M3_001 (0 : ℤ) 2 ≠ 0 ∧ r1M4_001 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_001, r1M0_001, r1M1_001, r1M2_001, r1M3_001, r1M4_001]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(0:0:1)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_001_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (t^2*s^2 + t^2) (t^2*s^2 - t^2) (2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) (0) / denom (t^2*s^2 + t^2) (t^2*s^2 - t^2) (2)
      = t ^ 0 * (r1M0_001 t s / r1U_001 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_001 t s / r1U_001 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_001 t s / r1U_001 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_001 t s / r1U_001 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_001 t s / r1U_001 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_001, r1_001_denom, mul_div_mul_left _ _ (pow_ne_zero 8 ht)]
  ring

/-- [M3], Appendix B (the hand check at `(0:0:1)`, chart `β = 1`, `A = E - α = t²`, `B = E + α = t²s²`): the printed
coefficients `c₀, …, c₄` of `ω₄ = Σ c_k (dt)^(4-k) (ds)^k` are `t^k M_k/U`, as cross-multiplied polynomial identities,
with `Δ = (s²t² - 1)(s²t² + 1)(s²t² + t² - 2)(s²t² + t² + 2)` and `U = 64 s² (s² + 1)² (t⁴ - 1) Δ`:
`c₀ = -16(s² - 1)²/((t⁴ - 1)Δ)`, `c₁ = -64st(s² - 1)/((t⁴ - 1)Δ)`, `c₂ = 48t²(s²t⁴ - 2s² + 1)/((t⁴ - 1)Δ)`,
`c₃ = 32st³(2s² + 1)/((s² + 1)Δ)`, `c₄ = 16s²t⁴/((s² + 1)Δ)`. -/
theorem r1_001_appendixB (t s : R) :
    r1U_001 t s = 64 * s ^ 2 * (s ^ 2 + 1) ^ 2 * (t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)) ∧
    t ^ 0 * r1M0_001 t s * ((t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = -16 * (s ^ 2 - 1) ^ 2 * r1U_001 t s ∧
    t ^ 1 * r1M1_001 t s * ((t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = -64 * s * t * (s ^ 2 - 1) * r1U_001 t s ∧
    t ^ 2 * r1M2_001 t s * ((t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = 48 * t ^ 2 * (s ^ 2 * t ^ 4 - 2 * s ^ 2 + 1) * r1U_001 t s ∧
    t ^ 3 * r1M3_001 t s * ((s ^ 2 + 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = 32 * s * t ^ 3 * (2 * s ^ 2 + 1) * r1U_001 t s ∧
    t ^ 4 * r1M4_001 t s * ((s ^ 2 + 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = 16 * s ^ 2 * t ^ 4 * r1U_001 t s := by
  simp only [r1U_001, r1M0_001, r1M1_001, r1M2_001, r1M3_001, r1M4_001]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ring


/-! ## The triple point `(0:1:1)`: grid line `P = (-1, 1), M = (0, 0), Q = (1, -1)`, chart `α = 1`, `e = 4` -/

/-- `U(t, s)` at `(0:1:1)`: `denom(2X) = t^8 · U`. -/
def r1U_011 (t s : R) : R := 64*t^12*s^14 + 256*t^12*s^12 + 192*t^10*s^14 + 384*t^12*s^10 + 576*t^10*s^12 + 128*t^8*s^14 + 256*t^12*s^8 + 384*t^10*s^10 - 64*t^8*s^12 + 64*t^12*s^6 - 384*t^10*s^8 - 1664*t^8*s^10 - 384*t^6*s^12 - 576*t^10*s^6 - 2944*t^8*s^8 - 1920*t^6*s^10 - 192*t^10*s^4 - 1664*t^8*s^6 - 1536*t^6*s^8 - 256*t^4*s^10 - 64*t^8*s^4 + 1536*t^6*s^6 + 2304*t^4*s^8 + 128*t^8*s^2 + 1920*t^6*s^4 + 5120*t^4*s^6 + 1536*t^2*s^8 + 384*t^6*s^2 + 2304*t^4*s^4 + 1536*t^2*s^6 - 256*t^4*s^2 - 1536*t^2*s^4 - 1024*s^6 - 1536*t^2*s^2 - 2048*s^4 - 1024*s^2

/-- `M_0(t, s)` at `(0:1:1)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^8 · t^0 · M_0`. -/
def r1M0_011 (_t s : R) : R := 2048*s^10 + 12288*s^8 + 20480*s^6 + 12288*s^4 + 2048*s^2

/-- `M_1(t, s)` at `(0:1:1)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^8 · t^1 · M_1`. -/
def r1M1_011 (t s : R) : R := 6144*t^2*s^9 + 18432*t^2*s^7 + 8192*s^9 + 18432*t^2*s^5 + 32768*s^7 + 6144*t^2*s^3 + 40960*s^5 + 16384*s^3

/-- `M_2(t, s)` at `(0:1:1)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^8 · t^2 · M_2`. -/
def r1M2_011 (t s : R) : R := 3072*t^4*s^8 + 6144*t^4*s^6 + 15360*t^2*s^8 + 3072*t^4*s^4 + 33792*t^2*s^6 + 12288*s^8 + 21504*t^2*s^4 + 30720*s^6 + 3072*t^2*s^2 + 24576*s^4 + 6144*s^2

/-- `M_3(t, s)` at `(0:1:1)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^8 · t^3 · M_3`. -/
def r1M3_011 (t s : R) : R := 4096*t^4*s^7 + 6144*t^4*s^5 + 12288*t^2*s^7 + 2048*t^4*s^3 + 18432*t^2*s^5 + 8192*s^7 + 6144*t^2*s^3 + 12288*s^5 + 4096*s^3

/-- `M_4(t, s)` at `(0:1:1)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^8 · t^4 · M_4`. -/
def r1M4_011 (t s : R) : R := 1024*t^4*s^6 + 1024*t^4*s^4 + 3072*t^2*s^6 + 3072*t^2*s^4 + 2048*s^6 + 2048*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(0:1:1)`: `ℓ_P = ℓ_(-1, 1)`, `ℓ_Q = ℓ_(1, -1)`, chart
`α = 1`; `2X = (t^2*s^2 + t^2, 2, -t^2*s^2 + t^2 + 2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt, 0, -2*t^2*s*ds - 2*t*s^2*dt + 2*t*dt)`;
the coefficient of `dt^(4-k) ds^k` is `t^8` (`= t^(2e)`, `e = 4`) times `t^k M_k`. -/
theorem r1_011 (t s dt ds : R) :
    NtX (t^2*s^2 + t^2) (2) (-t^2*s^2 + t^2 + 2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (0) (-2*t^2*s*ds - 2*t*s^2*dt + 2*t*dt)
      = t ^ 8 * (t ^ 0 * r1M0_011 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_011 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_011 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_011 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_011 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_011, r1M1_011, r1M2_011, r1M3_011, r1M4_011]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(0:1:1)` is `t^8 · U` (`t^(2e)`, `e = 4`). -/
theorem r1_011_denom (t s : R) : denom (t^2*s^2 + t^2) (2) (-t^2*s^2 + t^2 + 2) = t ^ 8 * r1U_011 t s := by
  simp only [denom, prodNC_eq, r1U_011]
  ring

/-- `U(0, s)` at `(0:1:1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_011_unit (s : R) : r1U_011 0 s = -1024*s^2*(s^2 + 1)^2 := by
  simp only [r1U_011]
  ring

/-- The `M_k(0, s)` at `(0:1:1)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_011_lead (s : R) :
    r1M0_011 0 s = 2048*s^2*(s^2 + 1)^2*(s^4 + 4*s^2 + 1) ∧
    r1M1_011 0 s = 8192*s^3*(s^2 + 2)*(s^2 + 1)^2 ∧
    r1M2_011 0 s = 6144*s^2*(2*s^2 + 1)*(s^2 + 1)^2 ∧
    r1M3_011 0 s = 4096*s^3*(2*s^2 + 1)*(s^2 + 1) ∧
    r1M4_011 0 s = 2048*s^4*(s^2 + 1) := by
  simp only [r1M0_011, r1M1_011, r1M2_011, r1M3_011, r1M4_011]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(0:1:1)` are non-zero integers. -/
theorem r1_011_ne : r1U_011 (0 : ℤ) 2 ≠ 0 ∧ r1M0_011 (0 : ℤ) 2 ≠ 0 ∧ r1M1_011 (0 : ℤ) 2 ≠ 0 ∧ r1M2_011 (0 : ℤ) 2 ≠ 0 ∧ r1M3_011 (0 : ℤ) 2 ≠ 0 ∧ r1M4_011 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_011, r1M0_011, r1M1_011, r1M2_011, r1M3_011, r1M4_011]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(0:1:1)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_011_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (t^2*s^2 + t^2) (2) (-t^2*s^2 + t^2 + 2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (0) (-2*t^2*s*ds - 2*t*s^2*dt + 2*t*dt) / denom (t^2*s^2 + t^2) (2) (-t^2*s^2 + t^2 + 2)
      = t ^ 0 * (r1M0_011 t s / r1U_011 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_011 t s / r1U_011 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_011 t s / r1U_011 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_011 t s / r1U_011 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_011 t s / r1U_011 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_011, r1_011_denom, mul_div_mul_left _ _ (pow_ne_zero 8 ht)]
  ring

/-! ## The triple point `(0:1:-1)`: grid line `P = (-1, -1), M = (0, 0), Q = (1, 1)`, chart `α = 1`, `e = 4` -/

/-- `U(t, s)` at `(0:1:-1)`: `denom(2X) = t^8 · U`. -/
def r1U_01m1 (t s : R) : R := 64*t^12*s^14 + 256*t^12*s^12 + 192*t^10*s^14 + 384*t^12*s^10 + 576*t^10*s^12 + 128*t^8*s^14 + 256*t^12*s^8 + 384*t^10*s^10 - 64*t^8*s^12 + 64*t^12*s^6 - 384*t^10*s^8 - 1664*t^8*s^10 - 384*t^6*s^12 - 576*t^10*s^6 - 2944*t^8*s^8 - 1920*t^6*s^10 - 192*t^10*s^4 - 1664*t^8*s^6 - 1536*t^6*s^8 - 256*t^4*s^10 - 64*t^8*s^4 + 1536*t^6*s^6 + 2304*t^4*s^8 + 128*t^8*s^2 + 1920*t^6*s^4 + 5120*t^4*s^6 + 1536*t^2*s^8 + 384*t^6*s^2 + 2304*t^4*s^4 + 1536*t^2*s^6 - 256*t^4*s^2 - 1536*t^2*s^4 - 1024*s^6 - 1536*t^2*s^2 - 2048*s^4 - 1024*s^2

/-- `M_0(t, s)` at `(0:1:-1)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^8 · t^0 · M_0`. -/
def r1M0_01m1 (_t s : R) : R := 2048*s^10 + 12288*s^8 + 20480*s^6 + 12288*s^4 + 2048*s^2

/-- `M_1(t, s)` at `(0:1:-1)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^8 · t^1 · M_1`. -/
def r1M1_01m1 (t s : R) : R := 6144*t^2*s^9 + 18432*t^2*s^7 + 8192*s^9 + 18432*t^2*s^5 + 32768*s^7 + 6144*t^2*s^3 + 40960*s^5 + 16384*s^3

/-- `M_2(t, s)` at `(0:1:-1)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^8 · t^2 · M_2`. -/
def r1M2_01m1 (t s : R) : R := 3072*t^4*s^8 + 6144*t^4*s^6 + 15360*t^2*s^8 + 3072*t^4*s^4 + 33792*t^2*s^6 + 12288*s^8 + 21504*t^2*s^4 + 30720*s^6 + 3072*t^2*s^2 + 24576*s^4 + 6144*s^2

/-- `M_3(t, s)` at `(0:1:-1)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^8 · t^3 · M_3`. -/
def r1M3_01m1 (t s : R) : R := 4096*t^4*s^7 + 6144*t^4*s^5 + 12288*t^2*s^7 + 2048*t^4*s^3 + 18432*t^2*s^5 + 8192*s^7 + 6144*t^2*s^3 + 12288*s^5 + 4096*s^3

/-- `M_4(t, s)` at `(0:1:-1)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^8 · t^4 · M_4`. -/
def r1M4_01m1 (t s : R) : R := 1024*t^4*s^6 + 1024*t^4*s^4 + 3072*t^2*s^6 + 3072*t^2*s^4 + 2048*s^6 + 2048*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(0:1:-1)`: `ℓ_P = ℓ_(-1, -1)`, `ℓ_Q = ℓ_(1, 1)`, chart
`α = 1`; `2X = (t^2*s^2 + t^2, 2, t^2*s^2 - t^2 - 2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt, 0, 2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)`;
the coefficient of `dt^(4-k) ds^k` is `t^8` (`= t^(2e)`, `e = 4`) times `t^k M_k`. -/
theorem r1_01m1 (t s dt ds : R) :
    NtX (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2 - 2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)
      = t ^ 8 * (t ^ 0 * r1M0_01m1 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_01m1 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_01m1 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_01m1 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_01m1 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_01m1, r1M1_01m1, r1M2_01m1, r1M3_01m1, r1M4_01m1]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(0:1:-1)` is `t^8 · U` (`t^(2e)`, `e = 4`). -/
theorem r1_01m1_denom (t s : R) : denom (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2 - 2) = t ^ 8 * r1U_01m1 t s := by
  simp only [denom, prodNC_eq, r1U_01m1]
  ring

/-- `U(0, s)` at `(0:1:-1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_01m1_unit (s : R) : r1U_01m1 0 s = -1024*s^2*(s^2 + 1)^2 := by
  simp only [r1U_01m1]
  ring

/-- The `M_k(0, s)` at `(0:1:-1)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_01m1_lead (s : R) :
    r1M0_01m1 0 s = 2048*s^2*(s^2 + 1)^2*(s^4 + 4*s^2 + 1) ∧
    r1M1_01m1 0 s = 8192*s^3*(s^2 + 2)*(s^2 + 1)^2 ∧
    r1M2_01m1 0 s = 6144*s^2*(2*s^2 + 1)*(s^2 + 1)^2 ∧
    r1M3_01m1 0 s = 4096*s^3*(2*s^2 + 1)*(s^2 + 1) ∧
    r1M4_01m1 0 s = 2048*s^4*(s^2 + 1) := by
  simp only [r1M0_01m1, r1M1_01m1, r1M2_01m1, r1M3_01m1, r1M4_01m1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(0:1:-1)` are non-zero integers. -/
theorem r1_01m1_ne : r1U_01m1 (0 : ℤ) 2 ≠ 0 ∧ r1M0_01m1 (0 : ℤ) 2 ≠ 0 ∧ r1M1_01m1 (0 : ℤ) 2 ≠ 0 ∧ r1M2_01m1 (0 : ℤ) 2 ≠ 0 ∧ r1M3_01m1 (0 : ℤ) 2 ≠ 0 ∧ r1M4_01m1 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_01m1, r1M0_01m1, r1M1_01m1, r1M2_01m1, r1M3_01m1, r1M4_01m1]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(0:1:-1)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_01m1_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2 - 2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) / denom (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2 - 2)
      = t ^ 0 * (r1M0_01m1 t s / r1U_01m1 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_01m1 t s / r1U_01m1 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_01m1 t s / r1U_01m1 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_01m1 t s / r1U_01m1 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_01m1 t s / r1U_01m1 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_01m1, r1_01m1_denom, mul_div_mul_left _ _ (pow_ne_zero 8 ht)]
  ring

/-! ## The triple point `(1:1:0)`: grid line `P = (-1, -1), M = (-1, 0), Q = (-1, 1)`, chart `E = 1`, `e = 3` -/

/-- `U(t, s)` at `(1:1:0)`: `denom(2X) = t^6 · U`. -/
def r1U_110 (t s : R) : R := 64*t^10*s^12 - 128*t^8*s^12 - 128*t^10*s^8 - 384*t^8*s^10 + 512*t^8*s^8 + 768*t^6*s^10 + 64*t^10*s^4 + 512*t^8*s^6 - 256*t^6*s^8 - 384*t^8*s^4 - 2048*t^6*s^6 - 512*t^4*s^8 - 128*t^8*s^2 - 256*t^6*s^4 + 3584*t^4*s^6 + 768*t^6*s^2 + 3584*t^4*s^4 - 3072*t^2*s^6 - 512*t^4*s^2 - 6144*t^2*s^4 - 3072*t^2*s^2 + 4096*s^4 + 4096*s^2

/-- `M_0(t, s)` at `(1:1:0)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^6 · t^0 · M_0`. -/
def r1M0_110 (_t s : R) : R := 4096*s^8 - 4096*s^6 - 4096*s^4 + 4096*s^2

/-- `M_1(t, s)` at `(1:1:0)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^6 · t^1 · M_1`. -/
def r1M1_110 (t s : R) : R := -4096*t^2*s^7 + 16384*s^7 + 4096*t^2*s^3 - 16384*s^3

/-- `M_2(t, s)` at `(1:1:0)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^6 · t^2 · M_2`. -/
def r1M2_110 (t s : R) : R := -6144*t^2*s^6 - 12288*t^2*s^4 + 24576*s^6 + 6144*t^2*s^2 + 12288*s^4 - 12288*s^2

/-- `M_3(t, s)` at `(1:1:0)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^6 · t^3 · M_3`. -/
def r1M3_110 (t s : R) : R := -4096*t^4*s^5 + 4096*t^4*s^3 - 12288*t^2*s^3 + 16384*s^5 + 8192*s^3

/-- `M_4(t, s)` at `(1:1:0)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^6 · t^4 · M_4`. -/
def r1M4_110 (t s : R) : R := 1024*t^6*s^4 - 4096*t^4*s^4 + 2048*t^2*s^4 + 4096*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(1:1:0)`: `ℓ_P = ℓ_(-1, -1)`, `ℓ_Q = ℓ_(-1, 1)`, chart
`E = 1`; `2X = (2, -t^2*s^2 - t^2 + 2, t^2*s^2 - t^2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (0, -2*t^2*s*ds - 2*t*s^2*dt - 2*t*dt, 2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)`;
the coefficient of `dt^(4-k) ds^k` is `t^6` (`= t^(2e)`, `e = 3`) times `t^k M_k`. -/
theorem r1_110 (t s dt ds : R) :
    NtX (2) (-t^2*s^2 - t^2 + 2) (t^2*s^2 - t^2) (0) (-2*t^2*s*ds - 2*t*s^2*dt - 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)
      = t ^ 6 * (t ^ 0 * r1M0_110 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_110 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_110 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_110 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_110 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_110, r1M1_110, r1M2_110, r1M3_110, r1M4_110]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(1:1:0)` is `t^6 · U` (`t^(2e)`, `e = 3`). -/
theorem r1_110_denom (t s : R) : denom (2) (-t^2*s^2 - t^2 + 2) (t^2*s^2 - t^2) = t ^ 6 * r1U_110 t s := by
  simp only [denom, prodNC_eq, r1U_110]
  ring

/-- `U(0, s)` at `(1:1:0)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_110_unit (s : R) : r1U_110 0 s = 4096*s^2*(s^2 + 1) := by
  simp only [r1U_110]
  ring

/-- The `M_k(0, s)` at `(1:1:0)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_110_lead (s : R) :
    r1M0_110 0 s = 4096*s^2*(s + 1)^2*(s - 1)^2*(s^2 + 1) ∧
    r1M1_110 0 s = 16384*s^3*(s + 1)*(s - 1)*(s^2 + 1) ∧
    r1M2_110 0 s = 12288*s^2*(2*s^2 - 1)*(s^2 + 1) ∧
    r1M3_110 0 s = 8192*s^3*(2*s^2 + 1) ∧
    r1M4_110 0 s = 4096*s^4 := by
  simp only [r1M0_110, r1M1_110, r1M2_110, r1M3_110, r1M4_110]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(1:1:0)` are non-zero integers. -/
theorem r1_110_ne : r1U_110 (0 : ℤ) 2 ≠ 0 ∧ r1M0_110 (0 : ℤ) 2 ≠ 0 ∧ r1M1_110 (0 : ℤ) 2 ≠ 0 ∧ r1M2_110 (0 : ℤ) 2 ≠ 0 ∧ r1M3_110 (0 : ℤ) 2 ≠ 0 ∧ r1M4_110 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_110, r1M0_110, r1M1_110, r1M2_110, r1M3_110, r1M4_110]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(1:1:0)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_110_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (2) (-t^2*s^2 - t^2 + 2) (t^2*s^2 - t^2) (0) (-2*t^2*s*ds - 2*t*s^2*dt - 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) / denom (2) (-t^2*s^2 - t^2 + 2) (t^2*s^2 - t^2)
      = t ^ 0 * (r1M0_110 t s / r1U_110 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_110 t s / r1U_110 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_110 t s / r1U_110 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_110 t s / r1U_110 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_110 t s / r1U_110 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_110, r1_110_denom, mul_div_mul_left _ _ (pow_ne_zero 6 ht)]
  ring

/-! ## The triple point `(1:-1:0)`: grid line `P = (1, -1), M = (1, 0), Q = (1, 1)`, chart `E = 1`, `e = 3` -/

/-- `U(t, s)` at `(1:-1:0)`: `denom(2X) = t^6 · U`. -/
def r1U_1m10 (t s : R) : R := 64*t^10*s^12 - 128*t^8*s^12 - 128*t^10*s^8 - 384*t^8*s^10 + 512*t^8*s^8 + 768*t^6*s^10 + 64*t^10*s^4 + 512*t^8*s^6 - 256*t^6*s^8 - 384*t^8*s^4 - 2048*t^6*s^6 - 512*t^4*s^8 - 128*t^8*s^2 - 256*t^6*s^4 + 3584*t^4*s^6 + 768*t^6*s^2 + 3584*t^4*s^4 - 3072*t^2*s^6 - 512*t^4*s^2 - 6144*t^2*s^4 - 3072*t^2*s^2 + 4096*s^4 + 4096*s^2

/-- `M_0(t, s)` at `(1:-1:0)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^6 · t^0 · M_0`. -/
def r1M0_1m10 (_t s : R) : R := 4096*s^8 - 4096*s^6 - 4096*s^4 + 4096*s^2

/-- `M_1(t, s)` at `(1:-1:0)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^6 · t^1 · M_1`. -/
def r1M1_1m10 (t s : R) : R := -4096*t^2*s^7 + 16384*s^7 + 4096*t^2*s^3 - 16384*s^3

/-- `M_2(t, s)` at `(1:-1:0)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^6 · t^2 · M_2`. -/
def r1M2_1m10 (t s : R) : R := -6144*t^2*s^6 - 12288*t^2*s^4 + 24576*s^6 + 6144*t^2*s^2 + 12288*s^4 - 12288*s^2

/-- `M_3(t, s)` at `(1:-1:0)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^6 · t^3 · M_3`. -/
def r1M3_1m10 (t s : R) : R := -4096*t^4*s^5 + 4096*t^4*s^3 - 12288*t^2*s^3 + 16384*s^5 + 8192*s^3

/-- `M_4(t, s)` at `(1:-1:0)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^6 · t^4 · M_4`. -/
def r1M4_1m10 (t s : R) : R := 1024*t^6*s^4 - 4096*t^4*s^4 + 2048*t^2*s^4 + 4096*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(1:-1:0)`: `ℓ_P = ℓ_(1, -1)`, `ℓ_Q = ℓ_(1, 1)`, chart
`E = 1`; `2X = (2, t^2*s^2 + t^2 - 2, t^2*s^2 - t^2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (0, 2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt, 2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)`;
the coefficient of `dt^(4-k) ds^k` is `t^6` (`= t^(2e)`, `e = 3`) times `t^k M_k`. -/
theorem r1_1m10 (t s dt ds : R) :
    NtX (2) (t^2*s^2 + t^2 - 2) (t^2*s^2 - t^2) (0) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt)
      = t ^ 6 * (t ^ 0 * r1M0_1m10 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_1m10 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_1m10 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_1m10 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_1m10 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_1m10, r1M1_1m10, r1M2_1m10, r1M3_1m10, r1M4_1m10]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(1:-1:0)` is `t^6 · U` (`t^(2e)`, `e = 3`). -/
theorem r1_1m10_denom (t s : R) : denom (2) (t^2*s^2 + t^2 - 2) (t^2*s^2 - t^2) = t ^ 6 * r1U_1m10 t s := by
  simp only [denom, prodNC_eq, r1U_1m10]
  ring

/-- `U(0, s)` at `(1:-1:0)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_1m10_unit (s : R) : r1U_1m10 0 s = 4096*s^2*(s^2 + 1) := by
  simp only [r1U_1m10]
  ring

/-- The `M_k(0, s)` at `(1:-1:0)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_1m10_lead (s : R) :
    r1M0_1m10 0 s = 4096*s^2*(s + 1)^2*(s - 1)^2*(s^2 + 1) ∧
    r1M1_1m10 0 s = 16384*s^3*(s + 1)*(s - 1)*(s^2 + 1) ∧
    r1M2_1m10 0 s = 12288*s^2*(2*s^2 - 1)*(s^2 + 1) ∧
    r1M3_1m10 0 s = 8192*s^3*(2*s^2 + 1) ∧
    r1M4_1m10 0 s = 4096*s^4 := by
  simp only [r1M0_1m10, r1M1_1m10, r1M2_1m10, r1M3_1m10, r1M4_1m10]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(1:-1:0)` are non-zero integers. -/
theorem r1_1m10_ne : r1U_1m10 (0 : ℤ) 2 ≠ 0 ∧ r1M0_1m10 (0 : ℤ) 2 ≠ 0 ∧ r1M1_1m10 (0 : ℤ) 2 ≠ 0 ∧ r1M2_1m10 (0 : ℤ) 2 ≠ 0 ∧ r1M3_1m10 (0 : ℤ) 2 ≠ 0 ∧ r1M4_1m10 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_1m10, r1M0_1m10, r1M1_1m10, r1M2_1m10, r1M3_1m10, r1M4_1m10]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(1:-1:0)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_1m10_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (2) (t^2*s^2 + t^2 - 2) (t^2*s^2 - t^2) (0) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) / denom (2) (t^2*s^2 + t^2 - 2) (t^2*s^2 - t^2)
      = t ^ 0 * (r1M0_1m10 t s / r1U_1m10 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_1m10 t s / r1U_1m10 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_1m10 t s / r1U_1m10 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_1m10 t s / r1U_1m10 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_1m10 t s / r1U_1m10 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_1m10, r1_1m10_denom, mul_div_mul_left _ _ (pow_ne_zero 6 ht)]
  ring

/-! ## The triple point `(1:0:1)`: grid line `P = (-1, -1), M = (0, -1), Q = (1, -1)`, chart `E = 1`, `e = 3` -/

/-- `U(t, s)` at `(1:0:1)`: `denom(2X) = t^6 · U`. -/
def r1U_101 (t s : R) : R := 64*t^10*s^12 - 128*t^8*s^12 - 128*t^10*s^8 - 384*t^8*s^10 + 512*t^8*s^8 + 768*t^6*s^10 + 64*t^10*s^4 + 512*t^8*s^6 - 256*t^6*s^8 - 384*t^8*s^4 - 2048*t^6*s^6 - 512*t^4*s^8 - 128*t^8*s^2 - 256*t^6*s^4 + 3584*t^4*s^6 + 768*t^6*s^2 + 3584*t^4*s^4 - 3072*t^2*s^6 - 512*t^4*s^2 - 6144*t^2*s^4 - 3072*t^2*s^2 + 4096*s^4 + 4096*s^2

/-- `M_0(t, s)` at `(1:0:1)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^6 · t^0 · M_0`. -/
def r1M0_101 (_t s : R) : R := 4096*s^8 - 4096*s^6 - 4096*s^4 + 4096*s^2

/-- `M_1(t, s)` at `(1:0:1)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^6 · t^1 · M_1`. -/
def r1M1_101 (t s : R) : R := -4096*t^2*s^7 + 16384*s^7 + 4096*t^2*s^3 - 16384*s^3

/-- `M_2(t, s)` at `(1:0:1)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^6 · t^2 · M_2`. -/
def r1M2_101 (t s : R) : R := -6144*t^2*s^6 - 12288*t^2*s^4 + 24576*s^6 + 6144*t^2*s^2 + 12288*s^4 - 12288*s^2

/-- `M_3(t, s)` at `(1:0:1)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^6 · t^3 · M_3`. -/
def r1M3_101 (t s : R) : R := -4096*t^4*s^5 + 4096*t^4*s^3 - 12288*t^2*s^3 + 16384*s^5 + 8192*s^3

/-- `M_4(t, s)` at `(1:0:1)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^6 · t^4 · M_4`. -/
def r1M4_101 (t s : R) : R := 1024*t^6*s^4 - 4096*t^4*s^4 + 2048*t^2*s^4 + 4096*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(1:0:1)`: `ℓ_P = ℓ_(-1, -1)`, `ℓ_Q = ℓ_(1, -1)`, chart
`E = 1`; `2X = (2, t^2*s^2 - t^2, -t^2*s^2 - t^2 + 2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (0, 2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt, -2*t^2*s*ds - 2*t*s^2*dt - 2*t*dt)`;
the coefficient of `dt^(4-k) ds^k` is `t^6` (`= t^(2e)`, `e = 3`) times `t^k M_k`. -/
theorem r1_101 (t s dt ds : R) :
    NtX (2) (t^2*s^2 - t^2) (-t^2*s^2 - t^2 + 2) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) (-2*t^2*s*ds - 2*t*s^2*dt - 2*t*dt)
      = t ^ 6 * (t ^ 0 * r1M0_101 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_101 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_101 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_101 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_101 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_101, r1M1_101, r1M2_101, r1M3_101, r1M4_101]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(1:0:1)` is `t^6 · U` (`t^(2e)`, `e = 3`). -/
theorem r1_101_denom (t s : R) : denom (2) (t^2*s^2 - t^2) (-t^2*s^2 - t^2 + 2) = t ^ 6 * r1U_101 t s := by
  simp only [denom, prodNC_eq, r1U_101]
  ring

/-- `U(0, s)` at `(1:0:1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_101_unit (s : R) : r1U_101 0 s = 4096*s^2*(s^2 + 1) := by
  simp only [r1U_101]
  ring

/-- The `M_k(0, s)` at `(1:0:1)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_101_lead (s : R) :
    r1M0_101 0 s = 4096*s^2*(s + 1)^2*(s - 1)^2*(s^2 + 1) ∧
    r1M1_101 0 s = 16384*s^3*(s + 1)*(s - 1)*(s^2 + 1) ∧
    r1M2_101 0 s = 12288*s^2*(2*s^2 - 1)*(s^2 + 1) ∧
    r1M3_101 0 s = 8192*s^3*(2*s^2 + 1) ∧
    r1M4_101 0 s = 4096*s^4 := by
  simp only [r1M0_101, r1M1_101, r1M2_101, r1M3_101, r1M4_101]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(1:0:1)` are non-zero integers. -/
theorem r1_101_ne : r1U_101 (0 : ℤ) 2 ≠ 0 ∧ r1M0_101 (0 : ℤ) 2 ≠ 0 ∧ r1M1_101 (0 : ℤ) 2 ≠ 0 ∧ r1M2_101 (0 : ℤ) 2 ≠ 0 ∧ r1M3_101 (0 : ℤ) 2 ≠ 0 ∧ r1M4_101 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_101, r1M0_101, r1M1_101, r1M2_101, r1M3_101, r1M4_101]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(1:0:1)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_101_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (2) (t^2*s^2 - t^2) (-t^2*s^2 - t^2 + 2) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) (-2*t^2*s*ds - 2*t*s^2*dt - 2*t*dt) / denom (2) (t^2*s^2 - t^2) (-t^2*s^2 - t^2 + 2)
      = t ^ 0 * (r1M0_101 t s / r1U_101 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_101 t s / r1U_101 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_101 t s / r1U_101 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_101 t s / r1U_101 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_101 t s / r1U_101 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_101, r1_101_denom, mul_div_mul_left _ _ (pow_ne_zero 6 ht)]
  ring

/-! ## The triple point `(1:0:-1)`: grid line `P = (-1, 1), M = (0, 1), Q = (1, 1)`, chart `E = 1`, `e = 3` -/

/-- `U(t, s)` at `(1:0:-1)`: `denom(2X) = t^6 · U`. -/
def r1U_10m1 (t s : R) : R := 64*t^10*s^12 - 128*t^8*s^12 - 128*t^10*s^8 - 384*t^8*s^10 + 512*t^8*s^8 + 768*t^6*s^10 + 64*t^10*s^4 + 512*t^8*s^6 - 256*t^6*s^8 - 384*t^8*s^4 - 2048*t^6*s^6 - 512*t^4*s^8 - 128*t^8*s^2 - 256*t^6*s^4 + 3584*t^4*s^6 + 768*t^6*s^2 + 3584*t^4*s^4 - 3072*t^2*s^6 - 512*t^4*s^2 - 6144*t^2*s^4 - 3072*t^2*s^2 + 4096*s^4 + 4096*s^2

/-- `M_0(t, s)` at `(1:0:-1)`: the coefficient of `dt^4 ds^0` in `Ñ(2X; d(2X))` is `t^6 · t^0 · M_0`. -/
def r1M0_10m1 (_t s : R) : R := 4096*s^8 - 4096*s^6 - 4096*s^4 + 4096*s^2

/-- `M_1(t, s)` at `(1:0:-1)`: the coefficient of `dt^3 ds^1` in `Ñ(2X; d(2X))` is `t^6 · t^1 · M_1`. -/
def r1M1_10m1 (t s : R) : R := -4096*t^2*s^7 + 16384*s^7 + 4096*t^2*s^3 - 16384*s^3

/-- `M_2(t, s)` at `(1:0:-1)`: the coefficient of `dt^2 ds^2` in `Ñ(2X; d(2X))` is `t^6 · t^2 · M_2`. -/
def r1M2_10m1 (t s : R) : R := -6144*t^2*s^6 - 12288*t^2*s^4 + 24576*s^6 + 6144*t^2*s^2 + 12288*s^4 - 12288*s^2

/-- `M_3(t, s)` at `(1:0:-1)`: the coefficient of `dt^1 ds^3` in `Ñ(2X; d(2X))` is `t^6 · t^3 · M_3`. -/
def r1M3_10m1 (t s : R) : R := -4096*t^4*s^5 + 4096*t^4*s^3 - 12288*t^2*s^3 + 16384*s^5 + 8192*s^3

/-- `M_4(t, s)` at `(1:0:-1)`: the coefficient of `dt^0 ds^4` in `Ñ(2X; d(2X))` is `t^6 · t^4 · M_4`. -/
def r1M4_10m1 (t s : R) : R := 1024*t^6*s^4 - 4096*t^4*s^4 + 2048*t^2*s^4 + 4096*s^4

/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `(1:0:-1)`: `ℓ_P = ℓ_(-1, 1)`, `ℓ_Q = ℓ_(1, 1)`, chart
`E = 1`; `2X = (2, t^2*s^2 - t^2, t^2*s^2 + t^2 - 2)` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = (0, 2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt, 2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt)`;
the coefficient of `dt^(4-k) ds^k` is `t^6` (`= t^(2e)`, `e = 3`) times `t^k M_k`. -/
theorem r1_10m1 (t s dt ds : R) :
    NtX (2) (t^2*s^2 - t^2) (t^2*s^2 + t^2 - 2) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt)
      = t ^ 6 * (t ^ 0 * r1M0_10m1 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_10m1 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_10m1 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_10m1 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_10m1 t s * dt ^ 0 * ds ^ 4) := by
  simp only [NtX, Nt, r1M0_10m1, r1M1_10m1, r1M2_10m1, r1M3_10m1, r1M4_10m1]
  ring

/-- The denominator of formula (2) at `2X(t, s)` over `(1:0:-1)` is `t^6 · U` (`t^(2e)`, `e = 3`). -/
theorem r1_10m1_denom (t s : R) : denom (2) (t^2*s^2 - t^2) (t^2*s^2 + t^2 - 2) = t ^ 6 * r1U_10m1 t s := by
  simp only [denom, prodNC_eq, r1U_10m1]
  ring

/-- `U(0, s)` at `(1:0:-1)`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/
theorem r1_10m1_unit (s : R) : r1U_10m1 0 s = 4096*s^2*(s^2 + 1) := by
  simp only [r1U_10m1]
  ring

/-- The `M_k(0, s)` at `(1:0:-1)`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`
(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/
theorem r1_10m1_lead (s : R) :
    r1M0_10m1 0 s = 4096*s^2*(s + 1)^2*(s - 1)^2*(s^2 + 1) ∧
    r1M1_10m1 0 s = 16384*s^3*(s + 1)*(s - 1)*(s^2 + 1) ∧
    r1M2_10m1 0 s = 12288*s^2*(2*s^2 - 1)*(s^2 + 1) ∧
    r1M3_10m1 0 s = 8192*s^3*(2*s^2 + 1) ∧
    r1M4_10m1 0 s = 4096*s^4 := by
  simp only [r1M0_10m1, r1M1_10m1, r1M2_10m1, r1M3_10m1, r1M4_10m1]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- At `s = 2`, `U(0, s)` and the five `M_k(0, s)` at `(1:0:-1)` are non-zero integers. -/
theorem r1_10m1_ne : r1U_10m1 (0 : ℤ) 2 ≠ 0 ∧ r1M0_10m1 (0 : ℤ) 2 ≠ 0 ∧ r1M1_10m1 (0 : ℤ) 2 ≠ 0 ∧ r1M2_10m1 (0 : ℤ) 2 ≠ 0 ∧ r1M3_10m1 (0 : ℤ) 2 ≠ 0 ∧ r1M4_10m1 (0 : ℤ) 2 ≠ 0 := by
  simp only [r1U_10m1, r1M0_10m1, r1M1_10m1, r1M2_10m1, r1M3_10m1, r1M4_10m1]
  norm_num

/-- `ω₄` in the chart (R1) at a node over `(1:0:-1)`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,
formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/
theorem r1_10m1_eta {K : Type*} [Field K] (t s dt ds : K) (ht : t ≠ 0) :
    NtX (2) (t^2*s^2 - t^2) (t^2*s^2 + t^2 - 2) (0) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) / denom (2) (t^2*s^2 - t^2) (t^2*s^2 + t^2 - 2)
      = t ^ 0 * (r1M0_10m1 t s / r1U_10m1 t s) * dt ^ 4 * ds ^ 0 + t ^ 1 * (r1M1_10m1 t s / r1U_10m1 t s) * dt ^ 3 * ds ^ 1 + t ^ 2 * (r1M2_10m1 t s / r1U_10m1 t s) * dt ^ 2 * ds ^ 2 + t ^ 3 * (r1M3_10m1 t s / r1U_10m1 t s) * dt ^ 1 * ds ^ 3 + t ^ 4 * (r1M4_10m1 t s / r1U_10m1 t s) * dt ^ 0 * ds ^ 4 := by
  rw [r1_10m1, r1_10m1_denom, mul_div_mul_left _ _ (pow_ne_zero 6 ht)]
  ring

end LeanRank.M3K14

#print axioms LeanRank.M3K14.r1_010
#print axioms LeanRank.M3K14.r1_010_denom
#print axioms LeanRank.M3K14.r1_010_unit
#print axioms LeanRank.M3K14.r1_010_lead
#print axioms LeanRank.M3K14.r1_010_ne
#print axioms LeanRank.M3K14.r1_010_eta
#print axioms LeanRank.M3K14.r1_001
#print axioms LeanRank.M3K14.r1_001_denom
#print axioms LeanRank.M3K14.r1_001_unit
#print axioms LeanRank.M3K14.r1_001_lead
#print axioms LeanRank.M3K14.r1_001_ne
#print axioms LeanRank.M3K14.r1_001_eta
#print axioms LeanRank.M3K14.r1_001_appendixB
#print axioms LeanRank.M3K14.r1_011
#print axioms LeanRank.M3K14.r1_011_denom
#print axioms LeanRank.M3K14.r1_011_unit
#print axioms LeanRank.M3K14.r1_011_lead
#print axioms LeanRank.M3K14.r1_011_ne
#print axioms LeanRank.M3K14.r1_011_eta
#print axioms LeanRank.M3K14.r1_01m1
#print axioms LeanRank.M3K14.r1_01m1_denom
#print axioms LeanRank.M3K14.r1_01m1_unit
#print axioms LeanRank.M3K14.r1_01m1_lead
#print axioms LeanRank.M3K14.r1_01m1_ne
#print axioms LeanRank.M3K14.r1_01m1_eta
#print axioms LeanRank.M3K14.r1_110
#print axioms LeanRank.M3K14.r1_110_denom
#print axioms LeanRank.M3K14.r1_110_unit
#print axioms LeanRank.M3K14.r1_110_lead
#print axioms LeanRank.M3K14.r1_110_ne
#print axioms LeanRank.M3K14.r1_110_eta
#print axioms LeanRank.M3K14.r1_1m10
#print axioms LeanRank.M3K14.r1_1m10_denom
#print axioms LeanRank.M3K14.r1_1m10_unit
#print axioms LeanRank.M3K14.r1_1m10_lead
#print axioms LeanRank.M3K14.r1_1m10_ne
#print axioms LeanRank.M3K14.r1_1m10_eta
#print axioms LeanRank.M3K14.r1_101
#print axioms LeanRank.M3K14.r1_101_denom
#print axioms LeanRank.M3K14.r1_101_unit
#print axioms LeanRank.M3K14.r1_101_lead
#print axioms LeanRank.M3K14.r1_101_ne
#print axioms LeanRank.M3K14.r1_101_eta
#print axioms LeanRank.M3K14.r1_10m1
#print axioms LeanRank.M3K14.r1_10m1_denom
#print axioms LeanRank.M3K14.r1_10m1_unit
#print axioms LeanRank.M3K14.r1_10m1_lead
#print axioms LeanRank.M3K14.r1_10m1_ne
#print axioms LeanRank.M3K14.r1_10m1_eta
