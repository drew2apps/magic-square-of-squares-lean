import LeanRank.NoMSS195Census
import LeanRank.NoMSS991Census
import LeanRank.NoMSS719Census
import LeanRank.NoMSS809Closed
import LeanRank.NoMSS861Final
import LeanRank.HeadlineCensus
import LeanRank.Headline

/-!
# The census closures and the capstone: statements pinned, axioms printed

Written by an AI model (vb, run 21; the pins of `edge_sums_ne` and of the list's facts added by i21 after the review REF21H), not read by a person. Not part of the library. Run from `lean_rank/` with
`lake env lean scripts/VerifiedTargets.lean` after `lake build` of the modules imported above (or with
`scripts/verify_targets.sh` from the repository root, which builds only those modules and their imports).
Expected: no error, and exactly the lines of `scripts/axioms_targets.txt` (CI compares them byte for byte).

For each target below (`census_capstone_of_cover` and the nine `Headline.no_mss_ratio_*`, conjunctions of the census forms
above: axioms only):
* an `example` restates the theorem's statement in this file's own words and proves it by applying the library
  theorem; so this file fails to elaborate if a target's statement changes (a ratio, an orientation, a hypothesis
  added or dropped), and the reader can check the statement here rather than in the library;
* `#print axioms` prints the axioms the theorem depends on (expected: `propext`, `Classical.choice`, `Quot.sound`,
  nothing else; in particular no `sorryAx` and no hypothesis-free `axiom`).

What this file does not show: that the statements say what the census means (read `Headline.lean`, `isMSS_iff`
below, and `docs/VERIFIED_BUILD.md`); anything about the 192 pairs that the census closes by computation only
(`HeadlineCensus.computationOnly192`); anything about Mathlib, `EllipticCurves` or the Lean kernel, which are trusted.

Targets: the census forms (`|b + d| : |h + f|` and its inverse, nine distinct squares, no other hypothesis) of the
nine pairs of the second-descent chains — the seven closures of run 17 (991:263, 627:364, 719:161, 440:279,
809:409, 609:200, 861:620) and the two of run 16 (195:28, 223:167) — the capstone `census_capstone` and its
ratio-level form `census_capstone_ratio` (in `HeadlineCensus` and their restatements in `Headline`), the nine
one-name theorems `Headline.no_mss_ratio_*`, `Headline.isMSS_iff` (the definition written out), and since 0.8.4 (the
review REF21H) `edge_sums_ne` (the ratio `1 : 1` does not occur; in `HeadlineCensus` and `Headline`) and
`Headline.computationOnly192_facts` (what the list of the capstone is).
-/

open MagicSquareOfSquares

/-! ## The definition -/

example {a b c d e f g h i T : ℤ} :
    IsMSS a b c d e f g h i T ↔
      a ^ 2 + b ^ 2 + c ^ 2 = T ∧ d ^ 2 + e ^ 2 + f ^ 2 = T ∧ g ^ 2 + h ^ 2 + i ^ 2 = T ∧
      a ^ 2 + d ^ 2 + g ^ 2 = T ∧ b ^ 2 + e ^ 2 + h ^ 2 = T ∧ c ^ 2 + f ^ 2 + i ^ 2 = T ∧
      a ^ 2 + e ^ 2 + i ^ 2 = T ∧ c ^ 2 + e ^ 2 + g ^ 2 = T :=
  LeanRank.Headline.isMSS_iff

/-! ## The nine pairs, census form: `|b + d| : |h + f|` is neither `m : n` nor `n : m` -/

section
variable {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
  (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
include hs hd

-- run 16: 195 : 28 and 223 : 167
example : |b + d| * 28 ≠ |h + f| * 195 := LeanRank.NoMSS195Census.no_mss_195_28_abs hs hd
example : |h + f| * 28 ≠ |b + d| * 195 := LeanRank.NoMSS195Census.no_mss_195_28_abs_rev hs hd
example : |b + d| * 167 ≠ |h + f| * 223 := LeanRank.NoMSS195Census.no_mss_223_167_abs hs hd
example : |h + f| * 167 ≠ |b + d| * 223 := LeanRank.NoMSS195Census.no_mss_223_167_abs_rev hs hd
-- run 17: 991 : 263 and 627 : 364
example : |b + d| * 263 ≠ |h + f| * 991 := LeanRank.NoMSS991Census.no_mss_991_263_abs hs hd
example : |h + f| * 263 ≠ |b + d| * 991 := LeanRank.NoMSS991Census.no_mss_991_263_abs_rev hs hd
example : |b + d| * 364 ≠ |h + f| * 627 := LeanRank.NoMSS991Census.no_mss_627_364_abs hs hd
example : |h + f| * 364 ≠ |b + d| * 627 := LeanRank.NoMSS991Census.no_mss_627_364_abs_rev hs hd
-- run 17: 719 : 161 and 440 : 279
example : |b + d| * 161 ≠ |h + f| * 719 := LeanRank.NoMSS719Census.no_mss_719_161_abs hs hd
example : |h + f| * 161 ≠ |b + d| * 719 := LeanRank.NoMSS719Census.no_mss_719_161_abs_rev hs hd
example : |b + d| * 279 ≠ |h + f| * 440 := LeanRank.NoMSS719Census.no_mss_440_279_abs hs hd
example : |h + f| * 279 ≠ |b + d| * 440 := LeanRank.NoMSS719Census.no_mss_440_279_abs_rev hs hd
-- run 17: 809 : 409 and 609 : 200
example : |b + d| * 409 ≠ |h + f| * 809 := LeanRank.NoMSS809Closed.no_mss_809_409_abs hs hd
example : |h + f| * 409 ≠ |b + d| * 809 := LeanRank.NoMSS809Closed.no_mss_809_409_abs_rev hs hd
example : |b + d| * 200 ≠ |h + f| * 609 := LeanRank.NoMSS809Closed.no_mss_609_200_abs hs hd
example : |h + f| * 200 ≠ |b + d| * 609 := LeanRank.NoMSS809Closed.no_mss_609_200_abs_rev hs hd
-- run 17: 861 : 620
example : |b + d| * 620 ≠ |h + f| * 861 := LeanRank.NoMSS861Final.no_mss_861_620_abs hs hd
example : |h + f| * 620 ≠ |b + d| * 861 := LeanRank.NoMSS861Final.no_mss_861_620_abs_rev hs hd

/-! ## The capstone -/

example {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ LeanRank.HeadlineCensus.computationOnly192 :=
  LeanRank.HeadlineCensus.census_capstone hs hd hnm hm hcop hr

example (hm : max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000) :
    (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
      min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈
      LeanRank.HeadlineCensus.computationOnly192 :=
  LeanRank.HeadlineCensus.census_capstone_ratio hs hd hm

example {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ LeanRank.HeadlineCensus.computationOnly192 :=
  LeanRank.Headline.census_capstone hs hd hnm hm hcop hr

example (hm : max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000) :
    (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
      min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈
      LeanRank.HeadlineCensus.computationOnly192 :=
  LeanRank.Headline.census_capstone_ratio hs hd hm

/-! ## The ratio `1 : 1` does not occur (review REF21H) -/

example : |b + d| ≠ |h + f| := LeanRank.HeadlineCensus.edge_sums_ne hs hd
example : |b + d| ≠ |h + f| := LeanRank.Headline.edge_sums_ne hs hd

end

/-- The list of the capstone has 192 entries. -/
example : LeanRank.HeadlineCensus.computationOnly192.length = 192 :=
  LeanRank.HeadlineCensus.computationOnly192_length

/-- What the list is: 192 distinct census pairs, outside the cover descent and `leanClosed`, which with `leanClosed`
cover the 306 pairs of `CoverDescent.exceptions`. (Review REF21H.) -/
example : LeanRank.HeadlineCensus.computationOnly192.length = 192 ∧ LeanRank.HeadlineCensus.computationOnly192.Nodup ∧
    (∀ x ∈ LeanRank.HeadlineCensus.computationOnly192, x ∈ G1.exceptions1000 ∧ x ∉ CoverDescent.ratios ∧
      ((x.1 : ℤ), (x.2 : ℤ)) ∉ LeanRank.HeadlineCensus.leanClosed) ∧
    (∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈ LeanRank.HeadlineCensus.leanClosed ∨
      x ∈ LeanRank.HeadlineCensus.computationOnly192) :=
  LeanRank.Headline.computationOnly192_facts

/-! ## Axioms (the lines of `scripts/axioms_targets.txt`) -/

#print axioms LeanRank.Headline.isMSS_iff
#print axioms LeanRank.NoMSS195Census.no_mss_195_28_abs
#print axioms LeanRank.NoMSS195Census.no_mss_195_28_abs_rev
#print axioms LeanRank.NoMSS195Census.no_mss_223_167_abs
#print axioms LeanRank.NoMSS195Census.no_mss_223_167_abs_rev
#print axioms LeanRank.NoMSS991Census.no_mss_991_263_abs
#print axioms LeanRank.NoMSS991Census.no_mss_991_263_abs_rev
#print axioms LeanRank.NoMSS991Census.no_mss_627_364_abs
#print axioms LeanRank.NoMSS991Census.no_mss_627_364_abs_rev
#print axioms LeanRank.NoMSS719Census.no_mss_719_161_abs
#print axioms LeanRank.NoMSS719Census.no_mss_719_161_abs_rev
#print axioms LeanRank.NoMSS719Census.no_mss_440_279_abs
#print axioms LeanRank.NoMSS719Census.no_mss_440_279_abs_rev
#print axioms LeanRank.NoMSS809Closed.no_mss_809_409_abs
#print axioms LeanRank.NoMSS809Closed.no_mss_809_409_abs_rev
#print axioms LeanRank.NoMSS809Closed.no_mss_609_200_abs
#print axioms LeanRank.NoMSS809Closed.no_mss_609_200_abs_rev
#print axioms LeanRank.NoMSS861Final.no_mss_861_620_abs
#print axioms LeanRank.NoMSS861Final.no_mss_861_620_abs_rev
#print axioms LeanRank.HeadlineCensus.census_capstone_of_cover
#print axioms LeanRank.HeadlineCensus.census_capstone
#print axioms LeanRank.HeadlineCensus.census_capstone_ratio
#print axioms LeanRank.HeadlineCensus.computationOnly192_length
#print axioms LeanRank.Headline.census_capstone
#print axioms LeanRank.Headline.census_capstone_ratio
#print axioms LeanRank.Headline.no_mss_ratio_195_28
#print axioms LeanRank.Headline.no_mss_ratio_223_167
#print axioms LeanRank.Headline.no_mss_ratio_991_263
#print axioms LeanRank.Headline.no_mss_ratio_627_364
#print axioms LeanRank.Headline.no_mss_ratio_719_161
#print axioms LeanRank.Headline.no_mss_ratio_440_279
#print axioms LeanRank.Headline.no_mss_ratio_861_620
#print axioms LeanRank.Headline.no_mss_ratio_609_200
#print axioms LeanRank.Headline.no_mss_ratio_809_409
#print axioms LeanRank.HeadlineCensus.edge_sums_ne
#print axioms LeanRank.Headline.edge_sums_ne
#print axioms LeanRank.Headline.computationOnly192_facts
