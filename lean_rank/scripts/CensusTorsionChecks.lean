import LeanRank.CensusRowsB4

/-!
# Non-vacuity checks for `LeanRank.CensusTorsion` and `LeanRank.CensusRowsB4` (each must PASS)

Written by an AI model (k7, run 17); not read by a person.  Not part of the library.  Run with
`lake env lean scripts/CensusTorsionChecks.lean` from `lean_rank/`.  **Expected: no error.**

* The bound 8 of both torsion routes is attained: `#E(ℚ) = 8` for `(71, 49)` (one prime, `card_le_eight`) and for
  `(595, 452)` (two primes, gcd 8), so the hypotheses of `card_le_eight` are met by a real curve and the theorems
  are not vacuous.
* Every reduction used has more points than `E(ℚ)`: `16` modulo 13 for `(71, 49)`; `24` and `32` modulo 19 and 23 for
  `(595, 452)` (so `CensusClosure.card_le` alone gives only `≤ 16` and `≤ 24`).
* A point of order 4 of `(71, 49)`: `(m²n², m²n²(m² + n²))` with `2P = (0, 0)` — the halves of `(0, 0)` that
  `card_le_eight` must show are not themselves doubles.
* The batch has 26 ratios.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.CensusClosure LeanRank.CensusRowsB4

example : Nat.card (curve (-25411681) (-5764801)).Point = 8 := card_71_49
example : Nat.card (curve (-125333700625) (-41740124416)).Point = 8 := card_595_452

example : Fintype.card Ep_71_49.toAffine.Point = 16 := cardp_71_49
example : Fintype.card Ep_595_452.toAffine.Point = 24 := cardp_595_452
example : Fintype.card Eq_595_452.toAffine.Point = 32 := cardq_595_452

-- `(12103441, 90073807922)` lies on `Y² = X(X + 71⁴)(X + 49⁴)`, `12103441 = 71²·49²`, `90073807922 = 71²·49²·(71² + 49²)`.
example : (90073807922 : ℤ) ^ 2 = 12103441 * (12103441 + 25411681) * (12103441 + 5764801) := by norm_num
example : (12103441 : ℤ) = 71 ^ 2 * 49 ^ 2 ∧ (90073807922 : ℤ) = 71 ^ 2 * 49 ^ 2 * (71 ^ 2 + 49 ^ 2) := by norm_num
-- its double is `(0, 0)`: `x² = e₂e₃`, the condition of `CensusTorsion.sq_of_double_eq`.
example : (12103441 : ℤ) ^ 2 = (-25411681) * (-5764801) := by norm_num

example : ratios.length = 26 := by decide
