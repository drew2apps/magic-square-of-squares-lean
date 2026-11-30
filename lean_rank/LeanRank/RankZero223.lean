import LeanRank.RankZeroTwist
import LeanRank.RankZeroMaps
import MagicSquareOfSquares.G1Sigma

/-!
# `E⁽⁻¹⁾(ℚ)` is finite for the second-descent curve of the ratio `223 : 167`

Written by an AI model (k1, run 16); not read by a person.  Experiment, not counted.

The chain (`SECOND_DESCENT_CHAIN.md`, steps 5 and 7) uses, for `223 : 167`, the twist by `−1` of the
Jacobian of `Y² = 37241·(223 − 167s)(167 + 223s)(1 − s²)` (`d = 37241`, quartic `L1·L3·L5·L6`, rational
root `r = 223/167`), in the model of `G1.quartic_root_weierstrass`:
`E⁽⁻¹⁾ : y² = x³ − c₂x² + c₁c₃x − c₁²c₄` (`Einv`, `Einv_eq`, `quartic_223`), whose coefficients are those of
`rank0_curve` in `scripts/second_descent/second_123.jsonl` (checked by `second_exact.py` up to isomorphism;
here they are equal, `Einv` is written with them).

* `c223`: a certificate (`Cert2`, `RankZeroTwist.lean`) for the curve
  `C₀ : y² = x(x + 37241·13⁴)(x + 37241·15⁴)`, with the twist test at `167` and `223` read with
  Euler's criterion (`twE`) and the valuation test `v1` at `13`;
  `finrank_C0 : rank C₀(ℚ) = 0`.
* `C₀` is 2-isogenous to `E⁽⁻¹⁾`: `x ↦ x − 969293584` takes `E⁽⁻¹⁾` to `W = Wc a b`, the isogeny `φ` of
  `E1RankGlue` takes `W` to `W' = Wc (−2a) (a² − 4b)`, and `(X, Y) ↦ (X/4, Y/8)` takes `W'` to `C₀`.
  No homomorphism property is used: the two changes of variable are injective maps of points, and
  `ψ(φ(R)) = R + R` (`psi_phi`) with `W'(ℚ)` finite makes every point of `W(ℚ)` of finite order.
* **`Einv_finite : Finite Einv.Point`**, **`finrank_Einv : Module.finrank ℤ Einv.Point = 0`**.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen
open MagicSquareOfSquares.E1Rank (Wc Good phi psi psi_phi Wc_eq some_eq)
open LeanRank.RankZeroMaps

namespace LeanRank.RankZero223

/-! ### 1. The certificate for `C₀` -/

/-- The squares modulo `3`. -/
def sq3 : List ℤ := [0, 1]

/-- The squares modulo `5`. -/
def sq5 : List ℤ := [0, 1, 4]

/-- The squares modulo `7`. -/
def sq7 : List ℤ := [0, 1, 2, 4]

/-- The squares modulo `8`. -/
def sq8 : List ℤ := [0, 1, 4]

/-- The squares modulo `13`. -/
def sq13 : List ℤ := [0, 1, 3, 4, 9, 10, 12]

/-- The squares modulo `16`. -/
def sq16 : List ℤ := [0, 1, 4, 9]

/-- The squares modulo `32`. -/
def sq32 : List ℤ := [0, 1, 4, 9, 16, 17, 25]

/-- The squares modulo `49`. -/
def sq49 : List ℤ := [0, 1, 2, 4, 8, 9, 11, 15, 16, 18, 22, 23, 25, 29, 30, 32, 36, 37, 39, 43, 44, 46]

/-- The squares modulo `64`. -/
def sq64 : List ℤ := [0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57]

/-- The squares modulo `128`. -/
def sq128 : List ℤ := [0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57, 64, 65, 68, 73, 81, 89, 97, 100, 105, 113, 121]

def c223 : Cert2 where
  e₂ := -1063640201
  e₃ := -1885325625
  S₁ := [3, 5, 13, 167, 223]
  S₂ := [2, 7, 13, 167, 197, 223]
  good := [(1, 1), (1, 37241), (-37241, -1379), (-37241, -51355339)]
  tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 167 (-6369103) (-11289375),
    .twE 223 (-4769687) (-8454375), .v1 13, .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16,
    .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64, .tab 2 128 sq128, .tab 7 49 sq49]

/-- The 64 classes `d₁` (the rows of the check). -/
theorem c223_S1 : classesOf c223.S₁ = [1, 223, 167, 37241, 13, 2899, 2171, 484133, 5, 1115, 835, 186205, 65, 14495, 10855, 2420665, 3, 669, 501, 111723, 39, 8697, 6513, 1452399, 15, 3345, 2505, 558615, 195, 43485, 32565, 7261995, -1, -223, -167, -37241, -13, -2899, -2171, -484133, -5, -1115, -835, -186205, -65, -14495, -10855, -2420665, -3, -669, -501, -111723, -39, -8697, -6513, -1452399, -15, -3345, -2505, -558615, -195, -43485, -32565, -7261995] := rfl

/-! The check, row by row (each row is one `decide +kernel`, at most about 9·10⁴ residue tests by the
Python twin `twin223.py`/`rows223.py`). -/

theorem c223_row_p1 : c223.row (1) = true := by decide +kernel
theorem c223_row_p223 : c223.row (223) = true := by decide +kernel
theorem c223_row_p167 : c223.row (167) = true := by decide +kernel
theorem c223_row_p37241 : c223.row (37241) = true := by decide +kernel
theorem c223_row_p13 : c223.row (13) = true := by decide +kernel
theorem c223_row_p2899 : c223.row (2899) = true := by decide +kernel
theorem c223_row_p2171 : c223.row (2171) = true := by decide +kernel
theorem c223_row_p484133 : c223.row (484133) = true := by decide +kernel
theorem c223_row_p5 : c223.row (5) = true := by decide +kernel
theorem c223_row_p1115 : c223.row (1115) = true := by decide +kernel
theorem c223_row_p835 : c223.row (835) = true := by decide +kernel
theorem c223_row_p186205 : c223.row (186205) = true := by decide +kernel
theorem c223_row_p65 : c223.row (65) = true := by decide +kernel
theorem c223_row_p14495 : c223.row (14495) = true := by decide +kernel
theorem c223_row_p10855 : c223.row (10855) = true := by decide +kernel
theorem c223_row_p2420665 : c223.row (2420665) = true := by decide +kernel
theorem c223_row_p3 : c223.row (3) = true := by decide +kernel
theorem c223_row_p669 : c223.row (669) = true := by decide +kernel
theorem c223_row_p501 : c223.row (501) = true := by decide +kernel
theorem c223_row_p111723 : c223.row (111723) = true := by decide +kernel
theorem c223_row_p39 : c223.row (39) = true := by decide +kernel
theorem c223_row_p8697 : c223.row (8697) = true := by decide +kernel
theorem c223_row_p6513 : c223.row (6513) = true := by decide +kernel
theorem c223_row_p1452399 : c223.row (1452399) = true := by decide +kernel
theorem c223_row_p15 : c223.row (15) = true := by decide +kernel
theorem c223_row_p3345 : c223.row (3345) = true := by decide +kernel
theorem c223_row_p2505 : c223.row (2505) = true := by decide +kernel
theorem c223_row_p558615 : c223.row (558615) = true := by decide +kernel
theorem c223_row_p195 : c223.row (195) = true := by decide +kernel
theorem c223_row_p43485 : c223.row (43485) = true := by decide +kernel
theorem c223_row_p32565 : c223.row (32565) = true := by decide +kernel
theorem c223_row_p7261995 : c223.row (7261995) = true := by decide +kernel
theorem c223_row_m1 : c223.row (-1) = true := by decide +kernel
theorem c223_row_m223 : c223.row (-223) = true := by decide +kernel
theorem c223_row_m167 : c223.row (-167) = true := by decide +kernel
theorem c223_row_m37241 : c223.row (-37241) = true := by decide +kernel
theorem c223_row_m13 : c223.row (-13) = true := by decide +kernel
theorem c223_row_m2899 : c223.row (-2899) = true := by decide +kernel
theorem c223_row_m2171 : c223.row (-2171) = true := by decide +kernel
theorem c223_row_m484133 : c223.row (-484133) = true := by decide +kernel
theorem c223_row_m5 : c223.row (-5) = true := by decide +kernel
theorem c223_row_m1115 : c223.row (-1115) = true := by decide +kernel
theorem c223_row_m835 : c223.row (-835) = true := by decide +kernel
theorem c223_row_m186205 : c223.row (-186205) = true := by decide +kernel
theorem c223_row_m65 : c223.row (-65) = true := by decide +kernel
theorem c223_row_m14495 : c223.row (-14495) = true := by decide +kernel
theorem c223_row_m10855 : c223.row (-10855) = true := by decide +kernel
theorem c223_row_m2420665 : c223.row (-2420665) = true := by decide +kernel
theorem c223_row_m3 : c223.row (-3) = true := by decide +kernel
theorem c223_row_m669 : c223.row (-669) = true := by decide +kernel
theorem c223_row_m501 : c223.row (-501) = true := by decide +kernel
theorem c223_row_m111723 : c223.row (-111723) = true := by decide +kernel
theorem c223_row_m39 : c223.row (-39) = true := by decide +kernel
theorem c223_row_m8697 : c223.row (-8697) = true := by decide +kernel
theorem c223_row_m6513 : c223.row (-6513) = true := by decide +kernel
theorem c223_row_m1452399 : c223.row (-1452399) = true := by decide +kernel
theorem c223_row_m15 : c223.row (-15) = true := by decide +kernel
theorem c223_row_m3345 : c223.row (-3345) = true := by decide +kernel
theorem c223_row_m2505 : c223.row (-2505) = true := by decide +kernel
theorem c223_row_m558615 : c223.row (-558615) = true := by decide +kernel
theorem c223_row_m195 : c223.row (-195) = true := by decide +kernel
theorem c223_row_m43485 : c223.row (-43485) = true := by decide +kernel
theorem c223_row_m32565 : c223.row (-32565) = true := by decide +kernel
theorem c223_row_m7261995 : c223.row (-7261995) = true := by decide +kernel

theorem c223_check : c223.check = true := by
  apply Cert2.check_of_rows
  rw [c223_S1]
  intro d hd
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c223_row_p1, c223_row_p223, c223_row_p167, c223_row_p37241, c223_row_p13, c223_row_p2899, c223_row_p2171, c223_row_p484133, c223_row_p5, c223_row_p1115, c223_row_p835, c223_row_p186205, c223_row_p65, c223_row_p14495, c223_row_p10855, c223_row_p2420665, c223_row_p3, c223_row_p669, c223_row_p501, c223_row_p111723, c223_row_p39, c223_row_p8697, c223_row_p6513, c223_row_p1452399, c223_row_p15, c223_row_p3345, c223_row_p2505, c223_row_p558615, c223_row_p195, c223_row_p43485, c223_row_p32565, c223_row_p7261995, c223_row_m1, c223_row_m223, c223_row_m167, c223_row_m37241, c223_row_m13, c223_row_m2899, c223_row_m2171, c223_row_m484133, c223_row_m5, c223_row_m1115, c223_row_m835, c223_row_m186205, c223_row_m65, c223_row_m14495, c223_row_m10855, c223_row_m2420665, c223_row_m3, c223_row_m669, c223_row_m501, c223_row_m111723, c223_row_m39, c223_row_m8697, c223_row_m6513, c223_row_m1452399, c223_row_m15, c223_row_m3345, c223_row_m2505, c223_row_m558615, c223_row_m195, c223_row_m43485, c223_row_m32565, c223_row_m7261995]

theorem c223_tests : c223.TestsOK := by
  intro T hT
  simp only [c223, List.mem_cons, List.not_mem_nil, or_false] at hT
  rcases hT with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    dsimp only [LTest.OK]
  · exact ⟨by simpa using int_prime 3 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 5 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c223], by norm_num [c223], by norm_num, by norm_num,
      by norm_num⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c223], by norm_num [c223], by norm_num, by norm_num,
      by norm_num⟩
  · norm_num
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 7 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 13 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 7 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩

/-- **`rank C₀(ℚ) = 0`** for `C₀ : y² = x(x + 1063640201)(x + 1885325625)`
(`1063640201 = 37241·13⁴`, `1885325625 = 37241·15⁴`). -/
theorem finrank_C0 : Module.finrank ℤ (curve (-1063640201) (-1885325625)).Point = 0 :=
  finrank_eq_zero_of₂ c223 (by decide) (by decide) (by decide)
    (by norm_num [c223]) (by norm_num [c223])
    (cover_of_factor (F := [3, 3, 3, 3, 5, 5, 5, 5, 13, 13, 13, 13, 167, 167, 223, 223])
      (by norm_num) (by decide) (by decide))
    (cover_of_factor (F := [2, 2, 2, 2, 7, 13, 13, 13, 13, 167, 167, 197, 223, 223])
      (by norm_num) (by decide) (by decide))
    c223_check c223_tests (by decide) (by decide)
    ⟨(1, 37241), by decide, (1416089025 : ℚ), (169 : ℚ), (225 : ℚ), by norm_num, by norm_num,
      by norm_num, by norm_num [c223], by norm_num [c223], by norm_num [c223]⟩
    ⟨(-37241, -1379), by decide, (169 : ℚ), (25174916 : ℚ), (4 : ℚ), by norm_num, by norm_num,
      by norm_num, by norm_num [c223], by norm_num [c223], by norm_num [c223]⟩
    ⟨(-37241, -51355339), by decide, (225 : ℚ), (4 : ℚ), (900 : ℚ), by norm_num, by norm_num,
      by norm_num, by norm_num [c223], by norm_num [c223], by norm_num [c223]⟩

/-! ### 2. Finiteness along explicit maps: `RankZeroMaps.lean` -/

/-! ### 3. The chain's curve `E⁽⁻¹⁾` -/

/-- The coefficients of `37241·(223 − 167s)(167 + 223s)(1 − s²)` at `s = 223/167 + h`. -/
def c1 : ℚ := 378024497760 / 167
def c2 : ℚ := 8805812404
def c3 : ℚ := 6594487316
def c4 : ℚ := 1386892081

theorem quartic_223 (h : ℚ) :
    37241 * (223 - 167 * (223 / 167 + h)) * (167 + 223 * (223 / 167 + h)) * (1 - (223 / 167 + h) ^ 2)
      = c1 * h + c2 * h ^ 2 + c3 * h ^ 3 + c4 * h ^ 4 := by
  simp only [c1, c2, c3, c4]; ring

/-- The chain's `E` (`G1.quartic_root_weierstrass`): `y² = x³ + c₂x² + c₁c₃x + c₁²c₄`. -/
def E223 : Affine ℚ := Wg c2 (c1 * c3) (c1 ^ 2 * c4)

/-- **The chain's `E⁽⁻¹⁾` for `223 : 167`**, in the coefficients of `second_123.jsonl` (`rank0_curve`). -/
def Einv : Affine ℚ := Wg (-8805812404) 14927411710272996480 (-7106399462169296484480230400)

theorem Einv_eq : Einv = Wg (-c2) (c1 * c3) (-(c1 ^ 2 * c4)) := by
  simp only [Einv, c1, c2, c3, c4]; norm_num

/-- A point `(s, Y)` of `Y² = 37241·(223 − 167s)(167 + 223s)(1 − s²)` with `s ≠ 223/167` gives the point
`(c₁/(s − r), c₁Y/(s − r)²)` of `E223` (`G1.quartic_root_weierstrass`). -/
theorem E223_point {s Y : ℚ} (hs : s ≠ 223 / 167)
    (hY : Y ^ 2 = 37241 * (223 - 167 * s) * (167 + 223 * s) * (1 - s ^ 2)) :
    E223.Equation (c1 / (s - 223 / 167)) (c1 * Y / (s - 223 / 167) ^ 2) := by
  rw [E223, Wg_eq]
  have hh : s - 223 / 167 ≠ 0 := sub_ne_zero.mpr hs
  have := MagicSquareOfSquares.G1.quartic_root_weierstrass c1 c2 c3 c4 (s - 223 / 167) Y hh
    (by rw [hY, ← quartic_223 (s - 223 / 167)]; ring)
  linear_combination this

/-! ### 4. `E⁽⁻¹⁾(ℚ)` is finite -/

theorem good_W : Good (-5897931652 : ℚ) 675166936014059776 := ⟨by norm_num, by norm_num⟩

theorem shift_eq (x : ℚ) :
    x ^ 3 + (-8805812404) * x ^ 2 + 14927411710272996480 * x + (-7106399462169296484480230400)
      = (x - 969293584) * ((x - 969293584) ^ 2 + (-5897931652) * (x - 969293584)
        + 675166936014059776) := by ring

theorem scale_eq (X : ℚ) :
    X * (X ^ 2 + (-2 * (-5897931652 : ℚ)) * X + ((-5897931652 : ℚ) ^ 2 - 4 * 675166936014059776))
      = X * (X - 4 * ((-1063640201 : ℤ) : ℚ)) * (X - 4 * ((-1885325625 : ℤ) : ℚ)) := by
  push_cast; ring

/-- **`E⁽⁻¹⁾(ℚ)` is finite** for the second-descent curve of `223 : 167`. -/
theorem Einv_finite : Finite Einv.Point := by
  have hC : Finite (curve (-1063640201) (-1885325625)).Point :=
    finite_of_finrank (by decide) (by decide) (by decide) finrank_C0
  have hW' : Finite (Wc (-2 * (-5897931652 : ℚ)) ((-5897931652 : ℚ) ^ 2 - 4 * 675166936014059776)).Point :=
    Finite.of_injective _ (scale_injective (by decide) (by decide) (by decide) scale_eq)
  have hW : Finite (Wc (-5897931652 : ℚ) 675166936014059776).Point := finite_of_isog good_W hW'
  exact Finite.of_injective _ (shift_injective good_W shift_eq)

/-- **`rank E⁽⁻¹⁾(ℚ) = 0`** for the second-descent curve of `223 : 167`. -/
theorem finrank_Einv : Module.finrank ℤ Einv.Point = 0 := finrank_eq_zero_of_finite Einv_finite

end LeanRank.RankZero223

#print axioms LeanRank.RankZero223.c223_check
#print axioms LeanRank.RankZero223.finrank_C0
#print axioms LeanRank.RankZero223.Einv_eq
#print axioms LeanRank.RankZero223.E223_point
#print axioms LeanRank.RankZero223.Einv_finite
#print axioms LeanRank.RankZero223.finrank_Einv
