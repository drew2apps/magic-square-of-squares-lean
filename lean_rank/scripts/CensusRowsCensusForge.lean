import LeanRank.CensusRowsCensus

/-!
# Forged claims against K7's census closures and their census form (each must FAIL)

Written by an AI model (i17g, run 17), not read by a person; the claims X1–X15 are review r17o's, moved here unchanged
(the import and the opened namespace name `CensusRowsCensus`). Not part of the library. Run with `lake env lean
scripts/CensusRowsCensusForge.lean` from `lean_rank/`. Expected: one error per claim, at lines 18 21 32 35 40 48 56 59 69 74 79 83 87 91 97.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open MagicSquareOfSquares LeanRank.RankZeroGen LeanRank.RankZeroIsog LeanRank.CensusClosure
open LeanRank.CensusRows LeanRank.CensusRowsCensus

-- X1 (a ratio not closed in the census): `no_mss_rows` at the open ratio 440:279; `decide` refutes membership.
example : ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup → (b + d) * 279 ≠ (h + f) * 440 :=
  no_mss_rows (440, 279) (by decide +kernel)

-- X2 (a non-census ratio in the list): some entry with m ≤ 1000 outside `G1.exceptions1000`.
example : ∃ p ∈ ratiosAll, p.1 ≤ 1000 ∧ (p.1.toNat, p.2.toNat) ∉ G1.exceptions1000 := by decide +kernel

-- X3 (a curve of positive rank): a class-of-x certificate for `w·f0·f8` at the open pair 15:8 (rank 1 by PARI,
-- generator of class −2) whose good classes are those of the 16 torsion points only.
def forgedX3 : XCert where
  a := 54721
  b := 207360000
  S := [2, 3, 5]
  good := [1, 15, -1, -15]
  tests := [.eulN 7, .eulN 17, .eulN 23]

example : forgedX3.check = true := by decide +kernel

-- X4 (a wrong curve): `finrank_357_20` read for `e₃ = −160001`.
example : Module.finrank ℤ (curve (-16243247601) (-160001)).Point = 0 := LeanRank.CensusRowsB9.finrank_357_20

-- X5 (a dropped torsion point, batch B9): the affine points of 357:20 without `(50979600, −6517690880400)`.
example {x y : ℚ} (h : y ^ 2 = x * (x + 16243247601) * (x + 160000)) :
    (x, y) ∈ ([(0, 0), ((-160000), 0), ((-16243247601), 0), ((-50979600), 6476907200400),
      ((-50979600), (-6476907200400)), (50979600, 6517690880400)] : List (ℚ × ℚ)) := by
  obtain ⟨i, hi⟩ := LeanRank.CensusRowsB9.points_357_20 (.some x y (ns (by push_cast; linear_combination h)))
  have hk := congrArg key hi
  fin_cases i <;> simp [LeanRank.CensusRowsB9.pts_357_20, key] at hk <;> obtain ⟨rfl, rfl⟩ := hk <;> simp

-- X6 (a dropped torsion point, the isogeny route of B6): the affine points of 239:1 without `(57121, −3262865762)`.
example {x y : ℚ} (h : y ^ 2 = x * (x + 3262808641) * (x + 1)) :
    (x, y) ∈ ([(0, 0), ((-1), 0), ((-3262808641), 0), ((-57121), 3262751520), ((-57121), (-3262751520)),
      (57121, 3262865762)] : List (ℚ × ℚ)) := by
  obtain ⟨i, hi⟩ := LeanRank.CensusRowsB6.points_239_1 (.some x y (ns (by push_cast; linear_combination h)))
  have hk := congrArg key hi
  fin_cases i <;> simp [LeanRank.CensusRowsB6.pts_239_1, key] at hk <;> obtain ⟨rfl, rfl⟩ := hk <;> simp

-- X7 (a wrong certificate row, B9): the class `(−1, −16243087601)` of the 2-torsion point `(e₂, 0)` dropped.
example : LeanRank.CensusRowsB9.ci_357_20.good.all (fun d₁ => (classesOf LeanRank.CensusRowsB9.c_357_20.S₂).all
    (({ LeanRank.CensusRowsB9.c_357_20 with good := [(1, 1), (1, 127849), (-1, -127049)] } : RCert).classOK d₁))
      = true := by decide +kernel

-- X8 (a wrong class-of-x list, B4): the class `−1` of `(e₂, 0) = (−47⁴, 0)` dropped from `ci_217_47`.
example : ({ LeanRank.CensusRowsB4.ci_217_47 with good := [1] } : XCert).check = true := by decide +kernel

-- X9 (the torsion step on a curve with 16 points): `card_le_eight` at 45:28; `r − e₂ = 2385²` is a square.
example : Nat.card (curve (-4100625) (-614656)).Point ≤ 8 :=
  LeanRank.CensusTorsion.card_le_eight (by decide) (by decide) (by decide)
    (LeanRank.CensusTorsion.card_dvd 11 4100625 614656 (by norm_num) LeanRank.CensusRowsB1.finrank_45_28
      LeanRank.CensusRowsB1.Ep_45_28 LeanRank.CensusRowsB1.base_45_28 LeanRank.CensusRowsB1.cardp_45_28)
    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))
    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))
    1587600 (by norm_num)
    (LeanRank.CensusTorsion.not_isSquare_between (N := 5688225) (k := 2385) (by norm_num) (by norm_num)
      (by norm_num))
    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))

-- X10 (a wrong partner): the partner of 1297:553 is 925:372, not 925:371.
example : partner (1297, 553) = (925, 371) := by decide +kernel

-- X11 (the census form is not literally the statement): `no_mss_rows` does not typecheck as the `|·|` form.
example : ∀ p ∈ ratiosAll, ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup → |b + d| * p.2 ≠ |h + f| * p.1 :=
  no_mss_rows

-- X12 (a node test where it does not apply): `nd3 11` at 357:20 (`11 ∤ e₃ = −357⁴`).
example : RTest.OK LeanRank.CensusRowsB9.c_357_20.e₂ LeanRank.CensusRowsB9.c_357_20.e₃ (.nd3 11) :=
  ⟨by norm_num, by norm_num, by norm_num [LeanRank.CensusRowsB9.c_357_20], by norm_num [LeanRank.CensusRowsB9.c_357_20]⟩

-- X13 (Euler's test excluding the class of a real point): `eulN 13` on the class `−1` of `(e₂, 0)` at 357:20.
example : (XTest.eulN 13).excl LeanRank.CensusRowsB9.ci_357_20.a LeanRank.CensusRowsB9.ci_357_20.b (-1) = true := by
  decide +kernel

-- X14 (the isogeny route of B8, a wrong image curve): `e₃ = 1235405574145` for the image of `φ` at 1163:491.
example : curve 2539720322500 1235405574145 = MagicSquareOfSquares.E1Rank.Wc (-2 * (1887562948322 : ℚ))
    ((1887562948322 : ℚ) ^ 2 - 4 * 106327310173685975293921) := by
  ext <;> simp only [curve, MagicSquareOfSquares.E1Rank.Wc] <;> norm_num

-- X15 (a ratio of the partner list with m > 1000, in the wrong orientation): 553:1297 is not in the list.
example : ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup → (b + d) * 1297 ≠ (h + f) * 553 :=
  no_mss_rows (553, 1297) (by decide +kernel)
