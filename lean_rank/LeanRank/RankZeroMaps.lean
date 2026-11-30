import LeanRank.RankZeroGenCurve
import LeanRank.E1RankGlue

/-!
# Finiteness of `E(ℚ)` along explicit maps of points

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proofs of
`NoMSS991Final.lean` and `NoMSS719.lean`, on which the census counts (991,263), (627,364), (719,161) and (440,279)
as closed (`docs/DECISIONS.md`).

`Wg A₂ A₄ A₆ : y² = x³ + A₂x² + A₄x + A₆`; the translation `shift` (to `Wc a b`) and the change of
variable `scale` (`(X, Y) ↦ (X/4, Y/8)`, to `curve e₂ e₃`) are injective maps of points (no group law);
`finite_of_isog`: along the 2-isogeny `φ : Wc a b → Wc (−2a) (a² − 4b)` of `E1RankGlue`, finiteness of
the target gives finiteness of the source (`ψ(φ(R)) = 2R`, Mordell–Weil); `finite_of_finrank`,
`finrank_eq_zero_of_finite`.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen
open MagicSquareOfSquares.E1Rank (Wc Good phi psi psi_phi Wc_eq some_eq)

namespace LeanRank.RankZeroMaps


/-- `y² = x³ + A₂x² + A₄x + A₆`. -/
def Wg (A₂ A₄ A₆ : ℚ) : Affine ℚ := ⟨0, A₂, 0, A₄, A₆⟩

@[simp] lemma Wg_a₁ {A₂ A₄ A₆ : ℚ} : (Wg A₂ A₄ A₆).a₁ = 0 := rfl
@[simp] lemma Wg_a₂ {A₂ A₄ A₆ : ℚ} : (Wg A₂ A₄ A₆).a₂ = A₂ := rfl
@[simp] lemma Wg_a₃ {A₂ A₄ A₆ : ℚ} : (Wg A₂ A₄ A₆).a₃ = 0 := rfl
@[simp] lemma Wg_a₄ {A₂ A₄ A₆ : ℚ} : (Wg A₂ A₄ A₆).a₄ = A₄ := rfl
@[simp] lemma Wg_a₆ {A₂ A₄ A₆ : ℚ} : (Wg A₂ A₄ A₆).a₆ = A₆ := rfl

lemma Wg_eq {A₂ A₄ A₆ x y : ℚ} :
    (Wg A₂ A₄ A₆).Equation x y ↔ y ^ 2 = x ^ 3 + A₂ * x ^ 2 + A₄ * x + A₆ := by
  rw [Affine.equation_iff]
  simp only [Wg_a₁, Wg_a₂, Wg_a₃, Wg_a₄, Wg_a₆]
  constructor <;> intro h <;> linear_combination h

/-- The translation `x ↦ x − r` from `Wg A₂ A₄ A₆` to `Wc a b`, when `r` is a root and the cubic
in `x − r` is `x(x² + ax + b)`. -/
noncomputable def shift {A₂ A₄ A₆ a b r : ℚ} (G : Good a b)
    (hE : ∀ x : ℚ, x ^ 3 + A₂ * x ^ 2 + A₄ * x + A₆ = (x - r) * ((x - r) ^ 2 + a * (x - r) + b)) :
    (Wg A₂ A₄ A₆).Point → (Wc a b).Point
  | .zero => 0
  | .some x y h => .some (x - r) y (G.ns ((Wg_eq.mp h.1).trans (hE x)))

theorem shift_injective {A₂ A₄ A₆ a b r : ℚ} (G : Good a b)
    (hE : ∀ x : ℚ, x ^ 3 + A₂ * x ^ 2 + A₄ * x + A₆ = (x - r) * ((x - r) ^ 2 + a * (x - r) + b)) :
    Function.Injective (shift G hE) := by
  rintro (_ | ⟨x, y, h⟩) (_ | ⟨x', y', h'⟩) hxy
  · rfl
  · simp only [shift] at hxy
    exact absurd hxy.symm (Point.some_ne_zero _)
  · simp only [shift] at hxy
    exact absurd hxy (Point.some_ne_zero _)
  · simp only [shift, Point.some.injEq] at hxy
    exact some_eq (by linarith [hxy.1]) hxy.2

theorem curve_ns {e₂ e₃ : ℤ} (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) {x y : ℚ}
    (h : y ^ 2 = x * (x - e₂) * (x - e₃)) : (curve e₂ e₃).Nonsingular x y := by
  have hΔ : (curve e₂ e₃).Δ ≠ 0 := by
    rw [curve_Δ]
    have a2 : (e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
    have a3 : (e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
    have a23 : (e₂ : ℚ) - e₃ ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast h23)
    exact mul_ne_zero (by norm_num) (pow_ne_zero 2 (mul_ne_zero (mul_ne_zero a2 a3) a23))
  exact (equation_iff_nonsingular_of_Δ_ne_zero hΔ).mp ((LeanRank.RankZeroGen.equation_iff' x y).mpr h)

/-- The change of variable `(X, Y) ↦ (X/4, Y/8)` from `Wc a b` to `curve e₂ e₃`, when
`X(X² + aX + b) = X(X − 4e₂)(X − 4e₃)`. -/
noncomputable def scale {a b : ℚ} {e₂ e₃ : ℤ} (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃)
    (hE : ∀ X : ℚ, X * (X ^ 2 + a * X + b) = X * (X - 4 * e₂) * (X - 4 * e₃)) :
    (Wc a b).Point → (curve e₂ e₃).Point
  | .zero => 0
  | .some X Y h => .some (X / 4) (Y / 8) (curve_ns h2 h3 h23 (by
      have h1 := (Wc_eq.mp h.1).trans (hE X)
      linear_combination h1 / 64))

theorem scale_injective {a b : ℚ} {e₂ e₃ : ℤ} (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃)
    (hE : ∀ X : ℚ, X * (X ^ 2 + a * X + b) = X * (X - 4 * e₂) * (X - 4 * e₃)) :
    Function.Injective (scale h2 h3 h23 hE) := by
  rintro (_ | ⟨x, y, h⟩) (_ | ⟨x', y', h'⟩) hxy
  · rfl
  · simp only [scale] at hxy
    exact absurd hxy.symm (Point.some_ne_zero _)
  · simp only [scale] at hxy
    exact absurd hxy (Point.some_ne_zero _)
  · simp only [scale, Point.some.injEq] at hxy
    exact some_eq (by linarith [hxy.1]) (by linarith [hxy.2])

theorem isOfFinAddOrder_of_nsmul_eq {G : Type*} [AddCommGroup G] {R : G} {i j : ℕ} (hij : i ≠ j)
    (h : i • R = j • R) : IsOfFinAddOrder R := by
  rcases Nat.lt_or_gt_of_ne hij with h1 | h1
  · refine isOfFinAddOrder_iff_nsmul_eq_zero.mpr ⟨j - i, by omega, ?_⟩
    have e : (j - i) • R + i • R = i • R := by rw [← add_nsmul, Nat.sub_add_cancel h1.le, h]
    rw [eq_sub_of_add_eq e, sub_self]
  · refine isOfFinAddOrder_iff_nsmul_eq_zero.mpr ⟨i - j, by omega, ?_⟩
    have e : (i - j) • R + j • R = j • R := by rw [← add_nsmul, Nat.sub_add_cancel h1.le, h]
    rw [eq_sub_of_add_eq e, sub_self]

theorem Wc_isElliptic {a b : ℚ} (G : Good a b) : (Wc a b).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero, MagicSquareOfSquares.E1Rank.Wc_Δ]
  exact mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ G.hb)) G.hd

/-- **Finiteness along the 2-isogeny `φ : W → W'`**: `ψ(φ(R)) = 2R` and `W'(ℚ)` finite make every
point of `W(ℚ)` of finite order, and `W(ℚ)` is finitely generated (Mordell–Weil, Stoll). -/
theorem finite_of_isog {a b : ℚ} (G : Good a b) (hfin : Finite (Wc (-2 * a) (a ^ 2 - 4 * b)).Point) :
    Finite (Wc a b).Point := by
  classical
  have := hfin
  have := Wc_isElliptic G
  have : IsAddFG (Wc a b).Point := fg_point_of_numberField
  apply AddCommGroup.finite_of_fg_isAddTorsion
  intro R
  have hmem : ∀ n : ℕ, (2 * n) • R ∈ Set.range (psi G) := fun n =>
    ⟨phi G (n • R), by rw [psi_phi, two_mul, add_nsmul]⟩
  obtain ⟨i, j, hij, heq⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun n : ℕ => (⟨(2 * n) • R, hmem n⟩ : Set.range (psi G)))
  have h2 : (2 * i) • R = (2 * j) • R := congrArg Subtype.val heq
  exact isOfFinAddOrder_of_nsmul_eq (by omega) h2

theorem finite_of_finrank {e₂ e₃ : ℤ} (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃)
    (h : Module.finrank ℤ (curve e₂ e₃).Point = 0) : Finite (curve e₂ e₃).Point := by
  have := isElliptic h2 h3 h23
  have : IsAddFG (curve e₂ e₃).Point := fg_point_of_numberField
  have ht : Module.IsTorsion ℤ (curve e₂ e₃).Point := Module.finrank_eq_zero_iff_isTorsion.mp h
  apply AddCommGroup.finite_of_fg_isAddTorsion
  intro P
  obtain ⟨a, ha⟩ := @ht P
  exact isOfFinAddOrder_iff_zsmul_eq_zero.mpr
    ⟨a, nonZeroDivisors.coe_ne_zero a, by rwa [Submonoid.smul_def] at ha⟩

theorem finrank_eq_zero_of_finite {W : Affine ℚ} (h : Finite W.Point) :
    Module.finrank ℤ W.Point = 0 := by
  have := h
  have : Module.Finite ℤ W.Point := Module.Finite.of_finite
  apply Module.finrank_eq_zero_iff_isTorsion.mpr
  intro P
  obtain ⟨n, hn, hP⟩ := isOfFinAddOrder_iff_nsmul_eq_zero.mp (isOfFinAddOrder_of_finite P)
  refine ⟨⟨(n : ℤ), mem_nonZeroDivisors_of_ne_zero (by exact_mod_cast hn.ne')⟩, ?_⟩
  rw [Submonoid.smul_def]
  simpa only [natCast_zsmul] using hP

end LeanRank.RankZeroMaps

#print axioms LeanRank.RankZeroMaps.shift_injective
#print axioms LeanRank.RankZeroMaps.scale_injective
#print axioms LeanRank.RankZeroMaps.finite_of_isog
#print axioms LeanRank.RankZeroMaps.finite_of_finrank
#print axioms LeanRank.RankZeroMaps.finrank_eq_zero_of_finite
