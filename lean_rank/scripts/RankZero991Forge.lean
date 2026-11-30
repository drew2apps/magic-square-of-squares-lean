import LeanRank.RankZero991

/-!
# Negative controls for `RankZero991.lean` (not part of the library)

Written by an AI model (k1, run 16); not read by a person.  Run with
`lake env lean scripts/RankZero991Forge.lean`; every `example` must compile.  Refused (`row = false`):
`c991` with the good class `(621357, 260633)` (the image of `(e₂, 0)`) removed, and `c991` without each of the
tests `m1E 991`, `x2 263`, `m0E 7`, `m0E 13`, `m2E 29` (each needed by some class, shown on one row).
Accepted (non-vacuity): the four good classes pass every new test (they are classes of points of order 2).
-/

open LeanRank.RankZeroGen LeanRank.RankZero991

def tl : List LTest2 := [.base (.twE 3 14326214111 (-14565815264)), .base (.twE 11 3907149303 (-3972495072)),
    .base (.twE 19 2262033807 (-2299865568)), .m1E 991 43368963, .x2 263 621357 (-166149984),
    .m0E 7 (-891784608), .m0E 13 (-258564768), .m2E 29 103063125, .base (.tab 2 16 sq16),
    .base (.tab 2 32 sq32)]

example : tl = c991.tests := rfl

example : ({ c991 with good := [(1, 1), (-521266, -621357), (-329802, -164901)] } : Cert3).row 621357
    = false := by decide +kernel
example : ({ c991 with tests := tl.eraseIdx 3 } : Cert3).row 3419 = false := by decide +kernel
example : ({ c991 with tests := tl.eraseIdx 4 } : Cert3).row 1982 = false := by decide +kernel
example : ({ c991 with tests := tl.eraseIdx 5 } : Cert3).row 3458 = false := by decide +kernel
example : ({ c991 with tests := tl.eraseIdx 6 } : Cert3).row 6 = false := by decide +kernel
example : ({ c991 with tests := tl.eraseIdx 7 } : Cert3).row 526 = false := by decide +kernel

-- non-vacuity: the good classes pass the new tests
example : m1EPass 991 (-43697445792) 621357 260633 = true ∧ x2Pass 263 621357 (-166149984) 621357 260633
    = true ∧ m0EPass 7 42978642333 (-521266) (-621357) = true ∧
    m2EPass 29 42978642333 (-329802) (-164901) = true := by decide +kernel
