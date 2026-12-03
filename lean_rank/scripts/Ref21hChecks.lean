import LeanRank.Headline

/-!
# REF21H: controls for the review of `Headline.lean` and `HeadlineCensus.lean` after R18H's G1 (must compile)

Written by an AI model (ref21h; trimmed by i21, run 21: its file `Ref21hControls.lean`, built in lean-ci run 47017095125,
without the four list facts below), not read by a person. Not part of the library: CI's job `rank` runs it
(`lake env lean scripts/Ref21hChecks.lean` from `lean_rank/`; every theorem must compile). Review REF21H:
`reviews/review_ref21h.md`.

* `sallows_seven`, `sallows_not_isMSS`: Sallows' square `127 46 58 / 2 113 94 / 74 82 97` (the main library's
  `Examples.sallows`) has nine distinct squares, and its three rows, three columns and anti-diagonal sum to `21609`;
  its diagonal does not, and `IsMSS` refuses it. So nine distinct squares and seven of the eight lines can hold
  together: the hypotheses of the capstone are not contradictory short of the last line.
* `capstone_needs_diag`, `capstone_needs_anti`, `capstone_ratio_needs_diag`: with either diagonal dropped from
  `IsMSS` (nine distinct squares kept) the capstone, and its ratio form, are false: Sallows' square (ratio `3 : 11`)
  and its mirror image (ratio `5 : 3`); neither pair is a census pair.
* `edge_sums_ne_needs_more_than_bd`: `edge_sums_ne` (the ratio `1 : 1` does not occur) is false with `Nodup` weakened
  to `b² ≠ d²`, `h² ≠ f²` (which give the hypotheses `b ≠ d`, `h + f ≠ 0` of the main library's census theorems): the
  magic square of squares `5 1 7 / 7 5 1 / 1 7 5` has `b + d = h + f = 8`.
* `one_one_not_census`: `(1, 1)` is not a census pair.
* Left out: REF21H's four list facts (`exceptions1000_nodup`, `exceptions_nodup`, `exceptions1000_ordered`,
  `computationOnly192_eq_filter`, all `decide +kernel` on the lists of 425, 306 and 192 pairs), with which the file
  peaked at 9.6 GB of resident memory on GitHub's runner, above what CI's jobs allow for one file.
-/

namespace LeanRank.Ref21hChecks

open MagicSquareOfSquares LeanRank.HeadlineCensus

/-- Sallows' square: the three rows, the three columns and the anti-diagonal sum to `21609 = 147²`, the diagonal
does not, and the nine squares are distinct. -/
theorem sallows_seven :
    (127 : ℤ) ^ 2 + 46 ^ 2 + 58 ^ 2 = 21609 ∧ (2 : ℤ) ^ 2 + 113 ^ 2 + 94 ^ 2 = 21609 ∧
      (74 : ℤ) ^ 2 + 82 ^ 2 + 97 ^ 2 = 21609 ∧ (127 : ℤ) ^ 2 + 2 ^ 2 + 74 ^ 2 = 21609 ∧
      (46 : ℤ) ^ 2 + 113 ^ 2 + 82 ^ 2 = 21609 ∧ (58 : ℤ) ^ 2 + 94 ^ 2 + 97 ^ 2 = 21609 ∧
      (58 : ℤ) ^ 2 + 113 ^ 2 + 74 ^ 2 = 21609 ∧ (127 : ℤ) ^ 2 + 113 ^ 2 + 97 ^ 2 ≠ 21609 ∧
      [(127 : ℤ) ^ 2, 46 ^ 2, 58 ^ 2, 2 ^ 2, 113 ^ 2, 94 ^ 2, 74 ^ 2, 82 ^ 2, 97 ^ 2].Nodup :=
  ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    (by first | decide +kernel | (norm_num; done))⟩

/-- `IsMSS` refuses Sallows' square (its diagonal). -/
theorem sallows_not_isMSS : ¬ IsMSS 127 46 58 2 113 94 74 82 97 21609 := by
  intro hs
  have h := (LeanRank.Headline.isMSS_iff.mp hs).2.2.2.2.2.2.1
  norm_num at h

/-- **The diagonal is needed**: with the three rows, the three columns and the anti-diagonal only (and nine distinct
squares) the capstone is false: Sallows' square has `b + d = 48`, `h + f = 176`, ratio `3 : 11`, and `(11, 3)` is not
in `computationOnly192`. -/
theorem capstone_needs_diag :
    ¬ ∀ a b c d e f g h i T : ℤ,
      a ^ 2 + b ^ 2 + c ^ 2 = T → d ^ 2 + e ^ 2 + f ^ 2 = T → g ^ 2 + h ^ 2 + i ^ 2 = T →
      a ^ 2 + d ^ 2 + g ^ 2 = T → b ^ 2 + e ^ 2 + h ^ 2 = T → c ^ 2 + f ^ 2 + i ^ 2 = T →
      c ^ 2 + e ^ 2 + g ^ 2 = T →
      [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      ∀ m n : ℕ, n < m → m ≤ 1000 → Nat.Coprime m n →
      (|b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) → (m, n) ∈ computationOnly192 := by
  intro H
  have h1 := H 127 46 58 2 113 94 74 82 97 21609 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by first | decide +kernel | (norm_num; done)) 11 3 (by norm_num)
    (by norm_num) (show Nat.gcd 11 3 = 1 by decide +kernel)
    (Or.inr (NoMSS195Census.abs_of_ratio (by norm_num) (by norm_num) (by norm_num)))
  exact absurd h1 (by decide +kernel)

/-- **The anti-diagonal is needed**: the same with the diagonal in place of the anti-diagonal, on Sallows' square
mirrored (`58 46 127 / 94 113 2 / 97 82 74`: `b + d = 140`, `h + f = 84`, ratio `5 : 3`, not in the list). -/
theorem capstone_needs_anti :
    ¬ ∀ a b c d e f g h i T : ℤ,
      a ^ 2 + b ^ 2 + c ^ 2 = T → d ^ 2 + e ^ 2 + f ^ 2 = T → g ^ 2 + h ^ 2 + i ^ 2 = T →
      a ^ 2 + d ^ 2 + g ^ 2 = T → b ^ 2 + e ^ 2 + h ^ 2 = T → c ^ 2 + f ^ 2 + i ^ 2 = T →
      a ^ 2 + e ^ 2 + i ^ 2 = T →
      [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      ∀ m n : ℕ, n < m → m ≤ 1000 → Nat.Coprime m n →
      (|b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) → (m, n) ∈ computationOnly192 := by
  intro H
  have h1 := H 58 46 127 94 113 2 97 82 74 21609 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by first | decide +kernel | (norm_num; done)) 5 3 (by norm_num)
    (by norm_num) (show Nat.gcd 5 3 = 1 by decide +kernel)
    (Or.inl (NoMSS195Census.abs_of_ratio (by norm_num) (by norm_num) (by norm_num)))
  exact absurd h1 (by decide +kernel)

/-- … and `census_capstone_ratio` likewise needs the diagonal (Sallows' square: `u = 48`, `v = 176`, `gcd = 16`). -/
theorem capstone_ratio_needs_diag :
    ¬ ∀ a b c d e f g h i T : ℤ,
      a ^ 2 + b ^ 2 + c ^ 2 = T → d ^ 2 + e ^ 2 + f ^ 2 = T → g ^ 2 + h ^ 2 + i ^ 2 = T →
      a ^ 2 + d ^ 2 + g ^ 2 = T → b ^ 2 + e ^ 2 + h ^ 2 = T → c ^ 2 + f ^ 2 + i ^ 2 = T →
      c ^ 2 + e ^ 2 + g ^ 2 = T →
      [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000 →
      (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
        min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈ computationOnly192 := by
  intro H
  exact absurd (H 127 46 58 2 113 94 74 82 97 21609 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by first | decide +kernel | (norm_num; done)) (by decide +kernel))
    (by decide +kernel)

/-- **`edge_sums_ne` needs more than `b² ≠ d²`, `h² ≠ f²`**: the magic square of squares `5 1 7 / 7 5 1 / 1 7 5`
(sum `75`, entries repeated) has `b² ≠ d²`, `h² ≠ f²` and `b + d = h + f = 8`. -/
theorem edge_sums_ne_needs_more_than_bd :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 → h ^ 2 ≠ f ^ 2 →
      |b + d| ≠ |h + f| := by
  intro H
  exact H 5 1 7 7 5 1 1 7 5 75 (by unfold IsMSS; constructor <;> norm_num) (by norm_num) (by norm_num)
    (by norm_num)

/-- `(1, 1)` is not a census pair. -/
theorem one_one_not_census : ((1 : ℕ), (1 : ℕ)) ∉ MagicSquareOfSquares.G1.exceptions1000 := by decide +kernel

end LeanRank.Ref21hChecks

#print axioms LeanRank.Ref21hChecks.sallows_seven
#print axioms LeanRank.Ref21hChecks.sallows_not_isMSS
#print axioms LeanRank.Ref21hChecks.capstone_needs_diag
#print axioms LeanRank.Ref21hChecks.capstone_needs_anti
#print axioms LeanRank.Ref21hChecks.capstone_ratio_needs_diag
#print axioms LeanRank.Ref21hChecks.edge_sums_ne_needs_more_than_bd
#print axioms LeanRank.Ref21hChecks.one_one_not_census
