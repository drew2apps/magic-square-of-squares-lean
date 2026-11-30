import LeanRank.CensusClosure

/-!
# The second descent at `195 : 28`: steps 5, 6, 8 and 9 of `SECOND_DESCENT_CHAIN.md` in Lean

Written by an AI model (k2, run 16), not read by a person. Part of the end-to-end proof of `NoMSS195Final.lean`,
on which the census counts `(195,28)` and `(223,167)` as closed since run 16 (`docs/DECISIONS.md`).

`E : y² = x(x − 77618)(x − 49729)` (`curve 77618 49729`, the curve of L4's `RankZero195.finrank_195_28`) is
the Frey curve `y² = X(X + 223²)(X − 167²)` of `GaussDescent.quartic_b_frey` at `m : n = 195 : 28`, moved by
`x = X + 223²` (`77618 = 2·197² = 223² + 167²`, `49729 = 223²`). Everything below assumes **rank 0**,
`Module.finrank ℤ E(ℚ) = 0`, as the hypothesis `hrank` (it is L4's `finrank_195_28`; the end-to-end file
`NoMSS195.lean` supplies it).

* §1 `points_195`, `affine_195`: with rank 0, `E(ℚ)` is exactly `O, (0, 0), (77618, 0), (49729, 0)`
  (reduction at `3` is injective on torsion, M. Stoll's `ReductionAtPrime`, and `#Ẽ(𝔽₃) = 4`).
* §2 `K = ℚ(i)` as Mathlib's `QuadraticAlgebra ℚ (−1) 0`, `ι = i`, complex conjugation `star`.
* §3 the curve over `K` (`EK = E⁄K`), its points with Mathlib's group law, and conjugation
  `σ = Point.map star : E(K) → E(K)`, a group homomorphism with `σ ∘ σ = id`.
  **Step 6** (`fixed_195`): a point of `E(K)` fixed by `σ` is one of the four rational points.
  (The `−1`-part `E⁽⁻¹⁾(ℚ)` is not needed at `195 : 28`: the summand of rank 0 is `E` itself.)
* §4 **Steps 5, 8, 9** (`core_195`): integers `u, v, a, b` with `v ≠ 0`,
  `5460·(u² + v²)² = a² − b²` and `−37241·uv(u² + v²) = 2ab` (that is, `(a + ib)² = v⁴·Q_b(−iu/v)` for
  `Q_b = L1·L3·L5·L6` at `195 : 28`, L4's `GSqP 1 (Vb 195 28 u v)`) give `u = 0` or `u = ±v`.
  The point is `P = (z + 49729, Y)` with `z = 37241·(v − iu)/(v + iu)`, `Y = −74482(a + ib)/(v + iu)²`;
  `R = P + σP` is fixed by `σ` (rank 0 enters here), so `R ∈ {O, (0,0), (77618,0), (49729,0)}`, and
  `σP = R − P`. The four cases, **including the special points and the points of order 2** (chain
  risk 4): `R = O` gives `σP = −P`, so `x(σP) = x(P)`, so `uv = 0`; `R = (e, 0)` gives `x(σP) = x(R + (−P))`
  by Mathlib's addition law (the abscissa of `P` is never `e`: `z ∉ {0, −49729, 27889}` because `v ≠ 0`),
  so `u² = v²` for `e = 0, 77618`, and a contradiction for `e = 49729`. There is no other case: the torsion
  of `E(K)` is never used, only the four rational points.

No `sorry`, no `native_decide`; `decide +kernel` only for the reduction modulo `3`.
-/

open WeierstrassCurve WeierstrassCurve.Affine IsDedekindDomain IsDedekindDomain.HeightOneSpectrum
open LeanRank.RankZeroGen
open LeanRank.RankZero (intPrime intPrime_asIdeal residueZModAlgEquiv)

namespace LeanRank.SecondDescent195

/-! ### 1. The rational points of `E`, given rank `0` -/

instance : (curve 77618 49729).IsElliptic :=
  LeanRank.RankZeroGen.isElliptic (by decide) (by decide) (by decide)

/-- The integral model `y² = x³ − 127347x² + 3859865522x` of `E`. -/
def W₃ : WeierstrassCurve ℤ := ⟨0, -127347, 0, 3859865522, 0⟩

theorem map_W₃ : W₃.map (algebraMap ℤ ℚ) = curve 77618 49729 := by
  ext <;> norm_num [W₃, curve]

theorem Δ_W₃ : W₃.Δ = 16 * (77618 * 49729 * (77618 - 49729)) ^ 2 := by
  simp only [W₃, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
    WeierstrassCurve.b₆, WeierstrassCurve.b₈]
  ring

instance : Fact (Nat.Prime 3) := ⟨by norm_num⟩

instance : (redCurve (intPrime 3) W₃).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W₃.map (algebraMap ℤ (ℤ ⧸ (intPrime 3).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W₃]
  norm_num

/-- `E` modulo `3`: `y² = x³ + 2x`. -/
def Ep3 : WeierstrassCurve (ZMod 3) := ⟨0, 0, 0, 2, 0⟩

theorem base3 : ((W₃.toAffine ⁄ (ZMod 3) : WeierstrassCurve _)).toAffine = Ep3.toAffine := by
  ext <;> decide +kernel

/-- The reduction modulo `3` has `4` points. -/
theorem cardp3 : Fintype.card Ep3.toAffine.Point = 4 := by decide +kernel

theorem natCard_red3 : Nat.card (redCurve (intPrime 3) W₃).Point = 4 := by
  have e : (redCurve (intPrime 3) W₃).Point ≃+ Ep3.toAffine.Point :=
    (Point.mapEquiv (W' := W₃.toAffine) (residueZModAlgEquiv 3)).trans (Point.congr base3)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, cardp3]

/-- With rank `0`, reduction modulo `3` is injective on `E(ℚ)`. -/
theorem red3_injective (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) :
    Function.Injective (redHom (intPrime 3) map_W₃) := by
  intro P Q hPQ
  have h0 : red (intPrime 3) map_W₃ (P - Q) = 0 := by
    rw [← coe_redHom, map_sub]
    exact sub_eq_zero.mpr hPQ
  exact sub_eq_zero.mp (eq_zero_of_isOfFinAddOrder_of_red_eq_zero (intPrime 3) map_W₃
    (p := 3) Fact.out (Ideal.mem_span_singleton_self _)
    (by rw [intPrime_asIdeal, Ideal.span_singleton_pow, Ideal.mem_span_singleton]; norm_num)
    (LeanRank.CensusClosure.isOfFinAddOrder_of_finrank hrank _) h0)

theorem card_le_four (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) :
    Finite (curve 77618 49729).Point ∧ Nat.card (curve 77618 49729).Point ≤ 4 := by
  have : Finite (redCurve (intPrime 3) W₃).Point :=
    Finite.of_equiv _ ((Point.mapEquiv (W' := W₃.toAffine)
      (residueZModAlgEquiv 3)).trans (Point.congr base3)).toEquiv.symm
  have hinj := red3_injective hrank
  refine ⟨Finite.of_injective _ hinj, ?_⟩
  calc Nat.card (curve 77618 49729).Point ≤ Nat.card (redCurve (intPrime 3) W₃).Point :=
        Nat.card_le_card_of_injective _ hinj
    _ = 4 := natCard_red3

theorem ns {x y : ℚ} (h : y ^ 2 = x * (x - 77618) * (x - 49729)) :
    (curve 77618 49729).Nonsingular x y :=
  LeanRank.CensusClosure.ns (by push_cast; linear_combination h)

/-- The four rational points `O, (0, 0), (77618, 0), (49729, 0)`. -/
noncomputable def pts : Fin 4 → (curve 77618 49729).Point :=
  ![0, .some 0 0 (ns (by norm_num)), .some 77618 0 (ns (by norm_num)),
    .some 49729 0 (ns (by norm_num))]

theorem pts_injective : Function.Injective pts := by
  have : Function.Injective (LeanRank.CensusClosure.key ∘ pts) := by decide +kernel
  exact this.of_comp

/-- **With rank `0`, `E(ℚ)` is exactly the four points of order dividing `2`.** -/
theorem points_195 (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0)
    (P : (curve 77618 49729).Point) : ∃ i, pts i = P := by
  have := (card_le_four hrank).1
  exact (pts_injective.bijective_of_nat_card_le
    (by rw [Nat.card_fin]; exact (card_le_four hrank).2)).2 P

/-- **The affine rational points of `y² = x(x − 77618)(x − 49729)`**, given rank `0`. -/
theorem affine_195 (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) {x y : ℚ}
    (h : y ^ 2 = x * (x - 77618) * (x - 49729)) :
    (x = 0 ∧ y = 0) ∨ (x = 77618 ∧ y = 0) ∨ (x = 49729 ∧ y = 0) := by
  obtain ⟨i, hi⟩ := points_195 hrank (.some x y (ns h))
  have hk := congrArg LeanRank.CensusClosure.key hi
  fin_cases i <;> simp [pts, LeanRank.CensusClosure.key] at hk <;>
    obtain ⟨rfl, rfl⟩ := hk <;> simp

/-! ### 2. `K = ℚ(i)` -/

/-- `K = ℚ(i)`: Mathlib's `QuadraticAlgebra ℚ (−1) 0`, with `ι² = −1`. -/
abbrev K := QuadraticAlgebra ℚ (-1) 0

instance : Fact (∀ r : ℚ, r ^ 2 ≠ (-1) + 0 * r) := ⟨fun r h => by nlinarith [sq_nonneg r]⟩

example : Field K := inferInstance

/-- `ι = i`. -/
def ι : K := QuadraticAlgebra.omega

theorem ι_mul_ι : ι * ι = -1 := by
  unfold ι
  rw [QuadraticAlgebra.omega_mul_omega_eq_mk]
  ext <;> simp [QuadraticAlgebra.re_one, QuadraticAlgebra.im_one]

theorem star_ι : star ι = -ι := by
  unfold ι
  ext <;> simp

/-- An element `p + qι` with `p, q` integers vanishes only if `p = q = 0`. -/
theorem int_eq_zero_of {p q : ℤ} (h : (p : K) + (q : K) * ι = 0) : p = 0 ∧ q = 0 := by
  have h1 := congrArg QuadraticAlgebra.re h
  have h2 := congrArg QuadraticAlgebra.im h
  simp [ι] at h1 h2
  exact ⟨by exact_mod_cast h1, by exact_mod_cast h2⟩

/-- An element fixed by conjugation is rational. -/
theorem real_of_star {x : K} (h : star x = x) : x = algebraMap ℚ K x.re := by
  have him : x.im = 0 := by
    have := congrArg QuadraticAlgebra.im h
    simp at this
    linarith
  ext
  · rfl
  · exact him

/-! ### 3. `E` over `K`, and conjugation on its points -/

/-- `E` over `K`. -/
abbrev EK : Affine K := WeierstrassCurve.Affine.baseChange (curve 77618 49729) K

instance : EK.IsElliptic :=
  inferInstanceAs (((curve 77618 49729).map (algebraMap ℚ K)).IsElliptic)

theorem EK_a₁ : EK.a₁ = 0 := by
  show algebraMap ℚ K (curve 77618 49729).a₁ = 0
  norm_num [curve]

theorem EK_a₂ : EK.a₂ = -127347 := by
  show algebraMap ℚ K (curve 77618 49729).a₂ = -127347
  norm_num [curve]

theorem EK_a₃ : EK.a₃ = 0 := by
  show algebraMap ℚ K (curve 77618 49729).a₃ = 0
  norm_num [curve]

theorem EK_a₄ : EK.a₄ = 3859865522 := by
  show algebraMap ℚ K (curve 77618 49729).a₄ = 3859865522
  norm_num [curve]

theorem EK_a₆ : EK.a₆ = 0 := by
  show algebraMap ℚ K (curve 77618 49729).a₆ = 0
  norm_num [curve]

theorem EK_equation {x y : K} (h : y ^ 2 = x * (x - 77618) * (x - 49729)) : EK.Equation x y := by
  rw [Affine.equation_iff, EK_a₁, EK_a₂, EK_a₃, EK_a₄, EK_a₆]
  linear_combination h

theorem EK_negY (x y : K) : EK.negY x y = -y := by
  simp only [WeierstrassCurve.Affine.negY, EK_a₁, EK_a₃]
  ring

theorem EK_addX (x₁ x₂ ℓ : K) : EK.addX x₁ x₂ ℓ = ℓ ^ 2 + 127347 - x₁ - x₂ := by
  simp only [WeierstrassCurve.Affine.addX, EK_a₁, EK_a₂]
  ring

/-- Complex conjugation on `E(K)`: Mathlib's `Point.map` for the `ℚ`-algebra automorphism `star`. -/
noncomputable def σ : EK.Point →+ EK.Point :=
  Point.map (W' := curve 77618 49729) (QuadraticAlgebra.starAlgEquiv : K ≃ₐ[ℚ] K).toAlgHom

/-- Coordinates of a point of `E(K)` (`none` for `O`). -/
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

/-- **Step 6 at `195 : 28`**: a point of `E(K)` fixed by conjugation is one of the four rational
points `O, (0, 0), (77618, 0), (49729, 0)` (given rank `0`). -/
theorem fixed_195 (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) {R : EK.Point}
    (hR : σ R = R) :
    R = 0 ∨ ∃ (x y : K) (h : EK.Nonsingular x y), R = .some x y h ∧ y = 0 ∧
      (x = 0 ∨ x = 77618 ∨ x = 49729) := by
  rcases R with _ | ⟨x, y, h⟩
  · left; rfl
  · right
    have hk := congrArg keyK hR
    rw [keyK_σ] at hk
    simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
    obtain ⟨hx, hy⟩ := hk
    have hx' := real_of_star hx
    have hy' := real_of_star hy
    have hE : (curve 77618 49729).Equation x.re y.re := by
      have h1 := h.1
      rw [hx', hy'] at h1
      exact ((curve 77618 49729).map_equation (algebraMap ℚ K).injective x.re y.re).mp h1
    rw [LeanRank.RankZeroGen.equation_iff'] at hE
    have hm := affine_195 hrank (x := x.re) (y := y.re) (by push_cast at hE; linear_combination hE)
    refine ⟨x, y, h, rfl, ?_⟩
    rcases hm with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inl (by rw [hx', h1, map_zero])⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inr (Or.inl (by rw [hx', h1]; norm_num))⟩
    · refine ⟨by rw [hy', h2, map_zero], Or.inr (Or.inr (by rw [hx', h1]; norm_num))⟩

/-- **Step 6, the `−1`-part** (not used at `195 : 28`, where the summand of rank `0` is `E` itself): a point
`(x, y)` of `E(K)` with `σP = −P` has `x` rational and `y = ι·y'` with `y'` rational, and `(−x, y')` lies on
the twist `E⁽⁻¹⁾ : y² = x(x + 77618)(x + 49729)` (the map `(x, y) ↦ (−x, −ιy)`, `SecondDescentIdentities.frey_twist`). -/
theorem minus_part {x y : K} (h : EK.Nonsingular x y) (hσ : σ (.some x y h) = -(.some x y h)) :
    ∃ x' y' : ℚ, x = algebraMap ℚ K x' ∧ y = ι * algebraMap ℚ K y' ∧
      y' ^ 2 = (-x') * ((-x') + 77618) * ((-x') + 49729) := by
  have hk := congrArg keyK hσ
  rw [keyK_σ, keyK_neg] at hk
  simp only [Option.some.injEq, Prod.mk.injEq] at hk
  obtain ⟨hx, hy⟩ := hk
  have hyre : y.re = 0 := by
    have := congrArg QuadraticAlgebra.re hy
    simp at this
    linarith
  have hy' : y = ι * algebraMap ℚ K y.im := by
    ext
    · show y.re = (0 : ℚ) * y.im + (-1) * 1 * 0
      rw [hyre]; ring
    · show y.im = (0 : ℚ) * 0 + 1 * y.im + 0 * 1 * 0
      ring
  have hx' := real_of_star hx
  refine ⟨x.re, y.im, hx', hy', ?_⟩
  have h1 := h.1
  rw [Affine.equation_iff, EK_a₁, EK_a₂, EK_a₃, EK_a₄, EK_a₆, hx', hy'] at h1
  apply (algebraMap ℚ K).injective
  simp only [map_pow, map_mul, map_add, map_neg, map_ofNat]
  linear_combination -h1 + (algebraMap ℚ K y.im) ^ 2 * ι_mul_ι

/-! ### 4. The point of a solution, and the four cases (steps 5, 8, 9) -/

section algebra

variable {u v a b z Y : K}

/-- `(a + ιb)²` from the two integer equations of `GSqP 1 (Vb 195 28 u v)`. -/
theorem hab_of (h1 : 5460 * (u ^ 2 + v ^ 2) ^ 2 = a ^ 2 - b ^ 2)
    (h2 : -(37241 * u * v * (u ^ 2 + v ^ 2)) = 2 * a * b) :
    (a + ι * b) ^ 2 = 5460 * (u ^ 2 + v ^ 2) ^ 2 + ι * (-(37241 * u * v * (u ^ 2 + v ^ 2))) := by
  linear_combination -h1 - ι * h2 + b ^ 2 * ι_mul_ι

/-- **Step 5**: `(z + 49729, Y)` lies on `y² = x(x − 77618)(x − 49729)`. -/
theorem curve_of (hN : v + ι * u ≠ 0) (hz : z * (v + ι * u) = 37241 * (v - ι * u))
    (hY : Y * (v + ι * u) ^ 2 = -74482 * (a + ι * b))
    (hab : (a + ι * b) ^ 2 = 5460 * (u ^ 2 + v ^ 2) ^ 2 + ι * (-(37241 * u * v * (u ^ 2 + v ^ 2)))) :
    Y ^ 2 = (z + 49729) * (z + 49729 - 77618) * (z + 49729 - 49729) := by
  have key : (v + ι * u) ^ 4 * (Y ^ 2 - (z + 49729) * (z + 49729 - 77618) * (z + 49729 - 49729)) = 0 := by
    linear_combination (Y * (v + ι * u) ^ 2 + -74482 * (a + ι * b)) * hY
      - ((v + ι * u) * ((z * (v + ι * u)) ^ 2 + (z * (v + ι * u)) * (37241 * (v - ι * u))
          + (37241 * (v - ι * u)) ^ 2 + 21840 * (v + ι * u) * (z * (v + ι * u) + 37241 * (v - ι * u))
          - 1386892081 * (v + ι * u) ^ 2)) * hz
      + 5547568324 * hab
      + (-5547568324 * u ^ 2 * (5460 * u ^ 2 * ι ^ 2 - 5460 * u ^ 2 + 37241 * u * v * ι
          - 10920 * v ^ 2)) * ι_mul_ι
  rcases mul_eq_zero.mp key with h | h
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h) hN
  · exact sub_eq_zero.mp h

/-- `x(σP)·x(P) = 37241²` in the coordinate `z = x − 49729`. -/
theorem hzz_of (hN : v + ι * u ≠ 0) (hN' : v - ι * u ≠ 0) (hz : z * (v + ι * u) = 37241 * (v - ι * u))
    (hsz : star z * (v - ι * u) = 37241 * (v + ι * u)) : z * star z = 37241 ^ 2 := by
  have h : (z * star z - 37241 ^ 2) * ((v + ι * u) * (v - ι * u)) = 0 := by
    linear_combination (star z * (v - ι * u)) * hz + (37241 * (v - ι * u)) * hsz
  rcases mul_eq_zero.mp h with h | h
  · exact sub_eq_zero.mp h
  · exact absurd h (mul_ne_zero hN hN')

/-- Case `R = O`: `x(σP) = x(P)` forces `37241²·4uv·ι = 0`. -/
theorem case_O (hz : z * (v + ι * u) = 37241 * (v - ι * u)) (hzz : z * star z = 37241 ^ 2)
    (hzs : star z = z) : 37241 ^ 2 * 4 * u * v * ι = 0 := by
  linear_combination (z * (v + ι * u) + 37241 * (v - ι * u)) * hz - (v + ι * u) ^ 2 * hzz
    + z * (v + ι * u) ^ 2 * hzs

/-- Cases `R = (0, 0)`, `(77618, 0)`: `x(σP) = −x(P)` (in `z`) forces `2·37241²·(v² − u²) = 0`. -/
theorem case_final (hz : z * (v + ι * u) = 37241 * (v - ι * u)) (h3 : z ^ 2 = -37241 ^ 2) :
    2 * 37241 ^ 2 * (v ^ 2 - u ^ 2) = 0 := by
  linear_combination (-(z * (v + ι * u) + 37241 * (v - ι * u))) * hz + (v + ι * u) ^ 2 * h3
    + (-2 * 37241 ^ 2 * u ^ 2) * ι_mul_ι

theorem sq_of_neg (hzz : z * star z = 37241 ^ 2) (h : star z + z = 0) : z ^ 2 = -37241 ^ 2 := by
  linear_combination z * h - hzz

end algebra

/-- The common step of the cases `R = (e, 0)`: `σP = R + (−P)` and Mathlib's addition law give the
abscissa of `σP`, with `y` eliminated through the slope. -/
theorem case_T {z Y e : K} {he : EK.Nonsingular e 0} {hns : EK.Nonsingular (z + 49729) Y}
    (hx : e ≠ z + 49729) (h : σ (.some (z + 49729) Y hns) = .some e 0 he + -(.some (z + 49729) Y hns)) :
    (star z + 49729) * (e - (z + 49729)) ^ 2 =
      Y ^ 2 + (127347 - e - (z + 49729)) * (e - (z + 49729)) ^ 2 := by
  rw [Point.neg_some, Point.add_of_X_ne hx] at h
  have hk := congrArg keyK h
  rw [keyK_σ] at hk
  simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
  obtain ⟨hk1, -⟩ := hk
  have hℓ : EK.slope e (z + 49729) 0 (EK.negY (z + 49729) Y) * (e - (z + 49729)) = Y := by
    rw [slope_of_X_ne hx, div_mul_cancel₀ _ (sub_ne_zero.mpr hx), EK_negY]
    ring
  rw [EK_addX, star_add, star_ofNat] at hk1
  generalize EK.slope e (z + 49729) 0 (EK.negY (z + 49729) Y) = ℓ at hk1 hℓ
  linear_combination (e - (z + 49729)) ^ 2 * hk1 + (ℓ * (e - (z + 49729)) + Y) * hℓ

/-- **Steps 5, 8 and 9 at `195 : 28`.** Integers `u, v, a, b` with `v ≠ 0`,
`5460·(u² + v²)² = a² − b²` and `−37241·uv(u² + v²) = 2ab` (the conditions of `GSqP 1 (Vb 195 28 u v)`,
i.e. `(a + ib)² = v⁴·Q_b(−iu/v)`) have `u = 0` or `u = v` or `u = −v`, given rank `E(ℚ) = 0`. -/
theorem core_195 (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 5460 * (u ^ 2 + v ^ 2) ^ 2 = a ^ 2 - b ^ 2)
    (h2 : -(37241 * u * v * (u ^ 2 + v ^ 2)) = 2 * a * b) :
    u = 0 ∨ u = v ∨ u = -v := by
  have h1K : (5460 : K) * ((u : K) ^ 2 + (v : K) ^ 2) ^ 2 = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : -(37241 * (u : K) * (v : K) * ((u : K) ^ 2 + (v : K) ^ 2)) = 2 * (a : K) * (b : K) := by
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
  -- the point `P = (z + 49729, Y)`
  obtain ⟨z, hz⟩ : ∃ z : K, z * ((v : K) + ι * (u : K)) = 37241 * ((v : K) - ι * (u : K)) :=
    ⟨37241 * ((v : K) - ι * (u : K)) / ((v : K) + ι * (u : K)), div_mul_cancel₀ _ hN⟩
  obtain ⟨Y, hY⟩ : ∃ Y : K, Y * ((v : K) + ι * (u : K)) ^ 2 = -74482 * ((a : K) + ι * (b : K)) :=
    ⟨-74482 * ((a : K) + ι * (b : K)) / ((v : K) + ι * (u : K)) ^ 2,
      div_mul_cancel₀ _ (pow_ne_zero 2 hN)⟩
  have hcurve := curve_of hN hz hY (hab_of h1K h2K)
  have hns : EK.Nonsingular (z + 49729) Y :=
    EK.equation_iff_nonsingular.mp (EK_equation (by linear_combination hcurve))
  -- conjugation
  have hsN : star ((v : K) + ι * (u : K)) = (v : K) - ι * (u : K) := by
    rw [star_add, star_mul', star_intCast, star_intCast, star_ι]; ring
  have hsN' : star ((v : K) - ι * (u : K)) = (v : K) + ι * (u : K) := by
    rw [star_sub, star_mul', star_intCast, star_intCast, star_ι]; ring
  have hsz : star z * ((v : K) - ι * (u : K)) = 37241 * ((v : K) + ι * (u : K)) := by
    have := congrArg star hz
    rwa [star_mul', star_mul', hsN, hsN', star_ofNat] at this
  have hzz := hzz_of hN hN' hz hsz
  -- the special points: the abscissa of `P` is not that of a point of order 2
  have hz0 : z ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hz
    exact hN' ((mul_eq_zero.mp hz.symm).resolve_left (by norm_num))
  have hzα : z + 49729 ≠ 0 := by
    intro h0
    have hz' : (-49729 : K) * ((v : K) + ι * (u : K)) = 37241 * ((v : K) - ι * (u : K)) := by
      rw [← hz]; congr 1; linear_combination -h0
    have := int_eq_zero_of (p := -86970 * v) (q := -12488 * u) (by push_cast; linear_combination hz')
    exact hv (by linarith [this.1])
  have hzβ : z - 27889 ≠ 0 := by
    intro h0
    have hz' : (27889 : K) * ((v : K) + ι * (u : K)) = 37241 * ((v : K) - ι * (u : K)) := by
      rw [← hz]; congr 1; linear_combination -h0
    have := int_eq_zero_of (p := -9352 * v) (q := 65130 * u) (by push_cast; linear_combination hz')
    exact hv (by linarith [this.1])
  -- `R = P + σP` is fixed by `σ`
  obtain ⟨P, hP⟩ : ∃ P : EK.Point, P = .some (z + 49729) Y hns := ⟨_, rfl⟩
  have hR : σ (P + σ P) = P + σ P := by rw [map_add, σ_σ, add_comm]
  rcases fixed_195 hrank hR with h0 | ⟨e, y0, he, hRe, hy0, hcases⟩
  · -- `R = O`: `σP = −P`
    left
    have hneg : σ P = -P := by rw [eq_neg_iff_add_eq_zero, add_comm]; exact h0
    have hk := congrArg keyK hneg
    rw [hP, keyK_σ, keyK_neg] at hk
    simp only [Option.some.injEq, Prod.mk.injEq] at hk
    have hzs : star z = z := by
      have := hk.1
      rw [star_add, star_ofNat] at this
      linear_combination this
    have h4 := case_O hz hzz hzs
    have := int_eq_zero_of (p := 0) (q := 37241 ^ 2 * 4 * u * v) (by push_cast; linear_combination h4)
    have h5 : (37241 ^ 2 * 4 : ℤ) * (u * v) = 0 := by linear_combination this.2
    have huv : u * v = 0 := (mul_eq_zero.mp h5).resolve_left (by norm_num)
    exact (mul_eq_zero.mp huv).resolve_right hv
  · -- `R = (e, 0)`: `σP = R + (−P)`
    subst hy0
    have hσP : σ P = .some e 0 he + -P := by rw [← sub_eq_add_neg, ← hRe]; abel
    rw [hP] at hσP
    have hsq : u ^ 2 = v ^ 2 := by
      rcases hcases with rfl | rfl | rfl
      · -- `e = 0`
        have hσ' := case_T (Ne.symm hzα) hσP
        have E1 : (z + 49729) * ((star z + 49729) * (z + 49729) - (z - 27889) * z
            - (77618 - z) * (z + 49729)) = 0 := by linear_combination hσ' + hcurve
        have E2 := (mul_eq_zero.mp E1).resolve_left hzα
        have E3 : (49729 : K) * (star z + z) = 0 := by linear_combination E2 - hzz
        have E4 := sq_of_neg hzz ((mul_eq_zero.mp E3).resolve_left (by norm_num))
        have E5 := case_final hz E4
        have : (((2 * 37241 ^ 2 * (v ^ 2 - u ^ 2) : ℤ)) : K) = 0 := by
          push_cast; linear_combination E5
        have : 2 * 37241 ^ 2 * (v ^ 2 - u ^ 2) = 0 := by exact_mod_cast this
        linarith
      · -- `e = 77618`
        have hx : (77618 : K) ≠ z + 49729 := by
          intro h0; exact hzβ (by linear_combination -h0)
        have hσ' := case_T hx hσP
        have E1 : (z - 27889) * ((star z + 49729) * (z - 27889) - (z + 49729) * z
            + z * (z - 27889)) = 0 := by linear_combination hσ' + hcurve
        have E2 := (mul_eq_zero.mp E1).resolve_left hzβ
        have E3 : (-27889 : K) * (star z + z) = 0 := by linear_combination E2 - hzz
        have E4 := sq_of_neg hzz ((mul_eq_zero.mp E3).resolve_left (by norm_num))
        have E5 := case_final hz E4
        have : (((2 * 37241 ^ 2 * (v ^ 2 - u ^ 2) : ℤ)) : K) = 0 := by
          push_cast; linear_combination E5
        have : 2 * 37241 ^ 2 * (v ^ 2 - u ^ 2) = 0 := by exact_mod_cast this
        linarith
      · -- `e = 49729`: impossible
        have hx : (49729 : K) ≠ z + 49729 := by
          intro h0; exact hz0 (by linear_combination -h0)
        have hσ' := case_T hx hσP
        have E1 : z * ((star z + 49729) * z - (z + 49729) * (z - 27889) - (27889 - z) * z) = 0 := by
          linear_combination hσ' + hcurve
        have E2 := (mul_eq_zero.mp E1).resolve_left hz0
        have : (2 * 37241 ^ 2 : K) = 0 := by linear_combination E2 - hzz
        norm_num at this
    right
    have : (u - v) * (u + v) = 0 := by linear_combination hsq
    rcases mul_eq_zero.mp this with h | h
    · left; linarith
    · right; linarith

end LeanRank.SecondDescent195

#print axioms LeanRank.SecondDescent195.points_195
#print axioms LeanRank.SecondDescent195.affine_195
#print axioms LeanRank.SecondDescent195.int_eq_zero_of
#print axioms LeanRank.SecondDescent195.real_of_star
#print axioms LeanRank.SecondDescent195.σ_σ
#print axioms LeanRank.SecondDescent195.fixed_195
#print axioms LeanRank.SecondDescent195.minus_part
#print axioms LeanRank.SecondDescent195.curve_of
#print axioms LeanRank.SecondDescent195.case_T
#print axioms LeanRank.SecondDescent195.core_195
