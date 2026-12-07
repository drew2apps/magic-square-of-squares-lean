-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Census

/-!
# Forged claims against `LeanRank.QF78.Census` (each must FAIL)

Written by an AI model (LR78); not read by a person. Not part of the library. Run with
`lake env lean scripts/QF78CensusForge.lean` from `lean_rank/`.

**Expected: exactly 3 errors, one per forged claim F1–F3, and no other error.** F1 the list of the capstone claimed one
pair shorter; F2 the capstone claimed for that shorter list (its first pair dropped); F3 the census form claimed for
`127 : 97`, a census pair whose rank 0 rests on `L(E,1) ≠ 0` only, not a ratio of the batches.
-/

open MagicSquareOfSquares LeanRank.QF78.Census

-- F1
example : computationOnly132.length = 131 := by decide +kernel

-- F2
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) : (m, n) ∈ computationOnly132.tail :=
  census_capstone_qf78 hs hd hnm hm hcop hr

-- F3
example : ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * 97 ≠ |h + f| * 127 ∧ |h + f| * 97 ≠ |b + d| * 127 :=
  fun a b c d e f g h i T => no_mss_qf78_census (127, 97) (by decide +kernel) a b c d e f g h i T
