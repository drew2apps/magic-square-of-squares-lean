import LeanRank.SecondDescent195
import LeanRank.RankZero719
import MagicSquareOfSquares.CensusLocalStep5At719

/-!
# The second descent at `719 : 161`: steps 5, 6, 8, 9 of `SECOND_DESCENT_CHAIN.md` for both cases of NR-1

Written by an AI model (k5, run 17), not read by a person. Part of the proof of
`NoMSS719.lean`, on which the census counts `(719,161)` and `(440,279)` as closed since run 17 (`docs/DECISIONS.md`); separate Lean review R17M (run 17): holds (`reviews/review_r17m.md`).

The route is X9's (`x9_plain_descent_routes/LEANABLE_ROUTES.md`), with round 14's case split NR-1
(`nine_ratios_routes/NR_LEMMA.md`, parts (1), (2)): by `CensusLocalStep5At719.class5_719_161` a solution
`t = u/v` has `322·v⁴·Q0(−iu/v)` (case `t = 0`, `Q0 = q₊L3L5`) or `322·v⁴·Q∞(−iu/v)` (case `t = ∞`,
`Q∞ = q₊L2L5`) a Gaussian square.

* §1, generic, for `Wg A₂ A₄ A₆ : y² = x³ + A₂x² + A₄x + A₆` over `ℚ` (K1's `RankZeroMaps.Wg`): the curve over
  `K = ℚ(i)` (`WK`), conjugation `σ` on its points (a group homomorphism, `σ ∘ σ = id`), **step 6**
  (`fixed`: a point fixed by `σ` is rational), and **`sigma_cases`**: if `E(ℚ) = {O, (e, 0)}`, a point `P = (x, y)`
  of `E(K)` with `x ≠ e` has `σx = x` (case `P + σP = O`) or `σx·(e − x)² = y² − (A₂ + e + x)(e − x)²`
  (case `P + σP = (e, 0)`, Mathlib's addition law).
* §2, generic: `nsmul_red_eq_zero` (`#Ẽ(𝔽_p)·P = 0` for `P ∈ E(ℚ)` when `E(ℚ)` is finite and `p` is an odd prime
  of good reduction; M. Stoll's reduction map, injective on torsion), `pts_of_two` (if `2P = 0` for all `P` and
  the cubic has one rational root `e`, then the affine rational points are `(e, 0)` only).
* §3 case `t = 0`: `E0 = Wg 53384610552 … = RankZero719.Einv719` (K1: finite); reductions modulo `3` (4 points) and
  `19` (22 points) give `2P = 0` (`two_E0`), so **`E0(ℚ) = {O, (−24004712312, 0)}`** (`pts0`). **`core_zero`**:
  integers `u, v, a, b`, `v ≠ 0`, with `(a + ib)² = 322·v⁴·Q0(−iu/v)` have `u = 0`. The point is
  `x = −29379898240·v/(v + iu)`, `y = 29379898240·i·(a + ib)/(v + iu)²` on `E0` (the model of
  `G1.quartic_root_weierstrass` for `Y² = −322·Q0(s)` at the root `s = 1`, `Y = i(a + ib)/v²`); `σP = −P` gives
  `uv = 0`; `σP = T − P` gives `−4361617989184891438080·v² = 3814284399763576273920·u²`, so `v = 0`.
* §4 case `t = ∞`: the same for `Ei = RankZero719.Einf719` (`Y² = 322·Q∞(s)`), `T = (5375185928, 0)`, the point
  `x = 29379898240·v/(v + iu)`, `y = −29379898240·(a + ib)/(v + iu)²`: **`core_inf`**, `u = 0`.
* `zero_of_VQ0`, `zero_of_VQinf`: the same from `GSqP 322 (VQ0 u v)`, `GSqP 322 (VQinf u v)`.

The `linear_combination` coefficients were generated and checked with sympy (a script of build agent K5, not in the repository). No `sorry`, no
`native_decide`; `decide +kernel` only for the reductions modulo `3` and `19`.
-/

open WeierstrassCurve WeierstrassCurve.Affine IsDedekindDomain IsDedekindDomain.HeightOneSpectrum
open LeanRank.RankZero (intPrime intPrime_asIdeal residueZModAlgEquiv)
open LeanRank.SecondDescent195 (K ι ι_mul_ι star_ι int_eq_zero_of real_of_star)
open LeanRank.RankZeroMaps (Wg Wg_eq)

namespace LeanRank.SecondDescent719

/-! ### 1. Conjugation on `Wg A₂ A₄ A₆` over `K`, generic -/

section generic

variable (A₂ A₄ A₆ : ℚ)

/-- `Wg A₂ A₄ A₆` over `K`. -/
abbrev WK : Affine K := WeierstrassCurve.Affine.baseChange (Wg A₂ A₄ A₆) K

/-- Complex conjugation on the points over `K`: Mathlib's `Point.map` for `star`. -/
noncomputable def σ : (WK A₂ A₄ A₆).Point →+ (WK A₂ A₄ A₆).Point :=
  Point.map (W' := Wg A₂ A₄ A₆) (QuadraticAlgebra.starAlgEquiv : K ≃ₐ[ℚ] K).toAlgHom

/-- Coordinates of a point (`none` for `O`). -/
def keyK : (WK A₂ A₄ A₆).Point → Option (K × K)
  | .zero => none
  | .some x y _ => some (x, y)

variable {A₂ A₄ A₆}

theorem WK_a₁ : (WK A₂ A₄ A₆).a₁ = 0 := by
  show algebraMap ℚ K (Wg A₂ A₄ A₆).a₁ = 0
  rw [LeanRank.RankZeroMaps.Wg_a₁, map_zero]

theorem WK_a₃ : (WK A₂ A₄ A₆).a₃ = 0 := by
  show algebraMap ℚ K (Wg A₂ A₄ A₆).a₃ = 0
  rw [LeanRank.RankZeroMaps.Wg_a₃, map_zero]

theorem WK_a₂ : (WK A₂ A₄ A₆).a₂ = algebraMap ℚ K A₂ := rfl

theorem WK_a₄ : (WK A₂ A₄ A₆).a₄ = algebraMap ℚ K A₄ := rfl

theorem WK_a₆ : (WK A₂ A₄ A₆).a₆ = algebraMap ℚ K A₆ := rfl

theorem WK_equation {x y : K} :
    (WK A₂ A₄ A₆).Equation x y ↔
      y ^ 2 = x ^ 3 + algebraMap ℚ K A₂ * x ^ 2 + algebraMap ℚ K A₄ * x + algebraMap ℚ K A₆ := by
  rw [Affine.equation_iff, WK_a₁, WK_a₂, WK_a₃, WK_a₄, WK_a₆]
  constructor <;> intro h <;> linear_combination h

theorem WK_negY (x y : K) : (WK A₂ A₄ A₆).negY x y = -y := by
  simp only [WeierstrassCurve.Affine.negY, WK_a₁, WK_a₃]
  ring

theorem WK_addX (x₁ x₂ ℓ : K) :
    (WK A₂ A₄ A₆).addX x₁ x₂ ℓ = ℓ ^ 2 - algebraMap ℚ K A₂ - x₁ - x₂ := by
  simp only [WeierstrassCurve.Affine.addX, WK_a₁, WK_a₂]
  ring

theorem keyK_injective : Function.Injective (keyK A₂ A₄ A₆) := by
  intro P Q h
  rcases P with _ | ⟨x, y, _⟩ <;> rcases Q with _ | ⟨x', y', _⟩
  · rfl
  · simp [keyK] at h
  · simp [keyK] at h
  · simp only [keyK, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    rfl

theorem σ_some {x y : K} (h : (WK A₂ A₄ A₆).Nonsingular x y) :
    ∃ h' : (WK A₂ A₄ A₆).Nonsingular (star x) (star y),
      σ A₂ A₄ A₆ (.some x y h) = .some (star x) (star y) h' :=
  ⟨_, rfl⟩

theorem keyK_σ {x y : K} (h : (WK A₂ A₄ A₆).Nonsingular x y) :
    keyK A₂ A₄ A₆ (σ A₂ A₄ A₆ (.some x y h)) = some (star x, star y) :=
  rfl

theorem keyK_neg {x y : K} (h : (WK A₂ A₄ A₆).Nonsingular x y) :
    keyK A₂ A₄ A₆ (-(.some x y h)) = some (x, -y) := by
  show some (x, (WK A₂ A₄ A₆).negY x y) = some (x, -y)
  rw [WK_negY]

theorem σ_σ (Q : (WK A₂ A₄ A₆).Point) : σ A₂ A₄ A₆ (σ A₂ A₄ A₆ Q) = Q := by
  rcases Q with _ | ⟨x, y, h⟩
  · rfl
  · obtain ⟨h', e1⟩ := σ_some h
    obtain ⟨h'', e2⟩ := σ_some h'
    apply keyK_injective
    rw [e1, e2]
    show some (star (star x), star (star y)) = some (x, y)
    rw [star_star, star_star]

/-- **Step 6**: a point of `E(K)` fixed by conjugation is rational; with `E(ℚ) = {O, (e, 0)}`
(`hpts`, for the affine points), it is `O` or `(e, 0)`. -/
theorem fixed {e : ℚ} (hpts : ∀ x y : ℚ, (Wg A₂ A₄ A₆).Equation x y → x = e ∧ y = 0)
    {R : (WK A₂ A₄ A₆).Point} (hR : σ A₂ A₄ A₆ R = R) :
    R = 0 ∨ ∃ (x y : K) (h : (WK A₂ A₄ A₆).Nonsingular x y), R = .some x y h ∧
      x = algebraMap ℚ K e ∧ y = 0 := by
  rcases R with _ | ⟨x, y, h⟩
  · left; rfl
  · right
    have hk := congrArg (keyK A₂ A₄ A₆) hR
    rw [keyK_σ] at hk
    simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
    obtain ⟨hx, hy⟩ := hk
    have hx' := real_of_star hx
    have hy' := real_of_star hy
    have hE : (Wg A₂ A₄ A₆).Equation x.re y.re := by
      have h1 := h.1
      rw [hx', hy'] at h1
      exact ((Wg A₂ A₄ A₆).map_equation (algebraMap ℚ K).injective x.re y.re).mp h1
    obtain ⟨h1, h2⟩ := hpts x.re y.re hE
    refine ⟨x, y, h, rfl, ?_, ?_⟩
    · rw [hx', h1]
    · rw [hy', h2, map_zero]

/-- The step of the case `P + σP = (e, 0)`: `σP = (e, 0) + (−P)` and Mathlib's addition law give the
abscissa of `σP`, with `y` eliminated through the slope. -/
theorem case_T {x y e : K} {he : (WK A₂ A₄ A₆).Nonsingular e 0}
    {hns : (WK A₂ A₄ A₆).Nonsingular x y} (hx : e ≠ x)
    (h : σ A₂ A₄ A₆ (.some x y hns) = .some e 0 he + -(.some x y hns)) :
    star x * (e - x) ^ 2 = y ^ 2 + (-algebraMap ℚ K A₂ - e - x) * (e - x) ^ 2 := by
  rw [Point.neg_some, Point.add_of_X_ne hx] at h
  have hk := congrArg (keyK A₂ A₄ A₆) h
  rw [keyK_σ] at hk
  simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
  obtain ⟨hk1, -⟩ := hk
  have hℓ : (WK A₂ A₄ A₆).slope e x 0 ((WK A₂ A₄ A₆).negY x y) * (e - x) = y := by
    rw [slope_of_X_ne hx, div_mul_cancel₀ _ (sub_ne_zero.mpr hx), WK_negY]
    ring
  rw [WK_addX] at hk1
  generalize (WK A₂ A₄ A₆).slope e x 0 ((WK A₂ A₄ A₆).negY x y) = ℓ at hk1 hℓ
  linear_combination (e - x) ^ 2 * hk1 + (ℓ * (e - x) + y) * hℓ

/-- **Steps 6 and 8, generic.** If `E(ℚ) = {O, (e, 0)}`, a point `(x, y)` of `E(K)` with `x ≠ e` has
`σx = x` (when `P + σP = O`) or `σx·(e − x)² = y² + (−A₂ − e − x)(e − x)²` (when `P + σP = (e, 0)`). -/
theorem sigma_cases {e : ℚ} (hpts : ∀ x y : ℚ, (Wg A₂ A₄ A₆).Equation x y → x = e ∧ y = 0)
    {x y : K} (hns : (WK A₂ A₄ A₆).Nonsingular x y) (hxe : algebraMap ℚ K e ≠ x) :
    star x = x ∨
      star x * (algebraMap ℚ K e - x) ^ 2 =
        y ^ 2 + (-algebraMap ℚ K A₂ - algebraMap ℚ K e - x) * (algebraMap ℚ K e - x) ^ 2 := by
  obtain ⟨P, hP⟩ : ∃ P : (WK A₂ A₄ A₆).Point, P = .some x y hns := ⟨_, rfl⟩
  have hR : σ A₂ A₄ A₆ (P + σ A₂ A₄ A₆ P) = P + σ A₂ A₄ A₆ P := by
    rw [map_add, σ_σ, add_comm]
  rcases fixed hpts hR with h0 | ⟨e', y0, he, hRe, he', hy0⟩
  · left
    have hneg : σ A₂ A₄ A₆ P = -P := by
      rw [eq_neg_iff_add_eq_zero, add_comm]
      exact h0
    have hk := congrArg (keyK A₂ A₄ A₆) hneg
    rw [hP, keyK_σ, keyK_neg] at hk
    simp only [Option.some.injEq, Prod.mk.injEq] at hk
    exact hk.1
  · right
    subst hy0 he'
    have hσP : σ A₂ A₄ A₆ P = .some (algebraMap ℚ K e) 0 he + -P := by
      rw [← sub_eq_add_neg, ← hRe]
      abel
    rw [hP] at hσP
    exact case_T hxe hσP

end generic

/-! ### 2. The rational points, generic -/

/-- With `E(ℚ)` finite, reduction at an odd prime `p` of good reduction is injective on `E(ℚ)`, so
`#Ẽ(𝔽_p)·P = 0`. -/
theorem nsmul_red_eq_zero {W₀ : WeierstrassCurve ℤ} {E : Affine ℚ} (hE : W₀.map (algebraMap ℤ ℚ) = E)
    [E.IsElliptic] (p : ℕ) [Fact p.Prime] [(redCurve (intPrime p) W₀).IsElliptic]
    (hram : ¬ ((p : ℤ) ^ (p - 1) ∣ (p : ℤ))) (hfin : Finite E.Point) (P : E.Point) :
    Nat.card (redCurve (intPrime p) W₀).Point • P = 0 := by
  have := hfin
  have h0 : red (intPrime p) hE (Nat.card (redCurve (intPrime p) W₀).Point • P) = 0 := by
    rw [← coe_redHom, map_nsmul]
    exact card_nsmul_eq_zero'
  exact eq_zero_of_isOfFinAddOrder_of_red_eq_zero (intPrime p) hE (p := p) Fact.out
    (Ideal.mem_span_singleton_self _)
    (by rw [intPrime_asIdeal, Ideal.span_singleton_pow, Ideal.mem_span_singleton]; exact hram)
    (isOfFinAddOrder_of_finite _) h0

/-- If every rational point has order dividing `2` and the cubic has the single rational root `e`
(the quadratic factor has negative discriminant), the affine rational points are `(e, 0)` only. -/
theorem pts_of_two {A₂ A₄ A₆ e a' b' : ℚ} [(Wg A₂ A₄ A₆).IsElliptic]
    (hcub : ∀ x : ℚ, x ^ 3 + A₂ * x ^ 2 + A₄ * x + A₆ = (x - e) * ((x - e) ^ 2 + a' * (x - e) + b'))
    (hdisc : a' ^ 2 - 4 * b' < 0) (h2 : ∀ P : (Wg A₂ A₄ A₆).Point, 2 • P = 0) :
    ∀ x y : ℚ, (Wg A₂ A₄ A₆).Equation x y → x = e ∧ y = 0 := by
  intro x y hxy
  have hns : (Wg A₂ A₄ A₆).Nonsingular x y := (Wg A₂ A₄ A₆).equation_iff_nonsingular.mp hxy
  have hP := h2 (.some x y hns)
  rw [two_nsmul, ← eq_neg_iff_add_eq_zero, Point.neg_some] at hP
  have hy0 : y = (Wg A₂ A₄ A₆).negY x y := (Point.some.inj hP).2
  have hneg : (Wg A₂ A₄ A₆).negY x y = -y := by
    simp only [WeierstrassCurve.Affine.negY, LeanRank.RankZeroMaps.Wg_a₁,
      LeanRank.RankZeroMaps.Wg_a₃]
    ring
  have hy : y = 0 := by linarith
  have hc := Wg_eq.mp hxy
  rw [hy, hcub x] at hc
  have hq : 0 < (x - e) ^ 2 + a' * (x - e) + b' := by nlinarith [sq_nonneg (2 * (x - e) + a')]
  have h3 : (x - e) * ((x - e) ^ 2 + a' * (x - e) + b') = 0 := by
    rw [← hc]
    ring
  have hx := (mul_eq_zero.mp h3).resolve_right hq.ne'
  exact ⟨by linarith, hy⟩

/-! ### 3. Case `t = 0`: `E0 = Einv719`, the curve of `Y² = −322·Q0(s)` -/

/-- `E0 : y² = x³ + 53384610552x² + 5224796409777646535680x + 108490267198978559124570175897600`. -/
abbrev E0 : Affine ℚ :=
  Wg 53384610552 5224796409777646535680 108490267198978559124570175897600

theorem E0_eq : E0 = LeanRank.RankZero719.Einv719 := rfl

/-- The integral model of `E0`. -/
def W0 : WeierstrassCurve ℤ :=
  ⟨0, 53384610552, 0, 5224796409777646535680, 108490267198978559124570175897600⟩

theorem map_W0 : W0.map (algebraMap ℤ ℚ) = E0 := by
  ext <;> norm_num [W0, E0, Wg]

theorem Δ_W0 : W0.Δ = -5309536961359552419947412559847609377465987681427469040319306137600 := by
  norm_num [W0, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄, WeierstrassCurve.b₆,
    WeierstrassCurve.b₈]

instance : E0.IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero, ← map_W0, map_Δ, Δ_W0]
  norm_num

instance : (WK 53384610552 5224796409777646535680 108490267198978559124570175897600).IsElliptic :=
  inferInstanceAs ((E0.map (algebraMap ℚ K)).IsElliptic)

instance fact19 : Fact (Nat.Prime 19) := ⟨by norm_num⟩

instance : (redCurve (intPrime 3) W0).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W0.map (algebraMap ℤ (ℤ ⧸ (intPrime 3).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W0]
  norm_num

instance : (redCurve (intPrime 19) W0).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W0.map (algebraMap ℤ (ℤ ⧸ (intPrime 19).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W0]
  norm_num

/-- `E0` modulo `3`: `y² = x³ + x + 1`. -/
def E0p3 : WeierstrassCurve (ZMod 3) := ⟨0, 0, 0, 1, 1⟩

/-- `E0` modulo `19`: `y² = x³ + 16x² + 11x + 11`. -/
def E0p19 : WeierstrassCurve (ZMod 19) := ⟨0, 16, 0, 11, 11⟩

theorem base_E0p3 : ((W0.toAffine ⁄ (ZMod 3) : WeierstrassCurve _)).toAffine = E0p3.toAffine := by
  ext <;> decide +kernel

theorem base_E0p19 : ((W0.toAffine ⁄ (ZMod 19) : WeierstrassCurve _)).toAffine = E0p19.toAffine := by
  ext <;> decide +kernel

theorem card_E0p3 : Fintype.card E0p3.toAffine.Point = 4 := by decide +kernel

theorem card_E0p19 : Fintype.card E0p19.toAffine.Point = 22 := by decide +kernel

theorem natCard_E0p3 : Nat.card (redCurve (intPrime 3) W0).Point = 4 := by
  have e : (redCurve (intPrime 3) W0).Point ≃+ E0p3.toAffine.Point :=
    (Point.mapEquiv (W' := W0.toAffine) (residueZModAlgEquiv 3)).trans (Point.congr base_E0p3)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, card_E0p3]

theorem natCard_E0p19 : Nat.card (redCurve (intPrime 19) W0).Point = 22 := by
  have e : (redCurve (intPrime 19) W0).Point ≃+ E0p19.toAffine.Point :=
    (Point.mapEquiv (W' := W0.toAffine) (residueZModAlgEquiv 19)).trans (Point.congr base_E0p19)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, card_E0p19]

theorem E0_finite : Finite E0.Point := LeanRank.RankZero719.Einv719_finite

/-- **Every point of `E0(ℚ)` has order dividing `2`** (`4P = 0` modulo `3`, `22P = 0` modulo `19`). -/
theorem two_E0 (P : E0.Point) : 2 • P = 0 := by
  have h4 : 4 • P = 0 := by
    have := nsmul_red_eq_zero map_W0 3 (by norm_num) E0_finite P
    rwa [natCard_E0p3] at this
  have h22 : 22 • P = 0 := by
    have := nsmul_red_eq_zero map_W0 19 (by norm_num) E0_finite P
    rwa [natCard_E0p19] at this
  have e : (22 : ℕ) • P = 2 • P + 5 • (4 • P) := by
    abel
  rw [h22, h4, nsmul_zero, add_zero] at e
  exact e.symm

/-- **`E0(ℚ) = {O, (−24004712312, 0)}`** (the affine points). -/
theorem pts0 : ∀ x y : ℚ, E0.Equation x y → x = -24004712312 ∧ y = 0 :=
  pts_of_two (e := -24004712312) (a' := -18629526384) (b' := 4390510612945460659264)
    (fun x => by ring) (by norm_num) two_E0

/-- **Step 5, case `t = 0`**: the point on `E0` over `K`. -/
theorem curve0 {u v a b x y : K} (hN : v + ι * u ≠ 0) (hz : x * (v + ι * u) = -29379898240 * v)
    (hY : y * (v + ι * u) ^ 2 = 29379898240 * ι * (a + ι * b))
    (hab : (a + ι * b) ^ 2 = 322 * ((87404002 * v ^ 4 + 850928796 * u ^ 2 * v ^ 2 - 390332158 * u ^ 4)
      + ι * (-(144813276 * u * v ^ 3) + 1009043676 * u ^ 3 * v))) :
    y ^ 2 = x ^ 3 + 53384610552 * x ^ 2 + 5224796409777646535680 * x +
      108490267198978559124570175897600 := by
  have key : (v + ι * u) ^ 6 * (y ^ 2 - (x ^ 3 + 53384610552 * x ^ 2 + 5224796409777646535680 * x +
      108490267198978559124570175897600)) = 0 := by
    linear_combination ((ι*u + v)^2*(29379898240*ι*(a + b*ι) + y*(ι*u + v)^2)) * hY + ((1568434425599790228480*v - 53384610552*x*(ι*u + v))*(ι*u + v)^4 - 5224796409777646535680*(ι*u + v)^5 - (ι*u + v)^3*(863178420592755097600*v^2 - 29379898240*v*x*(ι*u + v) + x^2*(ι*u + v)^2)) * hz + (863178420592755097600*ι^4*u^2 + 1726356841185510195200*ι^3*u*v + 863178420592755097600*ι^2*v^2) * hab
      + (-108490267198978559124570175897600*ι^4*u^6 - 216980534397957118249140351795200*ι^3*u^5*v - 40249901744450758270828147507200*ι^3*u^3*v^3 - 108490267198978559124570175897600*ι^2*u^4*v^2 - 56206433504151102050619023360000*ι^2*u^2*v^4 + 8336838225050070711246395801600*ι*u*v^5 + 24293369984750414491037271654400*v^6) * ι_mul_ι
  rcases mul_eq_zero.mp key with h | h
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h) hN
  · exact sub_eq_zero.mp h

/-- **Steps 5, 8, 9, case `t = 0`.** Integers `u, v, a, b` with `v ≠ 0` and
`(a + ib)² = 322·v⁴·Q0(−iu/v)` (`Q0 = q₊L3L5` at `719 : 161`) have `u = 0`. -/
theorem core_zero {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 322 * (87404002 * v ^ 4 + 850928796 * u ^ 2 * v ^ 2 - 390332158 * u ^ 4) = a ^ 2 - b ^ 2)
    (h2 : 322 * (-(144813276 * u * v ^ 3) + 1009043676 * u ^ 3 * v) = 2 * a * b) : u = 0 := by
  have h1K : (322 : K) * (87404002 * (v : K) ^ 4 + 850928796 * (u : K) ^ 2 * (v : K) ^ 2 -
      390332158 * (u : K) ^ 4) = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : (322 : K) * (-(144813276 * (u : K) * (v : K) ^ 3) + 1009043676 * (u : K) ^ 3 * (v : K)) =
      2 * (a : K) * (b : K) := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h2
  have hab : ((a : K) + ι * (b : K)) ^ 2 = 322 * ((87404002 * (v : K) ^ 4 + 850928796 * (u : K) ^ 2 *
      (v : K) ^ 2 - 390332158 * (u : K) ^ 4) + ι * (-(144813276 * (u : K) * (v : K) ^ 3) +
      1009043676 * (u : K) ^ 3 * (v : K))) := by
    linear_combination -h1K - ι * h2K + (b : K) ^ 2 * ι_mul_ι
  have hvu : v ^ 2 + u ^ 2 ≠ 0 := by
    intro h0
    have hv2 : v ^ 2 = 0 := by nlinarith [sq_nonneg u, sq_nonneg v]
    exact hv (pow_eq_zero_iff two_ne_zero |>.mp hv2)
  have hNN : ((v : K) + ι * (u : K)) * ((v : K) - ι * (u : K)) = ((v ^ 2 + u ^ 2 : ℤ) : K) := by
    push_cast
    linear_combination (-(u : K) ^ 2) * ι_mul_ι
  have hpos : ((v ^ 2 + u ^ 2 : ℤ) : K) ≠ 0 := by exact_mod_cast hvu
  have hN : (v : K) + ι * (u : K) ≠ 0 := fun h0 => hpos (by rw [← hNN, h0, zero_mul])
  obtain ⟨x, hz⟩ : ∃ x : K, x * ((v : K) + ι * (u : K)) = -29379898240 * (v : K) :=
    ⟨-29379898240 * (v : K) / ((v : K) + ι * (u : K)), div_mul_cancel₀ _ hN⟩
  obtain ⟨y, hY⟩ : ∃ y : K, y * ((v : K) + ι * (u : K)) ^ 2 = 29379898240 * ι * ((a : K) + ι * (b : K)) :=
    ⟨29379898240 * ι * ((a : K) + ι * (b : K)) / ((v : K) + ι * (u : K)) ^ 2,
      div_mul_cancel₀ _ (pow_ne_zero 2 hN)⟩
  have hc := curve0 hN hz hY hab
  have hns : (WK 53384610552 5224796409777646535680 108490267198978559124570175897600).Nonsingular x y :=
    (WK _ _ _).equation_iff_nonsingular.mp
      (WK_equation.mpr (by simp only [map_ofNat]; linear_combination hc))
  -- conjugation
  have hsN : star ((v : K) + ι * (u : K)) = (v : K) - ι * (u : K) := by
    rw [star_add, star_mul', star_intCast, star_intCast, star_ι]; ring
  have hsz : star x * ((v : K) - ι * (u : K)) = -29379898240 * (v : K) := by
    have := congrArg star hz
    rwa [star_mul', hsN, star_mul', star_neg, star_ofNat, star_intCast] at this
  -- the abscissa of `P` is not that of the point of order 2
  have hxe : algebraMap ℚ K (-24004712312) ≠ x := by
    intro h0
    rw [map_neg, map_ofNat] at h0
    rw [← h0] at hz
    have := int_eq_zero_of (p := 5375185928 * v) (q := -24004712312 * u)
      (by push_cast; linear_combination hz)
    exact hv (by linarith [this.1])
  rcases sigma_cases pts0 hns hxe with hfix | hT
  · -- `P + σP = O`: `σx = x`, so `uv = 0`
    rw [hfix] at hsz
    have h4 : (-29379898240 : K) * (v : K) * (2 * ι * (u : K)) = 0 := by
      linear_combination ((v : K) - ι * (u : K)) * hz - ((v : K) + ι * (u : K)) * hsz
    have := int_eq_zero_of (p := 0) (q := -29379898240 * v * 2 * u)
      (by push_cast; linear_combination h4)
    have h5 : (-29379898240 * 2 : ℤ) * (v * u) = 0 := by linear_combination this.2
    have h6 : v * u = 0 := (mul_eq_zero.mp h5).resolve_left (by norm_num)
    exact (mul_eq_zero.mp h6).resolve_left hv
  · -- `P + σP = (e, 0)`: `(σx − e)(x − e) = f'(e)`, so `A·v² = B·u²` with `A < 0 < B`
    exfalso
    simp only [map_neg, map_ofNat] at hT
    have E1 : (x + 24004712312) * ((star x + 24004712312) * (x + 24004712312) -
        4390510612945460659264) = 0 := by
      linear_combination hT + hc
    have hxe' : x + 24004712312 ≠ 0 := by
      intro h0
      apply hxe
      rw [map_neg, map_ofNat]
      linear_combination -h0
    have E2 : (star x + 24004712312) * (x + 24004712312) = 4390510612945460659264 := by
      have := (mul_eq_zero.mp E1).resolve_left hxe'
      linear_combination this
    have E3 : (-4361617989184891438080 : K) * (v : K) ^ 2 - 3814284399763576273920 * (u : K) ^ 2 = 0 := by
      linear_combination (((v : K) + ι * (u : K)) * ((v : K) - ι * (u : K))) * E2
        - (x * ((v : K) + ι * (u : K)) + 24004712312 * ((v : K) + ι * (u : K))) * hsz
        - (-29379898240 * (v : K) + 24004712312 * ((v : K) - ι * (u : K))) * hz
        - 3814284399763576273920 * (u : K) ^ 2 * ι_mul_ι
    have := int_eq_zero_of (p := -4361617989184891438080 * v ^ 2 - 3814284399763576273920 * u ^ 2)
      (q := 0) (by push_cast; linear_combination E3)
    have hv2 : v ^ 2 = 0 := by nlinarith [sq_nonneg u, sq_nonneg v, this.1]
    exact hv (pow_eq_zero_iff two_ne_zero |>.mp hv2)

/-! ### 4. Case `t = ∞`: `Ei = Einf719`, the curve of `Y² = 322·Q∞(s)` -/

/-- `Ei : y² = x³ − 34755084168x² + 4677462820356331371520x − 24293369984750414491037271654400`. -/
abbrev Ei : Affine ℚ :=
  Wg (-34755084168) 4677462820356331371520 (-24293369984750414491037271654400)

theorem Ei_eq : Ei = LeanRank.RankZero719.Einf719 := rfl

/-- The integral model of `Ei`. -/
def Wi : WeierstrassCurve ℤ :=
  ⟨0, -34755084168, 0, 4677462820356331371520, -24293369984750414491037271654400⟩

theorem map_Wi : Wi.map (algebraMap ℤ ℚ) = Ei := by
  ext <;> norm_num [Wi, Ei, Wg]

theorem Δ_Wi : Wi.Δ = -5309536961359552419947412559847609377465987681427469040319306137600 := by
  norm_num [Wi, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄, WeierstrassCurve.b₆,
    WeierstrassCurve.b₈]

instance : Ei.IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero, ← map_Wi, map_Δ, Δ_Wi]
  norm_num

instance : (WK (-34755084168) 4677462820356331371520 (-24293369984750414491037271654400)).IsElliptic :=
  inferInstanceAs ((Ei.map (algebraMap ℚ K)).IsElliptic)

instance : (redCurve (intPrime 3) Wi).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (Wi.map (algebraMap ℤ (ℤ ⧸ (intPrime 3).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_Wi]
  norm_num

instance : (redCurve (intPrime 19) Wi).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (Wi.map (algebraMap ℤ (ℤ ⧸ (intPrime 19).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_Wi]
  norm_num

/-- `Ei` modulo `3`: `y² = x³ + x + 2`. -/
def Eip3 : WeierstrassCurve (ZMod 3) := ⟨0, 0, 0, 1, 2⟩

/-- `Ei` modulo `19`: `y² = x³ + 15x² + 7x + 14`. -/
def Eip19 : WeierstrassCurve (ZMod 19) := ⟨0, 15, 0, 7, 14⟩

theorem base_Eip3 : ((Wi.toAffine ⁄ (ZMod 3) : WeierstrassCurve _)).toAffine = Eip3.toAffine := by
  ext <;> decide +kernel

theorem base_Eip19 : ((Wi.toAffine ⁄ (ZMod 19) : WeierstrassCurve _)).toAffine = Eip19.toAffine := by
  ext <;> decide +kernel

theorem card_Eip3 : Fintype.card Eip3.toAffine.Point = 4 := by decide +kernel

theorem card_Eip19 : Fintype.card Eip19.toAffine.Point = 22 := by decide +kernel

theorem natCard_Eip3 : Nat.card (redCurve (intPrime 3) Wi).Point = 4 := by
  have e : (redCurve (intPrime 3) Wi).Point ≃+ Eip3.toAffine.Point :=
    (Point.mapEquiv (W' := Wi.toAffine) (residueZModAlgEquiv 3)).trans (Point.congr base_Eip3)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, card_Eip3]

theorem natCard_Eip19 : Nat.card (redCurve (intPrime 19) Wi).Point = 22 := by
  have e : (redCurve (intPrime 19) Wi).Point ≃+ Eip19.toAffine.Point :=
    (Point.mapEquiv (W' := Wi.toAffine) (residueZModAlgEquiv 19)).trans (Point.congr base_Eip19)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, card_Eip19]

theorem Ei_finite : Finite Ei.Point := LeanRank.RankZero719.Einf719_finite

/-- **Every point of `Ei(ℚ)` has order dividing `2`.** -/
theorem two_Ei (P : Ei.Point) : 2 • P = 0 := by
  have h4 : 4 • P = 0 := by
    have := nsmul_red_eq_zero map_Wi 3 (by norm_num) Ei_finite P
    rwa [natCard_Eip3] at this
  have h22 : 22 • P = 0 := by
    have := nsmul_red_eq_zero map_Wi 19 (by norm_num) Ei_finite P
    rwa [natCard_Eip19] at this
  have e : (22 : ℕ) • P = 2 • P + 5 • (4 • P) := by
    abel
  rw [h22, h4, nsmul_zero, add_zero] at e
  exact e.symm

/-- **`Ei(ℚ) = {O, (5375185928, 0)}`** (the affine points). -/
theorem ptsi : ∀ x y : ℚ, Ei.Equation x y → x = 5375185928 ∧ y = 0 :=
  pts_of_two (e := 5375185928) (a' := -18629526384) (b' := 4390510612945460659264)
    (fun x => by ring) (by norm_num) two_Ei

/-- **Step 5, case `t = ∞`**: the point on `Ei` over `K`. -/
theorem curvei {u v a b x y : K} (hN : v + ι * u ≠ 0) (hz : x * (v + ι * u) = 29379898240 * v)
    (hY : y * (v + ι * u) ^ 2 = -29379898240 * (a + ι * b))
    (hab : (a + ι * b) ^ 2 = 322 * ((390332158 * v ^ 4 - 850928796 * u ^ 2 * v ^ 2 - 87404002 * u ^ 4)
      + ι * (1009043676 * u * v ^ 3 - 144813276 * u ^ 3 * v))) :
    y ^ 2 = x ^ 3 - 34755084168 * x ^ 2 + 4677462820356331371520 * x -
      24293369984750414491037271654400 := by
  have key : (v + ι * u) ^ 6 * (y ^ 2 - (x ^ 3 - 34755084168 * x ^ 2 + 4677462820356331371520 * x -
      24293369984750414491037271654400)) = 0 := by
    linear_combination ((ι*u + v)^2*(-29379898240*a - 29379898240*b*ι + y*(ι*u + v)^2)) * hY + ((1021100836178475064320*v + 34755084168*x*(ι*u + v))*(ι*u + v)^4 - 4677462820356331371520*(ι*u + v)^5 - (ι*u + v)^3*(863178420592755097600*v^2 + 29379898240*v*x*(ι*u + v) + x^2*(ι*u + v)^2)) * hz + (863178420592755097600*ι^2*u^2 + 1726356841185510195200*ι*u*v + 863178420592755097600*v^2) * hab
      + (24293369984750414491037271654400*ι^4*u^6 + 8336838225050070711246395801600*ι^3*u^5*v - 24293369984750414491037271654400*ι^2*u^6 - 292716519986303355941228041011200*ι^2*u^4*v^2 - 48586739969500828982074543308800*ι*u^5*v - 513270074708755266052046182809600*ι*u^3*v^3 - 24293369984750414491037271654400*u^4*v^2 - 236510086482152253890609017651200*u^2*v^4) * ι_mul_ι
  rcases mul_eq_zero.mp key with h | h
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h) hN
  · exact sub_eq_zero.mp h

/-- **Steps 5, 8, 9, case `t = ∞`.** Integers `u, v, a, b` with `v ≠ 0` and
`(a + ib)² = 322·v⁴·Q∞(−iu/v)` (`Q∞ = q₊L2L5` at `719 : 161`) have `u = 0`. -/
theorem core_inf {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 322 * (390332158 * v ^ 4 - 850928796 * u ^ 2 * v ^ 2 - 87404002 * u ^ 4) = a ^ 2 - b ^ 2)
    (h2 : 322 * (1009043676 * u * v ^ 3 - 144813276 * u ^ 3 * v) = 2 * a * b) : u = 0 := by
  have h1K : (322 : K) * (390332158 * (v : K) ^ 4 - 850928796 * (u : K) ^ 2 * (v : K) ^ 2 -
      87404002 * (u : K) ^ 4) = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : (322 : K) * (1009043676 * (u : K) * (v : K) ^ 3 - 144813276 * (u : K) ^ 3 * (v : K)) =
      2 * (a : K) * (b : K) := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h2
  have hab : ((a : K) + ι * (b : K)) ^ 2 = 322 * ((390332158 * (v : K) ^ 4 - 850928796 * (u : K) ^ 2 *
      (v : K) ^ 2 - 87404002 * (u : K) ^ 4) + ι * (1009043676 * (u : K) * (v : K) ^ 3 -
      144813276 * (u : K) ^ 3 * (v : K))) := by
    linear_combination -h1K - ι * h2K + (b : K) ^ 2 * ι_mul_ι
  have hvu : v ^ 2 + u ^ 2 ≠ 0 := by
    intro h0
    have hv2 : v ^ 2 = 0 := by nlinarith [sq_nonneg u, sq_nonneg v]
    exact hv (pow_eq_zero_iff two_ne_zero |>.mp hv2)
  have hNN : ((v : K) + ι * (u : K)) * ((v : K) - ι * (u : K)) = ((v ^ 2 + u ^ 2 : ℤ) : K) := by
    push_cast
    linear_combination (-(u : K) ^ 2) * ι_mul_ι
  have hpos : ((v ^ 2 + u ^ 2 : ℤ) : K) ≠ 0 := by exact_mod_cast hvu
  have hN : (v : K) + ι * (u : K) ≠ 0 := fun h0 => hpos (by rw [← hNN, h0, zero_mul])
  obtain ⟨x, hz⟩ : ∃ x : K, x * ((v : K) + ι * (u : K)) = 29379898240 * (v : K) :=
    ⟨29379898240 * (v : K) / ((v : K) + ι * (u : K)), div_mul_cancel₀ _ hN⟩
  obtain ⟨y, hY⟩ : ∃ y : K, y * ((v : K) + ι * (u : K)) ^ 2 = -29379898240 * ((a : K) + ι * (b : K)) :=
    ⟨-29379898240 * ((a : K) + ι * (b : K)) / ((v : K) + ι * (u : K)) ^ 2,
      div_mul_cancel₀ _ (pow_ne_zero 2 hN)⟩
  have hc := curvei hN hz hY hab
  have hns : (WK (-34755084168) 4677462820356331371520 (-24293369984750414491037271654400)).Nonsingular
      x y :=
    (WK _ _ _).equation_iff_nonsingular.mp
      (WK_equation.mpr (by simp only [map_neg, map_ofNat]; linear_combination hc))
  have hsN : star ((v : K) + ι * (u : K)) = (v : K) - ι * (u : K) := by
    rw [star_add, star_mul', star_intCast, star_intCast, star_ι]; ring
  have hsz : star x * ((v : K) - ι * (u : K)) = 29379898240 * (v : K) := by
    have := congrArg star hz
    rwa [star_mul', hsN, star_mul', star_ofNat, star_intCast] at this
  have hxe : algebraMap ℚ K 5375185928 ≠ x := by
    intro h0
    rw [map_ofNat] at h0
    rw [← h0] at hz
    have := int_eq_zero_of (p := -24004712312 * v) (q := 5375185928 * u)
      (by push_cast; linear_combination hz)
    exact hv (by linarith [this.1])
  rcases sigma_cases ptsi hns hxe with hfix | hT
  · rw [hfix] at hsz
    have h4 : (29379898240 : K) * (v : K) * (2 * ι * (u : K)) = 0 := by
      linear_combination ((v : K) - ι * (u : K)) * hz - ((v : K) + ι * (u : K)) * hsz
    have := int_eq_zero_of (p := 0) (q := 29379898240 * v * 2 * u)
      (by push_cast; linear_combination h4)
    have h5 : (29379898240 * 2 : ℤ) * (v * u) = 0 := by linear_combination this.2
    have h6 : v * u = 0 := (mul_eq_zero.mp h5).resolve_left (by norm_num)
    exact (mul_eq_zero.mp h6).resolve_left hv
  · exfalso
    simp only [map_neg, map_ofNat] at hT
    have E1 : (x - 5375185928) * ((star x - 5375185928) * (x - 5375185928) -
        4390510612945460659264) = 0 := by
      linear_combination hT + hc
    have hxe' : x - 5375185928 ≠ 0 := by
      intro h0
      apply hxe
      rw [map_ofNat]
      linear_combination -h0
    have E2 : (star x - 5375185928) * (x - 5375185928) = 4390510612945460659264 := by
      have := (mul_eq_zero.mp E1).resolve_left hxe'
      linear_combination this
    have E3 : (-3814284399763576273920 : K) * (v : K) ^ 2 - 4361617989184891438080 * (u : K) ^ 2 = 0 := by
      linear_combination (((v : K) + ι * (u : K)) * ((v : K) - ι * (u : K))) * E2
        - (x * ((v : K) + ι * (u : K)) - 5375185928 * ((v : K) + ι * (u : K))) * hsz
        - (29379898240 * (v : K) - 5375185928 * ((v : K) - ι * (u : K))) * hz
        - 4361617989184891438080 * (u : K) ^ 2 * ι_mul_ι
    have := int_eq_zero_of (p := -3814284399763576273920 * v ^ 2 - 4361617989184891438080 * u ^ 2)
      (q := 0) (by push_cast; linear_combination E3)
    have hv2 : v ^ 2 = 0 := by nlinarith [sq_nonneg u, sq_nonneg v, this.1]
    exact hv (pow_eq_zero_iff two_ne_zero |>.mp hv2)

/-! ### 5. From the classes of `CensusLocalStep5At719` -/

open MagicSquareOfSquares.CoverDescent (GSqP VQ VQ0 VQinf)

/-- **Case `t = 0`**: `322·v⁴·Q0(−iu/v)` a Gaussian square and `v ≠ 0` give `u = 0`. -/
theorem zero_of_VQ0 {u v : ℤ} (hv : v ≠ 0) (h : GSqP 322 (VQ0 u v)) : u = 0 := by
  obtain ⟨a, b, h1, h2⟩ := h
  simp only [VQ0, VQ] at h1 h2
  exact core_zero hv (a := a) (b := b) (by linear_combination h1) (by linear_combination h2)

/-- **Case `t = ∞`**: `322·v⁴·Q∞(−iu/v)` a Gaussian square and `v ≠ 0` give `u = 0`. -/
theorem zero_of_VQinf {u v : ℤ} (hv : v ≠ 0) (h : GSqP 322 (VQinf u v)) : u = 0 := by
  obtain ⟨a, b, h1, h2⟩ := h
  simp only [VQinf, VQ] at h1 h2
  exact core_inf hv (a := a) (b := b) (by linear_combination h1) (by linear_combination h2)

/-- **Sharpness**: `v ≠ 0` cannot be dropped from `zero_of_VQinf` (`(u, v) = (1, 0)`, `t = ∞`). -/
theorem zero_of_VQinf_sharp : ¬ ∀ u v : ℤ, GSqP 322 (VQinf u v) → u = 0 := by
  intro H
  have := H 1 0 MagicSquareOfSquares.CoverDescent.gsq_VQinf_inf
  norm_num at this

end LeanRank.SecondDescent719

#print axioms LeanRank.SecondDescent719.σ_σ
#print axioms LeanRank.SecondDescent719.fixed
#print axioms LeanRank.SecondDescent719.case_T
#print axioms LeanRank.SecondDescent719.sigma_cases
#print axioms LeanRank.SecondDescent719.nsmul_red_eq_zero
#print axioms LeanRank.SecondDescent719.pts_of_two
#print axioms LeanRank.SecondDescent719.map_W0
#print axioms LeanRank.SecondDescent719.Δ_W0
#print axioms LeanRank.SecondDescent719.card_E0p3
#print axioms LeanRank.SecondDescent719.card_E0p19
#print axioms LeanRank.SecondDescent719.two_E0
#print axioms LeanRank.SecondDescent719.pts0
#print axioms LeanRank.SecondDescent719.curve0
#print axioms LeanRank.SecondDescent719.core_zero
#print axioms LeanRank.SecondDescent719.map_Wi
#print axioms LeanRank.SecondDescent719.Δ_Wi
#print axioms LeanRank.SecondDescent719.card_Eip3
#print axioms LeanRank.SecondDescent719.card_Eip19
#print axioms LeanRank.SecondDescent719.two_Ei
#print axioms LeanRank.SecondDescent719.ptsi
#print axioms LeanRank.SecondDescent719.curvei
#print axioms LeanRank.SecondDescent719.core_inf
#print axioms LeanRank.SecondDescent719.zero_of_VQ0
#print axioms LeanRank.SecondDescent719.zero_of_VQinf
#print axioms LeanRank.SecondDescent719.zero_of_VQinf_sharp
