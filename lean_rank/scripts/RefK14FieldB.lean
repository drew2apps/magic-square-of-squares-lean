import LeanRank.M3K14Web
import Mathlib.Algebra.TrivSqZeroExt.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.RingTheory.Localization.FractionRing
import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.Algebra.CharP.Algebra

/-!
# REFK14: a control for K14's `web_derivation` over a FIELD (variant B)

Written by an AI model (refk14, run 20); not read by a person. Not part of the library. Must COMPILE.
K14's controls exercise `web_derivation_dom` in the domain `ℚ⟦X⟧` only ("Mathlib has no field with a non-zero
derivation ready-made"). `web_control_generic`: in any field of characteristic 0 with a derivation `dX` and `dX x = 1`
(and three quadratics non-zero at `x`), `web_derivation` itself applies to `Γ+`. Then `d/dX` is built on
`ℚ(X) = FractionRing ℚ[X]` (`p ↦ p + p'ε` into the dual numbers, extended by `IsLocalization.lift`) and the generic
control is instantiated there. `c7_alg'` is K14's `c7_alg` (M3K14Checks.lean), copied.
-/

set_option autoImplicit false

open Polynomial LeanRank.M3Identities LeanRank.M3K14

namespace RefK14FieldB

/-- `F(a, p, u)` of identity (3). -/
def F3' {K : Type*} [CommRing K] (a p u : K) : K := 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2)

theorem c7_alg' {K : Type*} [CommRing K] (x ei wi : K) (he : (8 * x ^ 2 + 20 * x + 14) * ei = 1) (hw : (-48 * x ^ 2 - 144 * x - 96) * wi = 1) :
    F3' ((-4 * x ^ 2 - 4 * x + 2) * ei) ((-48 * x ^ 2 - 96 * x - 36) * wi) (((-4 * x ^ 2 - 4 * x + 2) * ei) * ((-48 * x ^ 2 - 96 * x - 36) * wi) - ((4 * x ^ 2 + 16 * x + 13) * ei)) = 0 ∧
    1 * ((((-4 * x ^ 2 - 4 * x + 2) * ei) * ((-48 * x ^ 2 - 96 * x - 36) * wi) - ((4 * x ^ 2 + 16 * x + 13) * ei)) ^ 2 - 1) = ((-48 * x ^ 2 - 96 * x - 36) * wi) * (((-48 * x ^ 2 - 96 * x - 36) * wi) ^ 2 - (((-4 * x ^ 2 - 4 * x + 2) * ei) * ((-48 * x ^ 2 - 96 * x - 36) * wi) - ((4 * x ^ 2 + 16 * x + 13) * ei)) ^ 2) ∧
    4 * (((-4 * x ^ 2 - 4 * x + 2) * ei) ^ 2 - ((-4 * x ^ 2 - 4 * x + 2) * ei) * ((4 * x ^ 2 + 16 * x + 13) * ei) + ((4 * x ^ 2 + 16 * x + 13) * ei) ^ 2) = 3 ∧
    wi * (8 * x ^ 2 + 20 * x + 14) ^ 2 * ((-8 * x - 4) * ei + (-4 * x ^ 2 - 4 * x + 2) * (-ei ^ 2 * (16 * x + 20))) = 1 ∧
    wi * (8 * x ^ 2 + 20 * x + 14) ^ 2 * ((8 * x + 16) * ei + (4 * x ^ 2 + 16 * x + 13) * (-ei ^ 2 * (16 * x + 20))) = ((-48 * x ^ 2 - 96 * x - 36) * wi) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · simp only [F3']
    linear_combination (679477248*ei ^ 3*wi ^ 4*x ^ 14 + 8493465600*ei ^ 3*wi ^ 4*x ^ 13 + 47393538048*ei ^ 3*wi ^ 4*x ^ 12 + 154920812544*ei ^ 3*wi ^ 4*x ^ 11 + 326403883008*ei ^ 3*wi ^ 4*x ^ 10 + 456990916608*ei ^ 3*wi ^ 4*x ^ 9 + 416795590656*ei ^ 3*wi ^ 4*x ^ 8 + 220086927360*ei ^ 3*wi ^ 4*x ^ 7 + 29039689728*ei ^ 3*wi ^ 4*x ^ 6 - 42550935552*ei ^ 3*wi ^ 4*x ^ 5 - 28238782464*ei ^ 3*wi ^ 4*x ^ 4 - 5084135424*ei ^ 3*wi ^ 4*x ^ 3 + 1451188224*ei ^ 3*wi ^ 4*x ^ 2 + 761425920*ei ^ 3*wi ^ 4*x + 94058496*ei ^ 3*wi ^ 4 - 56623104*ei ^ 3*wi ^ 3*x ^ 12 - 764411904*ei ^ 3*wi ^ 3*x ^ 11 - 4544004096*ei ^ 3*wi ^ 3*x ^ 10 - 15670444032*ei ^ 3*wi ^ 3*x ^ 9 - 34653339648*ei ^ 3*wi ^ 3*x ^ 8 - 51045728256*ei ^ 3*wi ^ 3*x ^ 7 - 49978736640*ei ^ 3*wi ^ 3*x ^ 6 - 30791467008*ei ^ 3*wi ^ 3*x ^ 5 - 9594298368*ei ^ 3*wi ^ 3*x ^ 4 + 686002176*ei ^ 3*wi ^ 3*x ^ 3 + 1761232896*ei ^ 3*wi ^ 3*x ^ 2 + 588238848*ei ^ 3*wi ^ 3*x + 67931136*ei ^ 3*wi ^ 3 - 1769472*ei ^ 3*wi ^ 2*x ^ 10 - 20348928*ei ^ 3*wi ^ 2*x ^ 9 - 102629376*ei ^ 3*wi ^ 2*x ^ 8 - 298377216*ei ^ 3*wi ^ 2*x ^ 7 - 552019968*ei ^ 3*wi ^ 2*x ^ 6 - 675855360*ei ^ 3*wi ^ 2*x ^ 5 - 550900224*ei ^ 3*wi ^ 2*x ^ 4 - 292571136*ei ^ 3*wi ^ 2*x ^ 3 - 95755392*ei ^ 3*wi ^ 2*x ^ 2 - 17174592*ei ^ 3*wi ^ 2*x - 1251936*ei ^ 3*wi ^ 2 - 24576*ei ^ 3*wi*x ^ 8 - 233472*ei ^ 3*wi*x ^ 7 - 903168*ei ^ 3*wi*x ^ 6 - 1830912*ei ^ 3*wi*x ^ 5 - 2035200*ei ^ 3*wi*x ^ 4 - 1103616*ei ^ 3*wi*x ^ 3 - 83328*ei ^ 3*wi*x ^ 2 + 174336*ei ^ 3*wi*x + 52416*ei ^ 3*wi + 128*ei ^ 3*x ^ 6 + 1344*ei ^ 3*x ^ 5 + 5664*ei ^ 3*x ^ 4 + 12320*ei ^ 3*x ^ 3 + 14712*ei ^ 3*x ^ 2 + 9204*ei ^ 3*x + 2366*ei ^ 3 + 84934656*ei ^ 2*wi ^ 4*x ^ 12 + 849346560*ei ^ 2*wi ^ 4*x ^ 11 + 3652190208*ei ^ 2*wi ^ 4*x ^ 10 + 8748269568*ei ^ 2*wi ^ 4*x ^ 9 + 12538478592*ei ^ 2*wi ^ 4*x ^ 8 + 10468196352*ei ^ 2*wi ^ 4*x ^ 7 + 3986620416*ei ^ 2*wi ^ 4*x ^ 6 - 775028736*ei ^ 2*wi ^ 4*x ^ 5 - 1409052672*ei ^ 2*wi ^ 4*x ^ 4 - 439934976*ei ^ 2*wi ^ 4*x ^ 3 + 35831808*ei ^ 2*wi ^ 4*x ^ 2 + 44789760*ei ^ 2*wi ^ 4*x + 6718464*ei ^ 2*wi ^ 4 - 7077888*ei ^ 2*wi ^ 3*x ^ 10 - 77856768*ei ^ 2*wi ^ 3*x ^ 9 - 360972288*ei ^ 2*wi ^ 3*x ^ 8 - 920125440*ei ^ 2*wi ^ 3*x ^ 7 - 1399652352*ei ^ 2*wi ^ 3*x ^ 6 - 1271365632*ei ^ 2*wi ^ 3*x ^ 5 - 619536384*ei ^ 2*wi ^ 3*x ^ 4 - 75202560*ei ^ 2*wi ^ 3*x ^ 3 + 72907776*ei ^ 2*wi ^ 3*x ^ 2 + 35085312*ei ^ 2*wi ^ 3*x + 4852224*ei ^ 2*wi ^ 3 - 221184*ei ^ 2*wi ^ 2*x ^ 8 - 1990656*ei ^ 2*wi ^ 2*x ^ 7 - 7464960*ei ^ 2*wi ^ 2*x ^ 6 - 15151104*ei ^ 2*wi ^ 2*x ^ 5 - 18061056*ei ^ 2*wi ^ 2*x ^ 4 - 12814848*ei ^ 2*wi ^ 2*x ^ 3 - 5218560*ei ^ 2*wi ^ 2*x ^ 2 - 1099008*ei ^ 2*wi ^ 2*x - 89424*ei ^ 2*wi ^ 2 - 3072*ei ^ 2*wi*x ^ 6 - 21504*ei ^ 2*wi*x ^ 5 - 53760*ei ^ 2*wi*x ^ 4 - 56832*ei ^ 2*wi*x ^ 3 - 18240*ei ^ 2*wi*x ^ 2 + 7104*ei ^ 2*wi*x + 3744*ei ^ 2*wi + 16*ei ^ 2*x ^ 4 + 128*ei ^ 2*x ^ 3 + 360*ei ^ 2*x ^ 2 + 416*ei ^ 2*x + 169*ei ^ 2 - 55296*ei*wi ^ 2*x ^ 6 - 359424*ei*wi ^ 2*x ^ 5 - 953856*ei*wi ^ 2*x ^ 4 - 1313280*ei*wi ^ 2*x ^ 3 - 978048*ei*wi ^ 2*x ^ 2 - 368064*ei*wi ^ 2*x - 54432*ei*wi ^ 2 - 6912*wi ^ 2*x ^ 4 - 27648*wi ^ 2*x ^ 3 - 38016*wi ^ 2*x ^ 2 - 20736*wi ^ 2*x - 3888*wi ^ 2) * he + (84934656*ei ^ 4*wi ^ 3*x ^ 14 + 1104150528*ei ^ 4*wi ^ 3*x ^ 13 + 6370099200*ei ^ 4*wi ^ 3*x ^ 12 + 21403533312*ei ^ 4*wi ^ 3*x ^ 11 + 46087667712*ei ^ 4*wi ^ 3*x ^ 10 + 65580171264*ei ^ 4*wi ^ 3*x ^ 9 + 60468166656*ei ^ 4*wi ^ 3*x ^ 8 + 32121225216*ei ^ 4*wi ^ 3*x ^ 7 + 4239101952*ei ^ 4*wi ^ 3*x ^ 6 - 6217150464*ei ^ 4*wi ^ 3*x ^ 5 - 4102078464*ei ^ 4*wi ^ 3*x ^ 4 - 727584768*ei ^ 4*wi ^ 3*x ^ 3 + 212751360*ei ^ 4*wi ^ 3*x ^ 2 + 109734912*ei ^ 4*wi ^ 3*x + 13436928*ei ^ 4*wi ^ 3 - 8847360*ei ^ 4*wi ^ 2*x ^ 12 - 116785152*ei ^ 4*wi ^ 2*x ^ 11 - 684785664*ei ^ 4*wi ^ 2*x ^ 10 - 2341011456*ei ^ 4*wi ^ 2*x ^ 9 - 5143191552*ei ^ 4*wi ^ 2*x ^ 8 - 7528660992*ei ^ 4*wi ^ 2*x ^ 7 - 7315992576*ei ^ 4*wi ^ 2*x ^ 6 - 4460396544*ei ^ 4*wi ^ 2*x ^ 5 - 1362417408*ei ^ 4*wi ^ 2*x ^ 4 + 112568832*ei ^ 4*wi ^ 2*x ^ 3 + 255177216*ei ^ 4*wi ^ 2*x ^ 2 + 83794176*ei ^ 4*wi ^ 2*x + 9564480*ei ^ 4*wi ^ 2 - 184320*ei ^ 4*wi*x ^ 10 - 2174976*ei ^ 4*wi*x ^ 9 - 11132928*ei ^ 4*wi*x ^ 8 - 32698368*ei ^ 4*wi*x ^ 7 - 61300224*ei ^ 4*wi*x ^ 6 - 77059584*ei ^ 4*wi*x ^ 5 - 66221568*ei ^ 4*wi*x ^ 4 - 38691072*ei ^ 4*wi*x ^ 3 - 14788944*ei ^ 4*wi*x ^ 2 - 3340656*ei ^ 4*wi*x - 336960*ei ^ 4*wi + 768*ei ^ 4*x ^ 8 + 9216*ei ^ 4*x ^ 7 + 46080*ei ^ 4*x ^ 6 + 125184*ei ^ 4*x ^ 5 + 201888*ei ^ 4*x ^ 4 + 197568*ei ^ 4*x ^ 3 + 114240*ei ^ 4*x ^ 2 + 35568*ei ^ 4*x + 4563*ei ^ 4) * hw
  · linear_combination (-884736*ei*wi ^ 3*x ^ 8 - 7520256*ei*wi ^ 3*x ^ 7 - 27426816*ei*wi ^ 3*x ^ 6 - 55848960*ei*wi ^ 3*x ^ 5 - 69120000*ei*wi ^ 3*x ^ 4 - 52945920*ei*wi ^ 3*x ^ 3 - 24385536*ei*wi ^ 3*x ^ 2 - 6158592*ei*wi ^ 3*x - 653184*ei*wi ^ 3 + 8*ei*x ^ 2 + 20*ei*x + 14*ei - 110592*wi ^ 3*x ^ 6 - 663552*wi ^ 3*x ^ 5 - 1575936*wi ^ 3*x ^ 4 - 1880064*wi ^ 3*x ^ 3 - 1181952*wi ^ 3*x ^ 2 - 373248*wi ^ 3*x - 46656*wi ^ 3 + 1) * he + (-110592*ei ^ 2*wi ^ 2*x ^ 8 - 995328*ei ^ 2*wi ^ 2*x ^ 7 - 3787776*ei ^ 2*wi ^ 2*x ^ 6 - 7934976*ei ^ 2*wi ^ 2*x ^ 5 - 9974016*ei ^ 2*wi ^ 2*x ^ 4 - 7679232*ei ^ 2*wi ^ 2*x ^ 3 - 3530304*ei ^ 2*wi ^ 2*x ^ 2 - 886464*ei ^ 2*wi ^ 2*x - 93312*ei ^ 2*wi ^ 2 + 2304*ei ^ 2*wi*x ^ 5 + 12096*ei ^ 2*wi*x ^ 4 + 24192*ei ^ 2*wi*x ^ 3 + 22752*ei ^ 2*wi*x ^ 2 + 9936*ei ^ 2*wi*x + 1620*ei ^ 2*wi + 48*ei ^ 2*x ^ 4 + 192*ei ^ 2*x ^ 3 + 264*ei ^ 2*x ^ 2 + 144*ei ^ 2*x + 27*ei ^ 2) * hw
  · linear_combination (24*ei*x ^ 2 + 60*ei*x + 42*ei + 3) * he
  · linear_combination (512*ei*wi*x ^ 5 + 2816*ei*wi*x ^ 4 + 6272*ei*wi*x ^ 3 + 6976*ei*wi*x ^ 2 + 3808*ei*wi*x + 784*ei*wi + 8*ei*x ^ 2 + 20*ei*x + 14*ei + 1) * he + (64*ei ^ 2*x ^ 4 + 320*ei ^ 2*x ^ 3 + 624*ei ^ 2*x ^ 2 + 560*ei ^ 2*x + 196*ei ^ 2) * hw
  · linear_combination (-512*ei*wi*x ^ 5 - 3968*ei*wi*x ^ 4 - 11840*ei*wi*x ^ 3 - 17344*ei*wi*x ^ 2 - 12592*ei*wi*x - 3640*ei*wi - 48*wi*x ^ 2 - 96*wi*x - 36*wi) * he

/-! ## The control in any field of characteristic 0 with a derivation `dX`, `dX x = 1` -/

section Generic

variable {K : Type*} [Field K] [CharZero K]

theorem dX_ofNat' (dX : Derivation ℤ K K) (n : ℕ) [n.AtLeastTwo] : dX (ofNat(n) : K) = 0 :=
  dX.map_natCast n

/-- In any field `K` of characteristic 0 with a `ℤ`-derivation `dX` and an `x` with `dX x = 1` at which three
quadratics do not vanish, K14's `web_derivation` applies to `Γ+` (`a = α/E`, `b = β/E`, K14's parametrisation of
control C1, `Dr = (da/dx)⁻¹ dX`), and its conclusions hold. -/
theorem web_control_generic (dX : Derivation ℤ K K) (x : K) (hx : dX x = 1)
    (hE0 : (8 * x ^ 2 + 20 * x + 14 : K) ≠ 0) (hW0 : (-48 * x ^ 2 - 144 * x - 96 : K) ≠ 0)
    (hq0 : (4 * x ^ 2 + 10 * x + 7 : K) ≠ 0) :
    ∃ (Dr : Derivation ℤ K K) (a b p u : K),
      Dr a = 1 ∧ Dr b = p ∧ u = a * p - b ∧ Dr p ≠ 0 ∧
      2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0 ∧
      u ^ 2 - 1 ≠ 0 ∧ p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) = 1 ∧ gam 1 1 a b = 0 ∧ Kc 1 u (-p) 1 = 0 ∧
      p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) ≠ 0 := by
  have he : (8 * x ^ 2 + 20 * x + 14 : K) * (8 * x ^ 2 + 20 * x + 14)⁻¹ = 1 := mul_inv_cancel₀ hE0
  have hw : (-48 * x ^ 2 - 144 * x - 96 : K) * (-48 * x ^ 2 - 144 * x - 96)⁻¹ = 1 := mul_inv_cancel₀ hW0
  obtain ⟨hF, hK, -, hDa, hDb⟩ := c7_alg' x _ _ he hw
  have dE : dX (8 * x ^ 2 + 20 * x + 14 : K) = 16 * x + 20 := by
    simp only [map_add, Derivation.leibniz, pow_two, hx, dX_ofNat' dX, smul_eq_mul]
    ring
  have dA : dX (-4 * x ^ 2 - 4 * x + 2 : K) = -8 * x - 4 := by
    simp only [map_add, map_sub, map_neg, Derivation.leibniz, pow_two, hx, dX_ofNat' dX, smul_eq_mul]
    ring
  have dB : dX (4 * x ^ 2 + 16 * x + 13 : K) = 8 * x + 16 := by
    simp only [map_add, Derivation.leibniz, pow_two, hx, dX_ofNat' dX, smul_eq_mul]
    ring
  have dV : dX (-48 * x ^ 2 - 96 * x - 36 : K) = -96 * x - 96 := by
    simp only [map_sub, map_neg, Derivation.leibniz, pow_two, hx, dX_ofNat' dX, smul_eq_mul]
    ring
  have dW : dX (-48 * x ^ 2 - 144 * x - 96 : K) = -96 * x - 144 := by
    simp only [map_sub, map_neg, Derivation.leibniz, pow_two, hx, dX_ofNat' dX, smul_eq_mul]
    ring
  have dEi : dX (8 * x ^ 2 + 20 * x + 14 : K)⁻¹
      = -(8 * x ^ 2 + 20 * x + 14 : K)⁻¹ ^ 2 * dX (8 * x ^ 2 + 20 * x + 14) := by
    rw [Derivation.leibniz_inv]
    exact smul_eq_mul _ _
  have dWi : dX (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹
      = -(-48 * x ^ 2 - 144 * x - 96 : K)⁻¹ ^ 2 * dX (-48 * x ^ 2 - 144 * x - 96) := by
    rw [Derivation.leibniz_inv]
    exact smul_eq_mul _ _
  set Dr : Derivation ℤ K K := ((-48 * x ^ 2 - 144 * x - 96 : K)⁻¹ * (8 * x ^ 2 + 20 * x + 14) ^ 2) • dX with hDr
  have hDr' : ∀ f : K, Dr f = (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹ * (8 * x ^ 2 + 20 * x + 14) ^ 2 * dX f :=
    fun f => rfl
  have ha : Dr ((-4 * x ^ 2 - 4 * x + 2) * (8 * x ^ 2 + 20 * x + 14 : K)⁻¹) = 1 := by
    rw [hDr', Derivation.leibniz, dEi, dE, dA]
    simp only [smul_eq_mul]
    linear_combination hDa
  have hb : Dr ((4 * x ^ 2 + 16 * x + 13) * (8 * x ^ 2 + 20 * x + 14 : K)⁻¹)
      = (-48 * x ^ 2 - 96 * x - 36) * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹ := by
    rw [hDr', Derivation.leibniz, dEi, dE, dB]
    simp only [smul_eq_mul]
    linear_combination hDb
  have hDp : Dr ((-48 * x ^ 2 - 96 * x - 36) * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹)
      = 576 * (8 * x ^ 2 + 20 * x + 14) ^ 2 * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹ ^ 3
        * (4 * x ^ 2 + 10 * x + 7) := by
    rw [hDr', Derivation.leibniz, dWi, dW, dV]
    simp only [smul_eq_mul]
    linear_combination (96 * x + 96) * (8 * x ^ 2 + 20 * x + 14) ^ 2 * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹ ^ 2 * hw
  have hp : Dr ((-48 * x ^ 2 - 96 * x - 36) * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹) ≠ 0 := by
    rw [hDp]
    exact mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hE0))
      (pow_ne_zero 3 (inv_ne_zero hW0))) hq0
  -- K14-D over a field: `web_derivation` itself
  obtain ⟨hS, -, hk0, hG1, -, hKl⟩ := web_derivation Dr _ _ _ _ ha hb rfl hp hF
  have hk1 : ((-48 * x ^ 2 - 96 * x - 36) * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹)
      * (((-48 * x ^ 2 - 96 * x - 36) * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹) ^ 2
        - (((-4 * x ^ 2 - 4 * x + 2) * (8 * x ^ 2 + 20 * x + 14 : K)⁻¹)
          * ((-48 * x ^ 2 - 96 * x - 36) * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹)
          - (4 * x ^ 2 + 16 * x + 13) * (8 * x ^ 2 + 20 * x + 14 : K)⁻¹) ^ 2)
      / ((((-4 * x ^ 2 - 4 * x + 2) * (8 * x ^ 2 + 20 * x + 14 : K)⁻¹)
          * ((-48 * x ^ 2 - 96 * x - 36) * (-48 * x ^ 2 - 144 * x - 96 : K)⁻¹)
          - (4 * x ^ 2 + 16 * x + 13) * (8 * x ^ 2 + 20 * x + 14 : K)⁻¹) ^ 2 - 1) = 1 := by
    rw [div_eq_one_iff_eq hS]
    linear_combination -hK
  exact ⟨Dr, _, _, _, _, ha, hb, rfl, hp, hF, hS, hk1, hG1 hk1, hKl 1 hk1, hk0⟩

end Generic

/-! ## `d/dX` on `ℚ(X) = FractionRing ℚ[X]`, through the dual numbers -/

/-- `ℚ(X)`. -/
abbrev KQ : Type := FractionRing ℚ[X]

/- The ℤ-algebra structure of `ℚ(X)` used here: `Ring.toIntAlgebra` (priority 99 in Mathlib; its module structure
is `zsmul`), preferred locally to the one `Localization` inherits from `ℚ[X]`, whose `ℤ`-module structure is not
definitionally `zsmul` (seen in runs refk14-1 and refk14-2). -/
attribute [local instance 2000] Ring.toIntAlgebra

/-- `p ↦ p + p' ε` in the dual numbers `KQ[ε]`. -/
noncomputable def phiF (p : ℚ[X]) : TrivSqZeroExt KQ KQ :=
  TrivSqZeroExt.inl (algebraMap ℚ[X] KQ p) + TrivSqZeroExt.inr (algebraMap ℚ[X] KQ (derivative p))

theorem phiF_fst (p : ℚ[X]) : (phiF p).fst = algebraMap ℚ[X] KQ p := by
  simp only [phiF, TrivSqZeroExt.fst_add, TrivSqZeroExt.fst_inl, TrivSqZeroExt.fst_inr, add_zero]

theorem phiF_snd (p : ℚ[X]) : (phiF p).snd = algebraMap ℚ[X] KQ (derivative p) := by
  simp only [phiF, TrivSqZeroExt.snd_add, TrivSqZeroExt.snd_inl, TrivSqZeroExt.snd_inr, zero_add]

/-- `phiF` is a ring homomorphism (Leibniz for polynomials). -/
noncomputable def phi : ℚ[X] →+* TrivSqZeroExt KQ KQ where
  toFun := phiF
  map_one' := by
    ext
    · rw [phiF_fst, map_one, TrivSqZeroExt.fst_one]
    · rw [phiF_snd, derivative_one, map_zero, TrivSqZeroExt.snd_one]
  map_mul' p q := by
    ext
    · rw [phiF_fst, TrivSqZeroExt.fst_mul, phiF_fst, phiF_fst, map_mul]
    · rw [phiF_snd, TrivSqZeroExt.snd_mul]
      simp only [phiF_fst, phiF_snd]
      change algebraMap ℚ[X] KQ (derivative (p * q)) = algebraMap ℚ[X] KQ p * algebraMap ℚ[X] KQ (derivative q)
        + algebraMap ℚ[X] KQ (derivative p) * algebraMap ℚ[X] KQ q
      rw [derivative_mul, map_add, map_mul, map_mul]
      ring
  map_zero' := by
    ext
    · rw [phiF_fst, map_zero, TrivSqZeroExt.fst_zero]
    · rw [phiF_snd, derivative_zero, map_zero, TrivSqZeroExt.snd_zero]
  map_add' p q := by
    ext
    · rw [phiF_fst, TrivSqZeroExt.fst_add, phiF_fst, phiF_fst, map_add]
    · rw [phiF_snd, TrivSqZeroExt.snd_add, phiF_snd, phiF_snd, derivative_add, map_add]

theorem phi_fst (p : ℚ[X]) : (phi p).fst = algebraMap ℚ[X] KQ p := phiF_fst p

theorem phi_snd (p : ℚ[X]) : (phi p).snd = algebraMap ℚ[X] KQ (derivative p) := phiF_snd p

theorem phi_unit (y : nonZeroDivisors ℚ[X]) : IsUnit (phi y) := by
  rw [TrivSqZeroExt.isUnit_iff_isUnit_fst, phi_fst, isUnit_iff_ne_zero]
  exact IsFractionRing.to_map_ne_zero_of_mem_nonZeroDivisors y.2

/-- The extension of `phi` to `ℚ(X)`. -/
noncomputable def psi : KQ →+* TrivSqZeroExt KQ KQ :=
  IsLocalization.lift (M := nonZeroDivisors ℚ[X]) (S := KQ) phi_unit

theorem psi_alg (p : ℚ[X]) : psi (algebraMap ℚ[X] KQ p) = phi p :=
  IsLocalization.lift_eq (M := nonZeroDivisors ℚ[X]) (S := KQ) phi_unit p

theorem psi_fst (f : KQ) : (psi f).fst = f := by
  obtain ⟨p, q, hq, rfl⟩ := IsFractionRing.div_surjective (A := ℚ[X]) f
  have hq0 : algebraMap ℚ[X] KQ q ≠ 0 := IsFractionRing.to_map_ne_zero_of_mem_nonZeroDivisors hq
  have e : psi (algebraMap ℚ[X] KQ p / algebraMap ℚ[X] KQ q) * psi (algebraMap ℚ[X] KQ q)
      = psi (algebraMap ℚ[X] KQ p) := by
    rw [← map_mul psi, div_mul_cancel₀ _ hq0]
  have e2 := congrArg TrivSqZeroExt.fst e
  rw [TrivSqZeroExt.fst_mul, psi_alg, psi_alg, phi_fst, phi_fst] at e2
  rw [eq_div_iff hq0]
  exact e2

/-- `f ↦ (psi f).snd`, additive. -/
noncomputable def dAdd : KQ →+ KQ where
  toFun f := (psi f).snd
  map_zero' := by simp only [map_zero, TrivSqZeroExt.snd_zero]
  map_add' f g := by simp only [map_add, TrivSqZeroExt.snd_add]

theorem dAdd_apply (f : KQ) : dAdd f = (psi f).snd := rfl

theorem dAdd_leibniz (a b : KQ) : dAdd (a * b) = a * dAdd b + b * dAdd a := by
  rw [dAdd_apply, dAdd_apply, dAdd_apply, map_mul, TrivSqZeroExt.snd_mul, psi_fst, psi_fst]
  change a * (psi b).snd + (psi a).snd * b = a * (psi b).snd + b * (psi a).snd
  ring

/-- `d/dX` on `ℚ(X)`, as a `ℤ`-derivation, built field by field. -/
noncomputable def dX : Derivation ℤ KQ KQ where
  toFun f := dAdd f
  map_add' f g := map_add dAdd f g
  map_smul' n f := by
    rw [RingHom.id_apply]
    exact map_zsmul dAdd n f
  map_one_eq_zero' := by
    change dAdd 1 = 0
    have h := dAdd_leibniz 1 1
    simp only [one_mul] at h
    linear_combination -h
  leibniz' a b := by
    change dAdd (a * b) = a * dAdd b + b * dAdd a
    exact dAdd_leibniz a b

theorem dX_apply (f : KQ) : dX f = dAdd f := rfl

theorem dX_alg (p : ℚ[X]) : dX (algebraMap ℚ[X] KQ p) = algebraMap ℚ[X] KQ (derivative p) := by
  rw [dX_apply, dAdd_apply, psi_alg, phi_snd]

theorem dX_x : dX (algebraMap ℚ[X] KQ X) = 1 := by
  rw [dX_alg, derivative_X, map_one]

/-- A polynomial with non-zero constant term is non-zero in `ℚ(X)`. -/
theorem poly_ne (q : ℚ[X]) (hq : q.eval 0 ≠ 0) : algebraMap ℚ[X] KQ q ≠ 0 := by
  intro h
  apply hq
  have h0 : q = 0 := IsFractionRing.injective ℚ[X] KQ (by rw [h, map_zero])
  rw [h0, eval_zero]

/-- The control: in the FIELD `ℚ(X)` (characteristic 0) with `d/dX`, K14's `web_derivation` applies to `Γ+` and its
conclusions hold. -/
example : ∃ (Dr : Derivation ℤ KQ KQ) (a b p u : KQ),
    Dr a = 1 ∧ Dr b = p ∧ u = a * p - b ∧ Dr p ≠ 0 ∧
    2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0 ∧
    u ^ 2 - 1 ≠ 0 ∧ p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) = 1 ∧ gam 1 1 a b = 0 ∧ Kc 1 u (-p) 1 = 0 ∧
    p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) ≠ 0 := by
  have hE0 : (8 * algebraMap ℚ[X] KQ X ^ 2 + 20 * algebraMap ℚ[X] KQ X + 14 : KQ) ≠ 0 := by
    have h := poly_ne (8 * X ^ 2 + 20 * X + 14) (by norm_num)
    simpa only [map_add, map_mul, map_pow, map_ofNat] using h
  have hW0 : (-48 * algebraMap ℚ[X] KQ X ^ 2 - 144 * algebraMap ℚ[X] KQ X - 96 : KQ) ≠ 0 := by
    have h := poly_ne (-48 * X ^ 2 - 144 * X - 96) (by norm_num)
    simpa only [map_sub, map_neg, map_mul, map_pow, map_ofNat] using h
  have hq0 : (4 * algebraMap ℚ[X] KQ X ^ 2 + 10 * algebraMap ℚ[X] KQ X + 7 : KQ) ≠ 0 := by
    have h := poly_ne (4 * X ^ 2 + 10 * X + 7) (by norm_num)
    simpa only [map_add, map_mul, map_pow, map_ofNat] using h
  exact web_control_generic dX (algebraMap ℚ[X] KQ X) dX_x hE0 hW0 hq0

end RefK14FieldB
