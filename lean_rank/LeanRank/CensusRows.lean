import LeanRank.CensusRowsB1
import LeanRank.CensusRowsB2
import LeanRank.CensusRowsB3
import LeanRank.CensusRowsB4
import LeanRank.CensusRowsB6
import LeanRank.CensusRowsB7
import LeanRank.CensusRowsB8
import LeanRank.CensusRowsB9

/-!
# The census closures of the batches `CensusRowsB1`–`B4`, `B6`–`B9` together

Written by an AI model (k7, run 17); not read by a person.  Second proofs of closures that the census already counts
(tier B, PARI); no count changes.

`no_mss_rows`: no 3×3 magic square of nine distinct squares (the main library's `IsMSS`, distinctness as
`[a², …, i²].Nodup`) has edge ratio `(b + d) : (h + f)` in `ratiosAll`, the 144 ratios of the eight batches
(there is no batch 5), 125 of them census pairs closed by "an elliptic curve of rank 0" (99 with a trivial point;
26 without, which the main library's cover-descent table already excludes, `IsMSS.ratio_ne_of_coverDescent`),
the other 19 partners with `m > 1000` of census pairs of the list (not census pairs):
* B1–B3: 94 ratios, 82 census pairs with a trivial point, 12 partners;
* B4 (torsion step of `CensusTorsion.lean`, also used in B7, B8): 26 ratios, 22 census pairs (12 with a trivial point, 10 without),
  4 partners;
* B6 (rank 0 along two 2-isogenies): 4 ratios, 3 census pairs with a trivial point, 1 partner;
* B7, B8 (rank 0 along one 2-isogeny): 2 + 4 ratios, 2 census pairs with a trivial point and 2 without, 2 partners;
* B9: 14 ratios, census pairs without a trivial point.
Each comes from `no_mss_batch` of its batch.
-/

namespace LeanRank.CensusRows

open MagicSquareOfSquares

/-- The ratios of the eight batches. -/
def ratiosAll : List (ℤ × ℤ) :=
  LeanRank.CensusRowsB1.ratios ++ LeanRank.CensusRowsB2.ratios ++ LeanRank.CensusRowsB3.ratios ++
    LeanRank.CensusRowsB4.ratios ++ LeanRank.CensusRowsB6.ratios ++ LeanRank.CensusRowsB7.ratios ++
    LeanRank.CensusRowsB8.ratios ++ LeanRank.CensusRowsB9.ratios

theorem ratiosAll_length : ratiosAll.length = 144 := by decide +kernel

/-- **No `IsMSS` with nine distinct entries has an edge ratio in `ratiosAll`.** -/
theorem no_mss_rows : ∀ p ∈ ratiosAll, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 := by
  intro p hp
  simp only [ratiosAll, List.mem_append] at hp
  rcases hp with ((((((hp | hp) | hp) | hp) | hp) | hp) | hp) | hp
  · exact LeanRank.CensusRowsB1.no_mss_batch p hp
  · exact LeanRank.CensusRowsB2.no_mss_batch p hp
  · exact LeanRank.CensusRowsB3.no_mss_batch p hp
  · exact LeanRank.CensusRowsB4.no_mss_batch p hp
  · exact LeanRank.CensusRowsB6.no_mss_batch p hp
  · exact LeanRank.CensusRowsB7.no_mss_batch p hp
  · exact LeanRank.CensusRowsB8.no_mss_batch p hp
  · exact LeanRank.CensusRowsB9.no_mss_batch p hp

end LeanRank.CensusRows

#print axioms LeanRank.CensusRows.ratiosAll_length
#print axioms LeanRank.CensusRows.no_mss_rows
