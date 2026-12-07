-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Assembly

/-!
# 4-descent, part 6: helpers for the generated certificate modules

Written by an AI model (LR78); not read by a person.

* `sqfree_of_bound`: `D` has no square prime factor, by a bounded check;
* `tor_one`, `tor_t0`, `tor_t2`, `tor_t3`, `tor_point`: a torsion class `τ` is realised by `0`, a point of order 2
  or a rational point, given square witnesses.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.RankZero (cls)
open LeanRank.RankZeroGen

namespace LeanRank.QF78

def sqfreeB (D : ℤ) (B : ℕ) : Bool :=
  decide (D.natAbs < B * B) && (List.range B).all fun q => decide (q < 2) || D % ((q * q : ℕ) : ℤ) != 0

theorem sqfree_of_bound {D : ℤ} (hD0 : D ≠ 0) {B : ℕ} (h : sqfreeB D B = true) :
    ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ D) := by
  intro q hq hd
  simp only [sqfreeB, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, List.mem_range,
    Bool.or_eq_true, bne_iff_ne, ne_eq] at h
  obtain ⟨hB, hall⟩ := h
  have hd' : q * q ∣ D.natAbs := by
    have : ((q * q : ℕ) : ℤ) ∣ D := by push_cast; exact hd
    exact Int.natCast_dvd.mp this
  have hle : q * q ≤ D.natAbs := Nat.le_of_dvd (Int.natAbs_pos.mpr hD0) hd'
  have hqB : q < B := by
    by_contra hc
    push_neg at hc
    have : B * B ≤ q * q := Nat.mul_le_mul hc hc
    omega
  rcases hall q hqB with h1 | h1
  · exact absurd hq.two_le (by omega)
  · exact h1 (Int.emod_eq_zero_of_dvd (by push_cast; exact hd))

/-- `NoPt` moves along the translation `x ↦ x − e₂` (the class `(d₁, d₂)` becomes `(d₂, d₁)`). -/
theorem noPt_shift_a {e₂ e₃ d₁ d₂ : ℤ} (h : NoPt (-e₂) (e₃ - e₂) d₂ d₁) : NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  exact h (x - e₂) v u w (by linear_combination hv) (by push_cast; linear_combination hu)
    (by push_cast; linear_combination hw)

/-- `NoPt` moves along the translation `x ↦ x − e₃` (the class `(d₁, d₂)` becomes `(a, d₁)` with `a·d₁ = d₂·t²`). -/
theorem noPt_shift_b {e₂ e₃ d₁ d₂ a t : ℤ} (hd₁ : d₁ ≠ 0) (ht : t ≠ 0) (hat : a * d₁ = d₂ * t ^ 2)
    (h : NoPt (-e₃) (e₂ - e₃) a d₁) : NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  have q1 : (d₁ : ℚ) ≠ 0 := by exact_mod_cast hd₁
  have qt : (t : ℚ) ≠ 0 := by exact_mod_cast ht
  have hat' : (a : ℚ) * d₁ = d₂ * t ^ 2 := by exact_mod_cast hat
  -- x − e₃ = a (d₁ w / t)², x = d₁ u², x − e₂ = a d₁ (v / t)²
  refine h (x - e₃) (d₁ * w / t) u (v / t) ?_ (by push_cast; linear_combination hu) ?_
  · rw [div_pow, mul_pow]
    field_simp
    linear_combination (t : ℚ) ^ 2 * hw - (d₁ : ℚ) * w ^ 2 * hat'
  · push_cast
    rw [div_pow]
    field_simp
    linear_combination (t : ℚ) ^ 2 * hv - v ^ 2 * hat'

section Tor

variable {e₂ e₃ : ℤ} [(curve e₂ e₃).IsElliptic]

theorem tor_one : trip (1, 1) ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := mem_range_one

theorem tor_point (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) {x y : ℚ}
    (hy : y ^ 2 = x * (x - e₂) * (x - e₃)) (hx0 : x ≠ 0) (hx2 : x - e₂ ≠ 0) (hx3 : x - e₃ ≠ 0)
    {τ : ℤ × ℤ} (hτ1 : τ.1 ≠ 0) (hτ2 : τ.2 ≠ 0) {w₁ w₂ w₃ : ℚ} (e1 : x * τ.1 = w₁ ^ 2)
    (e2 : (x - e₂) * τ.2 = w₂ ^ 2) (e3 : (x - e₃) * (τ.1 * τ.2) = w₃ ^ 2) :
    trip τ ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  rw [trip_eq_cls hτ1 hτ2 hx0 hx2 hx3 e1 e2 e3]
  exact mem_range_point h2 h3 h23 hy (mul_ne_zero (mul_ne_zero hx0 hx2) hx3)

theorem tor_t0 (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) {τ : ℤ × ℤ} (hτ1 : τ.1 ≠ 0) (hτ2 : τ.2 ≠ 0)
    {w₁ w₂ w₃ : ℚ} (e1 : (e₂ : ℚ) * e₃ * τ.1 = w₁ ^ 2) (e2 : -(e₂ : ℚ) * τ.2 = w₂ ^ 2)
    (e3 : -(e₃ : ℚ) * (τ.1 * τ.2) = w₃ ^ 2) : trip τ ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  have a2 : (e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a3 : (e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  rw [trip_eq_cls hτ1 hτ2 (mul_ne_zero a2 a3) (neg_ne_zero.mpr a2) (neg_ne_zero.mpr a3) e1 e2 e3]
  exact mem_range_t0 h2 h3 h23

theorem tor_t2 (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) {τ : ℤ × ℤ} (hτ1 : τ.1 ≠ 0) (hτ2 : τ.2 ≠ 0)
    {w₁ w₂ w₃ : ℚ} (e1 : (e₂ : ℚ) * τ.1 = w₁ ^ 2) (e2 : (e₂ : ℚ) * (e₂ - e₃) * τ.2 = w₂ ^ 2)
    (e3 : ((e₂ : ℚ) - e₃) * (τ.1 * τ.2) = w₃ ^ 2) : trip τ ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  have a2 : (e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a23 : (e₂ : ℚ) - e₃ ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast h23)
  rw [trip_eq_cls hτ1 hτ2 a2 (mul_ne_zero a2 a23) a23 e1 e2 e3]
  exact mem_range_t2 h2 h3 h23

theorem tor_t3 (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) {τ : ℤ × ℤ} (hτ1 : τ.1 ≠ 0) (hτ2 : τ.2 ≠ 0)
    {w₁ w₂ w₃ : ℚ} (e1 : (e₃ : ℚ) * τ.1 = w₁ ^ 2) (e2 : ((e₃ : ℚ) - e₂) * τ.2 = w₂ ^ 2)
    (e3 : (e₃ : ℚ) * (e₃ - e₂) * (τ.1 * τ.2) = w₃ ^ 2) : trip τ ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  have a3 : (e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  have a32 : (e₃ : ℚ) - e₂ ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast h23.symm)
  rw [trip_eq_cls hτ1 hτ2 a3 a32 (mul_ne_zero a3 a32) e1 e2 e3]
  exact mem_range_t3 h2 h3 h23

end Tor

end LeanRank.QF78

#print axioms LeanRank.QF78.sqfree_of_bound
#print axioms LeanRank.QF78.tor_point
