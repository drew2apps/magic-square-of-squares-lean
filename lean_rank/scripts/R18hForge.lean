import LeanRank.Headline

/-!
# R18H: forged claims against K11's census capstone (each must FAIL)

Written by an AI model (r18h; brought into the repository by i18, run 18, with G8 rewritten for the
`census_capstone_ratio` without the hypothesis `u ≠ v`), not read by a person. Not part of the library. Run with
`lake env lean scripts/R18hForge.lean` from `lean_rank/`; ci.yml and lean-ci.yml check that it fails, one error per
claim, at the lines they list (G1–G14, in order).
-/

open MagicSquareOfSquares LeanRank LeanRank.HeadlineCensus

-- G1: a pair of the nine, (809, 409), moved into the list: the list is no longer disjoint from `leanClosed`.
example : ∀ x ∈ computationOnly192 ++ [(809, 409)], ((x.1 : ℤ), (x.2 : ℤ)) ∉ leanClosed := by
  decide +kernel
-- G2: the same for a pair of `CensusClosure`, (4, 3).
example : ∀ x ∈ (4, 3) :: computationOnly192, ((x.1 : ℤ), (x.2 : ℤ)) ∉ leanClosed := by
  decide +kernel
-- G3: the same for a pair of `CensusRows`, (35, 12).
example : ∀ x ∈ (35, 12) :: computationOnly192, ((x.1 : ℤ), (x.2 : ℤ)) ∉ leanClosed := by
  decide +kernel
-- G4: a pair of the cover-descent table, (231, 16), added: it is in `CoverDescent.ratios`.
example : ∀ x ∈ (231, 16) :: computationOnly192, x ∉ CoverDescent.ratios := by
  decide +kernel
-- G5: the other direction of a move: (15, 8) claimed closed in Lean; the exclusion of `leanClosed` is not one for it.
example : ∀ p ∈ leanClosed ++ [((15 : ℤ), (8 : ℤ))], ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * p.2 ≠ |h + f| * p.1 ∧ |h + f| * p.2 ≠ |b + d| * p.1 :=
  no_mss_leanClosed
-- G6: a coprime pair that is not a census pair, (16, 9), added.
example : ∀ x ∈ (16, 9) :: computationOnly192, x ∈ G1.exceptions1000 := by
  decide +kernel
-- G7: a repeated pair.
example : ((15, 8) :: computationOnly192).Nodup := by
  decide +kernel
-- G8: a wrong ratio, not in lowest terms (the larger sum and the smaller, undivided).
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    (hm : max (b + d).natAbs (h + f).natAbs ≤ 1000) :
    (max (b + d).natAbs (h + f).natAbs, min (b + d).natAbs (h + f).natAbs) ∈ computationOnly192 :=
  census_capstone_ratio hs hd hm
-- G9: the conclusion in the wrong order, (n, m) with n < m.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) {m n : ℕ} (hnm : n < m)
    (hm : m ≤ 1000) (hcop : Nat.Coprime m n) (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (n, m) ∈ computationOnly192 :=
  census_capstone hs hd hnm hm hcop hr
-- G10: a wrong ratio definition, the sums of opposite edges `|b + h| : |d + f|`.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) {m n : ℕ} (hnm : n < m)
    (hm : m ≤ 1000) (hcop : Nat.Coprime m n) (hr : |b + h| * n = |d + f| * m ∨ |d + f| * n = |b + h| * m) :
    (m, n) ∈ computationOnly192 :=
  census_capstone hs hd hnm hm hcop hr
-- G11: `Nodup` dropped, `b² ≠ d²`, `h² ≠ f²` kept (false: `HeadlineCensus.capstone_needs_more_than_bd`).
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) (hbd : b ^ 2 ≠ d ^ 2) (hhf : h ^ 2 ≠ f ^ 2)
    {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ computationOnly192 :=
  census_capstone hs hbd hnm hm hcop hr
-- G12: a uniform name read for another ratio (991 : 236 for 991 : 263).
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 236 ≠ |h + f| * 991 ∧ |h + f| * 236 ≠ |b + d| * 991 := LeanRank.Headline.no_mss_ratio_991_263 hs hd
-- G13: a wrong count of the pairs of `CoverDescent.exceptions` in `leanClosed`.
example : (CoverDescent.exceptions.filter fun x => decide (((x.1 : ℤ), (x.2 : ℤ)) ∈ leanClosed)).length = 115 := by
  decide +kernel
-- G14: the seven lines without the anti-diagonal taken for `IsMSS` (roots `1 0 0 / 0 0 1 / 0 1 0`, `T = 1`).
example : IsMSS 1 0 0 0 0 1 0 1 0 1 := by unfold IsMSS; constructor <;> norm_num
