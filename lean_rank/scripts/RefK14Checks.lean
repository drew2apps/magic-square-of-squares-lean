import LeanRank.M3K14Up
import LeanRank.M3K14R1
import LeanRank.M3K14Web
import LeanRank.M3K14Misc
import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.RingTheory.PowerSeries.Inverse
import LeanRank.M3K14Kummer

/-!
# REFK14: controls for the reviewer's forges (each must COMPILE)

Written by an AI model (refk14, run 20); not read by a person. Not part of the library.
CT1 (for forge G8): the line `b = -1` in `ℚ⟦X⟧` (`a = X`, `p = 0`, `u = 1`) satisfies every hypothesis of `web_S_ne`
except `Dr p ≠ 0`, and has `u² - 1 = 0`: so that hypothesis is needed.
CT2 (for forge G6): the point `(1/7, 13/14)` of K14's control C1 is on `Γ+`.
CT3 (for forge G1): the true statement, by the same tactic, compiles (the forge fails only by its exponent).
CT4: the hypotheses of the generated `_eta` theorems are satisfiable (`up_0_0_eta`, `r1_001_eta` at `w = t = 1`).
CT5 (for forge G15 and K14's F25): the TRUE values of `table1_r` are reached by `rw`, the mechanism of G15.
-/

set_option autoImplicit false

open LeanRank.M3Identities LeanRank.M3Finite LeanRank.M3Rank LeanRank.M3K14 PowerSeries

noncomputable abbrev Dq : Derivation ℚ ℚ⟦X⟧ ℚ⟦X⟧ := PowerSeries.derivative

-- CT1
example : Dq (X : ℚ⟦X⟧) = 1 ∧ Dq (-1 : ℚ⟦X⟧) = 0 ∧ (1 : ℚ⟦X⟧) = X * 0 - (-1) ∧
    2 * X * 0 * 1 * ((0 : ℚ⟦X⟧) ^ 2 - 1) + ((1 : ℚ⟦X⟧) ^ 2 - 1) * (1 ^ 2 - 3 * 0 ^ 2) = 0 ∧
    Dq (0 : ℚ⟦X⟧) = 0 ∧ (1 : ℚ⟦X⟧) ^ 2 - 1 = 0 :=
  ⟨PowerSeries.derivative_X, by rw [Derivation.map_neg, Derivation.map_one_eq_zero, neg_zero], by ring, by ring,
    Derivation.map_zero _, by ring⟩

-- CT2
example : gam 1 (1 : ℚ) (1/7) (13/14) = 0 := by norm_num [gam]

-- CT3
example (w s dw ds : ℚ) : NtX (1) (s) (w^2 - s - 1) (0) (ds) (2*w*dw - ds) = w ^ 2 * (w ^ 2 * upM0_1_1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_1_1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_1_1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_1_1 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_1_1 w s * dw ^ 0 * ds ^ 4) := by simp only [NtX, Nt, upM0_1_1, upM1_1_1, upM2_1_1, upM3_1_1, upM4_1_1]; ring

-- CT4
example := up_0_0_eta (K := ℚ) 1 2 1 1 one_ne_zero
example := r1_001_eta (K := ℚ) 1 2 1 1 one_ne_zero

-- CT5
example : ∀ c ∈ edges, Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask (cells.erase c) :: (cellParity c).map mask))).map (Submodule.span (ZMod 2) {toVec (mask (cells.erase c))}).mkQ) = 4 := fun c hc => by rw [table1_r.2.2.2.2.2.2.2.2.2.1 c hc]
example : Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells :: [[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]].map mask))).map (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 2 := by rw [table1_r.1]
