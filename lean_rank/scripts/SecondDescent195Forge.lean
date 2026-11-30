import LeanRank.NoMSS195

/-!
# Forged claims against `LeanRank.SecondDescent195` and `LeanRank.NoMSS195` (each must FAIL)

Written by an AI model (k2, run 16); not read by a person. Not part of the library. Run with
`lake env lean scripts/SecondDescent195Forge.lean` from `lean_rank/` (or, as K2 did in run 16, as a temporary
module target of `lake build`).

**Expected: exactly 8 errors, one per forged claim F1–F8, and no other error.**

F1: a wrong point count of `Ẽ(𝔽₃)` (`decide +kernel` evaluates the claim to false). F2: a wrong reduction model
modulo 3. F3: `(77618, 1)` is not on `E`. F4: four "rational points" with one repeated are not distinct. F5: the
conclusion of `core_195` without `u = −v` (false: `(u, v, a, b) = (−1, 1, 223, 167)`, see `core_195_sharp`).
F6: the contradiction of the case `R = (49729, 0)` claimed for `R = (0, 0)` (the `linear_combination` check fails).
F7: the five-form statement at `195 : 28` with `t = −1` dropped (false: `fullSquares_195_28_neg_one`).
F8: `no_mss_195_28` without the distinctness hypothesis (false: `control_195_28`).
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.SecondDescent195 LeanRank.NoMSS195

-- F1: the reduction modulo 3 does not have 8 points.
example : Fintype.card Ep3.toAffine.Point = 8 := by decide +kernel

-- F2: a wrong reduced model (`a₄ = 1` instead of `2`).
example : ((W₃.toAffine ⁄ (ZMod 3) : WeierstrassCurve _)).toAffine =
    (⟨0, 0, 0, 1, 0⟩ : WeierstrassCurve (ZMod 3)).toAffine := by
  ext <;> decide +kernel

-- F3: `(77618, 1)` is not on `y² = x(x − 77618)(x − 49729)`.
example : (curve 77618 49729).Nonsingular 77618 1 := ns (by norm_num)

-- F4: four points with `(77618, 0)` twice are not distinct.
noncomputable def forged_pts : Fin 4 → (curve 77618 49729).Point :=
  ![0, .some 0 0 (ns (by norm_num)), .some 77618 0 (ns (by norm_num)),
    .some 77618 0 (ns (by norm_num))]

example : Function.Injective (LeanRank.CensusClosure.key ∘ forged_pts) := by decide +kernel

-- F5: `core_195` without `u = −v`.
example (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 5460 * (u ^ 2 + v ^ 2) ^ 2 = a ^ 2 - b ^ 2)
    (h2 : -(37241 * u * v * (u ^ 2 + v ^ 2)) = 2 * a * b) : u = 0 ∨ u = v := by
  rcases core_195 hrank hv h1 h2 with h | h | h
  · exact Or.inl h
  · exact Or.inr h
  · exact Or.inr h

-- F6: the case `R = (0, 0)` does not give a contradiction.
example (z zs : ℚ) (E2 : (zs + 49729) * (z + 49729) - (z - 27889) * z - (77618 - z) * (z + 49729) = 0)
    (hzz : z * zs = 37241 ^ 2) : (2 * 37241 ^ 2 : ℚ) = 0 := by
  linear_combination E2 - hzz

-- F7: `t = −1` cannot be dropped.
example (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) {t : ℚ}
    (h : MagicSquareOfSquares.G1.FullSquares 195 28 t) : t = 0 ∨ t = 1 := by
  rcases fullSquares_195_28 hrank h with h | h | h
  · exact Or.inl h
  · exact Or.inr h
  · exact Or.inr h

-- F8: distinctness cannot be dropped.
example (hrank : Module.finrank ℤ (curve 77618 49729).Point = 0) {a b c d e f g h i T : ℤ}
    (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 28 ≠ (h + f) * 195 :=
  no_mss_195_28 hrank hs (by simp)
