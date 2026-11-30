import LeanRank.NoMSS991Final

/-!
# Forged claims against `LeanRank.SecondDescent991` and `LeanRank.NoMSS991` (each must FAIL)

Written by an AI model (k6, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/NoMSS991Forge.lean` from `lean_rank/`.

**Expected: exactly 11 errors, one per forged claim F1–F11, and no other error.**

F1: a wrong point count of `C991` modulo 59 (`decide +kernel` evaluates the claim to false). F2: a wrong reduction
model modulo 17. F3: `(42978642333, 1)` is not on `C991`. F4: four "rational points" with one repeated are not
distinct. F5: `core_991`'s hypotheses are satisfiable (`core_991_hyps_sat`), so they do not give `False`. F6: the
case `R = (42978642333, 0)` is not closed by a sign argument (the form `342155633·v² − 150828133·u²` is
indefinite). F7: the statement at `627 : 364` with `t = −1` dropped (false: `fullSquares_627_364_neg_one`).
F8, F9: `no_mss_991_263`, `no_mss_627_364` without the distinctness hypothesis (false: `control_991_263`,
`control_627_364`).
F10: the unconditional `NoMSS991Final.no_mss_991_263` without distinctness. F11: the unconditional
`NoMSS991Final.fullSquares_991_263` does not exclude `t = 0` (false: `fullSquares_991_263_at_zero`).
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.SecondDescent991 LeanRank.NoMSS991

-- F1: the reduction modulo 59 does not have 64 points.
example : Fintype.card Ep59.toAffine.Point = 64 := by decide +kernel

-- F2: a wrong reduced model (`a₄ = 8` instead of `7`).
example : ((W₉.toAffine ⁄ (ZMod 17) : WeierstrassCurve _)).toAffine =
    (⟨0, 7, 0, 8, 0⟩ : WeierstrassCurve (ZMod 17)).toAffine := by
  ext <;> decide +kernel

-- F3: `(42978642333, 1)` is not on `y² = x(x − 42978642333)(x + 43697445792)`.
example : (curve 42978642333 (-43697445792)).Nonsingular 42978642333 1 := ns (by norm_num)

-- F4: four points with `(42978642333, 0)` twice are not distinct.
noncomputable def forged_pts : Fin 4 → (curve 42978642333 (-43697445792)).Point :=
  ![0, .some 0 0 (ns (by norm_num)), .some 42978642333 0 (ns (by norm_num)),
    .some 42978642333 0 (ns (by norm_num))]

example : Function.Injective (LeanRank.CensusClosure.key ∘ forged_pts) := by decide +kernel

-- F5: the hypotheses of `core_991` do not give `False` (`u = 0, v = 1` satisfies them).
example (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) {u v a b : ℤ} (hv : v ≠ 0)
    (hcop : IsCoprime u v)
    (h1 : 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (263 * v ^ 2 + 991 * u ^ 2)) = a ^ 2 - b ^ 2)
    (h2 : 263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (-728 * u * v)) = 2 * a * b) : u ≠ 0 :=
  core_991 hrank hv hcop h1 h2

-- F6: the case `e = 42978642333` gives an indefinite form, not a sign contradiction.
example {u v : ℤ} (hv : v ≠ 0) (h6 : 342155633 * v ^ 2 - 150828133 * u ^ 2 = 0) : False := by
  nlinarith [sq_nonneg u, mul_self_pos.mpr hv]

-- F7: `t = −1` cannot be dropped at `627 : 364`.
example (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) (hcls : Step3Case0) {t : ℚ}
    (h : MagicSquareOfSquares.G1.FullSquares 627 364 t) : t = 1 := by
  rcases fullSquares_627_364 hrank hcls h with h | h
  · exact h
  · exact h

-- F8: distinctness cannot be dropped at `991 : 263`.
example (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) (hcls : Step3Case0)
    {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 263 ≠ (h + f) * 991 :=
  no_mss_991_263 hrank hcls hs (by simp)

-- F9: distinctness cannot be dropped at `627 : 364`.
example (hrank : Module.finrank ℤ (curve 42978642333 (-43697445792)).Point = 0) (hcls : Step3Case0)
    {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 364 ≠ (h + f) * 627 :=
  no_mss_627_364 hrank hcls hs (by simp)

-- F10: distinctness cannot be dropped from the unconditional theorem.
example {a b c d e f g h i T : ℤ} (hs : MagicSquareOfSquares.IsMSS a b c d e f g h i T) :
    (b + d) * 263 ≠ (h + f) * 991 :=
  LeanRank.NoMSS991Final.no_mss_991_263 hs (by simp)

-- F11: `t = 0` is not excluded.
example : ∀ t : ℚ, MagicSquareOfSquares.G1.FullSquares 991 263 t → False := fun t h =>
  absurd (LeanRank.NoMSS991Final.fullSquares_991_263 h) (by norm_num)
