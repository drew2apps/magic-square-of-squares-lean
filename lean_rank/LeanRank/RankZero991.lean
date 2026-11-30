import LeanRank.RankZeroTwist2
import LeanRank.RankZero991Rows
import LeanRank.RankZeroMaps
import MagicSquareOfSquares.G1Sigma

/-!
# Rank 0 for a second-descent curve of the last pair `991 : 263` (X9's route, case `t = 0`)

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proof of
`NoMSS991Final.lean`, on which the census counts (991,263) and (627,364) as closed (`docs/DECISIONS.md`).

X9 (`experiments/research-pairing/x9_plain_descent_routes/LEANABLE_ROUTES.md`, run 16;
reviewed by z46, `reports/z46.md`: holds, with the gaps stated there): for `S = 991² + 263² = 2k²` the local
step leaves the tuples of `t = 0` and `t = ∞`; in the case `t = 0` the class of `Q = L1·L2·L3·L5` is
`Q(0) ≡ 263`, and the chain's curve is `E⁽⁻¹⁾` of `Y² = 263·L1L2L3L5(s)` (rational root `s = 1`), in the model of
`G1.quartic_root_weierstrass`: `Einv991` (`quartic_991`, `Einv991_eq`).  That case split is not in
`SECOND_DESCENT_CHAIN.md`; this file proves the rank-0 statement only.

* `C991 : y² = x(x − 42978642333)(x + 43697445792)` (`e₂ = 3·11·19·263²·991`,
  `e₃ = −2⁵·3·7²·11·13²·19·263`): `c991` (`Cert3`, 2¹⁷ classes, checked row by row: 512 rows) with the twist test
  `twE` at `3, 11, 19`, `m1E` at `991`, `x2` at `263`, `m0E` at `7, 13`, `m2E` at `29` and tables
  modulo `16, 32` (`RankZero991Rows`);
  **`finrank_C991 = 0`**.
* `Einv991 ↦ C991`: `x ↦ x + 63145210128`, then `(X, Y) ↦ (X/4, Y/8)`; **`Einv991_finite`**,
  **`finrank_Einv991 : Module.finrank ℤ Einv991.Point = 0`**.
* X9's case `t = ∞`: `Einf991`, `E⁽⁻¹⁾` of `Y² = 263·L1L3L4L6(s)` (root `s = −1`; the quartic is
  `s⁴·Q₀(−1/s)`, `quartic_991_swap`), goes to `C991` by `x ↦ x − 237934993296`, then `(X, Y) ↦ (X/4, Y/8)`:
  **`Einf991_finite`**, **`finrank_Einf991`**.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen
open LeanRank.RankZeroMaps

namespace LeanRank.RankZero991

theorem c991_tests : c991.TestsOK := by
  intro T hT
  simp only [c991, List.mem_cons, List.not_mem_nil, or_false] at hT
  rcases hT with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    dsimp only [LTest2.OK, LTest.OK]
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num [c991], by norm_num, by norm_num,
      by norm_num⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num [c991], by norm_num, by norm_num,
      by norm_num⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num [c991], by norm_num, by norm_num,
      by norm_num⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num, by norm_num [c991]⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num [c991], by norm_num, by norm_num⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num, by norm_num [c991]⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num, by norm_num [c991]⟩
  · exact ⟨by norm_num, by norm_num, by norm_num [c991], by norm_num, by norm_num [c991],
      by norm_num [c991]⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩

/-- **`rank C991(ℚ) = 0`**, `C991 : y² = x(x − 42978642333)(x + 43697445792)`. -/
theorem finrank_C991 : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0 :=
  finrank_eq_zero_of₃ c991 (by decide) (by decide) (by decide)
    (by norm_num [c991]) (by norm_num [c991])
    (cover_of_factor (F := [2, 2, 2, 2, 2, 3, 3, 7, 7, 11, 11, 13, 13, 19, 19, 263, 263, 263, 991])
      (by norm_num) (by decide) (by decide))
    (cover_of_factor (F := [3, 3, 5, 5, 5, 5, 11, 11, 19, 19, 29, 29, 263, 263, 263, 991])
      (by norm_num) (by decide) (by decide))
    c991_check c991_tests (by decide) (by decide)
    ⟨(-521266, -621357), by decide, (60023964 : ℚ), (263 : ℚ), (364 / 991 : ℚ), by norm_num,
      by norm_num, by norm_num, by norm_num [c991], by norm_num [c991], by norm_num [c991]⟩
    ⟨(621357, 260633), by decide, (263 : ℚ), (119553225 : ℚ), (725 / 991 : ℚ), by norm_num,
      by norm_num, by norm_num, by norm_num [c991], by norm_num [c991], by norm_num [c991]⟩
    ⟨(-329802, -164901), by decide, (364 : ℚ), (725 : ℚ), (263900 : ℚ), by norm_num,
      by norm_num, by norm_num, by norm_num [c991], by norm_num [c991], by norm_num [c991]⟩

/-! ### The chain's curve -/

def c1 : ℚ := -301080203424
def c2 : ℚ := -192310844220
def c3 : ℚ := 58867522492
def c4 : ℚ := 18027723977

theorem quartic_991 (h : ℚ) :
    263 * (991 - 263 * (1 + h)) * (991 + 263 * (1 + h)) * (263 + 991 * (1 + h)) * (1 - (1 + h))
      = c1 * h + c2 * h ^ 2 + c3 * h ^ 3 + c4 * h ^ 4 := by
  simp only [c1, c2, c3, c4]; ring

/-- The chain-style `E` of `Y² = 263·L1L2L3L5(s)` at `991 : 263` (`G1.quartic_root_weierstrass`). -/
def E991 : Affine ℚ := Wg c2 (c1 * c3) (c1 ^ 2 * c4)

/-- **Its twist `E⁽⁻¹⁾`**, X9's curve for the case `t = 0`. -/
def Einv991 : Affine ℚ :=
  Wg 192310844220 (-17723845646958255412608) (-1634200358889429082393692275377152)

theorem Einv991_eq : Einv991 = Wg (-c2) (c1 * c3) (-(c1 ^ 2 * c4)) := by
  simp only [Einv991, c1, c2, c3, c4]; norm_num

theorem E991_point {s Y : ℚ} (hs : s ≠ 1)
    (hY : Y ^ 2 = 263 * (991 - 263 * s) * (991 + 263 * s) * (263 + 991 * s) * (1 - s)) :
    E991.Equation (c1 / (s - 1)) (c1 * Y / (s - 1) ^ 2) := by
  rw [E991, Wg_eq]
  have hh : s - 1 ≠ 0 := sub_ne_zero.mpr hs
  have := MagicSquareOfSquares.G1.quartic_root_weierstrass c1 c2 c3 c4 (s - 1) Y hh
    (by rw [hY, ← quartic_991 (s - 1)]; ring)
  linear_combination this

theorem good991 : MagicSquareOfSquares.E1Rank.Good (2875213836 : ℚ) (-30048910296960382603776) :=
  ⟨by norm_num, by norm_num⟩

theorem shift991_eq (x : ℚ) :
    x ^ 3 + 192310844220 * x ^ 2 + (-17723845646958255412608) * x +
      (-1634200358889429082393692275377152)
      = (x - (-63145210128)) * ((x - (-63145210128)) ^ 2 + 2875213836 * (x - (-63145210128))
        + (-30048910296960382603776)) := by ring

theorem scale991_eq (X : ℚ) :
    X * (X ^ 2 + 2875213836 * X + (-30048910296960382603776))
      = X * (X - 4 * ((42978642333 : ℤ) : ℚ)) * (X - 4 * ((-43697445792 : ℤ) : ℚ)) := by
  push_cast; ring

/-- **`Einv991(ℚ)` is finite.** -/
theorem Einv991_finite : Finite Einv991.Point := by
  have hC : Finite (curve 42978642333 (-43697445792)).Point :=
    finite_of_finrank (by decide) (by decide) (by decide) finrank_C991
  have hW : Finite (MagicSquareOfSquares.E1Rank.Wc (2875213836 : ℚ) (-30048910296960382603776)).Point :=
    Finite.of_injective _ (scale_injective (by decide) (by decide) (by decide) scale991_eq)
  exact Finite.of_injective _ (shift_injective good991 shift991_eq)

/-- **`rank Einv991(ℚ) = 0`.** -/
theorem finrank_Einv991 : Module.finrank ℤ Einv991.Point = 0 := finrank_eq_zero_of_finite Einv991_finite


/-! ### X9's case `t = ∞`: `E⁽⁻¹⁾` of `Y² = 263·L1L3L4L6(s)` goes to the same curve -/

/-- `s⁴·Q₀(−1/s) = Q∞(s)` for `Q₀ = 263·L1L2L3L5` (case `t = 0`) and `Q∞ = 263·L1L3L4L6` (case `t = ∞`). -/
theorem quartic_991_swap {s : ℚ} (hs : s ≠ 0) :
    s ^ 4 * (263 * (991 - 263 * (-s⁻¹)) * (991 + 263 * (-s⁻¹)) * (263 + 991 * (-s⁻¹)) * (1 - (-s⁻¹)))
      = 263 * (991 - 263 * s) * (263 + 991 * s) * (263 - 991 * s) * (1 + s) := by
  have h1 : s * s⁻¹ = 1 := mul_inv_cancel₀ hs
  linear_combination (18027723977 * s ^ 3 * s⁻¹ ^ 3 + 13243373416 * s ^ 3 * s⁻¹ ^ 2
    - 260747067834 * s ^ 3 * s⁻¹ - 188033156584 * s ^ 3 + 18027723977 * s ^ 2 * s⁻¹ ^ 2
    + 13243373416 * s ^ 2 * s⁻¹ - 260747067834 * s ^ 2 + 18027723977 * s * s⁻¹ + 13243373416 * s
    + 18027723977) * h1

def d1 : ℚ := -301080203424
def d2 : ℚ := 710929766052
def d3 : ℚ := -459751399340
def d4 : ℚ := 67929560689

theorem quartic_991_inf (h : ℚ) :
    263 * (991 - 263 * (-1 + h)) * (263 + 991 * (-1 + h)) * (263 - 991 * (-1 + h)) * (1 + (-1 + h))
      = d1 * h + d2 * h ^ 2 + d3 * h ^ 3 + d4 * h ^ 4 := by
  simp only [d1, d2, d3, d4]; ring

/-- **The chain-style `E⁽⁻¹⁾` of `Y² = 263·L1L3L4L6(s)`** (rational root `s = −1`), X9's case `t = ∞`. -/
def Einf991 : Affine ℚ :=
  Wg (-710929766052) 138422044837755859340160 (-6157766371328609204000566710641664)

theorem Einf991_eq : Einf991 = Wg (-d2) (d1 * d3) (-(d1 ^ 2 * d4)) := by
  simp only [Einf991, d1, d2, d3, d4]; norm_num

theorem shift991inf_eq (x : ℚ) :
    x ^ 3 + (-710929766052) * x ^ 2 + 138422044837755859340160 * x +
      (-6157766371328609204000566710641664)
      = (x - 237934993296) * ((x - 237934993296) ^ 2 + 2875213836 * (x - 237934993296)
        + (-30048910296960382603776)) := by ring

/-- **`Einf991(ℚ)` is finite**: `x ↦ x − 237934993296`, then `(X, Y) ↦ (X/4, Y/8)`, to `C991`. -/
theorem Einf991_finite : Finite Einf991.Point := by
  have hC : Finite (curve 42978642333 (-43697445792)).Point :=
    finite_of_finrank (by decide) (by decide) (by decide) finrank_C991
  have hW : Finite (MagicSquareOfSquares.E1Rank.Wc (2875213836 : ℚ) (-30048910296960382603776)).Point :=
    Finite.of_injective _ (scale_injective (by decide) (by decide) (by decide) scale991_eq)
  exact Finite.of_injective _ (shift_injective good991 shift991inf_eq)

/-- **`rank Einf991(ℚ) = 0`.** -/
theorem finrank_Einf991 : Module.finrank ℤ Einf991.Point = 0 := finrank_eq_zero_of_finite Einf991_finite

end LeanRank.RankZero991

#print axioms LeanRank.RankZero991.finrank_C991
#print axioms LeanRank.RankZero991.Einv991_eq
#print axioms LeanRank.RankZero991.E991_point
#print axioms LeanRank.RankZero991.Einv991_finite
#print axioms LeanRank.RankZero991.finrank_Einv991
#print axioms LeanRank.RankZero991.quartic_991_swap
#print axioms LeanRank.RankZero991.Einf991_eq
#print axioms LeanRank.RankZero991.Einf991_finite
#print axioms LeanRank.RankZero991.finrank_Einf991
