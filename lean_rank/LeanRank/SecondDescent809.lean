import LeanRank.SecondDescent195
import LeanRank.RankZeroMaps

/-!
# The second descent at `809 : 409`, case `t = 0`: the rank link and steps 5, 6, 8 and 9 in Lean

Written by an AI model (k9, run 17), not read by a person. The theorems here assume `hrank` (rank 0 of the
chain's curve); with it discharged by K8's `Descent809.finrank_E809` (`NoMSS809Closed.lean`) the census counts
`(809,409)` and `(609,200)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). Separate Lean
review r17m (run 17): holds, given `hrank`.

X9's route (`experiments/research-pairing/x9_plain_descent_routes/LEANABLE_ROUTES.md`; round 14's NR-1,
`nine_ratios_routes/NR_LEMMA.md`, `sheet_809_409.md`): for `S = 809² + 409² = 2·641²` a solution `t = u/v` of the
five-form system has the tuple of `t = 0` (`u` even) or of `t = ∞` (`v` even). In the case `t = 0` the class of
the quartic `Q₀ = L1·L3·L4·L5 = (809 − 409s)(409 + 809s)(409 − 809s)(1 − s)` is `Q₀(0) ≡ 809`, so `−809·Q₀(s₀)`
is a square in `K = ℚ(i)` at `s₀ = −iu/v`. The Jacobian of `Y² = −809·Q₀(s)` is the curve with full rational
2-torsion `C809 : y² = x(x − 4800683664)(x − 2659221832)` (`= Wc(−7459905496, 12766082807834552448)`), whose
2-isogenous curve along `(0, 0)` is `E′ : y² = x(x² + 3729952748x + 286616173619549764)` up to `(x, y) ↦ (x/4, y/8)`
(the ℤ/2 curve of X9's table, minimal model `[0, −1, 0, −4350899660484700737, 3487581724270396365227526273]`).
Everything assumes **rank 0 of `E′(ℚ)`** as the hypothesis `hrank` (in the form agreed with K8 through the
conductor; K8's full 2-descent over `ℚ × ℚ(√2)` is to supply it).

* §0 `finite_C809`: `hrank` gives `E′(ℚ)` finite (Mordell–Weil, Stoll's `fg_point_of_numberField`), then
  `Wc(14919810992, 4585858777912796224)(ℚ)` finite (an injective map of points, `scale4`), then `C809(ℚ)` finite
  along the 2-isogeny (`RankZeroMaps.finite_of_isog`), moved by `toF` (the same coordinates).
* §1 `points_809`, `affine_809`: with `C809(ℚ)` finite, it is exactly `O, (0, 0), (4800683664, 0),
  (2659221832, 0)`: reduction at `5` is injective on `C809(ℚ)` (M. Stoll's `ReductionAtPrime`) and the reduction
  has `4` points (`decide +kernel` over `ZMod 5`), so `#C809(ℚ)` divides `4` (Lagrange).
* §2 `C809` over `K` (`EK`), conjugation `σ`; **step 6** `fixed_809`: a point fixed by `σ` is one of the four.
* §3 **steps 5, 8, 9** (`core_809`): integers `u, v, a, b` with `v ≠ 0`, `u, v` coprime and
  `809·v⁴·Q₀(−iu/v) = (a + ib)²`, where `v⁴·Q₀(−iu/v) = (409²v² + 809²u²)·((809v² − 409u²) + 1218·uv·i)`
  (`= N(α8)·α0·(v + iu)`, the class `809` of case `t = 0`), give `u = 0`. The point is `P = (X, Y)`,
  `X = (3188631432·v + 1612052232·iu)/(v + iu)`, `Y = 157657920·i·(a + ib)/(v + iu)²`; `R = P + σP` is fixed by
  `σ`, so `R` is one of the four points, and `σP = R − P`. `R = O` gives `u = 0`; `R = (0, 0)`,
  `(4800683664, 0)` give negative definite, `R = (2659221832, 0)` a positive definite binary quadratic form in
  `u, v` equal to `0`, so `v = 0`. The special points: `X` is never the abscissa of a point of order 2
  (`v ≠ 0`). Only the four rational points are used, no torsion of `C809(K)`.

Every `linear_combination` was first checked as a polynomial identity with sympy (a script of build agent K9, not in the
repository); the model with PARI (a script of build agent K9, not in the repository; untrusted, only as a generator). No `sorry`, no `native_decide`;
`decide +kernel` only for the reduction modulo `5` and the point list. The structure follows K6's
`SecondDescent991.lean`.
-/

open WeierstrassCurve WeierstrassCurve.Affine IsDedekindDomain IsDedekindDomain.HeightOneSpectrum
open LeanRank.RankZeroGen
open LeanRank.RankZero (intPrime intPrime_asIdeal residueZModAlgEquiv)
open LeanRank.SecondDescent195 (K ι ι_mul_ι star_ι int_eq_zero_of real_of_star)
open MagicSquareOfSquares.E1Rank (Wc Good Wc_eq some_eq)

namespace LeanRank.SecondDescent809

/-! ### 0. From rank `0` of `E′` to finiteness of `C809(ℚ)` -/

theorem good_Ep : Good (3729952748 : ℚ) 286616173619549764 := ⟨by norm_num, by norm_num⟩

theorem good_F : Good (-7459905496 : ℚ) 12766082807834552448 := ⟨by norm_num, by norm_num⟩

instance : (Wc (3729952748 : ℚ) 286616173619549764).IsElliptic := RankZeroMaps.Wc_isElliptic good_Ep

/-- Rank `0` gives a finite group (Mordell–Weil, Stoll's `fg_point_of_numberField`). -/
theorem finite_of_finrank_zero {W : Affine ℚ} [W.IsElliptic] (h : Module.finrank ℤ W.Point = 0) :
    Finite W.Point := by
  have : IsAddFG W.Point := fg_point_of_numberField
  apply AddCommGroup.finite_of_fg_isAddTorsion
  exact LeanRank.CensusClosure.isOfFinAddOrder_of_finrank h

/-- `(X, Y) ↦ (X/4, Y/8)` from `y² = x(x² + 14919810992x + 4585858777912796224)` to `E′`. -/
noncomputable def scale4 :
    (Wc (14919810992 : ℚ) 4585858777912796224).Point → (Wc (3729952748 : ℚ) 286616173619549764).Point
  | .zero => 0
  | .some X Y h => .some (X / 4) (Y / 8) (good_Ep.ns (by
      have h1 := Wc_eq.mp h.1
      linear_combination h1 / 64))

theorem scale4_injective : Function.Injective scale4 := by
  rintro (_ | ⟨x, y, h⟩) (_ | ⟨x', y', h'⟩) hxy
  · rfl
  · simp only [scale4] at hxy
    exact absurd hxy.symm (Point.some_ne_zero _)
  · simp only [scale4] at hxy
    exact absurd hxy (Point.some_ne_zero _)
  · simp only [scale4, Point.some.injEq] at hxy
    exact some_eq (by linarith [hxy.1]) (by linarith [hxy.2])

/-- `C809` and `Wc(−7459905496, 12766082807834552448)` have the same equation: the identity on coordinates. -/
noncomputable def toF :
    (curve 4800683664 2659221832).Point → (Wc (-7459905496 : ℚ) 12766082807834552448).Point
  | .zero => 0
  | .some x y h => .some x y (good_F.ns (by
      have h1 := (LeanRank.RankZeroGen.equation_iff' x y).mp h.1
      push_cast at h1
      linear_combination h1))

theorem toF_injective : Function.Injective toF := by
  rintro (_ | ⟨x, y, h⟩) (_ | ⟨x', y', h'⟩) hxy
  · rfl
  · simp only [toF] at hxy
    exact absurd hxy.symm (Point.some_ne_zero _)
  · simp only [toF] at hxy
    exact absurd hxy (Point.some_ne_zero _)
  · simp only [toF, Point.some.injEq] at hxy
    exact some_eq hxy.1 hxy.2

/-- **The rank link**: rank `0` of `E′ : y² = x(x² + 3729952748x + 286616173619549764)` gives `C809(ℚ)` finite,
along the 2-isogeny `Wc(−7459905496, 12766082807834552448) → Wc(14919810992, 4585858777912796224) ≅ E′`. -/
theorem finite_C809
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0) :
    Finite (curve 4800683664 2659221832).Point := by
  have h1 : Finite (Wc (3729952748 : ℚ) 286616173619549764).Point := finite_of_finrank_zero hrank
  have h2 : Finite (Wc (14919810992 : ℚ) 4585858777912796224).Point :=
    Finite.of_injective _ scale4_injective
  have h3 : Finite (Wc (-7459905496 : ℚ) 12766082807834552448).Point := by
    apply RankZeroMaps.finite_of_isog good_F
    rw [show (-2 * (-7459905496 : ℚ)) = 14919810992 by norm_num,
      show ((-7459905496 : ℚ) ^ 2 - 4 * 12766082807834552448) = 4585858777912796224 by norm_num]
    exact h2
  exact Finite.of_injective _ toF_injective

/-! ### 1. The rational points of `C809`, given finiteness -/

instance : (curve 4800683664 2659221832).IsElliptic :=
  LeanRank.RankZeroGen.isElliptic (by decide) (by decide) (by decide)

/-- The integral model `y² = x³ − 7459905496x² + 12766082807834552448x` of `C809`. -/
def W₈ : WeierstrassCurve ℤ := ⟨0, -7459905496, 0, 12766082807834552448, 0⟩

theorem map_W₈ : W₈.map (algebraMap ℤ ℚ) = curve 4800683664 2659221832 := by
  ext <;> norm_num [W₈, curve]

theorem Δ_W₈ : W₈.Δ = 16 * (4800683664 * 2659221832 * (4800683664 - 2659221832)) ^ 2 := by
  simp only [W₈, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
    WeierstrassCurve.b₆, WeierstrassCurve.b₈]
  ring

instance : Fact (Nat.Prime 5) := ⟨by norm_num⟩

instance : (redCurve (intPrime 5) W₈).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W₈.map (algebraMap ℤ (ℤ ⧸ (intPrime 5).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W₈]
  norm_num

/-- `C809` modulo `5`: `y² = x³ + 4x² + 3x`. -/
def Ep5 : WeierstrassCurve (ZMod 5) := ⟨0, 4, 0, 3, 0⟩

theorem base5 : ((W₈.toAffine ⁄ (ZMod 5) : WeierstrassCurve _)).toAffine = Ep5.toAffine := by
  ext <;> decide +kernel

/-- The reduction modulo `5` has `4` points. -/
theorem cardp5 : Fintype.card Ep5.toAffine.Point = 4 := by decide +kernel

theorem natCard_red5 : Nat.card (redCurve (intPrime 5) W₈).Point = 4 := by
  have e : (redCurve (intPrime 5) W₈).Point ≃+ Ep5.toAffine.Point :=
    (Point.mapEquiv (W' := W₈.toAffine) (residueZModAlgEquiv 5)).trans (Point.congr base5)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, cardp5]

/-- With `C809(ℚ)` finite, reduction modulo `5` is injective on it. -/
theorem red5_injective (hfin : Finite (curve 4800683664 2659221832).Point) :
    Function.Injective (redHom (intPrime 5) map_W₈) := by
  have := hfin
  intro P Q hPQ
  have h0 : red (intPrime 5) map_W₈ (P - Q) = 0 := by
    rw [← coe_redHom, map_sub]
    exact sub_eq_zero.mpr hPQ
  exact sub_eq_zero.mp (eq_zero_of_isOfFinAddOrder_of_red_eq_zero (intPrime 5) map_W₈
    (p := 5) Fact.out (Ideal.mem_span_singleton_self _)
    (by rw [intPrime_asIdeal, Ideal.span_singleton_pow, Ideal.mem_span_singleton]; norm_num)
    (isOfFinAddOrder_of_finite _) h0)

/-- **`#C809(ℚ)` divides `4`**, given finiteness. -/
theorem card_le_four (hfin : Finite (curve 4800683664 2659221832).Point) :
    Nat.card (curve 4800683664 2659221832).Point ≤ 4 := by
  have : Finite (redCurve (intPrime 5) W₈).Point :=
    Finite.of_equiv _ ((Point.mapEquiv (W' := W₈.toAffine)
      (residueZModAlgEquiv 5)).trans (Point.congr base5)).toEquiv.symm
  have h5 := AddSubgroup.card_dvd_of_injective _ (red5_injective hfin)
  rw [natCard_red5] at h5
  exact Nat.le_of_dvd (by norm_num) h5

theorem ns {x y : ℚ} (h : y ^ 2 = x * (x - 4800683664) * (x - 2659221832)) :
    (curve 4800683664 2659221832).Nonsingular x y :=
  LeanRank.CensusClosure.ns (by push_cast; linear_combination h)

/-- The four rational points `O, (0, 0), (4800683664, 0), (2659221832, 0)`. -/
noncomputable def pts : Fin 4 → (curve 4800683664 2659221832).Point :=
  ![0, .some 0 0 (ns (by norm_num)), .some 4800683664 0 (ns (by norm_num)),
    .some 2659221832 0 (ns (by norm_num))]

theorem pts_injective : Function.Injective pts := by
  have : Function.Injective (LeanRank.CensusClosure.key ∘ pts) := by decide +kernel
  exact this.of_comp

/-- **With `C809(ℚ)` finite, it is exactly the four points of order dividing `2`.** -/
theorem points_809 (hfin : Finite (curve 4800683664 2659221832).Point)
    (P : (curve 4800683664 2659221832).Point) : ∃ i, pts i = P := by
  have := hfin
  exact (pts_injective.bijective_of_nat_card_le
    (by rw [Nat.card_fin]; exact card_le_four hfin)).2 P

/-- **The affine rational points of `y² = x(x − 4800683664)(x − 2659221832)`**, given finiteness. -/
theorem affine_809 (hfin : Finite (curve 4800683664 2659221832).Point) {x y : ℚ}
    (h : y ^ 2 = x * (x - 4800683664) * (x - 2659221832)) :
    (x = 0 ∧ y = 0) ∨ (x = 4800683664 ∧ y = 0) ∨ (x = 2659221832 ∧ y = 0) := by
  obtain ⟨i, hi⟩ := points_809 hfin (.some x y (ns h))
  have hk := congrArg LeanRank.CensusClosure.key hi
  fin_cases i <;> simp [pts, LeanRank.CensusClosure.key] at hk <;>
    obtain ⟨rfl, rfl⟩ := hk <;> norm_num

/-! ### 2. `C809` over `K = ℚ(i)`, and conjugation on its points (step 6) -/

/-- `C809` over `K`. -/
abbrev EK : Affine K := WeierstrassCurve.Affine.baseChange (curve 4800683664 2659221832) K

instance : EK.IsElliptic :=
  inferInstanceAs (((curve 4800683664 2659221832).map (algebraMap ℚ K)).IsElliptic)

theorem EK_a₁ : EK.a₁ = 0 := by
  show algebraMap ℚ K (curve 4800683664 2659221832).a₁ = 0
  norm_num [curve]

theorem EK_a₂ : EK.a₂ = -7459905496 := by
  show algebraMap ℚ K (curve 4800683664 2659221832).a₂ = -7459905496
  norm_num [curve]

theorem EK_a₃ : EK.a₃ = 0 := by
  show algebraMap ℚ K (curve 4800683664 2659221832).a₃ = 0
  norm_num [curve]

theorem EK_a₄ : EK.a₄ = 12766082807834552448 := by
  show algebraMap ℚ K (curve 4800683664 2659221832).a₄ = 12766082807834552448
  norm_num [curve]

theorem EK_a₆ : EK.a₆ = 0 := by
  show algebraMap ℚ K (curve 4800683664 2659221832).a₆ = 0
  norm_num [curve]

theorem EK_equation {x y : K} (h : y ^ 2 = x * (x - 4800683664) * (x - 2659221832)) :
    EK.Equation x y := by
  rw [Affine.equation_iff, EK_a₁, EK_a₂, EK_a₃, EK_a₄, EK_a₆]
  linear_combination h

theorem EK_negY (x y : K) : EK.negY x y = -y := by
  simp only [WeierstrassCurve.Affine.negY, EK_a₁, EK_a₃]
  ring

theorem EK_addX (x₁ x₂ ℓ : K) : EK.addX x₁ x₂ ℓ = ℓ ^ 2 + 7459905496 - x₁ - x₂ := by
  simp only [WeierstrassCurve.Affine.addX, EK_a₁, EK_a₂]
  ring

/-- Complex conjugation on `C809(K)`: Mathlib's `Point.map` for the `ℚ`-algebra automorphism `star`. -/
noncomputable def σ : EK.Point →+ EK.Point :=
  Point.map (W' := curve 4800683664 2659221832) (QuadraticAlgebra.starAlgEquiv : K ≃ₐ[ℚ] K).toAlgHom

/-- Coordinates of a point of `C809(K)` (`none` for `O`). -/
def keyK : EK.Point → Option (K × K)
  | .zero => none
  | .some x y _ => some (x, y)

theorem keyK_injective : Function.Injective keyK := by
  intro P Q h
  rcases P with _ | ⟨x, y, _⟩ <;> rcases Q with _ | ⟨x', y', _⟩
  · rfl
  · simp [keyK] at h
  · simp [keyK] at h
  · simp only [keyK, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    rfl

theorem σ_some {x y : K} (h : EK.Nonsingular x y) :
    ∃ h' : EK.Nonsingular (star x) (star y), σ (.some x y h) = .some (star x) (star y) h' :=
  ⟨_, rfl⟩

theorem keyK_σ {x y : K} (h : EK.Nonsingular x y) : keyK (σ (.some x y h)) = some (star x, star y) :=
  rfl

theorem keyK_neg {x y : K} (h : EK.Nonsingular x y) : keyK (-(.some x y h)) = some (x, -y) := by
  show some (x, EK.negY x y) = some (x, -y)
  rw [EK_negY]

theorem σ_σ (Q : EK.Point) : σ (σ Q) = Q := by
  rcases Q with _ | ⟨x, y, h⟩
  · rfl
  · obtain ⟨h', e1⟩ := σ_some h
    obtain ⟨h'', e2⟩ := σ_some h'
    apply keyK_injective
    rw [e1, e2]
    show some (star (star x), star (star y)) = some (x, y)
    rw [star_star, star_star]

/-- **Step 6 at `809 : 409`**: a point of `C809(K)` fixed by conjugation is one of the four rational points
`O, (0, 0), (4800683664, 0), (2659221832, 0)` (given `C809(ℚ)` finite). -/
theorem fixed_809 (hfin : Finite (curve 4800683664 2659221832).Point) {R : EK.Point} (hR : σ R = R) :
    R = 0 ∨ ∃ (x y : K) (h : EK.Nonsingular x y), R = .some x y h ∧ y = 0 ∧
      (x = 0 ∨ x = 4800683664 ∨ x = 2659221832) := by
  rcases R with _ | ⟨x, y, h⟩
  · left; rfl
  · right
    have hk := congrArg keyK hR
    rw [keyK_σ] at hk
    simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
    obtain ⟨hx, hy⟩ := hk
    have hx' := real_of_star hx
    have hy' := real_of_star hy
    have hE : (curve 4800683664 2659221832).Equation x.re y.re := by
      have h1 := h.1
      rw [hx', hy'] at h1
      exact ((curve 4800683664 2659221832).map_equation (algebraMap ℚ K).injective x.re y.re).mp h1
    rw [LeanRank.RankZeroGen.equation_iff'] at hE
    have hm := affine_809 hfin (x := x.re) (y := y.re) (by push_cast at hE; linear_combination hE)
    refine ⟨x, y, h, rfl, ?_⟩
    rcases hm with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inl (by rw [hx', h1, map_zero])⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inr (Or.inl (by rw [hx', h1]; norm_num))⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inr (Or.inr (by rw [hx', h1]; norm_num))⟩

/-! ### 3. The point of a solution, and the four cases (steps 5, 8, 9) -/

section algebra

variable {u v a b X Y : K}

/-- `(a + ιb)²` from the two integer equations of the class `809` of `v⁴·Q₀(−iu/v)`. -/
theorem hab_of
    (h1 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (809 * v ^ 2 - 409 * u ^ 2)) = a ^ 2 - b ^ 2)
    (h2 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (1218 * u * v)) = 2 * a * b) :
    (a + ι * b) ^ 2 = 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (809 * v ^ 2 - 409 * u ^ 2))
      + ι * (809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (1218 * u * v))) := by
  linear_combination -h1 - ι * h2 + b ^ 2 * ι_mul_ι

/-- **Step 5**: `(X, Y)` lies on `y² = x(x − 4800683664)(x − 2659221832)`. -/
theorem curve_of (hN : v + ι * u ≠ 0)
    (hz : X * (v + ι * u) = 3188631432 * v + 1612052232 * ι * u)
    (hY : Y * (v + ι * u) ^ 2 = 157657920 * ι * (a + ι * b))
    (hab : (a + ι * b) ^ 2 = 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (809 * v ^ 2 - 409 * u ^ 2))
      + ι * (809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (1218 * u * v)))) :
    Y ^ 2 = X * (X - 4800683664) * (X - 2659221832) := by
  have key : (v + ι * u) ^ 4 * (Y ^ 2 - X * (X - 4800683664) * (X - 2659221832)) = 0 := by
    linear_combination (Y * (v + ι * u) ^ 2 + 157657920 * ι * (a + ι * b)) * hY
      - ((v + ι * u) * ((X * (v + ι * u)) ^ 2
          + (X * (v + ι * u)) * (3188631432 * v + 1612052232 * ι * u)
          + (3188631432 * v + 1612052232 * ι * u) ^ 2
          - 7459905496 * (v + ι * u) * (X * (v + ι * u) + (3188631432 * v + 1612052232 * ι * u))
          + 12766082807834552448 * (v + ι * u) ^ 2)) * hz
      + 157657920 ^ 2 * ι ^ 2 * hab
      + (-5382703501353781136703590400 * ι ^ 2 * u ^ 4
          + 4097075914566507383136460800 * ι * u * v ^ 3
          + 2721292623057721242165350400 * v ^ 4) * ι_mul_ι
  rcases mul_eq_zero.mp key with h | h
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h) hN
  · exact sub_eq_zero.mp h

/-- Case `R = O`: `x(σP) = x(P)` forces `4·(A − B)·uv·ι = 0` (`A = 3188631432`, `B = 1612052232`). -/
theorem case_O {Xs : K} (hz : X * (v + ι * u) = 3188631432 * v + 1612052232 * ι * u)
    (hsz : Xs * (v - ι * u) = 3188631432 * v - 1612052232 * ι * u) (hzs : Xs = X) :
    4 * (3188631432 - 1612052232) * u * v * ι = 0 := by
  linear_combination (2 * v - 2 * ι * u) * hz + (-2 * ι * u - 2 * v) * hsz
    + (2 * ι * u + 2 * v) * (v - ι * u) * hzs

/-- The case `R = (e, 0)`, after the addition law: `(x(σP) − e)(x(P) − e) = (e − e')(e − e'')` and the two
Möbius expressions of `x(P)`, `x(σP)` give `cv·v² + cu·u² = 0`. -/
theorem case_e {Xs e e' e'' : K} (hz : X * (v + ι * u) = 3188631432 * v + 1612052232 * ι * u)
    (hsz : Xs * (v - ι * u) = 3188631432 * v - 1612052232 * ι * u)
    (E2 : Xs * (X - e) - (X - e') * (X - e'') - (e' + e'' - X) * (X - e) = 0) :
    ((3188631432 - e) ^ 2 - (e - e') * (e - e'')) * v ^ 2
      + ((1612052232 - e) ^ 2 - (e - e') * (e - e'')) * u ^ 2 = 0 := by
  linear_combination (v + ι * u) * (v - ι * u) * E2 - (X * (v + ι * u) - e * (v + ι * u)) * hsz
    - ((3188631432 - e) * v - (1612052232 - e) * ι * u) * hz
    + ((1612052232 - e) ^ 2 - (e - e') * (e - e'')) * u ^ 2 * ι_mul_ι

end algebra

/-- The common step of the cases `R = (e, 0)`: `σP = R + (−P)` and Mathlib's addition law give the
abscissa of `σP`, with `y` eliminated through the slope. -/
theorem case_T {X Y e : K} {he : EK.Nonsingular e 0} {hns : EK.Nonsingular X Y}
    (hx : e ≠ X) (h : σ (.some X Y hns) = .some e 0 he + -(.some X Y hns)) :
    star X * (e - X) ^ 2 = Y ^ 2 + (7459905496 - e - X) * (e - X) ^ 2 := by
  rw [Point.neg_some, Point.add_of_X_ne hx] at h
  have hk := congrArg keyK h
  rw [keyK_σ] at hk
  simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
  obtain ⟨hk1, -⟩ := hk
  have hℓ : EK.slope e X 0 (EK.negY X Y) * (e - X) = Y := by
    rw [slope_of_X_ne hx, div_mul_cancel₀ _ (sub_ne_zero.mpr hx), EK_negY]
    ring
  rw [EK_addX] at hk1
  generalize EK.slope e X 0 (EK.negY X Y) = ℓ at hk1 hℓ
  linear_combination (e - X) ^ 2 * hk1 + (ℓ * (e - X) + Y) * hℓ

/-- **Steps 5, 8 and 9 at `809 : 409`, case `t = 0`.** Integers `u, v, a, b` with `v ≠ 0` and
`809·v⁴·Q₀(−iu/v) = (a + ib)²` (the two integer equations below; `Q₀ = L1·L3·L4·L5`) have `u = 0`, given rank
`0` of `E′ : y² = x(x² + 3729952748x + 286616173619549764)`. -/
theorem core_809 (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (809 * v ^ 2 - 409 * u ^ 2)) = a ^ 2 - b ^ 2)
    (h2 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (1218 * u * v)) = 2 * a * b) : u = 0 := by
  have hfin := finite_C809 hrank
  have h1K : (809 : K) * ((167281 * (v : K) ^ 2 + 654481 * (u : K) ^ 2) * (809 * (v : K) ^ 2 - 409 * (u : K) ^ 2))
      = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : (809 : K) * ((167281 * (v : K) ^ 2 + 654481 * (u : K) ^ 2) * (1218 * (u : K) * (v : K)))
      = 2 * (a : K) * (b : K) := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h2
  -- `N = v + ιu`, `N' = v − ιu`, `N·N' = v² + u² ≠ 0`
  have hvu : v ^ 2 + u ^ 2 ≠ 0 := by
    intro h0
    have hv2 : v ^ 2 = 0 := by nlinarith [sq_nonneg u, sq_nonneg v]
    exact hv (pow_eq_zero_iff two_ne_zero |>.mp hv2)
  have hNN : ((v : K) + ι * (u : K)) * ((v : K) - ι * (u : K)) = ((v ^ 2 + u ^ 2 : ℤ) : K) := by
    push_cast
    linear_combination (-(u : K) ^ 2) * ι_mul_ι
  have hpos : ((v ^ 2 + u ^ 2 : ℤ) : K) ≠ 0 := by exact_mod_cast hvu
  have hN : (v : K) + ι * (u : K) ≠ 0 := fun h0 => hpos (by rw [← hNN, h0, zero_mul])
  -- the point `P = (X, Y)`
  obtain ⟨X, hz⟩ : ∃ X : K, X * ((v : K) + ι * (u : K)) =
      3188631432 * (v : K) + 1612052232 * ι * (u : K) :=
    ⟨(3188631432 * (v : K) + 1612052232 * ι * (u : K)) / ((v : K) + ι * (u : K)),
      div_mul_cancel₀ _ hN⟩
  obtain ⟨Y, hY⟩ : ∃ Y : K, Y * ((v : K) + ι * (u : K)) ^ 2 =
      157657920 * ι * ((a : K) + ι * (b : K)) :=
    ⟨157657920 * ι * ((a : K) + ι * (b : K)) / ((v : K) + ι * (u : K)) ^ 2,
      div_mul_cancel₀ _ (pow_ne_zero 2 hN)⟩
  have hcurve := curve_of hN hz hY (hab_of h1K h2K)
  have hns : EK.Nonsingular X Y := EK.equation_iff_nonsingular.mp (EK_equation hcurve)
  -- conjugation
  have hsz : star X * ((v : K) - ι * (u : K)) = 3188631432 * (v : K) - 1612052232 * ι * (u : K) := by
    have := congrArg star hz
    simp only [star_add, star_mul', star_ofNat, star_intCast, star_ι] at this
    linear_combination this
  -- the special points: the abscissa of `P` is not that of a point of order 2
  have hXe : ∀ e : ℤ, e ≠ 3188631432 → X ≠ (e : K) := by
    intro e he h0
    rw [h0] at hz
    have := int_eq_zero_of (p := (e - 3188631432) * v) (q := (e - 1612052232) * u)
      (by push_cast; linear_combination hz)
    rcases mul_eq_zero.mp this.1 with h | h
    · exact he (by omega)
    · exact hv h
  have hX0 : X ≠ 0 := by
    have := hXe 0 (by norm_num)
    exact_mod_cast this
  have hX2 : X ≠ 4800683664 := by
    have := hXe 4800683664 (by norm_num)
    exact_mod_cast this
  have hX3 : X ≠ 2659221832 := by
    have := hXe 2659221832 (by norm_num)
    exact_mod_cast this
  -- `R = P + σP` is fixed by `σ`
  obtain ⟨P, hP⟩ : ∃ P : EK.Point, P = .some X Y hns := ⟨_, rfl⟩
  have hR : σ (P + σ P) = P + σ P := by rw [map_add, σ_σ, add_comm]
  rcases fixed_809 hfin hR with h0 | ⟨e, y0, he, hRe, hy0, hcases⟩
  · -- `R = O`: `σP = −P`
    have hneg : σ P = -P := by rw [eq_neg_iff_add_eq_zero, add_comm]; exact h0
    have hk := congrArg keyK hneg
    rw [hP, keyK_σ, keyK_neg] at hk
    simp only [Option.some.injEq, Prod.mk.injEq] at hk
    have h4 := case_O hz hsz hk.1
    have := int_eq_zero_of (p := 0) (q := 4 * (3188631432 - 1612052232) * u * v)
      (by push_cast; linear_combination h4)
    have h5 : (4 * (3188631432 - 1612052232) : ℤ) * (u * v) = 0 := by linear_combination this.2
    have huv : u * v = 0 := (mul_eq_zero.mp h5).resolve_left (by norm_num)
    exact (mul_eq_zero.mp huv).resolve_right hv
  · -- `R = (e, 0)`: `σP = R + (−P)`
    exfalso
    subst hy0
    have hσP : σ P = .some e 0 he + -P := by rw [← sub_eq_add_neg, ← hRe]; abel
    rw [hP] at hσP
    rcases hcases with rfl | rfl | rfl
    · -- `e = 0`: a negative definite form
      have hσ' := case_T (Ne.symm hX0) hσP
      have E1 : (X - 0) * (star X * (X - 0) - (X - 4800683664) * (X - 2659221832)
          - (4800683664 + 2659221832 - X) * (X - 0)) = 0 := by linear_combination hσ' + hcurve
      have E2 := (mul_eq_zero.mp E1).resolve_left (sub_ne_zero.mpr hX0)
      have E3 := case_e hz hsz E2
      have : ((2598712398696181824 * v ^ 2 + 10167370409138370624 * u ^ 2 : ℤ) : K) = 0 := by
        push_cast; linear_combination -E3
      have h6 : 2598712398696181824 * v ^ 2 + 10167370409138370624 * u ^ 2 = 0 := by
        exact_mod_cast this
      nlinarith [sq_nonneg u, mul_self_pos.mpr hv]
    · -- `e = 4800683664`: a negative definite form
      have hσ' := case_T (Ne.symm hX2) hσP
      have E1 : (X - 4800683664) * (star X * (X - 4800683664) - (X - 0) * (X - 2659221832)
          - (0 + 2659221832 - X) * (X - 4800683664)) = 0 := by linear_combination hσ' + hcurve
      have E2 := (mul_eq_zero.mp E1).resolve_left (sub_ne_zero.mpr hX2)
      have E3 := case_e hz hsz E2
      have : ((7681768435265730624 * v ^ 2 + 113110424823541824 * u ^ 2 : ℤ) : K) = 0 := by
        push_cast; linear_combination -E3
      have h6 : 7681768435265730624 * v ^ 2 + 113110424823541824 * u ^ 2 = 0 := by
        exact_mod_cast this
      nlinarith [sq_nonneg u, mul_self_pos.mpr hv]
    · -- `e = 2659221832`: a positive definite form
      have hσ' := case_T (Ne.symm hX3) hσP
      have E1 : (X - 2659221832) * (star X * (X - 2659221832) - (X - 0) * (X - 4800683664)
          - (0 + 4800683664 - X) * (X - 2659221832)) = 0 := by linear_combination hσ' + hcurve
      have E2 := (mul_eq_zero.mp E1).resolve_left (sub_ne_zero.mpr hX3)
      have E3 := case_e hz hsz E2
      have : ((5974896580621276224 * v ^ 2 + 6791186227213276224 * u ^ 2 : ℤ) : K) = 0 := by
        push_cast; linear_combination E3
      have h6 : 5974896580621276224 * v ^ 2 + 6791186227213276224 * u ^ 2 = 0 := by
        exact_mod_cast this
      nlinarith [sq_nonneg u, mul_self_pos.mpr hv]

end LeanRank.SecondDescent809

#print axioms LeanRank.SecondDescent809.finite_of_finrank_zero
#print axioms LeanRank.SecondDescent809.scale4_injective
#print axioms LeanRank.SecondDescent809.toF_injective
#print axioms LeanRank.SecondDescent809.finite_C809
#print axioms LeanRank.SecondDescent809.cardp5
#print axioms LeanRank.SecondDescent809.card_le_four
#print axioms LeanRank.SecondDescent809.points_809
#print axioms LeanRank.SecondDescent809.affine_809
#print axioms LeanRank.SecondDescent809.σ_σ
#print axioms LeanRank.SecondDescent809.fixed_809
#print axioms LeanRank.SecondDescent809.curve_of
#print axioms LeanRank.SecondDescent809.case_O
#print axioms LeanRank.SecondDescent809.case_e
#print axioms LeanRank.SecondDescent809.case_T
#print axioms LeanRank.SecondDescent809.core_809
