import LeanRank.Headline

/-!
# Forged claims against the census capstone (each must FAIL)

Written by an AI model (k11, run 18), not read by a person. Not part of the library. Run with `lake env lean
scripts/HeadlineForge.lean` from `lean_rank/`. Expected: one error per claim, at lines 18 25 32 35 38 41 44 48 52 56 62 65.
-/

open MagicSquareOfSquares LeanRank LeanRank.HeadlineCensus

-- H1 (a pair removed from the list breaks the capstone): the proof of `census_capstone` for the list without its
-- first pair (15, 8); the cover of `CoverDescent.exceptions` is refused by the kernel.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) {m n : ℕ} (hnm : n < m)
    (hm : m ≤ 1000) (hcop : Nat.Coprime m n) (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ computationOnly192.erase (15, 8) :=
  census_capstone_of_cover _ (by decide +kernel) hs hd hnm hm hcop hr

-- H2 (the same, without the last pair (999, 320)).
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) {m n : ℕ} (hnm : n < m)
    (hm : m ≤ 1000) (hcop : Nat.Coprime m n) (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ computationOnly192.dropLast :=
  census_capstone_of_cover _ (by decide +kernel) hs hd hnm hm hcop hr

-- H3 (the same, without (631, 71) from the middle of the list).
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) {m n : ℕ} (hnm : n < m)
    (hm : m ≤ 1000) (hcop : Nat.Coprime m n) (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ computationOnly192.erase (631, 71) :=
  census_capstone_of_cover _ (by decide +kernel) hs hd hnm hm hcop hr

-- H4 (a pair of the list claimed closed in Lean): (15, 8) is not in `leanClosed`.
example : ((15 : ℤ), (8 : ℤ)) ∈ leanClosed := by decide +kernel

-- H5 (a pair closed in Lean claimed computation-only): (195, 28) is not in the list.
example : (195, 28) ∈ computationOnly192 := by decide +kernel

-- H6 (a list with a Lean-closed pair added is not disjoint from `leanClosed`).
example : ∀ x ∈ (223, 167) :: computationOnly192, ((x.1 : ℤ), (x.2 : ℤ)) ∉ leanClosed := by decide +kernel

-- H7 (a wrong count).
example : computationOnly192.length = 191 := by decide +kernel

-- H8 (the nine are needed): `leanClosed` without the nine does not cover `CoverDescent.exceptions`.
example : ∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈
    CensusClosureMSS.censusClosureRatios ++ CensusRows.ratiosAll ∨ x ∈ computationOnly192 := by decide +kernel

-- H9 (the six of `CensusClosure` are needed).
example : ∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈ nineRatios ++ CensusRows.ratiosAll ∨
    x ∈ computationOnly192 := by decide +kernel

-- H10 (the rows of `CensusRows` are needed).
example : ∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈
    nineRatios ++ CensusClosureMSS.censusClosureRatios ∨ x ∈ computationOnly192 := by decide +kernel

-- H11 (a uniform name read for another ratio): `no_mss_ratio_195_28` is not a statement about 195 : 27.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 27 ≠ |h + f| * 195 ∧ |h + f| * 27 ≠ |b + d| * 195 :=
  LeanRank.Headline.no_mss_ratio_195_28 hs hd

-- H12 (the list is not all of `CoverDescent.exceptions`: the 114 pairs closed in Lean are left out).
example : ∀ x ∈ CoverDescent.exceptions, x ∈ computationOnly192 := by decide +kernel
