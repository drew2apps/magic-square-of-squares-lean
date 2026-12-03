import LeanRank.Headline

/-!
# REF21H: forged claims against `Headline.lean` / `HeadlineCensus.lean` after R18H's G1 (each must FAIL)

Written by an AI model (ref21h), not read by a person. Not part of the library. Run with
`lake env lean scripts/Ref21hForge.lean` from `lean_rank/`. Expected: one error per claim, at lines 13 15 20 22 24 26.
-/

open MagicSquareOfSquares LeanRank LeanRank.HeadlineCensus

-- F1: Sallows' square (nine distinct squares; rows, columns, anti-diagonal) taken for `IsMSS`: the diagonal fails.
example : IsMSS 127 46 58 2 113 94 74 82 97 21609 := by unfold IsMSS; constructor <;> norm_num
-- F2: its mirror image (rows, columns, diagonal) taken for `IsMSS`: the anti-diagonal fails.
example : IsMSS 58 46 127 94 113 2 97 82 74 21609 := by unfold IsMSS; constructor <;> norm_num
-- F3: `edge_sums_ne` applied to `5 1 7 / 7 5 1 / 1 7 5` (a magic square of squares with `b + d = h + f`): the
-- kernel refuses its `Nodup` (entries repeated).
example : |(1 : ℤ) + 7| ≠ |(7 : ℤ) + 1| := HeadlineCensus.edge_sums_ne (a := 5) (b := 1) (c := 7) (d := 7) (e := 5)
    (f := 1) (g := 1) (h := 7) (i := 5) (T := 75) (by unfold IsMSS; constructor <;> norm_num)
    (by decide +kernel)
-- F4: the ratio `1 : 1` claimed impossible for that square (false: `8 = 8`).
example : |(1 : ℤ) + 7| ≠ |(7 : ℤ) + 1| := by decide +kernel
-- F5: `(1, 1)` claimed a census pair.
example : ((1 : ℕ), (1 : ℕ)) ∈ G1.exceptions1000 := by decide +kernel
-- F6: Sallows' ratio `11 : 3` claimed in the list.
example : ((11 : ℕ), (3 : ℕ)) ∈ computationOnly192 := by decide +kernel
