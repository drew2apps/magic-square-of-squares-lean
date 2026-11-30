import MagicSquareOfSquares.LocalLawFive

/-!
# Forged claims about LL-2 / LL-5 / LL-S: every example below must be REFUSED by Lean

Written by an AI model (k4), not read by a person. Run from the repository root:
`lake env lean scripts/LocalLawForge.lean` must exit non-zero with exactly one error in each of the
examples 1–8, at lines 26 29 32 40 43 46 49 53, and nothing else may fail (the last example, the
honest version, must be accepted). Nothing here is part of the library.

1 LL-2 with `2 ∣ m` for `4 ∣ m` (the ratio `2 : 1`)
2 LL-5 with `5 ∣ m² + n²` for `25 ∣ m² + n²` (the ratio `2 : 1`, `5 ∥ 5`)
3 the order of `m, n` ignored at 2 (the ratio `3 : 4`)
4 the certificate modulo 8 with the conclusion `m = 0` (false: `m = 4` passes)
5 the certificate modulo 25 claiming that nothing passes in the chart `(t : 1), (s : 1)`
6 a table entry with one square root changed (`r7 = 1121` replaced by `1122`)
7 a class that is not in the table claimed to be (`t = 2`, `25 ∤ 5`)
8 LL-S without the factor 2 (`(2,1,1,7) ↦ (2,1,7,1)`)
-/

namespace MagicSquareOfSquares.LocalLaw.Forge

open MagicSquareOfSquares.LocalLaw

-- 1
example : Passes 2 2 1 1 7 2 1 := (passes_two_iff ⟨0, 1, by norm_num⟩).mpr (by norm_num)

-- 2
example : Passes 5 2 1 1 7 2 1 := (passes_five_iff ⟨0, 1, by norm_num⟩).mpr (by norm_num)

-- 3
example : Passes 2 2 1 1 7 3 4 := (passes_two_iff ⟨-1, 1, by norm_num⟩).mpr (by norm_num)

-- 4
example : ∀ m n u v : ZMod 8, (4 * m ≠ 0 ∨ 4 * n ≠ 0) → (4 * u ≠ 0 ∨ 4 * v ≠ 0) →
    (((2 : ℤ) : ZMod 8) * (g0 m n u v).1, ((2 : ℤ) : ZMod 8) * (g0 m n u v).2) ∈ sq8 →
    (((1 : ℤ) : ZMod 8) * (g8 m n u v).1, ((1 : ℤ) : ZMod 8) * (g8 m n u v).2) ∈ sq8 →
    (((1 : ℤ) : ZMod 8) * (gL m n u v).1, ((1 : ℤ) : ZMod 8) * (gL m n u v).2) ∈ sq8 →
    (((7 : ℤ) : ZMod 8) * (gU m n u v).1, ((7 : ℤ) : ZMod 8) * (gU m n u v).2) ∈ sq8 →
    m = 0 := by decide +kernel

-- 5
example : ∀ t s : ZMod 25, ¬OK5 1 t 1 s 1 := by decide +kernel

-- 6
example : EntryOk ⟨7, 0, 1, 542, 542, 1, 1, 78, 80, 295, 1122⟩ := by decide +kernel

-- 7
example : ∃ w ∈ table5, w.t = 2 := by decide +kernel

-- 8 (with `Passes` irreducible here, so the refusal is a plain type mismatch, not a timeout)
attribute [local irreducible] Passes in
example {m n : ℤ} (h : Passes 2 2 1 1 7 m n) : Passes 2 2 1 7 1 m n := passes_swap h

/-- The honest versions are accepted (sanity check of the file itself). -/
example : Passes 2 2 1 1 7 4 3 ∧ Passes 5 2 1 1 7 4 3 :=
  ⟨passes_two_four_three.1, passes_five_four_three.1⟩

end MagicSquareOfSquares.LocalLaw.Forge
