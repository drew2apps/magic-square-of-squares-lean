import LeanRank.CensusRowsB4

/-!
# Forged claims against `LeanRank.CensusTorsion` and `LeanRank.CensusRowsB4` (each must FAIL)

Written by an AI model (k7, run 17); not read by a person.  Not part of the library.  Run with
`lake env lean scripts/CensusTorsionForge.lean` from `lean_rank/`.

**Expected: exactly 7 errors, one per forged claim T1–T7, and no other error.**

T1 a wrong count of `Ẽ(𝔽₁₃)` for `(71, 49)` (8 instead of 16); T2 the one-prime route (`card_le_eight`) asked for
`#E(ℚ) ≤ 4` for `(71, 49)`; T3 the hypothesis "`r − e₂` is not a square" for `(4, 3)`, where `m² + n² = 25` is a
square (`r − e₂ = 400 = 20²`; that curve has a point of order 8); T4 a wrong count of `Ẽ(𝔽₂₃)` for `(595, 452)`
(24 instead of 32); T5 the two-prime route asked for `#E(ℚ) ≤ 4` for `(595, 452)` (`gcd(24, 32) = 8 ∤ 4`); T6 a wrong
curve coefficient (`e₃ = −49⁴ − 1`) in the statement of `finrank_71_49`; T7 a list of the affine points of
`(71, 49)` with the point `(12103441, −90073807922)` missing.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.RankZeroIsog LeanRank.CensusClosure LeanRank.CensusRowsB4

-- T1: `Ẽ(𝔽₁₃)` has 16 points, not 8.
example : Fintype.card Ep_71_49.toAffine.Point = 8 := by decide +kernel

-- T2: the route of `fin_card_le_71_49` with the bound 4.
example : Nat.card (curve (-25411681) (-5764801)).Point ≤ 4 := by
  have h16 := card_le 13 25411681 5764801 (by norm_num) finrank_71_49 Ep_71_49 base_71_49 cardp_71_49
  haveI := h16.1
  exact LeanRank.CensusTorsion.card_le_eight (by decide) (by decide) (by decide)
    (LeanRank.CensusTorsion.card_dvd 13 25411681 5764801 (by norm_num) finrank_71_49 Ep_71_49 base_71_49 cardp_71_49)
    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))
    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))
    12103441 (by norm_num)
    (LeanRank.CensusTorsion.not_isSquare_between (N := 37515122) (k := 6124) (by norm_num) (by norm_num)
      (by norm_num))
    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))

-- T3: for `(m, n) = (4, 3)`: `r = m²n² = 144`, `e₂ = −256`, `r − e₂ = 400 = 20²`.
example : ¬ IsSquare (((144 : ℤ) : ℚ) - ((-256 : ℤ) : ℚ)) :=
  LeanRank.CensusTorsion.not_isSquare_between (N := 400) (k := 19) (by norm_num) (by norm_num) (by norm_num)

-- T4: `Ẽ(𝔽₂₃)` of `(595, 452)` has 32 points, not 24.
example : Fintype.card Eq_595_452.toAffine.Point = 24 := by decide +kernel

-- T5: the route of `fin_card_le_595_452` with the bound 4.
example : Nat.card (curve (-125333700625) (-41740124416)).Point ≤ 4 := by
  have d1 := LeanRank.CensusTorsion.card_dvd 19 125333700625 41740124416 (by norm_num) finrank_595_452 Ep_595_452
    base_595_452 cardp_595_452
  have d2 := LeanRank.CensusTorsion.card_dvd 23 125333700625 41740124416 (by norm_num) finrank_595_452 Eq_595_452
    baseq_595_452 cardq_595_452
  exact Nat.le_of_dvd (by norm_num) ((Nat.dvd_gcd d1 d2).trans (by first | decide | norm_num))

-- T6: `finrank_71_49` is not a statement about the curve with `e₃ = −5764802`.
example : Module.finrank ℤ (curve (-25411681) (-5764802)).Point = 0 := finrank_71_49

-- T7: the affine points of `(71, 49)` without `(12103441, −90073807922)`.
example {x y : ℚ} (h : y ^ 2 = x * (x + 25411681) * (x + 5764801)) :
    (x, y) ∈ ([(0, 0), ((-5764801), 0), ((-25411681), 0), ((-12103441), 31953084240),
      ((-12103441), (-31953084240)), (12103441, 90073807922)] : List (ℚ × ℚ)) := by
  obtain ⟨i, hi⟩ := points_71_49 (.some x y (ns (by push_cast; linear_combination h)))
  have hk := congrArg key hi
  fin_cases i <;> simp [pts_71_49, key] at hk <;> obtain ⟨rfl, rfl⟩ := hk <;> simp
