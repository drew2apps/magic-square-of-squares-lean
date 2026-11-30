import LeanRank.SecondDescent195
import LeanRank.RankZeroMaps

/-!
# The second descent at `861 : 620`: steps 5, 6, 8 and 9 of `SECOND_DESCENT_CHAIN.md` in Lean

Written by an AI model (k10, run 17), not read by a person. The theorems here assume `hrank` (rank 0 of the
chain's curve); with it discharged by K8's `Descent861.finrank_E861` (`NoMSS861Final.lean`) the census counts
`(861,620)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). Separate Lean review r17m
(run 17): holds, given `hrank`.

The direct chain at `861 : 620` (`SECOND_DESCENT_CHAIN.md`; `S = 861² + 620² = 1061²`, square type): the class of the
quartic `Q = q₊·L2·L3` at a solution is `d = 713842 = 2(861² − 620²)` (L4's `CoverDescent.class_861_620`), and the
summand of rank 0 is `E⁽⁻¹⁾`, the Jacobian of the twist `−713842·Q`. Its Weierstrass model at the rational root
`s = −861/620` of `L2`, shifted so that the rational point of order 2 is `(0, 0)`, is exactly

`E0 = E1Rank.Wc A B : y² = x(x² + Ax + B)`, `A = 2289517201409088004`, `B = 1384466520307932706250913766056326404`

(K1's curve, from a script of build agent K1, not in the repository; the transformation was checked with sympy, by
a script of build agent K10, not in the repository;
`B = k²`, `k = 1176633553961441602`, and `A² − 4B < 0`, so `x² + Ax + B` has no rational root). Everything below
assumes **rank 0**, `Module.finrank ℤ E0(ℚ) = 0`, as the hypothesis `hrank` (builder K8's theorem, run 17, a full
2-descent over `ℚ × ℚ(i)`; the end-to-end file supplies it).

* §1 `points_861`, `affine_861`: with rank 0, `E0(ℚ) = {O, (0, 0)}`. Reduction is injective on `E0(ℚ)` at 11 and at
  17 (M. Stoll's `ReductionAtPrime`), the reductions have 12 and 20 points (`decide +kernel`), so `#E0(ℚ)` divides
  `gcd(12, 20) = 4` and every point `R` has `4R = O`. (Every good prime up to 113 gives a multiple of 4, so the gcd
  alone cannot give 2.) A point of order dividing 2 has `y = 0`, hence `x = 0` (`x² + Ax + B > 0`): `two_torsion`.
  And `2R = (0, 0)` is impossible (`not_half_T`): `R = (0, 0) − R` forces `x(R)² = B` (`E1Rank.add_T_some`), so
  `x = ±k` and `y² = k²(A ± 2k)`, but `A − 2k < 0` and `A + 2k = 4642784309331971208` lies strictly between
  `2154712117²` and `2154712118²`.
* §2 `E0` over `K = ℚ(i)` (`EK`), conjugation `σ = Point.map star`; **step 6** `fixed_861`: a point fixed by `σ`
  is `O` or `(0, 0)`.
* §3 **steps 5, 8, 9** (`core_861`): integers `u, v, a, b` with `v ≠ 0` and
  `713842·v⁴·Q(−iu/v) = (a + ib)²` (the two integer equations of `GSqP 713842 (V23 861 620 u v)`, L4's
  `class_861_620`) give `u = 0` or `u = ±v`. The point is `P = (X, Y)`,
  `X = (αv + βiu)/(861v − 620iu)`, `Y = c·i·(a + ib)/(861v − 620iu)²` (`α = −729512803456093793240`,
  `β = 1013081489960801219322`, `c = 620α + 861β = 419965224713471698027442`); `R = P + σP` is fixed by `σ`, so
  `R ∈ {O, (0, 0)}`, and `σP = R − P`. `R = O` gives `x(σP) = x(P)`, so `2c·uv = 0`; `R = (0, 0)` gives
  `x(σP)·x(P) = B` (the addition law; `x(P) ≠ 0` because `v ≠ 0`), so `K0·(u² − v²) = 0`,
  `K0 = 494145174894827649447782392294590076442084`. Only the two rational points are used, no torsion of `E0(K)`.

Every `linear_combination` was first checked as a polynomial identity with sympy (a script of build agent K10, not in the repository).
No `sorry`, no `native_decide`; `decide +kernel` only for the reductions modulo 11 and 17.
-/

open WeierstrassCurve WeierstrassCurve.Affine IsDedekindDomain IsDedekindDomain.HeightOneSpectrum
open LeanRank.RankZeroGen
open LeanRank.RankZero (intPrime intPrime_asIdeal residueZModAlgEquiv int_sq_of_rat_sq)
open LeanRank.SecondDescent195 (K ι ι_mul_ι star_ι int_eq_zero_of real_of_star)
open MagicSquareOfSquares.E1Rank (Wc Wc_eq Good some_eq)

namespace LeanRank.SecondDescent861

/-! ### 1. The rational points of `E0`, given rank `0` -/

/-- `E0 : y² = x(x² + Ax + B)`, `A = 2289517201409088004`, `B = 1384466520307932706250913766056326404`
(`E1Rank.Wc A B`). -/
abbrev E0 : Affine ℚ := Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404

theorem good : Good (2289517201409088004 : ℚ) 1384466520307932706250913766056326404 :=
  ⟨by norm_num, by norm_num⟩

instance : E0.IsElliptic := LeanRank.RankZeroMaps.Wc_isElliptic good

/-- The integral model of `E0`. -/
def W₁ : WeierstrassCurve ℤ := ⟨0, 2289517201409088004, 0, 1384466520307932706250913766056326404, 0⟩

theorem map_W₁ : W₁.map (algebraMap ℤ ℚ) = E0 := by
  ext <;> norm_num [W₁, Wc]

theorem Δ_W₁ : W₁.Δ = 16 * 1384466520307932706250913766056326404 ^ 2 *
    (2289517201409088004 ^ 2 - 4 * 1384466520307932706250913766056326404) := by
  simp only [W₁, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
    WeierstrassCurve.b₆, WeierstrassCurve.b₈]
  ring

instance : Fact (Nat.Prime 11) := ⟨by norm_num⟩

instance : Fact (Nat.Prime 17) := ⟨by norm_num⟩

instance : (redCurve (intPrime 11) W₁).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W₁.map (algebraMap ℤ (ℤ ⧸ (intPrime 11).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W₁]
  norm_num

instance : (redCurve (intPrime 17) W₁).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  change (W₁.map (algebraMap ℤ (ℤ ⧸ (intPrime 17).asIdeal))).Δ ≠ 0
  rw [Ne, map_Δ, Ideal.Quotient.algebraMap_eq, Ideal.Quotient.eq_zero_iff_mem,
    intPrime_asIdeal, Ideal.mem_span_singleton, Δ_W₁]
  norm_num

/-- `E0` modulo `11`: `y² = x³ + 2x² + 5x`. -/
def Ep11 : WeierstrassCurve (ZMod 11) := ⟨0, 2, 0, 5, 0⟩

/-- `E0` modulo `17`: `y² = x³ + 2x² + 16x`. -/
def Ep17 : WeierstrassCurve (ZMod 17) := ⟨0, 2, 0, 16, 0⟩

theorem base11 : ((W₁.toAffine ⁄ (ZMod 11) : WeierstrassCurve _)).toAffine = Ep11.toAffine := by
  ext <;> decide +kernel

theorem base17 : ((W₁.toAffine ⁄ (ZMod 17) : WeierstrassCurve _)).toAffine = Ep17.toAffine := by
  ext <;> decide +kernel

/-- The reduction modulo `11` has `12` points. -/
theorem cardp11 : Fintype.card Ep11.toAffine.Point = 12 := by decide +kernel

/-- The reduction modulo `17` has `20` points. -/
theorem cardp17 : Fintype.card Ep17.toAffine.Point = 20 := by decide +kernel

theorem natCard_red11 : Nat.card (redCurve (intPrime 11) W₁).Point = 12 := by
  have e : (redCurve (intPrime 11) W₁).Point ≃+ Ep11.toAffine.Point :=
    (Point.mapEquiv (W' := W₁.toAffine) (residueZModAlgEquiv 11)).trans (Point.congr base11)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, cardp11]

theorem natCard_red17 : Nat.card (redCurve (intPrime 17) W₁).Point = 20 := by
  have e : (redCurve (intPrime 17) W₁).Point ≃+ Ep17.toAffine.Point :=
    (Point.mapEquiv (W' := W₁.toAffine) (residueZModAlgEquiv 17)).trans (Point.congr base17)
  rw [Nat.card_congr e.toEquiv, Nat.card_eq_fintype_card, cardp17]

/-- With rank `0`, reduction modulo `11` is injective on `E0(ℚ)`. -/
theorem red11_injective (hrank : Module.finrank ℤ E0.Point = 0) :
    Function.Injective (redHom (intPrime 11) map_W₁) := by
  intro P Q hPQ
  have h0 : red (intPrime 11) map_W₁ (P - Q) = 0 := by
    rw [← coe_redHom, map_sub]
    exact sub_eq_zero.mpr hPQ
  exact sub_eq_zero.mp (eq_zero_of_isOfFinAddOrder_of_red_eq_zero (intPrime 11) map_W₁
    (p := 11) Fact.out (Ideal.mem_span_singleton_self _)
    (by rw [intPrime_asIdeal, Ideal.span_singleton_pow, Ideal.mem_span_singleton]; norm_num)
    (LeanRank.CensusClosure.isOfFinAddOrder_of_finrank hrank _) h0)

/-- With rank `0`, reduction modulo `17` is injective on `E0(ℚ)`. -/
theorem red17_injective (hrank : Module.finrank ℤ E0.Point = 0) :
    Function.Injective (redHom (intPrime 17) map_W₁) := by
  intro P Q hPQ
  have h0 : red (intPrime 17) map_W₁ (P - Q) = 0 := by
    rw [← coe_redHom, map_sub]
    exact sub_eq_zero.mpr hPQ
  exact sub_eq_zero.mp (eq_zero_of_isOfFinAddOrder_of_red_eq_zero (intPrime 17) map_W₁
    (p := 17) Fact.out (Ideal.mem_span_singleton_self _)
    (by rw [intPrime_asIdeal, Ideal.span_singleton_pow, Ideal.mem_span_singleton]; norm_num)
    (LeanRank.CensusClosure.isOfFinAddOrder_of_finrank hrank _) h0)

/-- **`E0(ℚ)` is finite of order dividing `gcd(12, 20) = 4`**, given rank `0`. -/
theorem card_dvd_four (hrank : Module.finrank ℤ E0.Point = 0) :
    Finite E0.Point ∧ Nat.card E0.Point ∣ 4 := by
  have h11 := AddSubgroup.card_dvd_of_injective _ (red11_injective hrank)
  have h17 := AddSubgroup.card_dvd_of_injective _ (red17_injective hrank)
  rw [natCard_red11] at h11
  rw [natCard_red17] at h17
  have : Finite (redCurve (intPrime 11) W₁).Point :=
    Finite.of_equiv _ ((Point.mapEquiv (W' := W₁.toAffine)
      (residueZModAlgEquiv 11)).trans (Point.congr base11)).toEquiv.symm
  refine ⟨Finite.of_injective _ (red11_injective hrank), ?_⟩
  have h := Nat.dvd_gcd h11 h17
  rwa [show Nat.gcd 12 20 = 4 by norm_num] at h

theorem ns {x y : ℚ} (h : y ^ 2 = x * (x ^ 2 + 2289517201409088004 * x + 1384466520307932706250913766056326404)) :
    E0.Nonsingular x y :=
  good.ns h

/-- The rational point `T = (0, 0)` of order `2`. -/
noncomputable def T0 : E0.Point := .some 0 0 (ns (by norm_num))

/-- `x² + Ax + B` has no rational root (`4B − A² > 0`). -/
theorem quad_pos (x : ℚ) : x ^ 2 + 2289517201409088004 * x + 1384466520307932706250913766056326404 ≠ 0 := by
  intro h
  nlinarith [sq_nonneg (2 * x + 2289517201409088004)]

theorem E0_negY (x y : ℚ) : E0.negY x y = -y := MagicSquareOfSquares.E1Rank.Wc_negY x y

theorem key_neg {x y : ℚ} (h : E0.Nonsingular x y) :
    LeanRank.CensusClosure.key (-(Point.some x y h)) = some (x, -y) := by
  show some (x, E0.negY x y) = some (x, -y)
  rw [E0_negY]

/-- **A rational point of order dividing `2` is `O` or `T = (0, 0)`.** -/
theorem two_torsion {Q : E0.Point} (h : Q + Q = 0) : Q = 0 ∨ Q = T0 := by
  rcases Q with _ | ⟨x, y, hq⟩
  · left; rfl
  · right
    have hneg : Point.some x y hq = -(Point.some x y hq) := eq_neg_of_add_eq_zero_left h
    have hk := congrArg LeanRank.CensusClosure.key hneg
    rw [key_neg] at hk
    have hk2 : (x, y) = (x, -y) := Option.some.inj hk
    have hy : y = 0 := by linarith [congrArg Prod.snd hk2]
    have hc := Wc_eq.mp hq.1
    rw [hy] at hc
    have hx : x = 0 := by
      have h0 : x * (x ^ 2 + 2289517201409088004 * x + 1384466520307932706250913766056326404) = 0 := by
        linear_combination -hc
      exact (mul_eq_zero.mp h0).resolve_right (quad_pos x)
    unfold T0
    exact some_eq hx hy

theorem T0_ne_zero : T0 ≠ 0 := by
  unfold T0
  exact Point.some_ne_zero _

/-- **`T = (0, 0)` is not `2R` for a rational point `R`.** -/
theorem not_half_T (R : E0.Point) : R + R ≠ T0 := by
  intro h
  rcases R with _ | ⟨x, y, hR⟩
  · exact T0_ne_zero (h.symm.trans (add_zero (0 : E0.Point)))
  · have hc := Wc_eq.mp hR.1
    by_cases hx : x = 0
    · -- `R = T`, and `T + T = T` would give `T = O`
      have hy : y = 0 := by
        rw [hx] at hc
        have : y ^ 2 = 0 := by linear_combination hc
        exact pow_eq_zero_iff two_ne_zero |>.mp this
      have hRT : Point.some x y hR = T0 := by unfold T0; exact some_eq hx hy
      rw [hRT] at h
      have h0 : T0 = 0 := by
        have := congrArg (fun z => z - T0) h
        simpa using this
      exact T0_ne_zero h0
    · -- `R = T − R`, so `x(R)² = B`
      have hns' : E0.Nonsingular x (-y) := ns (by linear_combination hc)
      have hnegR : -(Point.some x y hR) = Point.some x (-y) hns' := by
        rw [Point.neg_some]
        exact some_eq rfl (E0_negY x y)
      obtain ⟨x', y', h', hsum, hxx⟩ :=
        MagicSquareOfSquares.E1Rank.add_T_some (ns (by norm_num)) hns' hx
      have hR' : Point.some x y hR = Point.some x' y' h' := by
        rw [← hsum, ← hnegR]
        exact eq_neg_add_of_add_eq h
      have hk := congrArg LeanRank.CensusClosure.key hR'
      have hk2 : (x, y) = (x', y') := Option.some.inj hk
      have hxx' : x' = x := (congrArg Prod.fst hk2).symm
      rw [hxx'] at hxx
      have hy2 : y ^ 2 = 1384466520307932706250913766056326404 * (2289517201409088004 + 2 * x) := by
        linear_combination hc + (x + 2289517201409088004) * hxx
      have hpm : (x - 1176633553961441602) * (x + 1176633553961441602) = 0 := by
        linear_combination hxx
      rcases mul_eq_zero.mp hpm with h1 | h1
      · -- `x = k`: `(y/k)² = A + 2k`, which is not a square
        have hxk : x = 1176633553961441602 := by linarith
        rw [hxk] at hy2
        have hr : (y / 1176633553961441602) ^ 2 = ((4642784309331971208 : ℕ) : ℚ) := by
          rw [div_pow, hy2]; norm_num
        exact LeanRank.CensusClosure.not_sq_between (k := 2154712117) (by norm_num) (by norm_num) hr
      · -- `x = −k`: `y² = k²(A − 2k) < 0`
        have hxk : x = -1176633553961441602 := by linarith
        rw [hxk] at hy2
        nlinarith [sq_nonneg y]

/-- **With rank `0`, `E0(ℚ) = {O, (0, 0)}`.** -/
theorem points_861 (hrank : Module.finrank ℤ E0.Point = 0) (P : E0.Point) : P = 0 ∨ P = T0 := by
  have h4 : 4 • P = 0 :=
    (addOrderOf_dvd_iff_nsmul_eq_zero).mp ((addOrderOf_dvd_natCard P).trans (card_dvd_four hrank).2)
  have h2 : (P + P) + (P + P) = 0 :=
    calc (P + P) + (P + P) = 4 • P := by abel
      _ = 0 := h4
  rcases two_torsion h2 with h | h
  · exact two_torsion h
  · exact absurd h (not_half_T P)

/-- **The affine rational points of `y² = x(x² + Ax + B)`**, given rank `0`: only `(0, 0)`. -/
theorem affine_861 (hrank : Module.finrank ℤ E0.Point = 0) {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + 2289517201409088004 * x + 1384466520307932706250913766056326404)) :
    x = 0 ∧ y = 0 := by
  rcases points_861 hrank (.some x y (ns h)) with h0 | h0
  · exact absurd h0 (Point.some_ne_zero _)
  · unfold T0 at h0
    have hk := congrArg LeanRank.CensusClosure.key h0
    simp only [LeanRank.CensusClosure.key, Option.some.injEq, Prod.mk.injEq] at hk
    exact hk

/-! ### 2. `E0` over `K = ℚ(i)`, and conjugation on its points (step 6) -/

/-- `E0` over `K`. -/
abbrev EK : Affine K := WeierstrassCurve.Affine.baseChange E0 K

instance : EK.IsElliptic :=
  inferInstanceAs ((E0.map (algebraMap ℚ K)).IsElliptic)

theorem EK_a₁ : EK.a₁ = 0 := by
  show algebraMap ℚ K E0.a₁ = 0
  norm_num [Wc]

theorem EK_a₂ : EK.a₂ = 2289517201409088004 := by
  show algebraMap ℚ K E0.a₂ = 2289517201409088004
  norm_num [Wc]

theorem EK_a₃ : EK.a₃ = 0 := by
  show algebraMap ℚ K E0.a₃ = 0
  norm_num [Wc]

theorem EK_a₄ : EK.a₄ = 1384466520307932706250913766056326404 := by
  show algebraMap ℚ K E0.a₄ = 1384466520307932706250913766056326404
  norm_num [Wc]

theorem EK_a₆ : EK.a₆ = 0 := by
  show algebraMap ℚ K E0.a₆ = 0
  norm_num [Wc]

theorem EK_equation {x y : K}
    (h : y ^ 2 = x * (x ^ 2 + 2289517201409088004 * x + 1384466520307932706250913766056326404)) :
    EK.Equation x y := by
  rw [Affine.equation_iff, EK_a₁, EK_a₂, EK_a₃, EK_a₄, EK_a₆]
  linear_combination h

theorem EK_negY (x y : K) : EK.negY x y = -y := by
  simp only [WeierstrassCurve.Affine.negY, EK_a₁, EK_a₃]
  ring

theorem EK_addX (x₁ x₂ ℓ : K) : EK.addX x₁ x₂ ℓ = ℓ ^ 2 - 2289517201409088004 - x₁ - x₂ := by
  simp only [WeierstrassCurve.Affine.addX, EK_a₁, EK_a₂]
  ring

/-- Complex conjugation on `E0(K)`: Mathlib's `Point.map` for the `ℚ`-algebra automorphism `star`. -/
noncomputable def σ : EK.Point →+ EK.Point :=
  Point.map (W' := E0) (QuadraticAlgebra.starAlgEquiv : K ≃ₐ[ℚ] K).toAlgHom

/-- Coordinates of a point of `E0(K)` (`none` for `O`). -/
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

/-- **Step 6 at `861 : 620`**: a point of `E0(K)` fixed by conjugation is `O` or `(0, 0)` (given rank `0`). -/
theorem fixed_861 (hrank : Module.finrank ℤ E0.Point = 0) {R : EK.Point} (hR : σ R = R) :
    R = 0 ∨ ∃ (x y : K) (h : EK.Nonsingular x y), R = .some x y h ∧ y = 0 ∧ x = 0 := by
  rcases R with _ | ⟨x, y, h⟩
  · left; rfl
  · right
    have hk := congrArg keyK hR
    rw [keyK_σ] at hk
    simp only [keyK, Option.some.injEq, Prod.mk.injEq] at hk
    obtain ⟨hx, hy⟩ := hk
    have hx' := real_of_star hx
    have hy' := real_of_star hy
    have hE : E0.Equation x.re y.re := by
      have h1 := h.1
      rw [hx', hy'] at h1
      exact (E0.map_equation (algebraMap ℚ K).injective x.re y.re).mp h1
    have hm := affine_861 hrank (x := x.re) (y := y.re) (Wc_eq.mp hE)
    refine ⟨x, y, h, rfl, by rw [hy', hm.2, map_zero], by rw [hx', hm.1, map_zero]⟩

/-! ### 3. The point of a solution, and the two cases (steps 5, 8, 9) -/

section algebra

variable {u v a b X Y : K}

/-- `(a + ιb)²` from the two integer equations of `GSqP 713842 (V23 861 620 u v)`. -/
theorem hab_of
    (h1 : 713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4) = a ^ 2 - b ^ 2)
    (h2 : 713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)) = 2 * a * b) :
    (a + ι * b) ^ 2 = 713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4)
      + ι * (713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3))) := by
  linear_combination -h1 - ι * h2 + b ^ 2 * ι_mul_ι

/-- **Step 5**: `(X, Y)` lies on `E0 : y² = x(x² + Ax + B)`. -/
theorem curve_of (hN : 861 * v - 620 * ι * u ≠ 0)
    (hz : X * (861 * v - 620 * ι * u) = -729512803456093793240 * v + 1013081489960801219322 * ι * u)
    (hY : Y * (861 * v - 620 * ι * u) ^ 2 = 419965224713471698027442 * ι * (a + ι * b))
    (hab : (a + ι * b) ^ 2 =
      713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4)
        + ι * (713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)))) :
    Y ^ 2 = X * (X ^ 2 + 2289517201409088004 * X + 1384466520307932706250913766056326404) := by
  have key : (861 * v - 620 * ι * u) ^ 4 *
      (Y ^ 2 - X * (X ^ 2 + 2289517201409088004 * X + 1384466520307932706250913766056326404)) = 0 := by
    linear_combination (Y * (861 * v - 620 * ι * u) ^ 2 + 419965224713471698027442 * ι * (a + ι * b)) * hY
      - ((861 * v - 620 * ι * u) * ((X * (861 * v - 620 * ι * u)) ^ 2
          + (X * (861 * v - 620 * ι * u)) * (-729512803456093793240 * v + 1013081489960801219322 * ι * u)
          + (-729512803456093793240 * v + 1013081489960801219322 * ι * u) ^ 2
          + 2289517201409088004 * (861 * v - 620 * ι * u) *
              (X * (861 * v - 620 * ι * u) + (-729512803456093793240 * v + 1013081489960801219322 * ι * u))
          + 1384466520307932706250913766056326404 * (861 * v - 620 * ι * u) ^ 2)) * hz
      + 419965224713471698027442 ^ 2 * ι ^ 2 * hab
      + (75657914463096106255274895966677477194631542776515391650873979360 * ι ^ 2 * u ^ 4
          - 111571422930366364846432916383639680891831187890307606864628583688 * ι * u * v ^ 3
          + 75657914463096106255274895966677477194631542776515391650873979360 * v ^ 4) * ι_mul_ι
  rcases mul_eq_zero.mp key with h | h
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h) hN
  · exact sub_eq_zero.mp h

/-- Case `R = O`: `x(σP) = x(P)` forces `2c·uv·ι = 0`, `c = 620α + 861β`. -/
theorem case_O {Xs : K}
    (hz : X * (861 * v - 620 * ι * u) = -729512803456093793240 * v + 1013081489960801219322 * ι * u)
    (hsz : Xs * (861 * v + 620 * ι * u) = -729512803456093793240 * v - 1013081489960801219322 * ι * u)
    (hzs : Xs = X) : 2 * 419965224713471698027442 * u * v * ι = 0 := by
  linear_combination (-(861 * v + 620 * ι * u)) * hz + (861 * v - 620 * ι * u) * hsz
    + (-(861 * v - 620 * ι * u) * (861 * v + 620 * ι * u)) * hzs

/-- Case `R = (0, 0)`: `x(σP)·x(P) = B` and the two Möbius expressions give `K0·(u² − v²) = 0`. -/
theorem case_TT {Xs : K}
    (hz : X * (861 * v - 620 * ι * u) = -729512803456093793240 * v + 1013081489960801219322 * ι * u)
    (hsz : Xs * (861 * v + 620 * ι * u) = -729512803456093793240 * v - 1013081489960801219322 * ι * u)
    (hXX : Xs * X = 1384466520307932706250913766056326404) :
    494145174894827649447782392294590076442084 * (u ^ 2 - v ^ 2) = 0 := by
  linear_combination (-(-729512803456093793240 * v - 1013081489960801219322 * ι * u)) * hz
    + (-X * (861 * v - 620 * ι * u)) * hsz
    + ((861 * v - 620 * ι * u) * (861 * v + 620 * ι * u)) * hXX
    + 494145174894827649447782392294590076442084 * u ^ 2 * ι_mul_ι

end algebra

/-- The step of the case `R = (e, 0)`: `σP = R + (−P)` and Mathlib's addition law give the abscissa of `σP`,
with `y` eliminated through the slope. -/
theorem case_T {X Y e : K} {he : EK.Nonsingular e 0} {hns : EK.Nonsingular X Y}
    (hx : e ≠ X) (h : σ (.some X Y hns) = .some e 0 he + -(.some X Y hns)) :
    star X * (e - X) ^ 2 = Y ^ 2 + (-2289517201409088004 - e - X) * (e - X) ^ 2 := by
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

/-- **Steps 5, 8 and 9 at `861 : 620`.** Integers `u, v, a, b` with `v ≠ 0` and
`713842·v⁴·q₊L2L3(−iu/v) = (a + ib)²` (the two integer equations below, i.e. `GSqP 713842 (V23 861 620 u v)`) have
`u = 0`, `u = v` or `u = −v`, given rank `E0(ℚ) = 0`. -/
theorem core_861 (hrank : Module.finrank ℤ E0.Point = 0) {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4) = a ^ 2 - b ^ 2)
    (h2 : 713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)) = 2 * a * b) :
    u = 0 ∨ u = v ∨ u = -v := by
  have h1K : (713842 : K) * (600932384220 * (v : K) ^ 4 - 398277838358 * (u : K) ^ 2 * (v : K) ^ 2
      + 600932384220 * (u : K) ^ 4) = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : (713842 : K) * (886184633401 * ((u : K) ^ 3 * (v : K) - (u : K) * (v : K) ^ 3))
      = 2 * (a : K) * (b : K) := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h2
  -- `N = 861v − 620ιu`, `N' = 861v + 620ιu`, `N·N' = 861²v² + 620²u² ≠ 0`
  have hvu : 741321 * v ^ 2 + 384400 * u ^ 2 ≠ 0 := by
    intro h0
    have hv2 : v ^ 2 = 0 := by nlinarith [sq_nonneg u, sq_nonneg v]
    exact hv (pow_eq_zero_iff two_ne_zero |>.mp hv2)
  have hNN : (861 * (v : K) - 620 * ι * (u : K)) * (861 * (v : K) + 620 * ι * (u : K))
      = ((741321 * v ^ 2 + 384400 * u ^ 2 : ℤ) : K) := by
    push_cast
    linear_combination (-384400 * (u : K) ^ 2) * ι_mul_ι
  have hpos : ((741321 * v ^ 2 + 384400 * u ^ 2 : ℤ) : K) ≠ 0 := by exact_mod_cast hvu
  have hN : 861 * (v : K) - 620 * ι * (u : K) ≠ 0 := fun h0 => hpos (by rw [← hNN, h0, zero_mul])
  have hN' : 861 * (v : K) + 620 * ι * (u : K) ≠ 0 := fun h0 => hpos (by rw [← hNN, h0, mul_zero])
  -- the point `P = (X, Y)`
  obtain ⟨X, hz⟩ : ∃ X : K, X * (861 * (v : K) - 620 * ι * (u : K)) =
      -729512803456093793240 * (v : K) + 1013081489960801219322 * ι * (u : K) :=
    ⟨(-729512803456093793240 * (v : K) + 1013081489960801219322 * ι * (u : K)) /
      (861 * (v : K) - 620 * ι * (u : K)), div_mul_cancel₀ _ hN⟩
  obtain ⟨Y, hY⟩ : ∃ Y : K, Y * (861 * (v : K) - 620 * ι * (u : K)) ^ 2 =
      419965224713471698027442 * ι * ((a : K) + ι * (b : K)) :=
    ⟨419965224713471698027442 * ι * ((a : K) + ι * (b : K)) / (861 * (v : K) - 620 * ι * (u : K)) ^ 2,
      div_mul_cancel₀ _ (pow_ne_zero 2 hN)⟩
  have hcurve := curve_of hN hz hY (hab_of h1K h2K)
  have hns : EK.Nonsingular X Y := EK.equation_iff_nonsingular.mp (EK_equation hcurve)
  -- conjugation
  have hsz : star X * (861 * (v : K) + 620 * ι * (u : K)) =
      -729512803456093793240 * (v : K) - 1013081489960801219322 * ι * (u : K) := by
    have := congrArg star hz
    simp only [star_add, star_sub, star_mul', star_neg, star_ofNat, star_intCast, star_ι] at this
    linear_combination this
  -- the special point: the abscissa of `P` is not `0`
  have hX0 : X ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hz
    have := int_eq_zero_of (p := -729512803456093793240 * v) (q := 1013081489960801219322 * u)
      (by push_cast; linear_combination -hz)
    exact hv (by linarith [this.1])
  -- `R = P + σP` is fixed by `σ`
  obtain ⟨P, hP⟩ : ∃ P : EK.Point, P = .some X Y hns := ⟨_, rfl⟩
  have hR : σ (P + σ P) = P + σ P := by rw [map_add, σ_σ, add_comm]
  rcases fixed_861 hrank hR with h0 | ⟨e, y0, he, hRe, hy0, he0⟩
  · -- `R = O`: `σP = −P`, so `uv = 0`
    left
    have hneg : σ P = -P := by rw [eq_neg_iff_add_eq_zero, add_comm]; exact h0
    have hk := congrArg keyK hneg
    rw [hP, keyK_σ, keyK_neg] at hk
    simp only [Option.some.injEq, Prod.mk.injEq] at hk
    have h4 := case_O hz hsz hk.1
    have := int_eq_zero_of (p := 0) (q := 2 * 419965224713471698027442 * u * v)
      (by push_cast; linear_combination h4)
    have h5 : (2 * 419965224713471698027442 : ℤ) * (u * v) = 0 := by linear_combination this.2
    have huv : u * v = 0 := (mul_eq_zero.mp h5).resolve_left (by norm_num)
    exact (mul_eq_zero.mp huv).resolve_right hv
  · -- `R = (0, 0)`: `σP = R + (−P)`, so `u² = v²`
    right
    subst hy0
    subst he0
    have hσP : σ P = .some 0 0 he + -P := by rw [← sub_eq_add_neg, ← hRe]; abel
    rw [hP] at hσP
    have hσ' := case_T (Ne.symm hX0) hσP
    have E1 : X * (star X * X - 1384466520307932706250913766056326404) = 0 := by
      linear_combination hσ' + hcurve
    have E2 : star X * X = 1384466520307932706250913766056326404 :=
      sub_eq_zero.mp ((mul_eq_zero.mp E1).resolve_left hX0)
    have E3 := case_TT hz hsz E2
    have : ((494145174894827649447782392294590076442084 * (u ^ 2 - v ^ 2) : ℤ) : K) = 0 := by
      push_cast; linear_combination E3
    have h6 : 494145174894827649447782392294590076442084 * (u ^ 2 - v ^ 2) = 0 := by exact_mod_cast this
    have h7 := (mul_eq_zero.mp h6).resolve_left (by norm_num)
    have : (u - v) * (u + v) = 0 := by linear_combination h7
    rcases mul_eq_zero.mp this with h | h
    · left; linarith
    · right; linarith

end LeanRank.SecondDescent861

#print axioms LeanRank.SecondDescent861.good
#print axioms LeanRank.SecondDescent861.map_W₁
#print axioms LeanRank.SecondDescent861.Δ_W₁
#print axioms LeanRank.SecondDescent861.base11
#print axioms LeanRank.SecondDescent861.base17
#print axioms LeanRank.SecondDescent861.cardp11
#print axioms LeanRank.SecondDescent861.cardp17
#print axioms LeanRank.SecondDescent861.natCard_red11
#print axioms LeanRank.SecondDescent861.natCard_red17
#print axioms LeanRank.SecondDescent861.red11_injective
#print axioms LeanRank.SecondDescent861.red17_injective
#print axioms LeanRank.SecondDescent861.card_dvd_four
#print axioms LeanRank.SecondDescent861.ns
#print axioms LeanRank.SecondDescent861.quad_pos
#print axioms LeanRank.SecondDescent861.E0_negY
#print axioms LeanRank.SecondDescent861.key_neg
#print axioms LeanRank.SecondDescent861.two_torsion
#print axioms LeanRank.SecondDescent861.T0_ne_zero
#print axioms LeanRank.SecondDescent861.not_half_T
#print axioms LeanRank.SecondDescent861.points_861
#print axioms LeanRank.SecondDescent861.affine_861
#print axioms LeanRank.SecondDescent861.EK_a₁
#print axioms LeanRank.SecondDescent861.EK_a₂
#print axioms LeanRank.SecondDescent861.EK_a₃
#print axioms LeanRank.SecondDescent861.EK_a₄
#print axioms LeanRank.SecondDescent861.EK_a₆
#print axioms LeanRank.SecondDescent861.EK_equation
#print axioms LeanRank.SecondDescent861.EK_negY
#print axioms LeanRank.SecondDescent861.EK_addX
#print axioms LeanRank.SecondDescent861.keyK_injective
#print axioms LeanRank.SecondDescent861.σ_some
#print axioms LeanRank.SecondDescent861.keyK_σ
#print axioms LeanRank.SecondDescent861.keyK_neg
#print axioms LeanRank.SecondDescent861.σ_σ
#print axioms LeanRank.SecondDescent861.fixed_861
#print axioms LeanRank.SecondDescent861.hab_of
#print axioms LeanRank.SecondDescent861.curve_of
#print axioms LeanRank.SecondDescent861.case_O
#print axioms LeanRank.SecondDescent861.case_TT
#print axioms LeanRank.SecondDescent861.case_T
#print axioms LeanRank.SecondDescent861.core_861
