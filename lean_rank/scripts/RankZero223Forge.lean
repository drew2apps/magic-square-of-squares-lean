import LeanRank.RankZero223

/-!
# Negative controls and non-vacuity for `RankZero223.lean` (not part of the library)

Written by an AI model (k1, run 16); not read by a person.  Run with
`lake env lean scripts/RankZero223Forge.lean`; every `example` must compile.  Refused (`row = false`, which
suffices: `check` is the conjunction of the rows):

1. the certificate `c223` with the good class `(1, 37241)` (the image of `(0, 0)`) removed;
2. `c223` without the twist test at `167`, or at `223`, or without the valuation test at `13`, or without
   the table modulo `49`, `5`, `13` or `128` (each needed by some class; the rows shown are the cheapest);
3. the certificate shape for `y² = x(x − 116787776)(x − 5781143876)` (the chain's `E⁽⁻¹⁾` moved by
   `x ↦ x + 969293584`, full 2-Selmer bound 2) with its four 2-torsion classes claimed as the whole image;
4. a twist test at `197` cannot be stated: `197 ∤ e₂`.
Accepted: the non-vacuity controls (a solution of the descent equations, from the point `(e₃, 0)` of `C₀`,
satisfies the hypotheses of `twEPass_of_sol`; `E⁽⁻¹⁾` has the point `(969293584, 0)`).
-/

open LeanRank.RankZeroGen LeanRank.RankZeroMaps LeanRank.RankZero223

-- 1. a good class removed (row `d₁ = 1` fails at `d₂ = 37241`)
example : ({ c223 with good := [(1, 1), (-37241, -1379), (-37241, -51355339)] } : Cert2).row 1
    = false := by decide +kernel

-- 2. tests removed
-- without the twist test at 167 (row `-2505`)
example : ({ c223 with tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 223 (-4769687) (-8454375), .v1 13, .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64, .tab 2 128 sq128, .tab 7 49 sq49] } :
    Cert2).row (-2505) = false := by decide +kernel
-- without the twist test at 223 (row `-3345`)
example : ({ c223 with tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 167 (-6369103) (-11289375), .v1 13, .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64, .tab 2 128 sq128, .tab 7 49 sq49] } :
    Cert2).row (-3345) = false := by decide +kernel
-- without the valuation test at 13 (row `65`)
example : ({ c223 with tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 167 (-6369103) (-11289375), .twE 223 (-4769687) (-8454375), .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64, .tab 2 128 sq128, .tab 7 49 sq49] } :
    Cert2).row (65) = false := by decide +kernel
-- without the table modulo 49 (row `-2420665`)
example : ({ c223 with tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 167 (-6369103) (-11289375), .twE 223 (-4769687) (-8454375), .v1 13, .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64, .tab 2 128 sq128] } :
    Cert2).row (-2420665) = false := by decide +kernel
-- without the table modulo 5 (row `-167`)
example : ({ c223 with tests := [.tab 3 3 sq3, .twE 167 (-6369103) (-11289375), .twE 223 (-4769687) (-8454375), .v1 13, .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64, .tab 2 128 sq128, .tab 7 49 sq49] } :
    Cert2).row (-167) = false := by decide +kernel
-- without the table modulo 13 (row `-167`)
example : ({ c223 with tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 167 (-6369103) (-11289375), .twE 223 (-4769687) (-8454375), .v1 13, .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 2 32 sq32, .tab 2 64 sq64, .tab 2 128 sq128, .tab 7 49 sq49] } :
    Cert2).row (-167) = false := by decide +kernel
-- without the table modulo 128 (row `14495`)
example : ({ c223 with tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 167 (-6369103) (-11289375), .twE 223 (-4769687) (-8454375), .v1 13, .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64, .tab 7 49 sq49] } :
    Cert2).row (14495) = false := by decide +kernel

-- 3. the 2-isogenous curve of bound 2 with only its torsion classes
def cE_forged : Cert2 where
  e₂ := 116787776
  e₃ := 5781143876
  S₁ := [2, 7, 167, 197, 223]
  S₂ := [2, 3, 5, 7, 13, 167, 223]
  good := [(1, 1), (1, -37241), (37241, -1), (37241, 37241)]
  tests := [.tab 3 3 sq3, .tab 5 5 sq5, .twE 167 699328 34617628, .twE 223 523712 25924412, .v1 13,
    .tab 2 8 sq8, .tab 7 7 sq7, .tab 2 16 sq16, .tab 13 13 sq13, .tab 2 32 sq32, .tab 2 64 sq64,
    .tab 2 128 sq128, .tab 7 49 sq49]

example : cE_forged.row 1 = false := by decide +kernel

-- 4. no twist test at 197
example : ¬ ∃ ε : ℤ, (-1063640201 : ℤ) = ((197 : ℕ) : ℤ) * ε := by
  rintro ⟨ε, h⟩; omega

-- non-vacuity: the point `(e₃, 0)` of `C₀` (`n = e₃ = −37241·225²`, `e = 1`, `b = 4`, `t = 0`)
example : twEPass 167 (-6369103) (-11289375) (-37241) (-51355339) = true :=
  twEPass_of_sol (p := 167) (a := 225) (e := 1) (b := 4) (t := 0) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) isCoprime_one_right

example : ∃ P : Einv.Point, P ≠ 0 := by
  have h : Einv.Nonsingular 969293584 0 := by
    rw [← WeierstrassCurve.Affine.equation_iff_nonsingular_of_Δ_ne_zero (by
      simp only [Einv, Wg, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
        WeierstrassCurve.b₆, WeierstrassCurve.b₈]; norm_num)]
    rw [Einv, Wg_eq]; norm_num
  exact ⟨.some _ _ h, WeierstrassCurve.Affine.Point.some_ne_zero _⟩
