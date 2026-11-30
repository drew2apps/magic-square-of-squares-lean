import LeanRank.CensusRowsB1

/-!
# Forged claims against `LeanRank.RankZeroNode` and `LeanRank.CensusRowsB1` (each must FAIL)

Written by an AI model (k7, run 17); not read by a person.  Not part of the library.  Run with
`lake env lean scripts/CensusRowsForge.lean` from `lean_rank/`.

**Expected: exactly 12 errors, one per forged claim F1–F12, and no other error.**

F1 a wrong curve coefficient (`e₃ = −28⁴ − 1`) with the certificate of `(45, 28)`: the check `ci.b = e₂e₃`
fails; F2 the same coefficient in the statement of `finrank_45_28`; F3 a list of the affine points of `(45, 28)`
with one point missing; F4 a wrong torsion count (`#E(ℚ) ≤ 8`, the count over `𝔽₁₁` is 16); F5 a wrong torsion
list of 16 points with a repeat; F6 the class `−70` dropped from the good list of the class of `x` (it is the class
of a torsion point, so no test may exclude it); F7 the class `(−70, 4505)` dropped from the rows; F8 a node test
`nd 11` where `11 ∤ e₂ − e₃`; F9 `qrN 7 3` (3 is not a square mod 7); F10 `eulN 3` at a prime where it does not
apply claimed to exclude the class `2`; F11 `τ = −1` dropped from `tau_45_28`; F12 the ratio `74 : 17` (the partner
of `45 : 28` is `73 : 17`).
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.RankZeroIsog LeanRank.CensusClosure LeanRank.CensusRowsB1

-- F1: the certificate of `(45, 28)` does not fit the curve with `e₃ = −614657`: the hypothesis
-- `ci.b = e₂e₃` of `finrank_eq_zero_of_rows₂` is false for it.
example : ci_45_28.b = (({ c_45_28 with e₃ := -614657 } : RCert).e₂) * (({ c_45_28 with e₃ := -614657 } : RCert).e₃) := by
  decide

-- F2: `finrank_45_28` is not a statement about the curve with `e₃ = −614657`.
example : Module.finrank ℤ (curve (-4100625) (-614657)).Point = 0 := finrank_45_28

-- F3: the affine points of `(45, 28)` without `(10001880, −38697273720)`.
example {x y : ℚ} (h : y ^ 2 = x * (x + 4100625) * (x + 614656)) :
    (x, y) ∈ ([(0, 0), ((-614656), 0), ((-4100625), 0), (252000, 974988000), (252000, (-974988000)),
      ((-816480), 735648480), ((-816480), (-735648480)), ((-1587600), 1970211600),
      ((-1587600), (-1970211600)), (1587600, 4459568400), (1587600, (-4459568400)), ((-3087000), 2781387000),
      ((-3087000), (-2781387000)), (10001880, 38697273720)] : List (ℚ × ℚ)) := by
  obtain ⟨i, hi⟩ := points_45_28 (.some x y (ns (by push_cast; linear_combination h)))
  have hk := congrArg key hi
  fin_cases i <;> simp [pts_45_28, key] at hk <;> obtain ⟨rfl, rfl⟩ := hk <;> simp

-- F4: `#E(ℚ) ≤ 8` for `(45, 28)` through `card_le`: the count `8` over `𝔽₁₁` is refused.
example : Nat.card (curve (-4100625) (-614656)).Point ≤ 8 :=
  (card_le 11 4100625 614656 (by norm_num) finrank_45_28 Ep_45_28 base_45_28 (N := 8) (by decide +kernel)).2

-- F5: sixteen points of `(45, 28)` with `(10001880, 38697273720)` twice are not distinct.
noncomputable def forged_pts : Fin 16 → (curve (-4100625) (-614656)).Point :=
  ![0, .some 0 0 (ns (by norm_num)), .some (-614656) 0 (ns (by norm_num)),
    .some (-4100625) 0 (ns (by norm_num)), .some 252000 974988000 (ns (by norm_num)),
    .some 252000 (-974988000) (ns (by norm_num)), .some (-816480) 735648480 (ns (by norm_num)),
    .some (-816480) (-735648480) (ns (by norm_num)), .some (-1587600) 1970211600 (ns (by norm_num)),
    .some (-1587600) (-1970211600) (ns (by norm_num)), .some 1587600 4459568400 (ns (by norm_num)),
    .some 1587600 (-4459568400) (ns (by norm_num)), .some (-3087000) 2781387000 (ns (by norm_num)),
    .some (-3087000) (-2781387000) (ns (by norm_num)), .some 10001880 38697273720 (ns (by norm_num)),
    .some 10001880 38697273720 (ns (by norm_num))]

example : Function.Injective (key ∘ forged_pts) := by decide +kernel

-- F6: the class `−70` of `x` dropped from the good list.
example : ({ ci_45_28 with good := [1, 70, -1] } : XCert).check = true := by decide +kernel

-- F7: the class `(−70, 4505)` dropped from the good classes of the rows.
example : ci_45_28.good.all (fun d₁ => (classesOf c_45_28.S₂).all
    (({ c_45_28 with good := [(1, 1), (70, 19345), (-1, 1241)] } : RCert).classOK d₁)) = true := by
  decide +kernel

-- F8: `nd 11` does not apply at `(45, 28)` (`11 ∤ e₂ − e₃`).
example : RTest.OK c_45_28.e₂ c_45_28.e₃ (.nd 11) :=
  ⟨by norm_num, by norm_num, by norm_num [c_45_28], by norm_num [c_45_28]⟩

-- F9: `3` is not a square modulo `7`.
example : qrN 7 3 = true := by decide +kernel

-- F10: `eulN 3` does not exclude the class `2` of `(45, 28)` (`3 ∤ a² − 4b`, so the test does not apply).
example : (XTest.eulN 3).excl ci_45_28.a ci_45_28.b 2 = true := by decide +kernel

-- F11: `τ = −1` cannot be dropped from `tau_45_28` (`F0 = F8 = 53²` there).
example {τ r0 r8 : ℚ} (h0 : r0 ^ 2 = 2025 + 784 * τ ^ 2) (h8 : r8 ^ 2 = 784 + 2025 * τ ^ 2) :
    τ = 0 ∨ τ = 1 := by
  rcases tau_45_28 h0 h8 with h | h | h
  · exact Or.inl h
  · exact Or.inr h
  · exact absurd h (by norm_num)

-- F12: `74 : 17` is not the partner of `45 : 28`.
example {a b c d e f g h i T : ℤ}
    (r₁ : a ^ 2 + b ^ 2 + c ^ 2 = T) (r₂ : d ^ 2 + e ^ 2 + f ^ 2 = T)
    (r₃ : g ^ 2 + h ^ 2 + i ^ 2 = T) (c₁ : a ^ 2 + d ^ 2 + g ^ 2 = T)
    (c₂ : b ^ 2 + e ^ 2 + h ^ 2 = T) (c₃ : c ^ 2 + f ^ 2 + i ^ 2 = T)
    (dg : a ^ 2 + e ^ 2 + i ^ 2 = T) (ad : c ^ 2 + e ^ 2 + g ^ 2 = T)
    (hbd : b ^ 2 ≠ d ^ 2) (hbf : b ^ 2 ≠ f ^ 2) : (b + d) * (17 : ℕ) ≠ (h + f) * (74 : ℕ) :=
  ratio_ne_partner (m := 74) (n := 17) (M := 45) (N := 28) (by norm_num) (by norm_num)
    (fun a b c d e f g h i T r₁ r₂ r₃ c₁ c₂ c₃ dg ad hbd hbf => by
      have := ratio_ne_45_28 r₁ r₂ r₃ c₁ c₂ c₃ dg ad hbd hbf
      exact_mod_cast this)
    r₁ r₂ r₃ c₁ c₂ c₃ dg ad hbd hbf
