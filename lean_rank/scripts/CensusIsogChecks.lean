import LeanRank.CensusRowsB6

/-!
# Non-vacuity checks for the isogeny route of `LeanRank.CensusRowsB6` (each must PASS)

Written by an AI model (k7, run 17); not read by a person.  Not part of the library.  Run with
`lake env lean scripts/CensusIsogChecks.lean` from `lean_rank/`.  **Expected: no error.**

* The curve certified by rows, `Y² = X(X − 802135684)(X − 829440000)`, is not the census curve
  `Y² = X(X + 239⁴)(X + 1)` (its coefficients differ), and both have rank 0 in Lean.
* `E(ℚ)` of the census curve has 8 points (so the chain's finiteness is attained, not vacuous), and the
  batch has 4 ratios.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.CensusClosure LeanRank.CensusRowsB6

example : (curve 802135684 829440000).a₂ ≠ (curve (-3262808641) (-1)).a₂ := by
  simp only [curve]; norm_num

example : Module.finrank ℤ (curve 802135684 829440000).Point = 0 := finrank_239_1_iso
example : Module.finrank ℤ (curve (-3262808641) (-1)).Point = 0 := finrank_239_1
example : Nat.card (curve (-3262808641) (-1)).Point = 8 := card_239_1
example : ratios.length = 4 := by decide
