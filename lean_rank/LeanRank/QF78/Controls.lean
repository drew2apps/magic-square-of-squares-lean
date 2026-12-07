-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.C49_31

/-!
# Non-vacuity controls for `LeanRank.QF78`

Written by an AI model (LR78); not read by a person.

* `need_nopt`: `NoPt` is not empty: the torsion class `(−1, 5)` of `E_{49,31}` has the rational point `(e₂, 0)`;
* `need_hc`: the last hypothesis of `leaf_core` (odd valuation or a non-residue) cannot be dropped: without it the
  other hypotheses hold at `p = 3`;
* `need_joint`: the single-field tests of the first coset of `E_{49,31}` leave survivors (the joint test is needed);
* `tests_refuse`: the kernel checks are not trivially true: a test that does not refute its class is refused.
(`finrank_eq_zero_of_sha`, `noPt2c`, `map_quartic`: their hypotheses hold together in `finrank_49_31`.)
-/

open LeanRank.QF78 LeanRank.QF78.C49_31
open LeanRank.RankZeroGen (classesOf)

namespace LeanRank.QF78.Controls

theorem need_nopt : ¬ NoPt (-5764801) (-923521) (-1) 5 := fun h =>
  h (-5764801) 2401 0 984 (by norm_num) (by norm_num) (by norm_num)

theorem need_hc : ∃ X x u s : ℤ, (3 : ℤ) ^ 1 ∣ X - x ^ 2 ∧ (3 : ℤ) ^ (0 + 1) ∣ X - (3 : ℤ) ^ 0 * u * s ^ 2 ∧
    ¬ (3 : ℤ) ∣ u ∧ ¬ (3 : ℤ) ∣ s ∧ ¬ (0 % 2 = 1 ∨ LeanRank.GaussDescent.qrI 3 u = false) :=
  ⟨1, 1, 1, 1, by norm_num, by norm_num, by norm_num, by norm_num, by decide +kernel⟩

theorem need_joint : survOf ((classesOf F0_0.S).zip sp0_0) ≠ [] := by
  rw [sv0_0]; decide

theorem tests_refuse : checkSc ctx F0_0 (sp0_0.set 0 (.tree 5 4)) = false := by decide +kernel

end LeanRank.QF78.Controls

#print axioms LeanRank.QF78.Controls.need_nopt
#print axioms LeanRank.QF78.Controls.need_hc
#print axioms LeanRank.QF78.Controls.need_joint
#print axioms LeanRank.QF78.Controls.tests_refuse
