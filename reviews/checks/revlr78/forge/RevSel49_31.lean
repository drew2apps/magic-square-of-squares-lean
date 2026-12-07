-- Written by an AI model (REV-LR78, a referee), not read by a person. Forged claims against the 2-Selmer step of C49_31; S1 and S2 must FAIL.
import LeanRank.QF78.C49_31

/-!
# Forged Selmer claims against `LeanRank.QF78.C49_31` (REV-LR78)

`control` is the committed check `c_rows` (it must pass). `forged_S1`: the class `(31, 41)` dropped from the certified
list `c.good`, i.e. claimed refuted by the local tests of `c`; `forged_S2`: the same for `(-1, 5)`, the class of the
2-torsion point `(e₂, 0)`. Both classes are in the 2-Selmer group (PARI: dim Sel₂ = 4, and `c.good` has 16 classes), so
no sound local test refutes them: both must fail.
-/

open LeanRank.QF78 LeanRank.QF78.C49_31 LeanRank.RankZeroGen

namespace LeanRank.QF78.RevSel49_31

theorem control : ci.good.all (fun d₁ => (classesOf c.S₂).all (c.classOK d₁)) = true := by
  decide +kernel

theorem forged_S1 : ci.good.all (fun d₁ => (classesOf c.S₂).all
    (({ c with good := c.good.erase (31, 41) } : RCert).classOK d₁)) = true := by
  decide +kernel

theorem forged_S2 : ci.good.all (fun d₁ => (classesOf c.S₂).all
    (({ c with good := c.good.erase (-1, 5) } : RCert).classOK d₁)) = true := by
  decide +kernel

end LeanRank.QF78.RevSel49_31

#print axioms LeanRank.QF78.RevSel49_31.control
