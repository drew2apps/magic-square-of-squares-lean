import LeanRank.Descent809

/-!
# Controls for `LeanRank.Descent809` (each must PASS)

Written by an AI model (k8, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/Descent809Checks.lean` from `lean_rank/`. **Expected: no error.**

C1: the point `(0, 0)` of order 2 is on `E` (the curve has the torsion the bound counts).
C2: the four classes of `D1` are not excluded by stage 1 (the test accepts the true classes).
C3: the two surviving classes `r = 1, 809` (for `d = 1`) pass all seven stage-2 tests; `qrI` accepts a residue.
C4: the factors `η_d` have norm `d`, and `σ(η̄_d) > 0` holds through the sign conditions.
-/

open LeanRank.Sqrt2Descent LeanRank.Descent809
open LeanRank.GaussDescent (qrI)

-- C1
example : (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Nonsingular 0 0 :=
  MagicSquareOfSquares.E1Rank.Wc_ns good.hb good.hd (by norm_num)

-- C2
example : s1excl 1 = false ∧ s1excl 330881 = false ∧ s1excl 1618 = false ∧ s1excl 818 = false := by
  decide +kernel

-- C3
example : ok2 1 1 = true ∧ ok2 1 809 = true := by decide +kernel
example : qrI 7 2 = true ∧ qrI 409 2 = true := by decide +kernel

-- C4
example : ∀ d ∈ D1, eta d * star (eta d) = (d : Z2) ∧ 0 < (star (eta d)).re ∧ (star (eta d)).im ≤ 0 := by
  decide +kernel
