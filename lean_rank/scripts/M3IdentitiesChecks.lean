import LeanRank.M3Identities
import LeanRank.M3Finite
import LeanRank.M3Rank
import Mathlib.Algebra.Polynomial.Derivation
import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.RingTheory.PowerSeries.Inverse

/-!
# Non-vacuity controls for `LeanRank.M3Identities` and `LeanRank.M3Finite` (each must COMPILE)

Written by an AI model (k13, run 19); not read by a person. Not part of the library. Run with
`lake env lean scripts/M3IdentitiesChecks.lean` from `lean_rank/`.

C1: the hypothesis `λ² ≠ 1` of `K_smooth` is needed: `K_1` has the singular point `(√3 : 1 : 1)` over `ℝ`.
C2: the hypotheses of `K_singular_affine` hold at `λ = 1`, `X = Y = 1/√3` over `ℝ`.
C3: the hypotheses of `kappa_first_integral_ring` hold together in `ℚ[X]` with `d/dX` (`a = X`, `b = p = u = κ = 0`).
C4: the branch `u² = 3` of `lines_solutions` is inhabited over `ℝ`, and `line_integral_iff` gives the edge line
`b = a - 1`.
C6: `finrank_span_eq` is not vacuous: the nine unit vectors span a space of dimension 9.
C5: the hypotheses of `LineRow` are met by a row (`row_alpha0`), and `Γ+` has real points (the tangency points).
C7 (asked by the review REFK13, L3): a non-degenerate instance of `kappa_first_integral_ring` on the conic `Γ+`, in
`ℚ⟦X⟧` with the derivation `d/da` (`F = 0`, `κ = 1`, `u² - 1 ≠ 0`, `p' ≠ 0`).
P1, P2: the review REFK13's positive controls, copied unchanged (P1: the dimensions of the three rows `α ± β = ±√3E`
other than the printed one; P2: `Ñ(x; A₊x) = 0` at the point `(2:2:1)` of `Γ+`).
-/

set_option autoImplicit false

open LeanRank.M3Identities LeanRank.M3Finite LeanRank.M3Rank

-- C1
example : ∃ c₀ c₁ c₂ : ℝ, (c₀, c₁, c₂) ≠ (0, 0, 0) ∧ Kc 1 c₀ c₁ c₂ = 0 ∧ 3 * c₁ ^ 2 - c₀ ^ 2 = 0 ∧
    -1 * (3 * c₂ ^ 2 - c₀ ^ 2) = 0 := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  refine ⟨Real.sqrt 3, 1, 1, ?_, ?_, ?_, ?_⟩
  · simp
  · simp only [Kc]
    ring
  · rw [h3]
    norm_num
  · rw [h3]
    norm_num

-- C2
example : (1 : ℝ) ^ 2 = 1 := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hX : 3 * (1 / Real.sqrt 3) ^ 2 = (1 : ℝ) := by
    rw [div_pow, h3]
    norm_num
  exact K_singular_affine 1 (1 / Real.sqrt 3) (1 / Real.sqrt 3) hX hX (by ring)

-- C3
section C3
open Polynomial

example : derivative' (R := ℚ) (0 : ℚ[X]) = 0 :=
  kappa_first_integral_ring derivative' X 0 0 0 0 (by simp) (by simp) (by ring) (by ring) (by ring)
    (fun x hx => by simpa using hx)

end C3

-- C4
example : (1 : ℝ) * Real.sqrt 3 * (1 ^ 2 - 1) = 0 ∧
    (Real.sqrt 3 ^ 2 - 1) * (Real.sqrt 3 ^ 2 - 3 * 1 ^ 2) = 0 :=
  (lines_solutions (1 : ℝ) (Real.sqrt 3)).2 (Or.inr (Or.inr (Or.inr ⟨Or.inl rfl, Real.sq_sqrt (by norm_num)⟩)))

example : ∀ a : ℚ, Q a (1 * a - 1) 1 (1 * 1) = 0 := (line_integral_iff (1 : ℚ) 1).2 ⟨by norm_num, by norm_num⟩

-- C5
example : LineRow ((0, 1, 0) : V3) [(1, 0, 1), (1, 0, -1), (0, 0, 1)]
    [[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]] 3 2 := row_alpha0

example : gam (1 : ℚ) 2 2 1 = 0 ∧ gam (1 : ℚ) 2 1 (-1) = 0 := by
  constructor <;> simp only [gam] <;> norm_num

-- C6
example : Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet [1, 2, 4, 8, 16, 32, 64, 128, 256])) = 8 + 1 :=
  finrank_span_eq _ 8 (by decide +kernel) (by decide +kernel)

-- P1, P2: from the review REFK13 (unchanged).

-- P1
example : Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
    [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map mask))) = 6 + 1 :=
  finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_sqrt3_pm)

example : Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
    [[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]].map mask))) = 6 + 1 :=
  finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_sqrt3_mp)

example : Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
    [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map mask))) = 6 + 1 :=
  finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_sqrt3_mm)

-- P2
example : Nt (2 : ℤ) 2 1 (-3 * 2) (4 * 2 - 2 * 1) (-2 * 2 + 4 * 1) = 0 := by norm_num [Nt]

example : gam (1 : ℤ) 2 2 1 = 0 ∧ Nt (2 : ℤ) 2 1 (-3 * 2) (4 * 2 - 2 * 1) (-2 * 2 + 4 * 1)
    = (-27 * 2 ^ 4 - 36 * 2 ^ 2 * 2 ^ 2 + 36 * 2 ^ 2 * 2 * 1 - 36 * 2 ^ 2 * 1 ^ 2 - 112 * 2 ^ 4 + 416 * 2 ^ 3 * 1
        - 672 * 2 ^ 2 * 1 ^ 2 + 416 * 2 * 1 ^ 3 - 112 * 1 ^ 4) * gam 1 2 2 1 :=
  ⟨by norm_num [gam], gam_plus_integral 2 2 1⟩

-- C7 (review REFK13, L3): a non-degenerate instance of `kappa_first_integral_ring`, on `Γ+`.

/-- `F(a, p, u)` of identity (3). -/
def F3 {K : Type*} [CommRing K] (a p u : K) : K := 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2)

/-- The algebra of control C7, in any commutative ring, with `ei = E⁻¹`, `wi = W⁻¹` as variables
(`E = 8x² + 20x + 14`, `W = α'E - αE' = -48x² - 144x - 96`): with `a = αei`, `b = βei`, `p = Vwi`
(`V = β'E - βE' = -48x² - 96x - 36`), `u = ap - b`: `F(a, p, u) = 0`, `κ = 1`, `(a, b)` on `Γ+`, and the two
derivative identities. Cofactors computed in SymPy (`ei^N` telescoping); `linear_combination` checks them. -/
theorem c7_alg {K : Type*} [CommRing K] (x ei wi : K) (he : (8 * x ^ 2 + 20 * x + 14) * ei = 1) (hw : (-48 * x ^ 2 - 144 * x - 96) * wi = 1) :
    F3 ((-4 * x ^ 2 - 4 * x + 2) * ei) ((-48 * x ^ 2 - 96 * x - 36) * wi) (((-4 * x ^ 2 - 4 * x + 2) * ei) * ((-48 * x ^ 2 - 96 * x - 36) * wi) - ((4 * x ^ 2 + 16 * x + 13) * ei)) = 0 ∧
    1 * ((((-4 * x ^ 2 - 4 * x + 2) * ei) * ((-48 * x ^ 2 - 96 * x - 36) * wi) - ((4 * x ^ 2 + 16 * x + 13) * ei)) ^ 2 - 1) = ((-48 * x ^ 2 - 96 * x - 36) * wi) * (((-48 * x ^ 2 - 96 * x - 36) * wi) ^ 2 - (((-4 * x ^ 2 - 4 * x + 2) * ei) * ((-48 * x ^ 2 - 96 * x - 36) * wi) - ((4 * x ^ 2 + 16 * x + 13) * ei)) ^ 2) ∧
    4 * (((-4 * x ^ 2 - 4 * x + 2) * ei) ^ 2 - ((-4 * x ^ 2 - 4 * x + 2) * ei) * ((4 * x ^ 2 + 16 * x + 13) * ei) + ((4 * x ^ 2 + 16 * x + 13) * ei) ^ 2) = 3 ∧
    wi * (8 * x ^ 2 + 20 * x + 14) ^ 2 * ((-8 * x - 4) * ei + (-4 * x ^ 2 - 4 * x + 2) * (-ei ^ 2 * (16 * x + 20))) = 1 ∧
    wi * (8 * x ^ 2 + 20 * x + 14) ^ 2 * ((8 * x + 16) * ei + (4 * x ^ 2 + 16 * x + 13) * (-ei ^ 2 * (16 * x + 20))) = ((-48 * x ^ 2 - 96 * x - 36) * wi) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · simp only [F3]
    linear_combination (679477248*ei ^ 3*wi ^ 4*x ^ 14 + 8493465600*ei ^ 3*wi ^ 4*x ^ 13 + 47393538048*ei ^ 3*wi ^ 4*x ^ 12 + 154920812544*ei ^ 3*wi ^ 4*x ^ 11 + 326403883008*ei ^ 3*wi ^ 4*x ^ 10 + 456990916608*ei ^ 3*wi ^ 4*x ^ 9 + 416795590656*ei ^ 3*wi ^ 4*x ^ 8 + 220086927360*ei ^ 3*wi ^ 4*x ^ 7 + 29039689728*ei ^ 3*wi ^ 4*x ^ 6 - 42550935552*ei ^ 3*wi ^ 4*x ^ 5 - 28238782464*ei ^ 3*wi ^ 4*x ^ 4 - 5084135424*ei ^ 3*wi ^ 4*x ^ 3 + 1451188224*ei ^ 3*wi ^ 4*x ^ 2 + 761425920*ei ^ 3*wi ^ 4*x + 94058496*ei ^ 3*wi ^ 4 - 56623104*ei ^ 3*wi ^ 3*x ^ 12 - 764411904*ei ^ 3*wi ^ 3*x ^ 11 - 4544004096*ei ^ 3*wi ^ 3*x ^ 10 - 15670444032*ei ^ 3*wi ^ 3*x ^ 9 - 34653339648*ei ^ 3*wi ^ 3*x ^ 8 - 51045728256*ei ^ 3*wi ^ 3*x ^ 7 - 49978736640*ei ^ 3*wi ^ 3*x ^ 6 - 30791467008*ei ^ 3*wi ^ 3*x ^ 5 - 9594298368*ei ^ 3*wi ^ 3*x ^ 4 + 686002176*ei ^ 3*wi ^ 3*x ^ 3 + 1761232896*ei ^ 3*wi ^ 3*x ^ 2 + 588238848*ei ^ 3*wi ^ 3*x + 67931136*ei ^ 3*wi ^ 3 - 1769472*ei ^ 3*wi ^ 2*x ^ 10 - 20348928*ei ^ 3*wi ^ 2*x ^ 9 - 102629376*ei ^ 3*wi ^ 2*x ^ 8 - 298377216*ei ^ 3*wi ^ 2*x ^ 7 - 552019968*ei ^ 3*wi ^ 2*x ^ 6 - 675855360*ei ^ 3*wi ^ 2*x ^ 5 - 550900224*ei ^ 3*wi ^ 2*x ^ 4 - 292571136*ei ^ 3*wi ^ 2*x ^ 3 - 95755392*ei ^ 3*wi ^ 2*x ^ 2 - 17174592*ei ^ 3*wi ^ 2*x - 1251936*ei ^ 3*wi ^ 2 - 24576*ei ^ 3*wi*x ^ 8 - 233472*ei ^ 3*wi*x ^ 7 - 903168*ei ^ 3*wi*x ^ 6 - 1830912*ei ^ 3*wi*x ^ 5 - 2035200*ei ^ 3*wi*x ^ 4 - 1103616*ei ^ 3*wi*x ^ 3 - 83328*ei ^ 3*wi*x ^ 2 + 174336*ei ^ 3*wi*x + 52416*ei ^ 3*wi + 128*ei ^ 3*x ^ 6 + 1344*ei ^ 3*x ^ 5 + 5664*ei ^ 3*x ^ 4 + 12320*ei ^ 3*x ^ 3 + 14712*ei ^ 3*x ^ 2 + 9204*ei ^ 3*x + 2366*ei ^ 3 + 84934656*ei ^ 2*wi ^ 4*x ^ 12 + 849346560*ei ^ 2*wi ^ 4*x ^ 11 + 3652190208*ei ^ 2*wi ^ 4*x ^ 10 + 8748269568*ei ^ 2*wi ^ 4*x ^ 9 + 12538478592*ei ^ 2*wi ^ 4*x ^ 8 + 10468196352*ei ^ 2*wi ^ 4*x ^ 7 + 3986620416*ei ^ 2*wi ^ 4*x ^ 6 - 775028736*ei ^ 2*wi ^ 4*x ^ 5 - 1409052672*ei ^ 2*wi ^ 4*x ^ 4 - 439934976*ei ^ 2*wi ^ 4*x ^ 3 + 35831808*ei ^ 2*wi ^ 4*x ^ 2 + 44789760*ei ^ 2*wi ^ 4*x + 6718464*ei ^ 2*wi ^ 4 - 7077888*ei ^ 2*wi ^ 3*x ^ 10 - 77856768*ei ^ 2*wi ^ 3*x ^ 9 - 360972288*ei ^ 2*wi ^ 3*x ^ 8 - 920125440*ei ^ 2*wi ^ 3*x ^ 7 - 1399652352*ei ^ 2*wi ^ 3*x ^ 6 - 1271365632*ei ^ 2*wi ^ 3*x ^ 5 - 619536384*ei ^ 2*wi ^ 3*x ^ 4 - 75202560*ei ^ 2*wi ^ 3*x ^ 3 + 72907776*ei ^ 2*wi ^ 3*x ^ 2 + 35085312*ei ^ 2*wi ^ 3*x + 4852224*ei ^ 2*wi ^ 3 - 221184*ei ^ 2*wi ^ 2*x ^ 8 - 1990656*ei ^ 2*wi ^ 2*x ^ 7 - 7464960*ei ^ 2*wi ^ 2*x ^ 6 - 15151104*ei ^ 2*wi ^ 2*x ^ 5 - 18061056*ei ^ 2*wi ^ 2*x ^ 4 - 12814848*ei ^ 2*wi ^ 2*x ^ 3 - 5218560*ei ^ 2*wi ^ 2*x ^ 2 - 1099008*ei ^ 2*wi ^ 2*x - 89424*ei ^ 2*wi ^ 2 - 3072*ei ^ 2*wi*x ^ 6 - 21504*ei ^ 2*wi*x ^ 5 - 53760*ei ^ 2*wi*x ^ 4 - 56832*ei ^ 2*wi*x ^ 3 - 18240*ei ^ 2*wi*x ^ 2 + 7104*ei ^ 2*wi*x + 3744*ei ^ 2*wi + 16*ei ^ 2*x ^ 4 + 128*ei ^ 2*x ^ 3 + 360*ei ^ 2*x ^ 2 + 416*ei ^ 2*x + 169*ei ^ 2 - 55296*ei*wi ^ 2*x ^ 6 - 359424*ei*wi ^ 2*x ^ 5 - 953856*ei*wi ^ 2*x ^ 4 - 1313280*ei*wi ^ 2*x ^ 3 - 978048*ei*wi ^ 2*x ^ 2 - 368064*ei*wi ^ 2*x - 54432*ei*wi ^ 2 - 6912*wi ^ 2*x ^ 4 - 27648*wi ^ 2*x ^ 3 - 38016*wi ^ 2*x ^ 2 - 20736*wi ^ 2*x - 3888*wi ^ 2) * he + (84934656*ei ^ 4*wi ^ 3*x ^ 14 + 1104150528*ei ^ 4*wi ^ 3*x ^ 13 + 6370099200*ei ^ 4*wi ^ 3*x ^ 12 + 21403533312*ei ^ 4*wi ^ 3*x ^ 11 + 46087667712*ei ^ 4*wi ^ 3*x ^ 10 + 65580171264*ei ^ 4*wi ^ 3*x ^ 9 + 60468166656*ei ^ 4*wi ^ 3*x ^ 8 + 32121225216*ei ^ 4*wi ^ 3*x ^ 7 + 4239101952*ei ^ 4*wi ^ 3*x ^ 6 - 6217150464*ei ^ 4*wi ^ 3*x ^ 5 - 4102078464*ei ^ 4*wi ^ 3*x ^ 4 - 727584768*ei ^ 4*wi ^ 3*x ^ 3 + 212751360*ei ^ 4*wi ^ 3*x ^ 2 + 109734912*ei ^ 4*wi ^ 3*x + 13436928*ei ^ 4*wi ^ 3 - 8847360*ei ^ 4*wi ^ 2*x ^ 12 - 116785152*ei ^ 4*wi ^ 2*x ^ 11 - 684785664*ei ^ 4*wi ^ 2*x ^ 10 - 2341011456*ei ^ 4*wi ^ 2*x ^ 9 - 5143191552*ei ^ 4*wi ^ 2*x ^ 8 - 7528660992*ei ^ 4*wi ^ 2*x ^ 7 - 7315992576*ei ^ 4*wi ^ 2*x ^ 6 - 4460396544*ei ^ 4*wi ^ 2*x ^ 5 - 1362417408*ei ^ 4*wi ^ 2*x ^ 4 + 112568832*ei ^ 4*wi ^ 2*x ^ 3 + 255177216*ei ^ 4*wi ^ 2*x ^ 2 + 83794176*ei ^ 4*wi ^ 2*x + 9564480*ei ^ 4*wi ^ 2 - 184320*ei ^ 4*wi*x ^ 10 - 2174976*ei ^ 4*wi*x ^ 9 - 11132928*ei ^ 4*wi*x ^ 8 - 32698368*ei ^ 4*wi*x ^ 7 - 61300224*ei ^ 4*wi*x ^ 6 - 77059584*ei ^ 4*wi*x ^ 5 - 66221568*ei ^ 4*wi*x ^ 4 - 38691072*ei ^ 4*wi*x ^ 3 - 14788944*ei ^ 4*wi*x ^ 2 - 3340656*ei ^ 4*wi*x - 336960*ei ^ 4*wi + 768*ei ^ 4*x ^ 8 + 9216*ei ^ 4*x ^ 7 + 46080*ei ^ 4*x ^ 6 + 125184*ei ^ 4*x ^ 5 + 201888*ei ^ 4*x ^ 4 + 197568*ei ^ 4*x ^ 3 + 114240*ei ^ 4*x ^ 2 + 35568*ei ^ 4*x + 4563*ei ^ 4) * hw
  · linear_combination (-884736*ei*wi ^ 3*x ^ 8 - 7520256*ei*wi ^ 3*x ^ 7 - 27426816*ei*wi ^ 3*x ^ 6 - 55848960*ei*wi ^ 3*x ^ 5 - 69120000*ei*wi ^ 3*x ^ 4 - 52945920*ei*wi ^ 3*x ^ 3 - 24385536*ei*wi ^ 3*x ^ 2 - 6158592*ei*wi ^ 3*x - 653184*ei*wi ^ 3 + 8*ei*x ^ 2 + 20*ei*x + 14*ei - 110592*wi ^ 3*x ^ 6 - 663552*wi ^ 3*x ^ 5 - 1575936*wi ^ 3*x ^ 4 - 1880064*wi ^ 3*x ^ 3 - 1181952*wi ^ 3*x ^ 2 - 373248*wi ^ 3*x - 46656*wi ^ 3 + 1) * he + (-110592*ei ^ 2*wi ^ 2*x ^ 8 - 995328*ei ^ 2*wi ^ 2*x ^ 7 - 3787776*ei ^ 2*wi ^ 2*x ^ 6 - 7934976*ei ^ 2*wi ^ 2*x ^ 5 - 9974016*ei ^ 2*wi ^ 2*x ^ 4 - 7679232*ei ^ 2*wi ^ 2*x ^ 3 - 3530304*ei ^ 2*wi ^ 2*x ^ 2 - 886464*ei ^ 2*wi ^ 2*x - 93312*ei ^ 2*wi ^ 2 + 2304*ei ^ 2*wi*x ^ 5 + 12096*ei ^ 2*wi*x ^ 4 + 24192*ei ^ 2*wi*x ^ 3 + 22752*ei ^ 2*wi*x ^ 2 + 9936*ei ^ 2*wi*x + 1620*ei ^ 2*wi + 48*ei ^ 2*x ^ 4 + 192*ei ^ 2*x ^ 3 + 264*ei ^ 2*x ^ 2 + 144*ei ^ 2*x + 27*ei ^ 2) * hw
  · linear_combination (24*ei*x ^ 2 + 60*ei*x + 42*ei + 3) * he
  · linear_combination (512*ei*wi*x ^ 5 + 2816*ei*wi*x ^ 4 + 6272*ei*wi*x ^ 3 + 6976*ei*wi*x ^ 2 + 3808*ei*wi*x + 784*ei*wi + 8*ei*x ^ 2 + 20*ei*x + 14*ei + 1) * he + (64*ei ^ 2*x ^ 4 + 320*ei ^ 2*x ^ 3 + 624*ei ^ 2*x ^ 2 + 560*ei ^ 2*x + 196*ei ^ 2) * hw
  · linear_combination (-512*ei*wi*x ^ 5 - 3968*ei*wi*x ^ 4 - 11840*ei*wi*x ^ 3 - 17344*ei*wi*x ^ 2 - 12592*ei*wi*x - 3640*ei*wi - 48*wi*x ^ 2 - 96*wi*x - 36*wi) * he

section C7
open PowerSeries

/-- `d/dX` on `ℚ⟦X⟧`. -/
noncomputable abbrev D0 : Derivation ℚ ℚ⟦X⟧ ℚ⟦X⟧ := PowerSeries.derivative

theorem D0_ofNat (n : ℕ) [n.AtLeastTwo] : D0 (ofNat(n) : ℚ⟦X⟧) = 0 := D0.map_natCast n

theorem D0_X : D0 (X : ℚ⟦X⟧) = 1 := PowerSeries.derivative_X

theorem cc_ofNat (n : ℕ) [n.AtLeastTwo] : constantCoeff (ofNat(n) : ℚ⟦X⟧) = (n : ℚ) :=
  map_natCast constantCoeff n

/-- C7: on the conic `Γ+`, near its point `(a, b) = (1/7, 13/14)` (the parametrisation
`(E : α : β) = (8s² - 12s + 6 : -4s² + 12s - 6 : 4s² - 3)` of `Γ+` at `s = 2 + X`), with the derivation
`Dr = d/da = (da/dX)⁻¹ d/dX` of `ℚ⟦X⟧`: `Dr a = 1`, `Dr b = p`, `u = ap - b`, `F(a, p, u) = 0`, `κ = 1` (that is,
`1·(u² - 1) = p(p² - u²)`: the tangent lines lie on `K_1`), `u² - 1 ≠ 0`, `Dr p ≠ 0` (so `Γ+` is not a line), and
`(a, b)` lies on `Γ+`; so `kappa_first_integral_ring` applies to a non-linear integral curve. -/
example : ∃ (Dr : Derivation ℚ ℚ⟦X⟧ ℚ⟦X⟧) (a b p u : ℚ⟦X⟧),
    Dr a = 1 ∧ Dr b = p ∧ u = a * p - b ∧ F3 a p u = 0 ∧ 1 * (u ^ 2 - 1) = p * (p ^ 2 - u ^ 2) ∧
    u ^ 2 - 1 ≠ 0 ∧ Dr p ≠ 0 ∧ 4 * (a ^ 2 - a * b + b ^ 2) = 3 ∧ Dr 1 = 0 := by
  have hE0 : constantCoeff (8 * X ^ 2 + 20 * X + 14 : ℚ⟦X⟧) ≠ 0 := by norm_num [PowerSeries.constantCoeff_X, cc_ofNat]
  have hW0 : constantCoeff (-48 * X ^ 2 - 144 * X - 96 : ℚ⟦X⟧) ≠ 0 := by norm_num [PowerSeries.constantCoeff_X, cc_ofNat]
  have he : (8 * X ^ 2 + 20 * X + 14 : ℚ⟦X⟧) * (8 * X ^ 2 + 20 * X + 14)⁻¹ = 1 := PowerSeries.mul_inv_cancel _ hE0
  have hw : (-48 * X ^ 2 - 144 * X - 96 : ℚ⟦X⟧) * (-48 * X ^ 2 - 144 * X - 96)⁻¹ = 1 := PowerSeries.mul_inv_cancel _ hW0
  obtain ⟨hF, hK, hG, hDa, hDb⟩ := c7_alg (X : ℚ⟦X⟧) _ _ he hw
  have dE : D0 (8 * X ^ 2 + 20 * X + 14 : ℚ⟦X⟧) = 16 * X + 20 := by
    simp only [map_add, Derivation.leibniz, pow_two, D0_X, D0_ofNat, smul_eq_mul]
    ring
  have dA : D0 (-4 * X ^ 2 - 4 * X + 2 : ℚ⟦X⟧) = -8 * X - 4 := by
    simp only [map_add, map_sub, map_neg, Derivation.leibniz, pow_two, D0_X, D0_ofNat, smul_eq_mul]
    ring
  have dB : D0 (4 * X ^ 2 + 16 * X + 13 : ℚ⟦X⟧) = 8 * X + 16 := by
    simp only [map_add, Derivation.leibniz, pow_two, D0_X, D0_ofNat, smul_eq_mul]
    ring
  have dV : D0 (-48 * X ^ 2 - 96 * X - 36 : ℚ⟦X⟧) = -96 * X - 96 := by
    simp only [map_sub, map_neg, Derivation.leibniz, pow_two, D0_X, D0_ofNat, smul_eq_mul]
    ring
  have dW : D0 (-48 * X ^ 2 - 144 * X - 96 : ℚ⟦X⟧) = -96 * X - 144 := by
    simp only [map_sub, map_neg, Derivation.leibniz, pow_two, D0_X, D0_ofNat, smul_eq_mul]
    ring
  have dEi : D0 (8 * X ^ 2 + 20 * X + 14 : ℚ⟦X⟧)⁻¹ = -(8 * X ^ 2 + 20 * X + 14)⁻¹ ^ 2 * D0 (8 * X ^ 2 + 20 * X + 14) := PowerSeries.derivative_inv' _
  have dWi : D0 (-48 * X ^ 2 - 144 * X - 96 : ℚ⟦X⟧)⁻¹ = -(-48 * X ^ 2 - 144 * X - 96)⁻¹ ^ 2 * D0 (-48 * X ^ 2 - 144 * X - 96) := PowerSeries.derivative_inv' _
  set Dr : Derivation ℚ ℚ⟦X⟧ ℚ⟦X⟧ :=
    ((-48 * X ^ 2 - 144 * X - 96 : ℚ⟦X⟧)⁻¹ * (8 * X ^ 2 + 20 * X + 14) ^ 2) • D0 with hDr
  have hDr' : ∀ f : ℚ⟦X⟧,
      Dr f = (-48 * X ^ 2 - 144 * X - 96 : ℚ⟦X⟧)⁻¹ * (8 * X ^ 2 + 20 * X + 14) ^ 2 * D0 f := fun f => rfl
  have ha : Dr ((-4 * X ^ 2 - 4 * X + 2) * (8 * X ^ 2 + 20 * X + 14)⁻¹) = 1 := by
    rw [hDr', Derivation.leibniz, dEi, dE, dA]
    simp only [smul_eq_mul]
    linear_combination hDa
  have hb : Dr ((4 * X ^ 2 + 16 * X + 13) * (8 * X ^ 2 + 20 * X + 14)⁻¹) = (-48 * X ^ 2 - 96 * X - 36) * (-48 * X ^ 2 - 144 * X - 96)⁻¹ := by
    rw [hDr', Derivation.leibniz, dEi, dE, dB]
    simp only [smul_eq_mul]
    linear_combination hDb
  have hne : (((-4 * X ^ 2 - 4 * X + 2 : ℚ⟦X⟧) * (8 * X ^ 2 + 20 * X + 14)⁻¹) * ((-48 * X ^ 2 - 96 * X - 36) * (-48 * X ^ 2 - 144 * X - 96)⁻¹)
      - (4 * X ^ 2 + 16 * X + 13) * (8 * X ^ 2 + 20 * X + 14)⁻¹) ^ 2 - 1 ≠ 0 := by
    intro h
    have h0 := congrArg (fun f : ℚ⟦X⟧ => constantCoeff f) h
    norm_num [PowerSeries.constantCoeff_inv, PowerSeries.constantCoeff_X, cc_ofNat] at h0
  have hp : Dr ((-48 * X ^ 2 - 96 * X - 36) * (-48 * X ^ 2 - 144 * X - 96)⁻¹) ≠ 0 := by
    rw [hDr', Derivation.leibniz, dWi, dW, dV]
    simp only [smul_eq_mul]
    intro h
    have h0 := congrArg (fun f : ℚ⟦X⟧ => constantCoeff f) h
    norm_num [PowerSeries.constantCoeff_inv, PowerSeries.constantCoeff_X, cc_ofNat] at h0
  refine ⟨Dr, _, _, _, _, ha, hb, rfl, hF, hK, hne, hp, hG, ?_⟩
  exact kappa_first_integral_ring Dr _ _ _ _ 1 ha hb rfl hF hK
    (fun y hy => (mul_eq_zero.1 hy).resolve_left (pow_ne_zero 2 hne))

end C7
