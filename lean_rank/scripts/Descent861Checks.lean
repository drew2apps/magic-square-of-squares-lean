import LeanRank.Descent861

/-!
# Controls for `LeanRank.Descent861` (each must PASS)

Written by an AI model (k8, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/Descent861Checks.lean` from `lean_rank/`. **Expected: no error.**

C1: the point `(0, 0)` of order 2 is on `E0` (the curve is not empty of the torsion the bound counts).
C2: the four classes of `D1` are not excluded by stage 1 (the test accepts the true classes).
C3: the two surviving Gaussian classes pass all nine stage-2 tests; `qrI` accepts a residue.
C4: the Gaussian factors `η_d` have norm `d`.
-/

open LeanRank.GaussDescent LeanRank.Descent861

-- C1
example : (MagicSquareOfSquares.E1Rank.Wc (2289517201409088004 : ℚ)
    1384466520307932706250913766056326404).Nonsingular 0 0 :=
  MagicSquareOfSquares.E1Rank.Wc_ns good.hb good.hd (by norm_num)

-- C2
example : s1excl 1 = false ∧ s1excl 92833 = false ∧ s1excl 17755657 = false ∧
    s1excl 1648310906281 = false := by decide +kernel

-- C3
example : ok2 1 0 1 = true ∧ ok2 1 1 356921 = true := by decide +kernel
example : qrI 13 3 = true ∧ qrI 17755657 4 = true := by decide +kernel

-- C4
example : ∀ d ∈ D1, eta d * star (eta d) = (d : GI) := by decide +kernel
