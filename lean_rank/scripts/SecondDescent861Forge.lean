import LeanRank.NoMSS861Final

/-!
# Forged claims against `LeanRank.SecondDescent861`, `NoMSS861`, `NoMSS861Census`, `NoMSS861Final` (each must FAIL)

Written by an AI model (k10, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/SecondDescent861Forge.lean` from `lean_rank/` (CI: a line `rank:scripts/SecondDescent861Forge.lean`
in `.lean-ci/run`).

**Expected: exactly 12 errors, one per forged claim F1–F12, and no other error.**

F1: a wrong point count of `Ẽ(𝔽₁₁)` (`decide +kernel` evaluates the claim to false). F2: a wrong reduction model
modulo 17. F3: `(1, 1)` is not on `E0`. F4: a wrong torsion bound (`gcd(12, 20) = 2` is false; the true bound is 4).
F5: `A + 2k` "between" the wrong pair of squares (`2154712116² < A + 2k < 2154712117²` is false). F6: the conclusion of
`core_861` without `u = −v` (false: `(u, v, a, b) = (−1, 1, 757386362, 0)`, see `core_861_sharp`). F7: the case
`R = (0, 0)` claimed to give `uv = 0` with the combination of the case `R = O` (the `linear_combination` check fails).
F8: `t = 0` claimed a solution (`1125721/2` is not `1061²`). F9: the five-form statement with `t = −1` dropped (false:
`fullSquares_861_620_neg_one`). F10: `no_mss_861_620` without distinctness (false: `control_861_620`). F11: the census
form `|b + d| : |h + f|` without distinctness (false: the same square). F12: the unconditional
`NoMSS861Final.no_mss_861_620` without distinctness (false: the same square).
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.SecondDescent861 LeanRank.NoMSS861 LeanRank.NoMSS861Census
open LeanRank.SecondDescent195 (K ι ι_mul_ι)

-- F1: the reduction modulo 11 does not have 14 points.
example : Fintype.card Ep11.toAffine.Point = 14 := by decide +kernel

-- F2: a wrong reduced model modulo 17 (`a₄ = 15` instead of `16`).
example : ((W₁.toAffine ⁄ (ZMod 17) : WeierstrassCurve _)).toAffine =
    (⟨0, 2, 0, 15, 0⟩ : WeierstrassCurve (ZMod 17)).toAffine := by
  ext <;> decide +kernel

-- F3: `(1, 1)` is not on `E0`.
example : E0.Nonsingular 1 1 := ns (by norm_num)

-- F4: the gcd of the two point counts is `4`, not `2`.
example (hrank : Module.finrank ℤ E0.Point = 0) : Nat.card E0.Point ∣ 2 := by
  have h11 := AddSubgroup.card_dvd_of_injective _ (red11_injective hrank)
  have h17 := AddSubgroup.card_dvd_of_injective _ (red17_injective hrank)
  rw [natCard_red11] at h11
  rw [natCard_red17] at h17
  have h := Nat.dvd_gcd h11 h17
  rwa [show Nat.gcd 12 20 = 2 by norm_num] at h

-- F5: `A + 2k` is not between `2154712116²` and `2154712117²`.
example {r : ℚ} (hr : r ^ 2 = ((4642784309331971208 : ℕ) : ℚ)) : False :=
  LeanRank.CensusClosure.not_sq_between (k := 2154712116) (by norm_num) (by norm_num) hr

-- F6: `core_861` without `u = −v`.
example (hrank : Module.finrank ℤ E0.Point = 0) {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4) = a ^ 2 - b ^ 2)
    (h2 : 713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)) = 2 * a * b) : u = 0 ∨ u = v := by
  rcases core_861 hrank hv h1 h2 with h | h | h
  · exact Or.inl h
  · exact Or.inr h
  · exact Or.inr h

-- F7: the case `R = (0, 0)` does not give `uv = 0` by the combination of the case `R = O`.
example {u v X Xs : K}
    (hz : X * (861 * v - 620 * ι * u) = -729512803456093793240 * v + 1013081489960801219322 * ι * u)
    (hsz : Xs * (861 * v + 620 * ι * u) = -729512803456093793240 * v - 1013081489960801219322 * ι * u)
    (hXX : Xs * X = 1384466520307932706250913766056326404) :
    2 * 419965224713471698027442 * u * v * ι = 0 := by
  linear_combination (-(861 * v + 620 * ι * u)) * hz + (861 * v - 620 * ι * u) * hsz
    + (-(861 * v - 620 * ι * u) * (861 * v + 620 * ι * u)) * hXX

-- F8: `t = 0` is not a solution: the centre form `(861² + 620²)(0² + 1)/2` is not `1061²`.
example : IsSquare (((861 : ℚ) ^ 2 + 620 ^ 2) * (0 ^ 2 + 1) / 2) := ⟨1061, by norm_num⟩

-- F9: `t = −1` cannot be dropped.
example (hrank : Rank0) {t : ℚ} (h : MagicSquareOfSquares.G1.FullSquares 861 620 t) : t = 1 := by
  rcases fullSquares_861_620 hrank h with h | h
  · exact h
  · exact h

-- F10: distinctness cannot be dropped.
example (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 620 ≠ (h + f) * 861 :=
  no_mss_861_620 hrank hs (by simp)

-- F11: nor in the census form.
example (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    |b + d| * 620 ≠ |h + f| * 861 :=
  no_mss_861_620_abs hrank hs (by simp)

-- F12: nor unconditionally.
example {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 620 ≠ (h + f) * 861 :=
  LeanRank.NoMSS861Final.no_mss_861_620 hs (by simp)
