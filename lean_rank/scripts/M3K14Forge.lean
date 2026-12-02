import LeanRank.M3K14Up
import LeanRank.M3K14R1
import LeanRank.M3K14Web
import LeanRank.M3K14Misc
import LeanRank.M3K14Kummer
import LeanRank.M3K14Square

/-!
# Forged claims against the K14 modules (each must FAIL)

Written by an AI model (k14, run 20); not read by a person. Not part of the library. Run with
`lake env lean scripts/M3K14Forge.lean` from `lean_rank/`.

**Expected: exactly one error per forged claim F1–F29, at its own line, every one a refusal (`ring`/`linear_combination`
failed, `decide` found the proposition false, `omega`/`norm_num` could not prove it), and no other error.** Each claim
is a false variant of a K14 statement (a wrong order, exponent, sign, chart, conic, cell, count or dimension); the
comment above each says what is wrong.
-/

set_option autoImplicit false

open LeanRank.M3Identities LeanRank.M3Finite LeanRank.M3Rank LeanRank.M3K14


-- F1 (K14-B): on the corner line `L_(1,0)` the coefficient of `dw² ds²` has `w`-order 0, not 1 (BP's `up_1_0_bad`).
example (w s dw ds : ℚ) : NtX (1) (w^2 - 1) (s) (0) (2*w*dw) (ds) = w ^ 2 * (w ^ 2 * upM0_1_0 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_1_0 w s * dw ^ 3 * ds ^ 1 + w ^ 1 * upM2_1_0 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_1_0 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_1_0 w s * dw ^ 0 * ds ^ 4) := by simp only [NtX, Nt, upM0_1_0, upM1_1_0, upM2_1_0, upM3_1_0, upM4_1_0]; ring

-- F2 (K14-B): the centre line has orders `[2,1,2,1,0]`, not the non-central `[2,1,0,1,0]`.
example (w s dw ds : ℚ) : NtX (w^2) (-w^2 + 1) (s) (2*w*dw) (-2*w*dw) (ds) = w ^ 4 * (w ^ 2 * upM0_0_0 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_0_0 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_0_0 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_0_0 w s * dw ^ 1 * ds ^ 3 + w ^ 0 * upM4_0_0 w s * dw ^ 0 * ds ^ 4) := by simp only [NtX, Nt, upM0_0_0, upM1_0_0, upM2_0_0, upM3_0_0, upM4_0_0]; ring

-- F3 (K14-B): the denominator on `L_(1,0)` has `w`-order 2, not 4.
example (w s : ℚ) : denom (1) (w^2 - 1) (s) = w ^ 4 * upU_1_0 w s := by simp only [denom, prodNC_eq, upU_1_0]; ring

-- F4 (K14-B): `U(0, s)` on `L_(1,0)` with the wrong sign.
example (s : ℚ) : upU_1_0 0 s = 2*s^2*(s + 2)*(s + 1)*(s - 1)*(s - 2) := by simp only [upU_1_0]; ring

-- F5 (K14-C): at `(0:0:1)` the numerator has `t`-order exactly `8 = 2e`, not 9 (BP's `r1_001_bad`).
example (t s dt ds : ℚ) : NtX (t^2*s^2 + t^2) (t^2*s^2 - t^2) (2) (2*t^2*s*ds + 2*t*s^2*dt + 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) (0) = t ^ 9 * (t ^ 0 * r1M0_001 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_001 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_001 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_001 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_001 t s * dt ^ 0 * ds ^ 4) := by simp only [NtX, Nt, r1M0_001, r1M1_001, r1M2_001, r1M3_001, r1M4_001]; ring

-- F6 (K14-C): at `(1:1:0)` (off `E = 0`, `e = 3`) the factor is `t^6`, not the `t^8` of the points on `E = 0`.
example (t s dt ds : ℚ) : NtX (2) (-t^2*s^2 - t^2 + 2) (t^2*s^2 - t^2) (0) (-2*t^2*s*ds - 2*t*s^2*dt - 2*t*dt) (2*t^2*s*ds + 2*t*s^2*dt - 2*t*dt) = t ^ 8 * (t ^ 0 * r1M0_110 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_110 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_110 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_110 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_110 t s * dt ^ 0 * ds ^ 4) := by simp only [NtX, Nt, r1M0_110, r1M1_110, r1M2_110, r1M3_110, r1M4_110]; ring

-- F7 (K14-C, REFK13 R6's analogue): with the centre's exponent 1 instead of 2 in the denominator the `t`-order at `(0:0:1)` is not `8`.
example (t s : ℚ) : (t^2*s^2 + t^2) * prodNC (t^2*s^2 + t^2) (t^2*s^2 - t^2) (2) = t ^ 8 * r1U_001 t s := by simp only [prodNC_eq, r1U_001]; ring

-- F8 (K14-C): `U` does not vanish on `𝓔_q`.
example (s : ℚ) : r1U_001 0 s = 0 := by simp only [r1U_001]; ring

-- F9 (K14-C): Appendix B's `c₁` with the sign changed.
example (t s : ℚ) : t ^ 1 * r1M1_001 t s * ((t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2))) = 64 * s * t * (s ^ 2 - 1) * r1U_001 t s := by simp only [r1U_001, r1M1_001]; ring

-- F10 (K14-C): the denominator at `(0:1:0)`'s chart point is not that of `(1:1:0)`.
example (t s : ℚ) : denom (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2) = t ^ 6 * r1U_110 t s := by simp only [denom, prodNC_eq, r1U_110]; ring

-- F11 (K14-D): `κ = 1` does not give `Γ-`: the `Γ+` certificate applied to `Γ-`'s equation (with `b = ap - u` adapted) is refused; the hypotheses hold at `(a, p, u, b) = (1/2, 1, 1, -1/2)`, where `Γ-` fails (F12).
example (a b p u : ℚ) (hh1 : u ^ 2 - p ^ 2 + p - 1 = 0) (hh2 : 2 * u * a - 2 * p + 1 = 0) (hu : u = a * p - b) : u ^ 2 * gam (-1) 1 a b = 0 := by simp only [gam]; linear_combination (-4 * p ^ 2 + 4 * p + 4 * u ^ 2 - 1) * hh1 + (2 * a * p ^ 2 * u - 2 * a * p * u + 2 * a * u + 2 * p ^ 3 - 3 * p ^ 2 - 4 * p * u ^ 2 + 3 * p + 2 * u ^ 2 - 1) * hh2 + 4 * u ^ 2 * (b + a * p - u + a) * hu

-- F12 (K14-D): at `(a, b) = (1/2, -1/2)` (`p = u = 1`: `κ = 1`'s equations `h₁`, `h₂` hold, see M3K14Checks C10) the point is on `Γ+`, not on `Γ-`.
example : gam (-1) (1 : ℚ) (1/2) (-1/2) = 0 := by norm_num [gam]

-- F13 (K14-H): the meeting points need `r² = 3`, not `r² = 2`.
example (r : ℝ) (hr : r ^ 2 = 2) : conK 1 r 1 1 = 0 := by simp only [conK]; linear_combination -hr

-- F14 (K14-H): the difference of two members at infinity is `(μ - λ)c₂³`, not `(λ - μ)c₂³`.
example (l m c₁ c₂ : ℚ) : Kc l 0 c₁ c₂ - Kc m 0 c₁ c₂ = (l - m) * c₂ ^ 3 := by simp only [Kc]; ring

-- F15 (K14-G): `Ñ` is homogeneous of degree 4 in `w`, not 3.
example (l E α β w₀ w₁ w₂ : ℚ) : Nt E α β (l * w₀) (l * w₁) (l * w₂) = l ^ 3 * Nt E α β w₀ w₁ w₂ := by simp only [Nt]; ring

-- F16 (K14-G): `tangent_parallel` needs `dx` on the line: `x = (1,2,3)`, `dx = (0,1,0)`, `c = (-1,-1,1)` (`c·dx = -1`), and `x × dx = (-3,0,1)` is not a multiple of `c`.
example : ∃ l : ℚ, LeanRank.M3Identities.cross ((1 : ℚ), (2 : ℚ), (3 : ℚ)) (0, 1, 0) = (l * -1, l * -1, l * 1) := tangent_parallel ((1 : ℚ), (2 : ℚ), (3 : ℚ)) (0, 1, 0) (-1, -1, 1) (by norm_num) (by norm_num [LeanRank.M3Finite.dot]) (by norm_num [LeanRank.M3Finite.dot])

-- F17 (K14-A): entry `(0,1)` of Lucas' square is `E - α - β`, not `E - α + β`.
example (E α β : ℚ) : lucas E α β 0 1 = E - α + β := by simp only [lucas, Matrix.cons_val_zero, Matrix.cons_val_one]; ring

-- F18 (K14-A): position `(0,1)` holds the edge cell `(-1,-1)`, not `(1,1)` (a transposed index).
example : lucasCell 0 1 = (1, 1) := by decide

-- F19 (K14-A): the square `1…9` in rows is not magic: it is not Lucas' square of its own `m₁₁, m₀₀ - m₁₁, m₀₂ - m₁₁` (`isMagic_iff`).
example : IsMagic (![![1, 2, 3], ![4, 5, 6], ![7, 8, 9]] : Fin 3 → Fin 3 → ℤ) := (isMagic_iff _).2 (by decide)

-- F20 (K14-I): on `α = 0`, `ℓ_(i,j)` depends on `j`, not on `i`.
example (i j : ℤ) (E β : ℚ) : ell (i, j) E 0 β = E + (i : ℚ) * β := by simp only [ell]; ring

-- F21 (K14-E): `Γ-`'s equation for `Γ+`'s parametrisation.
example (s t : ℚ) : gam (-1) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 0 := by simp only [gam, gamP_phi]; ring

-- F22 (K14-E): `Γ+` is not tangent to the centre line: `ℓ_(0,0) ∘ φ+` is not a square.
example (s t : ℚ) : ell (0, 0) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 2 * (s - t) ^ 2 := by simp only [ell, gamP_phi, Int.cast_zero]; ring

-- F23 (K14-F): the Kummer kernel of `Γ+` has `2^(8-3) = 32` elements, not `2^(8-4)`.
example : (kummerKer 511 (gamParity.map mask)).length = 2 ^ (8 - 4) := by decide +kernel

-- F24 (K14-F, BP's control): `Γ+` with the two points on `L_(1,1)` dropped has kernel 64, not 32.
example : (kummerKer 511 ([[(-1, -1)], [(-1, -1)], [(0, 0)], [(0, 0)]].map mask)).length = 2 ^ (8 - 3) := by decide +kernel

-- F25 (K14-F): `r` is the dimension in the quotient (2 for `α = 0`), not the `r + 1 = 3` of the span of `1` and the `v_P`.
example : Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells :: [[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]].map mask))).map (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 3 := by have h := table1_r.1; omega

-- F26 (K14-F): the corner line `L_(1,0)` has `r = 5`, so its kernel in `𝓘∖{c}` has `2^(7-5) = 4` elements, not the centre line's `2^(7-3)`.
example : (kummerKer (mask (cells.erase (1, 0))) ((cellParity (1, 0)).map mask)).length = 2 ^ (7 - 3) := by decide +kernel

-- F27 (K14-J): the relation of `ℓ_(i,j)` has the coefficient `1 - i - j` on `ℓ_(0,0)`, not `1 + i - j`.
example (c : ℤ × ℤ) (E α β : ℚ) : ell c E α β = (1 + (c.1 : ℚ) - (c.2 : ℚ)) * ell (0, 0) E α β + (c.1 : ℚ) * ell (1, 0) E α β + (c.2 : ℚ) * ell (0, 1) E α β := by simp only [ell, Int.cast_zero, Int.cast_one]; ring

-- F28 (K14-J): the cell forms `1 + ia + jb` have total degree 1, not 2.
example : (lpoly (K := ℚ) (1, 0)).totalDegree = 2 := by rw [lpoly_totalDegree (1, 0) (by decide)]

-- F29 (K14-J): `1 + a` does not divide `1 + a + b` (the quotient 1 is refused).
example : lpoly (K := ℚ) (1, 0) ∣ lpoly (1, 1) := ⟨1, by simp only [lpoly, mul_one]; ring⟩
