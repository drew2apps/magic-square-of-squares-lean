-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.C49_31
import LeanRank.QF78.RowChunk

/-!
# Forged claims against `LeanRank.QF78` (each must FAIL)

Written by an AI model (LR78); not read by a person. Not part of the library. Run with
`lake env lean scripts/QF78Forge.lean` from `lean_rank/`.

**Expected: exactly 12 errors, one per forged claim F1–F12, and no other error.**

Against the 4-descent certificate of `E_{49,31}` (`QF78.C49_31K0`, coset 1, `ξ = (−1, 41)`, two fields):
F1 a survivor of field 1 dropped from the survivor list; F2 a survivor (`k = −21`) claimed refuted by the tree at
`3`; F3 a test replaced by one that does not refute the class (a tree at 5 for the class `k = 1`); F4 a pair test
removed and the pair claimed not to survive; F5 a wrong square root of `205` modulo `31⁸`; F6 a wrong table of
squares of `ℤ[√205]/16` (the square `1` removed); F7 `3` claimed a square modulo `7` by `qrN`; F8 the tests of
field 1 claimed for field 2; F9 the rank-0 theorem claimed for a neighbouring curve
(`n⁴ + 1`); F10 the first coset claimed refuted by the single-field tests alone (`noPt1c` needs no survivors).
Against the row blocks of `RowChunk` (`rows_blk`): F11 a block whose row has a failing test; F12 a block with one test
too few.
-/

open LeanRank.QF78 LeanRank.QF78.C49_31
open LeanRank.RankZeroGen (classesOf)
open WeierstrassCurve WeierstrassCurve.Affine

-- F1
example : survOf ((classesOf F0_0.S).zip sp0_0) = L0_0.tail := by decide +kernel

-- F2
example : checkSc ctx F0_0 (sp0_0.set 84 (.tree 3 4)) = true := by decide +kernel

-- F3
example : checkSc ctx F0_0 (sp0_0.set 0 (.tree 5 4)) = true := by decide +kernel

-- F4
example : survOf ((prodL L0_0 L0_1).zip (sp0_01.set 0 .none)) = [] := by decide +kernel

-- F5
example : ∀ t ∈ [((205 : ℤ), (31 : ℕ), (242176281699 : ℤ))], ((t.2.1 : ℤ)) ^ 8 ∣ t.2.2 * t.2.2 - t.1 := by
  decide +kernel

-- F6
example : ∀ t ∈ ctx.masks.map (fun t => if t.1 = 205 ∧ t.2.1 = 16 then (t.1, t.2.1, t.2.2 - 2 ^ 16) else t),
    maskOK t.1 t.2.1 t.2.2 = true := by
  decide +kernel

-- F7
example : qrN 7 3 = true := by decide

-- F8
example : checkSc ctx F0_1 sp0_0 = true := by decide +kernel

-- F9
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-5764801) (-923522)).Point = 0 := finrank_49_31

-- F10
example : survOf ((classesOf F0_0.S).zip sp0_0) = [] := by decide +kernel

-- F11
example : (prodL ([1, 2, 0] : List ℕ) ([1, 2] : List ℕ)).length = (([0, 0, 0, 0] : List ℕ) ++ (([0, 0] : List ℕ) ++ [])).length ∧
    ((prodL ([1, 2, 0] : List ℕ) ([1, 2] : List ℕ)).zip (([0, 0, 0, 0] : List ℕ) ++ (([0, 0] : List ℕ) ++ []))).all
      (fun x => decide (0 < x.1.1 * x.1.2)) = true :=
  all_of_blk_zero (rows_blk _ _ _ _ _ 0 2 (by decide) (rows_blk _ _ _ _ _ 2 1 (by decide) (by decide)))

-- F12
example : (prodL ([1, 2, 3] : List ℕ) ([1, 2] : List ℕ)).length = (([0, 0, 0] : List ℕ) ++ (([0, 0] : List ℕ) ++ [])).length ∧
    ((prodL ([1, 2, 3] : List ℕ) ([1, 2] : List ℕ)).zip (([0, 0, 0] : List ℕ) ++ (([0, 0] : List ℕ) ++ []))).all
      (fun x => decide (0 < x.1.1 * x.1.2)) = true :=
  all_of_blk_zero (rows_blk _ _ _ _ _ 0 2 (by decide) (rows_blk _ _ _ _ _ 2 1 (by decide) (by decide)))
