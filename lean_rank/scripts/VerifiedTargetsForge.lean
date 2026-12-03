import LeanRank.NoMSS991Census
import LeanRank.HeadlineCensus

/-!
Written by an AI model (vb, run 21), not read by a person. Not part of the library.

Forged pins for `scripts/VerifiedTargets.lean`: each `example` restates a target with one detail changed and must be
refused (one error each, at the line of its proof term); nothing else may fail. They show that the statement pins of
`VerifiedTargets.lean` bite. Run from `lean_rank/` with `lake env lean scripts/VerifiedTargetsForge.lean`.
-/

open MagicSquareOfSquares

section
variable {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
  (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
include hs hd

-- V1: another ratio (992 for 991)
example : |b + d| * 263 ≠ |h + f| * 992 := LeanRank.NoMSS991Census.no_mss_991_263_abs hs hd
-- V2: the other orientation given to the theorem of the first
example : |b + d| * 263 ≠ |h + f| * 991 := LeanRank.NoMSS991Census.no_mss_991_263_abs_rev hs hd
-- V3: the capstone's conclusion with another list (the 119 pairs of the cover descent)
example {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) : (m, n) ∈ CoverDescent.ratios :=
  LeanRank.HeadlineCensus.census_capstone hs hd hnm hm hcop hr
-- V4: the capstone's bound 1000 raised to 2000
example {m n : ℕ} (hnm : n < m) (hm : m ≤ 2000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ LeanRank.HeadlineCensus.computationOnly192 :=
  LeanRank.HeadlineCensus.census_capstone hs hd hnm hm hcop hr
end

-- V5: distinctness weakened to `b² ≠ d²` (the census form needs all nine distinct)
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) (hbd : b ^ 2 ≠ d ^ 2) :
    |b + d| * 263 ≠ |h + f| * 991 := LeanRank.NoMSS991Census.no_mss_991_263_abs hs hbd
-- V6: the list's length 191
example : LeanRank.HeadlineCensus.computationOnly192.length = 191 :=
  LeanRank.HeadlineCensus.computationOnly192_length
