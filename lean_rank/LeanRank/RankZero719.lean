import LeanRank.RankZeroIsog
import LeanRank.RankZeroMaps
import MagicSquareOfSquares.G1Sigma

/-!
# Rank 0 of a second-descent curve for `719 : 161` (and `440 : 279`), by a 2-isogeny descent

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proof of
`NoMSS719.lean`, on which the census counts (719,161) and (440,279) as closed (`docs/DECISIONS.md`).

The route is X9's (`experiments/research-pairing/x9_plain_descent_routes/LEANABLE_ROUTES.md`, run 16;
reviewed by z46, `reports/z46.md`: holds, with the gaps stated there): for `S = 2k²`
(here `S = 719² + 161² = 2·521²`) the local step leaves the tuples of `t = 0` and `t = ∞`; in the case
`t = 0` the class of the quartic `Q = q₊·L3·L5` is `Q(0) ≡ 322`, and the chain's curve is `E⁽⁻¹⁾` of
`Y² = 322·q₊L3L5(s)` (rational root `s = 1`), in the model of `G1.quartic_root_weierstrass`:
`Einv719 : y² = x³ − c₂x² + c₁c₃x − c₁²c₄` (`quartic_719`, `Einv719_eq`).  That case split is not in
`SECOND_DESCENT_CHAIN.md`; this file proves only the rank-0 statement it needs.

* `W719 = Wc (−179676) 408405464644`, `y² = x(x² − 179676x + 408405464644)`; its 2-isogenous curve is
  `Wc 359352 (−1601338393600)`.  Certificates `cE` (classes of `2, 157, 241, 2698453`; allowed `1`,
  `b/4`) and `cF` (classes of `2, 5, 11, 719`; allowed `±1`; a table modulo `25`, Euler tests at `157`,
  `241` (`eulD`) and `719` (`eulV`)) give `DescentW`, `DescentW'`, and `E1RankGlue.cover` gives **`finrank_W719 = 0`**.
* `Einv719 ↦ W719`: `x ↦ x + 24004712312`, then `(x, y) ↦ (x/322², y/322³)`; injective maps of points.
  **`Einv719_finite`**, **`finrank_Einv719 : Module.finrank ℤ Einv719.Point = 0`**.
* X9's case `t = ∞`: `Einf719`, `E` of `Y² = 322·q₊L2L5(s)` (root `s = 1`), goes to the same curve by
  `x ↦ x − 5375185928`: **`Einf719_finite`**, **`finrank_Einf719`**.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.RankZeroIsog
open LeanRank.RankZeroMaps (Wg Wg_eq shift shift_injective finrank_eq_zero_of_finite Wc_isElliptic)
open MagicSquareOfSquares.E1Rank (Wc Good DescentW DescentW' cover finrank_eq_zero_of_cover T0
  T0_ne_zero T0_add_T0 Wc_eq some_eq)

namespace LeanRank.RankZero719

/-- The squares modulo `11`. -/
def sq11 : List ℤ := [0, 1, 3, 4, 5, 9]

/-- The squares modulo `16`. -/
def sq16 : List ℤ := [0, 1, 4, 9]

/-- The squares modulo `25`. -/
def sq25 : List ℤ := [0, 1, 4, 6, 9, 11, 14, 16, 19, 21, 24]

/-- The squares modulo `32`. -/
def sq32 : List ℤ := [0, 1, 4, 9, 16, 17, 25]

/-! ### 1. The two certificates -/

/-- `y² = x(x² − 179676x + 408405464644)`, `b = 2²·157·241·2698453`. -/
def cE : ICert where
  a := -179676
  b := 408405464644
  S := [2, 157, 241, 2698453]
  good := [1, 102101366161]
  tests := [.tab 2 16 sq16, .tab 2 32 sq32, .tab 11 11 sq11]

theorem cE_check : cE.check = true := by decide +kernel

theorem cE_tests : ∀ T ∈ cE.tests, T.OK := by
  intro T hT
  simp only [cE, List.mem_cons, List.not_mem_nil, or_false] at hT
  rcases hT with rfl | rfl | rfl <;> dsimp only [ITest.OK]
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 11 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩

/-- The 2-isogenous curve `y² = x(x² + 359352x − 1601338393600)`, `b = −2¹⁰·5²·11²·719²`. -/
def cF : ICert where
  a := 359352
  b := -1601338393600
  S := [2, 5, 11, 719]
  good := [1, -1]
  tests := [.tab 5 25 sq25, .eulD 157, .eulD 241, .eulV 719]

theorem cF_check : cF.check = true := by decide +kernel

theorem cF_tests : ∀ T ∈ cF.tests, T.OK := by
  intro T hT
  simp only [cF, List.mem_cons, List.not_mem_nil, or_false] at hT
  rcases hT with rfl | rfl | rfl | rfl <;> dsimp only [ITest.OK]
  · exact ⟨by simpa using int_prime 5 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by norm_num, by norm_num⟩
  · exact ⟨by norm_num, by norm_num⟩
  · exact ⟨by norm_num, by norm_num⟩

/-! ### 2. Rank 0 of `W719` -/

theorem good_W719 : Good (-179676 : ℚ) 408405464644 := ⟨by norm_num, by norm_num⟩

theorem hD : DescentW (-179676 : ℚ) 408405464644 := by
  have hg : ∀ d ∈ cE.good, d = 1 ∨ d = 102101366161 := by
    intro d hd
    simp only [cE, List.mem_cons, List.not_mem_nil, or_false] at hd
    exact hd
  have h := descentW_of cE cE_check cE_tests (by norm_num [cE])
    (cover_of_factor (F := [2, 2, 157, 241, 2698453]) (by norm_num) (by decide) (by decide))
    hg (k := 2) (by norm_num [cE])
  simpa [cE] using h

theorem hD' : DescentW' (-179676 : ℚ) 408405464644 := by
  have hg : ∀ d ∈ cF.good, d = 1 ∨ d = -1 := by
    intro d hd
    simp only [cF, List.mem_cons, List.not_mem_nil, or_false] at hd
    exact hd
  have h := descentW_of cF cF_check cF_tests (by norm_num [cF])
    (cover_of_factor (F := [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5, 5, 11, 11, 719, 719]) (by norm_num)
      (by decide) (by decide))
    hg (k := 1265440) (by norm_num [cF])
  simp only [cF] at h
  unfold DescentW'
  intro X Y hXY hX
  have h1 : Y ^ 2 = X * (X ^ 2 + ((359352 : ℤ) : ℚ) * X + ((-1601338393600 : ℤ) : ℚ)) := by
    rw [hXY]; push_cast; ring
  rcases h X Y h1 hX with ⟨v, hv⟩ | ⟨v, hv⟩
  · exact Or.inl ⟨v, hv⟩
  · refine Or.inr ⟨v, ?_⟩
    push_cast at hv
    linear_combination hv

/-- **`rank W719(ℚ) = 0`**, `W719 : y² = x(x² − 179676x + 408405464644)`. -/
theorem finrank_W719 : Module.finrank ℤ (Wc (-179676 : ℚ) 408405464644).Point = 0 := by
  have := Wc_isElliptic good_W719
  have : IsAddFG (Wc (-179676 : ℚ) 408405464644).Point := fg_point_of_numberField
  exact finrank_eq_zero_of_cover (T0_ne_zero good_W719) (T0_add_T0 good_W719)
    (cover good_W719 hD hD')

/-! ### 3. The chain's curve -/

/-- The coefficients of `322·(542882s² − 982080s + 542882)(161 + 719s)(1 − s)` at `s = 1 + h`. -/
def c1 : ℚ := -29379898240
def c2 : ℚ := -53384610552
def c3 : ℚ := -177835755832
def c4 : ℚ := -125686954876

theorem quartic_719 (h : ℚ) :
    322 * (542882 * (1 + h) ^ 2 - 2 * 491040 * (1 + h) + 542882) * (161 + 719 * (1 + h)) *
      (1 - (1 + h)) = c1 * h + c2 * h ^ 2 + c3 * h ^ 3 + c4 * h ^ 4 := by
  simp only [c1, c2, c3, c4]; ring

/-- The chain-style `E` of `Y² = 322·q₊L3L5(s)` at `719 : 161` (`G1.quartic_root_weierstrass`). -/
def E719 : Affine ℚ := Wg c2 (c1 * c3) (c1 ^ 2 * c4)

/-- **Its twist `E⁽⁻¹⁾`**, the curve of X9's case `t = 0`. -/
def Einv719 : Affine ℚ :=
  Wg 53384610552 5224796409777646535680 108490267198978559124570175897600

theorem Einv719_eq : Einv719 = Wg (-c2) (c1 * c3) (-(c1 ^ 2 * c4)) := by
  simp only [Einv719, c1, c2, c3, c4]; norm_num

theorem E719_point {s Y : ℚ} (hs : s ≠ 1)
    (hY : Y ^ 2 = 322 * (542882 * s ^ 2 - 2 * 491040 * s + 542882) * (161 + 719 * s) * (1 - s)) :
    E719.Equation (c1 / (s - 1)) (c1 * Y / (s - 1) ^ 2) := by
  rw [E719, Wg_eq]
  have hh : s - 1 ≠ 0 := sub_ne_zero.mpr hs
  have := MagicSquareOfSquares.G1.quartic_root_weierstrass c1 c2 c3 c4 (s - 1) Y hh
    (by rw [hY, ← quartic_719 (s - 1)]; ring)
  linear_combination this

/-! ### 4. `Einv719(ℚ)` is finite -/

/-- `(x, y) ↦ (x/c², y/c³)` from `Wc (c²a) (c⁴b)` to `Wc a b`. -/
noncomputable def scaleW {a b : ℚ} (c : ℚ) (hc : c ≠ 0) (G : Good a b) :
    (Wc (c ^ 2 * a) (c ^ 4 * b)).Point → (Wc a b).Point
  | .zero => 0
  | .some x y h => .some (x / c ^ 2) (y / c ^ 3) (G.ns (by
      have h1 := Wc_eq.mp h.1
      have hx : x = x / c ^ 2 * c ^ 2 := (div_mul_cancel₀ x (pow_ne_zero 2 hc)).symm
      have hy : y = y / c ^ 3 * c ^ 3 := (div_mul_cancel₀ y (pow_ne_zero 3 hc)).symm
      rw [hx, hy] at h1
      apply mul_left_cancel₀ (pow_ne_zero 6 hc)
      linear_combination h1))

theorem scaleW_injective {a b : ℚ} (c : ℚ) (hc : c ≠ 0) (G : Good a b) :
    Function.Injective (scaleW c hc G) := by
  rintro (_ | ⟨x, y, h⟩) (_ | ⟨x', y', h'⟩) hxy
  · rfl
  · simp only [scaleW] at hxy
    exact absurd hxy.symm (Point.some_ne_zero _)
  · simp only [scaleW] at hxy
    exact absurd hxy (Point.some_ne_zero _)
  · simp only [scaleW, Point.some.injEq] at hxy
    exact some_eq ((div_left_inj₀ (pow_ne_zero 2 hc)).mp hxy.1)
      ((div_left_inj₀ (pow_ne_zero 3 hc)).mp hxy.2)

theorem finite_of_finrank_Wc {a b : ℚ} (G : Good a b) (h : Module.finrank ℤ (Wc a b).Point = 0) :
    Finite (Wc a b).Point := by
  have := Wc_isElliptic G
  have : IsAddFG (Wc a b).Point := fg_point_of_numberField
  have ht : Module.IsTorsion ℤ (Wc a b).Point := Module.finrank_eq_zero_iff_isTorsion.mp h
  apply AddCommGroup.finite_of_fg_isAddTorsion
  intro P
  obtain ⟨z, hz⟩ := @ht P
  exact isOfFinAddOrder_iff_zsmul_eq_zero.mpr
    ⟨z, nonZeroDivisors.coe_ne_zero z, by rwa [Submonoid.smul_def] at hz⟩

theorem good_big : Good (-18629526384 : ℚ) 4390510612945460659264 := ⟨by norm_num, by norm_num⟩

theorem shift719_eq (x : ℚ) :
    x ^ 3 + 53384610552 * x ^ 2 + 5224796409777646535680 * x + 108490267198978559124570175897600
      = (x - (-24004712312)) * ((x - (-24004712312)) ^ 2 + (-18629526384) * (x - (-24004712312))
        + 4390510612945460659264) := by ring

/-- **`Einv719(ℚ)` is finite.** -/
theorem Einv719_finite : Finite Einv719.Point := by
  have h1 : Finite (Wc (-179676 : ℚ) 408405464644).Point := finite_of_finrank_Wc good_W719 finrank_W719
  have h2 : Finite (Wc ((322 : ℚ) ^ 2 * -179676) ((322 : ℚ) ^ 4 * 408405464644)).Point :=
    Finite.of_injective _ (scaleW_injective 322 (by norm_num) good_W719)
  have e : Wc ((322 : ℚ) ^ 2 * -179676) ((322 : ℚ) ^ 4 * 408405464644) =
      Wc (-18629526384 : ℚ) 4390510612945460659264 := by norm_num
  rw [e] at h2
  exact Finite.of_injective _ (shift_injective good_big shift719_eq)

/-- **`rank Einv719(ℚ) = 0`.** -/
theorem finrank_Einv719 : Module.finrank ℤ Einv719.Point = 0 :=
  finrank_eq_zero_of_finite Einv719_finite

/-! ### 5. X9's case `t = ∞`: `E` of `Y² = 322·q₊L2L5(s)` is isomorphic to `W719` -/

def d1 : ℚ := -29379898240
def d2 : ℚ := -34755084168
def d3 : ℚ := -159206229448
def d4 : ℚ := -28144088644

theorem quartic_719_inf (h : ℚ) :
    322 * (542882 * (1 + h) ^ 2 - 2 * 491040 * (1 + h) + 542882) * (719 + 161 * (1 + h)) *
      (1 - (1 + h)) = d1 * h + d2 * h ^ 2 + d3 * h ^ 3 + d4 * h ^ 4 := by
  simp only [d1, d2, d3, d4]; ring

/-- **The chain-style `E` of `Y² = 322·q₊L2L5(s)`** (rational root `s = 1`), X9's case `t = ∞`. -/
def Einf719 : Affine ℚ :=
  Wg (-34755084168) 4677462820356331371520 (-24293369984750414491037271654400)

theorem Einf719_eq : Einf719 = Wg d2 (d1 * d3) (d1 ^ 2 * d4) := by
  simp only [Einf719, d1, d2, d3, d4]; norm_num

theorem shift719inf_eq (x : ℚ) :
    x ^ 3 + (-34755084168) * x ^ 2 + 4677462820356331371520 * x +
      (-24293369984750414491037271654400)
      = (x - 5375185928) * ((x - 5375185928) ^ 2 + (-18629526384) * (x - 5375185928)
        + 4390510612945460659264) := by ring

/-- **`Einf719(ℚ)` is finite**, and its rank is 0. -/
theorem Einf719_finite : Finite Einf719.Point := by
  have h1 : Finite (Wc (-179676 : ℚ) 408405464644).Point := finite_of_finrank_Wc good_W719 finrank_W719
  have h2 : Finite (Wc ((322 : ℚ) ^ 2 * -179676) ((322 : ℚ) ^ 4 * 408405464644)).Point :=
    Finite.of_injective _ (scaleW_injective 322 (by norm_num) good_W719)
  have e : Wc ((322 : ℚ) ^ 2 * -179676) ((322 : ℚ) ^ 4 * 408405464644) =
      Wc (-18629526384 : ℚ) 4390510612945460659264 := by norm_num
  rw [e] at h2
  exact Finite.of_injective _ (shift_injective good_big shift719inf_eq)

theorem finrank_Einf719 : Module.finrank ℤ Einf719.Point = 0 :=
  finrank_eq_zero_of_finite Einf719_finite

end LeanRank.RankZero719

#print axioms LeanRank.RankZero719.cE_check
#print axioms LeanRank.RankZero719.cF_check
#print axioms LeanRank.RankZero719.hD
#print axioms LeanRank.RankZero719.hD'
#print axioms LeanRank.RankZero719.finrank_W719
#print axioms LeanRank.RankZero719.Einv719_eq
#print axioms LeanRank.RankZero719.E719_point
#print axioms LeanRank.RankZero719.Einv719_finite
#print axioms LeanRank.RankZero719.finrank_Einv719
#print axioms LeanRank.RankZero719.Einf719_eq
#print axioms LeanRank.RankZero719.Einf719_finite
#print axioms LeanRank.RankZero719.finrank_Einf719
