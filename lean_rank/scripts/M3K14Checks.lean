import LeanRank.M3Identities
import LeanRank.M3Finite
import LeanRank.M3Rank
import LeanRank.M3K14Up
import LeanRank.M3K14R1
import LeanRank.M3K14Web
import LeanRank.M3K14Misc
import LeanRank.M3K14Kummer
import LeanRank.M3K14Square
import Mathlib.Algebra.Polynomial.Derivation
import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.RingTheory.PowerSeries.Inverse

/-!
# Non-vacuity controls for the K14 modules (each must COMPILE)

Written by an AI model (k14, run 20); not read by a person. Not part of the library. Run with
`lake env lean scripts/M3K14Checks.lean` from `lean_rank/`.

C1 (K14-D, asked by REFK13 L3 and by BP for K14): the hypotheses of `web_derivation_dom` hold on the conic `Γ+` in
`ℚ⟦X⟧` with the derivation `d/da` (K13's control C7 of `M3IdentitiesChecks.lean`, copied with its algebra `c7_alg`),
and the theorem then gives `(1 : a : b) ∈ Γ+`, `κ ≠ 0` and `(u : -p : 1) ∈ K_1`. (The field version `web_derivation`
needs a field with a non-zero derivation; Mathlib has none ready-made, and `ℚ⟦X⟧` is a domain, not a field.)
C2 (K14-G): `tangent_Nt` at `x = (1, 2, 3)`, `dx = (0, 1, 1)`, `c = (-1, -1, 1)` over `ℚ`.
C3, C4 (K14-H): `K_pm_meet_two` and `K_pm_meet_exactly` at `r = √3` over `ℝ`.
C5 (K14-I): Bremner's point (`m = 2`, `n = 1`: `y = (-1, 5, 7)`) through `lemma23_conics` and back through
`lemma23_points`.
C6 (K14-A): the Lo Shu square is magic, and `isMagic_iff` writes it as `lucas 5 (-3) 1`.
C7 (K14-E): `φ+(0, 1) = (2, 2, 1)` (a tangency point of K13's `tangPts`) and `φ-(0, 1) = (2, 2, -1)`.
C8 (K14-F): `rank_quot_of_spanCard` on the nine unit vectors: dimension 8 in the quotient by `⟨e₀⟩`.
C9 (K14-F): `kummerKer` with no condition has `2⁸` elements, with the single condition `v = e₀` `2⁷`.
C10 (K14-D): the point `(a, b, p, u) = (1/2, -1/2, 1, 1)` of forge F12 satisfies the equations of the case `κ = 1`.
C11 (K14-J): `six_quadrics_iff` at Bremner's point.
C12 (K14-J): the hypotheses of `no_square` are satisfiable.
-/

set_option autoImplicit false

open LeanRank.M3Identities LeanRank.M3Finite LeanRank.M3Rank LeanRank.M3K14

-- C2
example : ∃ l : ℚ, LeanRank.M3Identities.cross ((1 : ℚ), (2 : ℚ), (3 : ℚ)) (0, 1, 1) = (l * -1, l * -1, l * 1) ∧
    NtX (1 : ℚ) 2 3 0 1 1 = l ^ 4 * Nt (1 : ℚ) 2 3 (-1) (-1) 1 :=
  tangent_Nt (1 : ℚ) 2 3 0 1 1 (-1) (-1) 1 (by norm_num) (by norm_num) (by norm_num)

-- C3
example : Kc 1 (Real.sqrt 3) 1 1 = 0 ∧ conK 1 (-Real.sqrt 3) 1 1 = 0 :=
  ⟨(K_pm_meet_two (Real.sqrt 3) (Real.sq_sqrt (by norm_num))).1.1,
    (K_pm_meet_two (Real.sqrt 3) (Real.sq_sqrt (by norm_num))).1.2.2.2.1⟩

-- C4
example : (1 : ℝ) = 1 * 1 ∧ (Real.sqrt 3 = Real.sqrt 3 * 1 ∨ Real.sqrt 3 = -(Real.sqrt 3 * 1)) :=
  K_pm_meet_exactly (Real.sqrt 3) 1 (Real.sqrt 3) 1 1 (Real.sq_sqrt (by norm_num)) (by norm_num) (by norm_num)
    (by simp only [conK]; rw [Real.sq_sqrt (by norm_num)]; norm_num)

-- C5
section C5

/-- Bremner's square at `m = 2`, `n = 1`: `y_{-1} = m² - 2mn - n² = -1`, `y_0 = m² + n² = 5`, `y_1 = m² + 2mn - n² = 7`. -/
def yB (j : ℤ) : ℤ := if j = -1 then -1 else if j = 0 then 5 else 7

example : (25 : ℤ) = (1 * yB 0) ^ 2 ∧ (25 : ℤ) + 24 = (1 * yB 1) ^ 2 := by
  have hz : ∀ c ∈ cells, ((fun c : ℤ × ℤ => (1 : ℤ)) c * yB c.2) ^ 2 = ell c (yB 0 ^ 2) 0 (yB 1 ^ 2 - yB 0 ^ 2) :=
    lemma23_conics (fun _ => (1 : ℤ)) yB (fun _ _ => by norm_num) (by norm_num [yB])
  have h25 : yB 0 ^ 2 = 25 := by norm_num [yB]
  have h24 : yB 1 ^ 2 - yB 0 ^ 2 = 24 := by norm_num [yB]
  rw [h24, h25] at hz
  obtain ⟨-, hE, hE1, -, -⟩ := lemma23_points (25 : ℤ) 24 (fun c => 1 * yB c.2) hz
  exact ⟨hE, hE1⟩

end C5

-- C6
example : IsMagic (![![2, 7, 6], ![9, 5, 1], ![4, 3, 8]] : Fin 3 → Fin 3 → ℤ) ∧
    (![![2, 7, 6], ![9, 5, 1], ![4, 3, 8]] : Fin 3 → Fin 3 → ℤ) = lucas 5 (2 - 5) (6 - 5) := by
  have h : IsMagic (![![2, 7, 6], ![9, 5, 1], ![4, 3, 8]] : Fin 3 → Fin 3 → ℤ) := by
    refine ⟨15, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide
  exact ⟨h, (isMagic_iff _).1 h⟩

-- C7
example : gamP_phi (0 : ℤ) 1 = (2, 2, 1) ∧ gamM_phi (0 : ℤ) 1 = (2, 2, -1) ∧ (2, 2, 1) ∈ tangPts := by
  refine ⟨?_, ?_, ?_⟩
  · simp only [gamP_phi]; norm_num
  · simp only [gamM_phi]; norm_num
  · decide

-- C8
example : Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (1 :: [2, 4, 8, 16, 32, 64, 128, 256]))).map
    (Submodule.span (ZMod 2) {toVec 1}).mkQ) = 8 :=
  rank_quot_of_spanCard 1 [2, 4, 8, 16, 32, 64, 128, 256] 8 (toVec_ne_zero 1 0 (by norm_num) (by decide))
    (by decide +kernel) (by decide +kernel)

-- C9
example : (kummerKer 511 []).length = 2 ^ 8 ∧ (kummerKer 511 [1]).length = 2 ^ 7 := by
  decide +kernel

-- C10 (the point of forge F12): `(a, b, p, u) = (1/2, -1/2, 1, 1)` satisfies `κ = 1`'s equations `h₁`, `h₂` and
-- `u = ap - b`, and lies on `Γ+`.
example : (1 : ℚ) ^ 2 - 1 ^ 2 + 1 - 1 = 0 ∧ 2 * 1 * (1 / 2 : ℚ) - 2 * 1 + 1 = 0 ∧ (1 : ℚ) = 1 / 2 * 1 - (-1 / 2) ∧
    gam (1 : ℚ) 1 (1 / 2) (-1 / 2) = 0 := by
  norm_num [gam]

-- C11 (K14-J): Bremner's point (`z_(i,j) = y_j`, `y = (-1, 5, 7)`) satisfies the six quadrics (checked by `decide`), so
-- `six_quadrics_iff` gives its `(E, α, β)`.
example : ∃ E α β : ℤ, ∀ c ∈ cells, (fun c : ℤ × ℤ => 1 * yB c.2) c ^ 2 = ell c E α β :=
  (six_quadrics_iff (fun c : ℤ × ℤ => 1 * yB c.2)).1.2 (by decide +kernel)

-- C12 (K14-J): the hypotheses of `no_square` are met (`T = {(1,0)}`, `h = g = 1`, `λ = 1`).
example : (1 : MvPolynomial (Fin 2) ℚ) ^ 2 * ∏ c ∈ ({(1, 0)} : Finset (ℤ × ℤ)), lpoly c ≠ MvPolynomial.C 1 * 1 ^ 2 :=
  no_square _ (by decide) ⟨(1, 0), Finset.mem_singleton_self _⟩ 1 1 1 one_ne_zero

-- C1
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

section C1
open PowerSeries

/-- `d/dX` on `ℚ⟦X⟧`. -/
noncomputable abbrev D0 : Derivation ℚ ℚ⟦X⟧ ℚ⟦X⟧ := PowerSeries.derivative

theorem D0_ofNat (n : ℕ) [n.AtLeastTwo] : D0 (ofNat(n) : ℚ⟦X⟧) = 0 := D0.map_natCast n

theorem D0_X : D0 (X : ℚ⟦X⟧) = 1 := PowerSeries.derivative_X

theorem cc_ofNat (n : ℕ) [n.AtLeastTwo] : constantCoeff (ofNat(n) : ℚ⟦X⟧) = (n : ℚ) :=
  map_natCast constantCoeff n

/-- C1 (K13's C7, reused): on the conic `Γ+`, near its point `(a, b) = (1/7, 13/14)` (the parametrisation
`(E : α : β) = (8s² - 12s + 6 : -4s² + 12s - 6 : 4s² - 3)` of `Γ+` at `s = 2 + X`), with the derivation
`Dr = d/da = (da/dX)⁻¹ d/dX` of `ℚ⟦X⟧`: `Dr a = 1`, `Dr b = p`, `u = ap - b`, `F(a, p, u) = 0`, `κ = 1` (that is,
`1·(u² - 1) = p(p² - u²)`: the tangent lines lie on `K_1`), `u² - 1 ≠ 0`, `Dr p ≠ 0` (so `Γ+` is not a line), and
`(a, b)` lies on `Γ+`; so K14's `web_derivation_dom` applies to a non-linear integral curve (with `κ = 1`), and its conclusions
`gam 1 1 a b = 0` (`Γ+`, not `Γ-`), `κ ≠ 0` and `(u : -p : 1) ∈ K_1` hold. -/
example : ∃ (Dr : Derivation ℚ ℚ⟦X⟧ ℚ⟦X⟧) (a b p u : ℚ⟦X⟧),
    Dr a = 1 ∧ Dr b = p ∧ u = a * p - b ∧ Dr p ≠ 0 ∧ F3 a p u = 0 ∧ 1 * (u ^ 2 - 1) = p * (p ^ 2 - u ^ 2) ∧
    gam 1 1 a b = 0 ∧ Kc 1 u (-p) 1 = 0 ∧ (1 : ℚ⟦X⟧) ≠ 0 := by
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
  have h3 : (3 : ℚ⟦X⟧) ≠ 0 := by
    intro h
    have h0 := congrArg (fun f : ℚ⟦X⟧ => constantCoeff f) h
    norm_num [cc_ofNat] at h0
  -- K14-D applied to `Γ+`: its conclusions `κ = 1 → (1 : a : b) ∈ Γ+` and `(u : -p : 1) ∈ K_1`
  obtain ⟨-, -, hκ0, hG1, -, hK1⟩ := web_derivation_dom Dr _ _ _ _ 1 h3 ha hb rfl hp hF hK
  exact ⟨Dr, _, _, _, _, ha, hb, rfl, hp, hF, hK, hG1 rfl, hK1, hκ0⟩

end C1
