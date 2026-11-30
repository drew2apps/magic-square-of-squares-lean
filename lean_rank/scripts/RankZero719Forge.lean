import LeanRank.RankZero719

/-!
# Negative controls and non-vacuity for `RankZero719.lean` (not part of the library)

Written by an AI model (k1, run 16); not read by a person.  Run with
`lake env lean scripts/RankZero719Forge.lean`; every `example` must compile.  Refused:

1. `cE` with the allowed class `b/4 = 102101366161` removed (the class of the point `(0, 0)`);
2. `cF` with the allowed class `−1` removed (the class of `(0, 0)` on the isogenous curve);
3. `cF` without the Euler test at `719` (the classes `±1438` survive), or without the one at `241`
   (the classes `±11`, `±15818` survive);
4. an Euler test at `719` for a class with `719 ∤ d` does not apply (`d = 11`).
Accepted (non-vacuity): `W719` has the point `(0, 0)`, so `T0` exists; a class with a real solution of
its quartic passes the Euler test (`d = −1` at `719`: the test does not apply, `719 ∤ d`).
-/

open LeanRank.RankZeroGen LeanRank.RankZeroIsog LeanRank.RankZero719

-- 1.
example : ({ cE with good := [1] } : ICert).classOK 102101366161 = false := by decide +kernel
-- 2.
example : ({ cF with good := [1] } : ICert).classOK (-1) = false := by decide +kernel
-- 3.
example : ({ cF with tests := [.tab 5 25 sq25, .eulD 157, .eulD 241] } : ICert).classOK 1438
    = false := by decide +kernel
example : ({ cF with tests := [.tab 5 25 sq25, .eulD 157, .eulV 719] } : ICert).classOK 11
    = false := by decide +kernel
-- 4.
example : ITest.excl 359352 (-1601338393600) 11 (.eulV 719) = false := by decide +kernel

-- non-vacuity
example : (MagicSquareOfSquares.E1Rank.T0 good_W719) ≠ 0 := MagicSquareOfSquares.E1Rank.T0_ne_zero _
example : ITest.excl 359352 (-1601338393600) (-1) (.eulV 719) = false := by decide +kernel
