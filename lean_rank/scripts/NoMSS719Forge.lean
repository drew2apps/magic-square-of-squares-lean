import LeanRank.NoMSS719

/-!
# Forged claims against `LeanRank.SecondDescent719`, `LeanRank.NoMSS719` and the five-class step at `719 : 161`
# (each must FAIL)

Written by an AI model (k5, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/NoMSS719Forge.lean` from `lean_rank/`.

**Expected: exactly 10 errors, one per forged claim F1–F10, and no other error.**

F1: a wrong point count of `E0` modulo 19 (`decide +kernel` evaluates the claim to false). F2: a wrong reduced
model of `E0` modulo 3. F3: the rational 2-torsion point of `Ei` claimed for `E0` (the cubic identity fails).
F4: the five-class certificate with one quartic for both cases (round 14's F2; `decide +kernel` gives `false`,
so `rfl` fails). F5: the certificate with the class of `γ4` left out (round 14's F1). F6: case `t = 0`'s
conclusion from case `t = ∞`'s hypothesis (the two quartics differ). F7: `zero_of_VQinf` without `v ≠ 0`
(false: `zero_of_VQinf_sharp`). F8: the case `P + σP = T` claimed contradictory with a wrong constant (the
`linear_combination` check fails). F9: `t = −1` dropped at `440 : 279` (false: `fullSquares_440_279_neg_one`).
F10: `no_mss_719_161` without distinctness (false: `control_719_161`).
-/

open WeierstrassCurve WeierstrassCurve.Affine
open MagicSquareOfSquares MagicSquareOfSquares.CoverDescent
open LeanRank.SecondDescent719 LeanRank.NoMSS719

-- F1: the reduction of `E0` modulo 19 does not have 20 points.
example : Fintype.card E0p19.toAffine.Point = 20 := by decide +kernel

-- F2: a wrong reduced model modulo 3 (`a₆ = 2` instead of `1`).
example : ((W0.toAffine ⁄ (ZMod 3) : WeierstrassCurve _)).toAffine =
    (⟨0, 0, 0, 1, 2⟩ : WeierstrassCurve (ZMod 3)).toAffine := by
  ext <;> decide +kernel

-- F3: `(5375185928, 0)` is not the rational 2-torsion point of `E0`.
example : ∀ x : ℚ, x ^ 3 + 53384610552 * x ^ 2 + 5224796409777646535680 * x +
    108490267198978559124570175897600 = (x - 5375185928) * ((x - 5375185928) ^ 2 +
      (-18629526384) * (x - 5375185928) + 4390510612945460659264) := fun x => by ring

-- F4: one quartic (`Q0`) for both cases is refused by the certificate check.
example : entryCls5 masks e719five
    [⟨2, (false, true, true, true, true), 644⟩, ⟨1, (false, true, true, true, true), 644⟩]
    roots719 = true := by decide +kernel

-- F5: the class of `γ4` cannot be left out.
example : entryCls5 masks e719five
    [⟨2, (false, true, false, true, true), 644⟩, ⟨1, (true, false, false, true, true), 644⟩]
    roots719 = true := by decide +kernel

-- F6: case `t = 0`'s curve does not take case `t = ∞`'s class.
example {u v : ℤ} (hv : v ≠ 0) (h : GSqP 322 (VQinf u v)) : u = 0 := zero_of_VQ0 hv h

-- F7: `v ≠ 0` cannot be dropped.
example {u v : ℤ} (h : GSqP 322 (VQinf u v)) : u = 0 := zero_of_VQinf (by omega) h

-- F8: a wrong constant in the relation of the case `P + σP = T` at `t = 0`.
example (u v x xb : LeanRank.SecondDescent195.K)
    (hz : x * (v + LeanRank.SecondDescent195.ι * u) = -29379898240 * v)
    (hsz : xb * (v - LeanRank.SecondDescent195.ι * u) = -29379898240 * v)
    (E2 : (xb + 24004712312) * (x + 24004712312) = 4390510612945460659264) :
    (-4361617989184891438080 : LeanRank.SecondDescent195.K) * v ^ 2 + 3814284399763576273920 * u ^ 2 = 0 := by
  linear_combination ((v + LeanRank.SecondDescent195.ι * u) * (v - LeanRank.SecondDescent195.ι * u)) * E2
    - (x * (v + LeanRank.SecondDescent195.ι * u) + 24004712312 * (v + LeanRank.SecondDescent195.ι * u)) * hsz
    - (-29379898240 * v + 24004712312 * (v - LeanRank.SecondDescent195.ι * u)) * hz
    - 3814284399763576273920 * u ^ 2 * LeanRank.SecondDescent195.ι_mul_ι

-- F9: `t = −1` cannot be dropped at `440 : 279`.
example {t : ℚ} (h : G1.FullSquares 440 279 t) : t = 1 := by
  rcases fullSquares_440_279 h with h | h
  · exact h
  · exact h

-- F10: distinctness cannot be dropped.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    (b + d) * 161 ≠ (h + f) * 719 :=
  no_mss_719_161 hs (by simp)
