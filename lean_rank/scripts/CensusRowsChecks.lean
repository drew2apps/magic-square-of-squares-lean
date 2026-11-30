import LeanRank.CensusRowsB1

/-!
# Non-vacuity controls for `LeanRank.CensusRowsB1` (each must compile)

Written by an AI model (k7, run 17); not read by a person.  Not part of the library.  Run with
`lake env lean scripts/CensusRowsChecks.lean` from `lean_rank/`; expected: no error.

* `control_hbf_needed`: without the hypothesis `b² ≠ f²`, `ratio_ne_45_28` would be false: the degenerate
  square of squares `53² 73² 17² / 17² 53² 73² / 73² 17² 53²` (roots `53 73 17 / 17 53 73 / 73 −17 53`, the trivial
  point `τ = 1` of `45 : 28`) satisfies the eight line equations, has `b² ≠ d²` and edge ratio `90 : 56 = 45 : 28`.
* The three values of `τ` in `tau_45_28` are attained (`τ = 0`: `45², 28²`; `τ = ±1`: `53², 53²`).
* The batch list has 20 ratios; its theorem applies to each.
-/

open LeanRank.CensusRowsB1

theorem control_hbf_needed :
    ¬ ∀ a b c d e f g h i T : ℤ,
      a ^ 2 + b ^ 2 + c ^ 2 = T → d ^ 2 + e ^ 2 + f ^ 2 = T → g ^ 2 + h ^ 2 + i ^ 2 = T →
      a ^ 2 + d ^ 2 + g ^ 2 = T → b ^ 2 + e ^ 2 + h ^ 2 = T → c ^ 2 + f ^ 2 + i ^ 2 = T →
      a ^ 2 + e ^ 2 + i ^ 2 = T → c ^ 2 + e ^ 2 + g ^ 2 = T → b ^ 2 ≠ d ^ 2 →
      (b + d) * 28 ≠ (h + f) * 45 := by
  intro H
  exact H 53 73 17 17 53 73 73 (-17) 53 8427 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)

example : ∃ r0 r8 : ℚ, r0 ^ 2 = 2025 + 784 * (0 : ℚ) ^ 2 ∧ r8 ^ 2 = 784 + 2025 * (0 : ℚ) ^ 2 :=
  ⟨45, 28, by norm_num, by norm_num⟩

example : ∃ r0 r8 : ℚ, r0 ^ 2 = 2025 + 784 * (1 : ℚ) ^ 2 ∧ r8 ^ 2 = 784 + 2025 * (1 : ℚ) ^ 2 :=
  ⟨53, 53, by norm_num, by norm_num⟩

example : ∃ r0 r8 : ℚ, r0 ^ 2 = 2025 + 784 * (-1 : ℚ) ^ 2 ∧ r8 ^ 2 = 784 + 2025 * (-1 : ℚ) ^ 2 :=
  ⟨53, 53, by norm_num, by norm_num⟩

example : ratios.length = 20 := by decide

example : ((73 : ℤ), (17 : ℤ)) ∈ ratios := by decide

#print axioms control_hbf_needed
