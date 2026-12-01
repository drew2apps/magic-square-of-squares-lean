import LeanRank.QuadCert809
import LeanRank.QuadCert861
import LeanRank.QuadCertDm1
import LeanRank.Descent809
import LeanRank.Descent861

/-!
# Controls for `QuadCert` (no error expected)

Written by an AI model (k12, run 18); not read by a person.  Not part of the library: run with
`lake env lean scripts/QuadCertChecks.lean`; no error is expected.
-/

open LeanRank.QuadCert MagicSquareOfSquares.E1Rank

-- C1: the class `(1, 809)` (that of the 2-torsion point) passes every stage-2 test of 809, so no certificate with
-- an empty survivor list can exist for that test list (non-vacuity of the tests).
example : LeanRank.QuadCert809.cert.T2s.any (T2.excl LeanRank.QuadCert809.cert 1 809) = false := by decide +kernel

-- C2: the same for 861's `(1, 356921)`, and for the trivial classes `(1, 1)` (809) and `(1, 2)` (861).
example : LeanRank.QuadCert861.cert.T2s.any (T2.excl LeanRank.QuadCert861.cert 1 356921) = false := by
  decide +kernel
example : LeanRank.QuadCert809.cert.T2s.any (T2.excl LeanRank.QuadCert809.cert 1 1) = false := by decide +kernel
example : LeanRank.QuadCert861.cert.T2s.any (T2.excl LeanRank.QuadCert861.cert 1 2) = false := by decide +kernel

-- C3: the elements `η_d` have the norms `d` (here `c = 1`).
example : (LeanRank.QuadCert861.cert.η 92833).norm = 92833 := by decide +kernel
example : (LeanRank.QuadCert809.cert.η 1618).norm = 1618 := by decide +kernel

-- C4: definitionally equal statements to K8's theorems (`Descent861.finrank_E861`, `Descent809.finrank_E809`), with
-- other proofs (`rfl` on the proofs; the texts differ by the `MagicSquareOfSquares.E1Rank.` prefix of `Wc` in K8's 809
-- file).
example : LeanRank.QuadCert861.finrank_E861 = LeanRank.Descent861.finrank_E861 := rfl
example : LeanRank.QuadCert809.finrank_E809 = LeanRank.Descent809.finrank_E809 := rfl

-- C5: `(0, 0)` is a point of both curves (the 2-torsion point counted in `#E(ℚ)[2] = 2`).
example : (Wc (3729952748 : ℚ) 286616173619549764).Equation 0 0 := Wc_eq.mpr (by norm_num)
example : (Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Equation 0 0 :=
  Wc_eq.mpr (by norm_num)

-- C6: the surviving class `(1, 4207)` of the certificate over `ℚ(i)` that uses the prime-power table passes every
-- stage-2 test, the table included (so that test does not exclude the class it must keep).
example : LeanRank.QuadCertDm1.cert.T2s.any (T2.excl LeanRank.QuadCertDm1.cert 1 4207) = false := by decide +kernel
