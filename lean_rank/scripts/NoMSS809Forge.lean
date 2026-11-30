import LeanRank.NoMSS809Final
import LeanRank.SecondDescent809Link
import LeanRank.NoMSS809Closed

/-!
# Forged claims against `LeanRank.SecondDescent809`, `LeanRank.NoMSS809`, `LeanRank.NoMSS809Final` (each must FAIL)

Written by an AI model (k9, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/NoMSS809Forge.lean` from `lean_rank/`.

**Expected: exactly 15 errors, one per forged claim F1–F15, and no other error.**

F1: a wrong point count of `C809` modulo 5 (`decide +kernel` evaluates the claim to false). F2: a wrong reduction
model modulo 5. F3: `(4800683664, 1)` is not on `C809`. F4: four "rational points" with one repeated are not
distinct. F5: `core_809`'s hypotheses are satisfiable (`core_809_hyps_sat`), so they do not give `u ≠ 0`. F6: the
scaling map is not `(X, Y) ↦ (X/2, Y/4)`: `(X/2, Y/4)` of a point of `Wc(14919810992, 4585858777912796224)` is not
on `E′` (a forged link). F7: the statement at `609 : 200` with `t = −1` dropped (false:
`fullSquares_609_200_neg_one`). F8, F9: `no_mss_809_409`, `no_mss_609_200` (`NoMSS809`) without the distinctness
hypothesis (false: `control_809_409`, `control_609_200`). F10: `NoMSS809Final.no_mss_809_409` without
distinctness. F11: `NoMSS809Final.fullSquares_809_409` does not exclude `t = 0` (false:
`fullSquares_809_409_at_zero`). F12: X9's quartic with the other sign, `W² = +809·Q0(s)` (the quadratic twist),
does not map to `C809` by the same formulas (false at `s = 0`, `W = 809·409`: then `y² > 0` but
`x(x − 4800683664)(x − 2659221832) < 0` at `x = 3188631432`). F13, F14: the unconditional
`NoMSS809Closed.no_mss_809_409`, `no_mss_609_200` without distinctness (false: `control_809_409`,
`control_609_200`). F15: the unconditional `NoMSS809Closed.fullSquares_809_409` does not exclude `t = 0`. (Forged certificates of the local step are refused inside
`MagicSquareOfSquares/CensusLocalStep5At809.lean`.)
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.SecondDescent809 LeanRank.NoMSS809
open MagicSquareOfSquares.E1Rank (Wc)

-- F1: the reduction modulo 5 does not have 8 points.
example : Fintype.card Ep5.toAffine.Point = 8 := by decide +kernel

-- F2: a wrong reduced model (`a₄ = 2` instead of `3`).
example : ((W₈.toAffine ⁄ (ZMod 5) : WeierstrassCurve _)).toAffine =
    (⟨0, 4, 0, 2, 0⟩ : WeierstrassCurve (ZMod 5)).toAffine := by
  ext <;> decide +kernel

-- F3: `(4800683664, 1)` is not on `y² = x(x − 4800683664)(x − 2659221832)`.
example : (curve 4800683664 2659221832).Nonsingular 4800683664 1 := ns (by norm_num)

-- F4: four points with `(4800683664, 0)` twice are not distinct.
noncomputable def forged_pts : Fin 4 → (curve 4800683664 2659221832).Point :=
  ![0, .some 0 0 (ns (by norm_num)), .some 4800683664 0 (ns (by norm_num)),
    .some 4800683664 0 (ns (by norm_num))]

example : Function.Injective (LeanRank.CensusClosure.key ∘ forged_pts) := by decide +kernel

-- F5: the hypotheses of `core_809` do not give `u ≠ 0` (`u = 0, v = 1` satisfies them).
example (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0) {u v a b : ℤ}
    (hv : v ≠ 0)
    (h1 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (809 * v ^ 2 - 409 * u ^ 2)) = a ^ 2 - b ^ 2)
    (h2 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (1218 * u * v)) = 2 * a * b) : u ≠ 0 :=
  core_809 hrank hv h1 h2

-- F6: a forged scaling `(X, Y) ↦ (X/2, Y/4)` does not land on `E′`.
example {X Y : ℚ} (h : Y ^ 2 = X * (X ^ 2 + 14919810992 * X + 4585858777912796224)) :
    (Y / 4) ^ 2 = (X / 2) * ((X / 2) ^ 2 + 3729952748 * (X / 2) + 286616173619549764) := by
  linear_combination h / 16

-- F7: `t = −1` cannot be dropped at `609 : 200`.
example (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0) (hcls : Step3Case0)
    {t : ℚ} (h : MagicSquareOfSquares.G1.FullSquares 609 200 t) : t = 1 := by
  rcases fullSquares_609_200 hrank hcls h with h | h
  · exact h
  · exact h

-- F8: distinctness cannot be dropped at `809 : 409`.
example (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0) (hcls : Step3Case0)
    {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 409 ≠ (h + f) * 809 :=
  no_mss_809_409 hrank hcls hs (by simp)

-- F9: distinctness cannot be dropped at `609 : 200`.
example (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0) (hcls : Step3Case0)
    {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 200 ≠ (h + f) * 609 :=
  no_mss_609_200 hrank hcls hs (by simp)

-- F10: distinctness cannot be dropped from the final theorem.
example (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 409 ≠ (h + f) * 809 :=
  LeanRank.NoMSS809Final.no_mss_809_409 hrank hs (by simp)

-- F11: `t = 0` is not excluded.
example (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0) :
    ∀ t : ℚ, MagicSquareOfSquares.G1.FullSquares 809 409 t → False := fun t h =>
  absurd (LeanRank.NoMSS809Final.fullSquares_809_409 hrank h) (by norm_num)

-- F12: the other sign of X9's quartic does not map to `C809`.
example {s W x y : ℚ} (hs1 : 1 - s ≠ 0) (hx : x * (1 - s) = 3188631432 - 1612052232 * s)
    (hy : y * (1 - s) ^ 2 = 157657920 * W) (h : W ^ 2 = 809 * LeanRank.SecondDescent809Link.Q0 s) :
    y ^ 2 = x * (x - 4800683664) * (x - 2659221832) :=
  LeanRank.SecondDescent809Link.link_C809 hs1 hx hy h

-- F13: distinctness cannot be dropped from the unconditional theorem at `809 : 409`.
example {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 409 ≠ (h + f) * 809 :=
  LeanRank.NoMSS809Closed.no_mss_809_409 hs (by simp)

-- F14: distinctness cannot be dropped from the unconditional theorem at `609 : 200`.
example {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 200 ≠ (h + f) * 609 :=
  LeanRank.NoMSS809Closed.no_mss_609_200 hs (by simp)

-- F15: `t = 0` is not excluded, unconditionally.
example : ∀ t : ℚ, MagicSquareOfSquares.G1.FullSquares 809 409 t → False := fun t h =>
  absurd (LeanRank.NoMSS809Closed.fullSquares_809_409 h) (by norm_num)
