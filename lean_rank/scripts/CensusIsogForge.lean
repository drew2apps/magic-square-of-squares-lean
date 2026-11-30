import LeanRank.CensusRowsB6

/-!
# Forged claims against the isogeny route of `LeanRank.CensusRowsB6` (each must FAIL)

Written by an AI model (k7, run 17); not read by a person.  Not part of the library.  Run with
`lake env lean scripts/CensusIsogForge.lean` from `lean_rank/`.

**Expected: exactly 5 errors, one per forged claim I1–I5, and no other error.**

For `(239, 1)`: I1 the second isogeny's image with a wrong coefficient (`e₂ = 802135685`); I2 the translation by
the other root `(m² − n²)² = 3262694400` with the coefficients of the root `(m² + n²)² = 3262922884`; I3 the census
curve written as `Wc` with a wrong `b`; I4 `finite_239_1` read as a statement about another curve (`e₃ = −2`);
I5 `finrank_239_1_iso` read as a statement about the census curve itself.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.CensusClosure LeanRank.CensusRowsB6

-- I1
example (X : ℚ) :
    X * (X ^ 2 + (-2 * (3263151368 : ℚ)) * X + ((3263151368 : ℚ) ^ 2 - 4 * 745525672227856))
      = X * (X - 4 * ((802135685 : ℤ) : ℚ)) * (X - 4 * ((829440000 : ℤ) : ℚ)) := by push_cast; ring

-- I2
example (x : ℚ) :
    x ^ 3 + (-2 * (3262808642 : ℚ)) * x ^ 2 + ((3262808642 : ℚ) ^ 2 - 4 * 3262808641) * x + 0
      = (x - 3262694400) * ((x - 3262694400) ^ 2 + 3263151368 * (x - 3262694400) + 745525672227856) := by ring

-- I3
example : curve (-3262808641) (-1) = MagicSquareOfSquares.E1Rank.Wc (3262808642 : ℚ) 3262808640 := by
  ext <;> simp only [curve, MagicSquareOfSquares.E1Rank.Wc] <;> norm_num

-- I4
example : Finite (curve (-3262808641) (-2)).Point := finite_239_1

-- I5
example : Module.finrank ℤ (curve (-3262808641) (-1)).Point = 0 := finrank_239_1_iso
