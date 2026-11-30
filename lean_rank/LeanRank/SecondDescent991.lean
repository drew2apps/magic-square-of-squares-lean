import LeanRank.SecondDescent195

/-!
# The second descent at `991 : 263`, case `t = 0`: steps 5, 6, 8 and 9 in Lean

Written by an AI model (k6, run 17), not read by a person. Part of the proof of
`NoMSS991Final.lean`, on which the census counts `(991,263)` and `(627,364)` as closed since run 17 (`docs/DECISIONS.md`); separate Lean review R17M (run 17): holds (`reviews/review_r17m.md`).

X9's route (`experiments/research-pairing/x9_plain_descent_routes/LEANABLE_ROUTES.md`; round 14's NR-1,
`nine_ratios_routes/NR_LEMMA.md`): for `S = 991² + 263² = 2·725²` a solution `t = u/v` of the five-form system
has the tuple of `t = 0` (`u` even) or of `t = ∞` (`v` even). In the case `t = 0` the class of the quartic
`Q₀ = L1·L2·L3·L5 = (991 − 263s)(991 + 263s)(263 + 991s)(1 − s)` is `Q₀(0) ≡ 263`, so `−263·Q₀(s₀)` is a square in
`K = ℚ(i)` at `s₀ = −iu/v`, and the point lies on the Jacobian `Einv991` (K1, `RankZero991.lean`), which is
`C991 : y² = x(x − 42978642333)(x + 43697445792)` after `x ↦ (x + 63145210128)/4`. Here the point is put on
`C991` directly. Everything assumes **rank 0** of `C991(ℚ)` as the hypothesis `hrank` (it is K1's
`RankZero991.finrank_C991`; `NoMSS991Final.lean` supplies it).

* §1 `points_991`, `affine_991`: with rank 0, `C991(ℚ)` is exactly `O, (0, 0), (42978642333, 0),
  (−43697445792, 0)`: reduction is injective on `C991(ℚ)` at 17 and at 59 (M. Stoll's `ReductionAtPrime`), the
  reductions have 24 and 68 points (`decide +kernel` over `ZMod 17`, `ZMod 59`), so `#C991(ℚ)` divides
  `gcd(24, 68) = 4` (Lagrange, `AddSubgroup.card_dvd_of_injective`).
* §2 `C991` over `K` (`EK`), conjugation `σ`; **step 6** `fixed_991`: a point fixed by `σ` is one of the four.
* §3 **steps 5, 8, 9** (`core_991`): integers `u, v, a, b` with `v ≠ 0`, `u, v` coprime and
  `263·v⁴·Q₀(−iu/v) = (a + ib)²`, where `v⁴·Q₀(−iu/v) = (991²v² + 263²u²)·((263v² + 991u²) − 728·uv·i)`
  (`= N(α0)·conj(α8)·(v + iu)`, the class `263` of case `t = 0`), give `u = 0`. The point is `P = (X, Y)`,
  `X = (−59483748324·v + 15786302532·iu)/(v + iu)`, `Y = 37635025428·i·(a + ib)/(v + iu)²`; `R = P + σP` is
  fixed by `σ`, so `R` is one of the four points, and `σP = R − P`. `R = O` gives `u = 0`; `R = (0, 0)` and
  `R = (−43697445792, 0)` give a definite binary quadratic form in `u, v` equal to 0, so `v = 0`; `R = (42978642333, 0)`
  gives `342155633·v² = 150828133·u²`, impossible for coprime `u, v` (263 divides both). The special points:
  `X` is never the abscissa of a point of order 2 (`v ≠ 0`). Only the four rational points are used, no torsion
  of `C991(K)`.

Every `linear_combination` was first checked as a polynomial identity with sympy (a script of build agent K6, not in the repository).
No `sorry`, no `native_decide`; `decide +kernel` only for the reductions modulo 17 and 59 and the point list.
-/

open WeierstrassCurve WeierstrassCurve.Affine IsDedekindDomain IsDedekindDomain.HeightOneSpectrum
open LeanRank.RankZeroGen
open LeanRank.RankZero (intPrime intPrime_asIdeal residueZModAlgEquiv)
open LeanRank.SecondDescent195 (K ι ι_mul_ι star_ι int_eq_zero_of real_of_star)

namespace LeanRank.SecondDescent991

/-! ### 1. The rational points of `C991`, given rank `0` -/

instance : (curve 42978642333 (-43697445792)).IsElliptic :=
  LeanRank.RankZeroGen.isElliptic (by decide) (by decide) (by decide)

/-- The integral model `y² = x³ + 718803459x² − 1878056893560023912736x` of `C991`. -/
def W₉ : WeierstrassCurve ℤ := ⟨0, 718803459, 0, -1878056893560023912736, 0⟩

theorem map_W₉ : W₉.map (algebraMap ℤ ℚ) = curve 42978642333 (-43697445792) := by
  ext <;> norm_num [W₉, curve]

theorem Δ_W₉ : W₉.Δ = 16 * (42978642333 * (-43697445792) * (42978642333 - (-43697445792))) ^ 2 := by
  simp only [W₉, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
    WeierstrassCurve.b₆, WeierstrassCurve.b₈]
  ring

instance : Fact (Nat.Prime 17) := ⟨by norm_num⟩

instance : Fact (Nat.Prime 59) := ⟨by norm_num⟩

instance : (redCurve (intPrime 17) W₉).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W₉.map (algebraMap ℤ (ℤ ⧸ (intPrime 17).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W₉]
  norm_num

instance : (redCurve (intPrime 59) W₉).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W₉.map (algebraMap ℤ (ℤ ⧸ (intPrime 59).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W₉]
  norm_num

/-- `C991` modulo `17`: `y² = x³ + 7x² + 7x`. -/
def Ep17 : WeierstrassCurve (ZMod 17) := ⟨0, 7, 0, 7, 0⟩

/-- `C991` modulo `59`: `y² = x³ + 28x² + 52x`. -/
def Ep59 : WeierstrassCurve (ZMod 59) := ⟨0, 28, 0, 52, 0⟩

theorem base17 : ((W₉.toAffine ⁄ (ZMod 17) : WeierstrassCurve _)).toAffine = Ep17.toAffine := by
  ext <;> decide +kernel

theorem base59 : ((W₉.toAffine ⁄ (ZMod 59) : WeierstrassCurve _)).toAffine = Ep59.toAffine := by
  ext <;> decide +kernel

/-- The reduction modulo `17` has `24` points. -/
theorem cardp17 : Fintype.card Ep17.toAffine.Point = 24 := by decide +kernel

/-- The reduction modulo `59` has `68` points. -/
theorem cardp59 : Fintype.card Ep59.toAffine.Point = 68 := by decide +kernel

theorem natCard_red17 : Nat.card (redCurve (intPrime 17) W₉).Point = 24 := by
  have e : (redCurve (intPrime 17) W₉).Point ≃+ Ep17.toAffine.Point :=
    (Point.mapEquiv (W' := W₉.toAffine) (residueZModAlgEquiv 17)).trans (Point.congr base17)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, cardp17]

theorem natCard_red59 : Nat.card (redCurve (intPrime 59) W₉).Point = 68 := by
  have e : (redCurve (intPrime 59) W₉).Point ≃+ Ep59.toAffine.Point :=
    (Point.mapEquiv (W' := W₉.toAffine) (residueZModAlgEquiv 59)).trans (Point.congr base59)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, cardp59]

/-- With rank `0`, reduction modulo `17` is injective on `C991(ℚ)`. -/
theorem red17_injective (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) :
    Function.Injective (redHom (intPrime 17) map_W₉) := by
  intro P Q hPQ
  have h0 : red (intPrime 17) map_W₉ (P - Q) = 0 := by
    rw [← coe_redHom, map_sub]
    exact sub_eq_zero.mpr hPQ
  exact sub_eq_zero.mp (eq_zero_of_isOfFinAddOrder_of_red_eq_zero (intPrime 17) map_W₉
    (p := 17) Fact.out (Ideal.mem_span_singleton_self _)
    (by rw [intPrime_asIdeal, Ideal.span_singleton_pow, Ideal.mem_span_singleton]; norm_num)
    (LeanRank.CensusClosure.isOfFinAddOrder_of_finrank hrank _) h0)

/-- With rank `0`, reduction modulo `59` is injective on `C991(ℚ)`. -/
theorem red59_injective (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) :
    Function.Injective (redHom (intPrime 59) map_W₉) := by
  intro P Q hPQ
  have h0 : red (intPrime 59) map_W₉ (P - Q) = 0 := by
    rw [← coe_redHom, map_sub]
    exact sub_eq_zero.mpr hPQ
  exact sub_eq_zero.mp (eq_zero_of_isOfFinAddOrder_of_red_eq_zero (intPrime 59) map_W₉
    (p := 59) Fact.out (Ideal.mem_span_singleton_self _)
    (by rw [intPrime_asIdeal, Ideal.span_singleton_pow, Ideal.mem_span_singleton]; norm_num)
    (LeanRank.CensusClosure.isOfFinAddOrder_of_finrank hrank _) h0)

/-- **`C991(ℚ)` is finite of order dividing `gcd(24, 68) = 4`**, given rank `0`. -/
theorem card_le_four (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) :
    Finite (curve 42978642333 (-43697445792)).Point ∧
      Nat.card (curve 42978642333 (-43697445792)).Point ≤ 4 := by
  have hfin : Finite (redCurve (intPrime 17) W₉).Point :=
    Finite.of_equiv _ ((Point.mapEquiv (W' := W₉.toAffine)
      (residueZModAlgEquiv 17)).trans (Point.congr base17)).toEquiv.symm
  have h17 := AddSubgroup.card_dvd_of_injective _ (red17_injective hrank)
  have h59 := AddSubgroup.card_dvd_of_injective _ (red59_injective hrank)
  rw [natCard_red17] at h17
  rw [natCard_red59] at h59
  have h4 : Nat.card (curve 42978642333 (-43697445792)).Point ∣ 4 := by
    have h := Nat.dvd_gcd h17 h59
    rwa [show Nat.gcd 24 68 = 4 by norm_num] at h
  exact ⟨Finite.of_injective _ (red17_injective hrank), Nat.le_of_dvd (by norm_num) h4⟩

theorem ns {x y : ℚ} (h : y ^ 2 = x * (x - 42978642333) * (x + 43697445792)) :
    (curve 42978642333 (-43697445792)).Nonsingular x y :=
  LeanRank.CensusClosure.ns (by push_cast; linear_combination h)

/-- The four rational points `O, (0, 0), (42978642333, 0), (−43697445792, 0)`. -/
noncomputable def pts : Fin 4 → (curve 42978642333 (-43697445792)).Point :=
  ![0, .some 0 0 (ns (by norm_num)), .some 42978642333 0 (ns (by norm_num)),
    .some (-43697445792) 0 (ns (by norm_num))]

theorem pts_injective : Function.Injective pts := by
  have : Function.Injective (LeanRank.CensusClosure.key ∘ pts) := by decide +kernel
  exact this.of_comp

/-- **With rank `0`, `C991(ℚ)` is exactly the four points of order dividing `2`.** -/
theorem points_991 (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0)
    (P : (curve 42978642333 (-43697445792)).Point) : ∃ i, pts i = P := by
  have := (card_le_four hrank).1
  exact (pts_injective.bijective_of_nat_card_le
    (by rw [Nat.card_fin]; exact (card_le_four hrank).2)).2 P

/-- **The affine rational points of `y² = x(x − 42978642333)(x + 43697445792)`**, given rank `0`. -/
theorem affine_991 (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) {x y : ℚ}
    (h : y ^ 2 = x * (x - 42978642333) * (x + 43697445792)) :
    (x = 0 ∧ y = 0) ∨ (x = 42978642333 ∧ y = 0) ∨ (x = -43697445792 ∧ y = 0) := by
  obtain ⟨i, hi⟩ := points_991 hrank (.some x y (ns h))
  have hk := congrArg LeanRank.CensusClosure.key hi
  fin_cases i <;> simp [pts, LeanRank.CensusClosure.key] at hk <;>
    obtain ⟨rfl, rfl⟩ := hk <;> norm_num

/-! ### 2. `C991` over `K = ℚ(i)`, and conjugation on its points (step 6) -/

/-- `C991` over `K`. -/
abbrev EK : Affine K := WeierstrassCurve.Affine.baseChange (curve 42978642333 (-43697445792)) K

instance : EK.IsElliptic :=
  inferInstanceAs (((curve 42978642333 (-43697445792)).map (algebraMap ℚ K)).IsElliptic)

theorem EK_a₁ : EK.a₁ = 0 := by
  show algebraMap ℚ K (curve 42978642333 (-43697445792)).a₁ = 0
  norm_num [curve]

theorem EK_a₂ : EK.a₂ = 718803459 := by
  show algebraMap ℚ K (curve 42978642333 (-43697445792)).a₂ = 718803459
  norm_num [curve]

theorem EK_a₃ : EK.a₃ = 0 := by
  show algebraMap ℚ K (curve 42978642333 (-43697445792)).a₃ = 0
  norm_num [curve]

theorem EK_a₄ : EK.a₄ = -1878056893560023912736 := by
  show algebraMap ℚ K (curve 42978642333 (-43697445792)).a₄ = -1878056893560023912736
  norm_num [curve]

theorem EK_a₆ : EK.a₆ = 0 := by
  show algebraMap ℚ K (curve 42978642333 (-43697445792)).a₆ = 0
  norm_num [curve]

theorem EK_equation {x y : K} (h : y ^ 2 = x * (x - 42978642333) * (x + 43697445792)) :
    EK.Equation x y := by
  rw [Affine.equation_iff, EK_a₁, EK_a₂, EK_a₃, EK_a₄, EK_a₆]
  linear_combination h

theorem EK_negY (x y : K) : EK.negY x y = -y := by
  simp only [WeierstrassCurve.Affine.negY, EK_a₁, EK_a₃]
  ring

theorem EK_addX (x₁ x₂ ℓ : K) : EK.addX x₁ x₂ ℓ = ℓ ^ 2 - 718803459 - x₁ - x₂ := by
  simp only [WeierstrassCurve.Affine.addX, EK_a₁, EK_a₂]
  ring

/-- Complex conjugation on `C991(K)`: Mathlib's `Point.map` for the `ℚ`-algebra automorphism `star`. -/
noncomputable def σ : EK.Point →+ EK.Point :=
  Point.map (W' := curve 42978642333 (-43697445792)) (QuadraticAlgebra.starAlgEquiv : K ≃ₐ[ℚ] K).toAlgHom

/-- Coordinates of a point of `C991(K)` (`none` for `O`). -/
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

/-- **Step 6 at `991 : 263`**: a point of `C991(K)` fixed by conjugation is one of the four rational points
`O, (0, 0), (42978642333, 0), (−43697445792, 0)` (given rank `0`). -/
theorem fixed_991 (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) {R : EK.Point}
    (hR : σ R = R) :
    R = 0 ∨ ∃ (x y : K) (h : EK.Nonsingular x y), R = .some x y h ∧ y = 0 ∧
      (x = 0 ∨ x = 42978642333 ∨ x = -43697445792) := by
  rcases R with _ | ⟨x, y, h⟩
  · left; rfl
  · right
    have hk := congrArg keyK hR
    rw [keyK_σ] at hk
    simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
    obtain ⟨hx, hy⟩ := hk
    have hx' := real_of_star hx
    have hy' := real_of_star hy
    have hE : (curve 42978642333 (-43697445792)).Equation x.re y.re := by
      have h1 := h.1
      rw [hx', hy'] at h1
      exact ((curve 42978642333 (-43697445792)).map_equation (algebraMap ℚ K).injective x.re y.re).mp h1
    rw [LeanRank.RankZeroGen.equation_iff'] at hE
    have hm := affine_991 hrank (x := x.re) (y := y.re) (by push_cast at hE; linear_combination hE)
    refine ⟨x, y, h, rfl, ?_⟩
    rcases hm with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inl (by rw [hx', h1, map_zero])⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inr (Or.inl (by rw [hx', h1]; norm_num))⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inr (Or.inr (by rw [hx', h1]; norm_num))⟩

/-! ### 3. The point of a solution, and the four cases (steps 5, 8, 9) -/

section algebra

variable {u v a b X Y : K}

/-- `(a + ιb)²` from the two integer equations of the class `263` of `v⁴·Q₀(−iu/v)`. -/
theorem hab_of (h1 : 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (263 * v ^ 2 + 991 * u ^ 2)) = a ^ 2 - b ^ 2)
    (h2 : 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (-728 * u * v)) = 2 * a * b) :
    (a + ι * b) ^ 2 = 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (263 * v ^ 2 + 991 * u ^ 2))
      + ι * (263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (-728 * u * v))) := by
  linear_combination -h1 - ι * h2 + b ^ 2 * ι_mul_ι

/-- **Step 5**: `(X, Y)` lies on `y² = x(x − 42978642333)(x + 43697445792)`. -/
theorem curve_of (hN : v + ι * u ≠ 0)
    (hz : X * (v + ι * u) = -59483748324 * v + 15786302532 * ι * u)
    (hY : Y * (v + ι * u) ^ 2 = 37635025428 * ι * (a + ι * b))
    (hab : (a + ι * b) ^ 2 = 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (263 * v ^ 2 + 991 * u ^ 2))
      + ι * (263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (-728 * u * v)))) :
    Y ^ 2 = X * (X - 42978642333) * (X + 43697445792) := by
  have key : (v + ι * u) ^ 4 * (Y ^ 2 - X * (X - 42978642333) * (X + 43697445792)) = 0 := by
    linear_combination (Y * (v + ι * u) ^ 2 + 37635025428 * ι * (a + ι * b)) * hY
      - ((v + ι * u) * ((X * (v + ι * u)) ^ 2
          + (X * (v + ι * u)) * (-59483748324 * v + 15786302532 * ι * u)
          + (-59483748324 * v + 15786302532 * ι * u) ^ 2
          + 718803459 * (v + ι * u) * (X * (v + ι * u) + (-59483748324 * v + 15786302532 * ι * u))
          - 1878056893560023912736 * (v + ι * u) ^ 2)) * hz
      + 37635025428 ^ 2 * ι ^ 2 * hab
      + (25534380607647329412401441802768 * ι ^ 2 * u ^ 4
          - 266329248950049162340328693283456 * ι * u * v ^ 3
          + 96215099552009518812508854853776 * v ^ 4) * ι_mul_ι
  rcases mul_eq_zero.mp key with h | h
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h) hN
  · exact sub_eq_zero.mp h

/-- Case `R = O`: `x(σP) = x(P)` forces `4·(A − B)·uv·ι = 0` (`A = −59483748324`, `B = 15786302532`). -/
theorem case_O {Xs : K} (hz : X * (v + ι * u) = -59483748324 * v + 15786302532 * ι * u)
    (hsz : Xs * (v - ι * u) = -59483748324 * v - 15786302532 * ι * u) (hzs : Xs = X) :
    4 * (-59483748324 - 15786302532) * u * v * ι = 0 := by
  linear_combination (2 * v - 2 * ι * u) * hz + (-2 * ι * u - 2 * v) * hsz
    + (2 * ι * u + 2 * v) * (v - ι * u) * hzs

/-- The case `R = (e, 0)`, after the addition law: `(x(σP) − e)(x(P) − e) = (e − e')(e − e'')` and the two
Möbius expressions of `x(P)`, `x(σP)` give `cv·v² + cu·u² = 0`. -/
theorem case_e {Xs e e' e'' : K} (hz : X * (v + ι * u) = -59483748324 * v + 15786302532 * ι * u)
    (hsz : Xs * (v - ι * u) = -59483748324 * v - 15786302532 * ι * u)
    (E2 : Xs * (X - e) - (X - e') * (X - e'') - (e' + e'' - X) * (X - e) = 0) :
    ((-59483748324 - e) ^ 2 - (e - e') * (e - e'')) * v ^ 2
      + ((15786302532 - e) ^ 2 - (e - e') * (e - e'')) * u ^ 2 = 0 := by
  linear_combination (v + ι * u) * (v - ι * u) * E2 - (X * (v + ι * u) - e * (v + ι * u)) * hsz
    - ((-59483748324 - e) * v - (15786302532 - e) * ι * u) * hz
    + ((15786302532 - e) ^ 2 - (e - e') * (e - e'')) * u ^ 2 * ι_mul_ι

end algebra

/-- The common step of the cases `R = (e, 0)`: `σP = R + (−P)` and Mathlib's addition law give the
abscissa of `σP`, with `y` eliminated through the slope. -/
theorem case_T {X Y e : K} {he : EK.Nonsingular e 0} {hns : EK.Nonsingular X Y}
    (hx : e ≠ X) (h : σ (.some X Y hns) = .some e 0 he + -(.some X Y hns)) :
    star X * (e - X) ^ 2 = Y ^ 2 + (-718803459 - e - X) * (e - X) ^ 2 := by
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

/-- `342155633·v² = 150828133·u²` has no coprime solution: `263` would divide `v`, then `u`. -/
theorem no_coprime_263 {u v : ℤ} (hcop : IsCoprime u v)
    (h : 342155633 * v ^ 2 = 150828133 * u ^ 2) : False := by
  have hp : Prime (263 : ℤ) := by
    have := Nat.prime_iff_prime_int.mp (by norm_num : Nat.Prime 263)
    exact_mod_cast this
  have hv : (263 : ℤ) ∣ v := by
    have h1 : (263 : ℤ) ∣ 342155633 * v ^ 2 := ⟨573491 * u ^ 2, by linear_combination h⟩
    rcases hp.dvd_or_dvd h1 with h2 | h2
    · norm_num at h2
    · exact hp.dvd_of_dvd_pow h2
  obtain ⟨k, rfl⟩ := hv
  have hu : (263 : ℤ) ∣ u := by
    have h1 : (263 : ℤ) ∣ 573491 * u ^ 2 := by
      refine ⟨342155633 * k ^ 2, ?_⟩
      have h3 : (263 : ℤ) * (573491 * u ^ 2) = 263 * (263 * (342155633 * k ^ 2)) := by
        linear_combination -h
      exact mul_left_cancel₀ (by norm_num) h3
    rcases hp.dvd_or_dvd h1 with h2 | h2
    · norm_num at h2
    · exact hp.dvd_of_dvd_pow h2
  exact hp.not_isUnit (hcop.isUnit_of_dvd' hu (dvd_mul_right 263 k))

/-- **Steps 5, 8 and 9 at `991 : 263`, case `t = 0`.** Integers `u, v, a, b` with `v ≠ 0`, `u, v` coprime and
`263·v⁴·Q₀(−iu/v) = (a + ib)²` (the two integer equations below; `Q₀ = L1·L2·L3·L5`) have `u = 0`, given rank
`C991(ℚ) = 0`. -/
theorem core_991 (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) {u v a b : ℤ}
    (hv : v ≠ 0) (hcop : IsCoprime u v)
    (h1 : 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (263 * v ^ 2 + 991 * u ^ 2)) = a ^ 2 - b ^ 2)
    (h2 : 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (-728 * u * v)) = 2 * a * b) : u = 0 := by
  have h1K : (263 : K) * ((982081 * (v : K) ^ 2 + 69169 * (u : K) ^ 2) * (263 * (v : K) ^ 2 + 991 * (u : K) ^ 2))
      = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : (263 : K) * ((982081 * (v : K) ^ 2 + 69169 * (u : K) ^ 2) * (-728 * (u : K) * (v : K)))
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
  have hN' : (v : K) - ι * (u : K) ≠ 0 := fun h0 => hpos (by rw [← hNN, h0, mul_zero])
  -- the point `P = (X, Y)`
  obtain ⟨X, hz⟩ : ∃ X : K, X * ((v : K) + ι * (u : K)) =
      -59483748324 * (v : K) + 15786302532 * ι * (u : K) :=
    ⟨(-59483748324 * (v : K) + 15786302532 * ι * (u : K)) / ((v : K) + ι * (u : K)),
      div_mul_cancel₀ _ hN⟩
  obtain ⟨Y, hY⟩ : ∃ Y : K, Y * ((v : K) + ι * (u : K)) ^ 2 =
      37635025428 * ι * ((a : K) + ι * (b : K)) :=
    ⟨37635025428 * ι * ((a : K) + ι * (b : K)) / ((v : K) + ι * (u : K)) ^ 2,
      div_mul_cancel₀ _ (pow_ne_zero 2 hN)⟩
  have hcurve := curve_of hN hz hY (hab_of h1K h2K)
  have hns : EK.Nonsingular X Y := EK.equation_iff_nonsingular.mp (EK_equation hcurve)
  -- conjugation
  have hsz : star X * ((v : K) - ι * (u : K)) = -59483748324 * (v : K) - 15786302532 * ι * (u : K) := by
    have := congrArg star hz
    simp only [star_add, star_mul', star_neg, star_ofNat, star_intCast, star_ι] at this
    linear_combination this
  -- the special points: the abscissa of `P` is not that of a point of order 2
  have hXe : ∀ e : ℤ, e ≠ -59483748324 → X ≠ (e : K) := by
    intro e he h0
    rw [h0] at hz
    have := int_eq_zero_of (p := (e + 59483748324) * v) (q := (e - 15786302532) * u)
      (by push_cast; linear_combination hz)
    rcases mul_eq_zero.mp this.1 with h | h
    · exact he (by omega)
    · exact hv h
  have hX0 : X ≠ 0 := by
    have := hXe 0 (by norm_num)
    exact_mod_cast this
  have hX2 : X ≠ 42978642333 := by
    have := hXe 42978642333 (by norm_num)
    exact_mod_cast this
  have hX3 : X ≠ -43697445792 := by
    have := hXe (-43697445792) (by norm_num)
    exact_mod_cast this
  -- `R = P + σP` is fixed by `σ`
  obtain ⟨P, hP⟩ : ∃ P : EK.Point, P = .some X Y hns := ⟨_, rfl⟩
  have hR : σ (P + σ P) = P + σ P := by rw [map_add, σ_σ, add_comm]
  rcases fixed_991 hrank hR with h0 | ⟨e, y0, he, hRe, hy0, hcases⟩
  · -- `R = O`: `σP = −P`
    have hneg : σ P = -P := by rw [eq_neg_iff_add_eq_zero, add_comm]; exact h0
    have hk := congrArg keyK hneg
    rw [hP, keyK_σ, keyK_neg] at hk
    simp only [Option.some.injEq, Prod.mk.injEq] at hk
    have h4 := case_O hz hsz hk.1
    have := int_eq_zero_of (p := 0) (q := 4 * (-59483748324 - 15786302532) * u * v)
      (by push_cast; linear_combination h4)
    have h5 : (4 * (-59483748324 - 15786302532) : ℤ) * (u * v) = 0 := by linear_combination this.2
    have huv : u * v = 0 := (mul_eq_zero.mp h5).resolve_left (by norm_num)
    exact (mul_eq_zero.mp huv).resolve_right hv
  · -- `R = (e, 0)`: `σP = R + (−P)`
    exfalso
    subst hy0
    have hσP : σ P = .some e 0 he + -P := by rw [← sub_eq_add_neg, ← hRe]; abel
    rw [hP] at hσP
    rcases hcases with rfl | rfl | rfl
    · -- `e = 0`: a positive definite form
      have hσ' := case_T (Ne.symm hX0) hσP
      have E1 : (X - 0) * (star X * (X - 0) - (X - 42978642333) * (X - (-43697445792))
          - (42978642333 + (-43697445792) - X) * (X - 0)) = 0 := by linear_combination hσ' + hcurve
      have E2 := (mul_eq_zero.mp E1).resolve_left (sub_ne_zero.mpr hX0)
      have E3 := case_e hz hsz E2
      have : ((5416373208232996721712 * v ^ 2 + 2127264241191853523760 * u ^ 2 : ℤ) : K) = 0 := by
        push_cast; linear_combination E3
      have h6 : 5416373208232996721712 * v ^ 2 + 2127264241191853523760 * u ^ 2 = 0 := by
        exact_mod_cast this
      nlinarith [sq_nonneg u, mul_self_pos.mpr hv]
    · -- `e = 42978642333`: `342155633·v² = 150828133·u²`
      have hσ' := case_T (Ne.symm hX2) hσP
      have E1 : (X - 42978642333) * (star X * (X - 42978642333) - (X - 0) * (X - (-43697445792))
          - (0 + (-43697445792) - X) * (X - 42978642333)) = 0 := by linear_combination hσ' + hcurve
      have E2 := (mul_eq_zero.mp E1).resolve_left (sub_ne_zero.mpr hX2)
      have E3 := case_e hz hsz E2
      have : ((19796023375128 * (342155633 * v ^ 2 - 150828133 * u ^ 2) : ℤ) : K) = 0 := by
        push_cast; linear_combination E3
      have h6 : 19796023375128 * (342155633 * v ^ 2 - 150828133 * u ^ 2) = 0 := by
        exact_mod_cast this
      have h7 := (mul_eq_zero.mp h6).resolve_left (by norm_num)
      exact no_coprime_263 hcop (by linear_combination h7)
    · -- `e = −43697445792`: a negative definite form
      have hσ' := case_T (Ne.symm hX3) hσP
      have E1 : (X - (-43697445792)) * (star X * (X - (-43697445792)) - (X - 0) * (X - 42978642333)
          - (0 + 42978642333 - X) * (X - (-43697445792))) = 0 := by linear_combination hσ' + hcurve
      have E2 := (mul_eq_zero.mp E1).resolve_left (sub_ne_zero.mpr hX3)
      have E3 := case_e hz hsz E2
      have : ((3538316314672972808976 * v ^ 2 + 249207347631829611024 * u ^ 2 : ℤ) : K) = 0 := by
        push_cast; linear_combination -E3
      have h6 : 3538316314672972808976 * v ^ 2 + 249207347631829611024 * u ^ 2 = 0 := by
        exact_mod_cast this
      nlinarith [sq_nonneg u, mul_self_pos.mpr hv]

end LeanRank.SecondDescent991

#print axioms LeanRank.SecondDescent991.card_le_four
#print axioms LeanRank.SecondDescent991.points_991
#print axioms LeanRank.SecondDescent991.affine_991
#print axioms LeanRank.SecondDescent991.σ_σ
#print axioms LeanRank.SecondDescent991.fixed_991
#print axioms LeanRank.SecondDescent991.curve_of
#print axioms LeanRank.SecondDescent991.case_O
#print axioms LeanRank.SecondDescent991.case_e
#print axioms LeanRank.SecondDescent991.case_T
#print axioms LeanRank.SecondDescent991.no_coprime_263
#print axioms LeanRank.SecondDescent991.core_991
