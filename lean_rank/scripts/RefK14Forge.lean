import LeanRank.M3K14Up
import LeanRank.M3K14R1
import LeanRank.M3K14Web
import LeanRank.M3K14Misc
import LeanRank.M3K14Kummer
import LeanRank.M3K14Square
import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.RingTheory.PowerSeries.Inverse

/-!
# REFK14: forged claims against the K14 modules, written by the hostile reviewer (each must FAIL)

Written by an AI model (refk14, run 20); not read by a person. Not part of the library. Run with
`lake env lean scripts/RefK14Forge.lean` from `lean_rank/`. Independent of K14's own `M3K14Forge.lean` (F1-F29):
other lines, other cells, other mechanisms. Expected: exactly one error per forged claim G1-G16, at its own line.
-/

set_option autoImplicit false

open LeanRank.M3Identities LeanRank.M3Finite LeanRank.M3Rank LeanRank.M3K14 PowerSeries

noncomputable abbrev Dq : Derivation ℚ ℚ⟦X⟧ ℚ⟦X⟧ := PowerSeries.derivative

-- G1 (K14-B, wrong exponent): on the edge line `L_(1,1)` the coefficient of `ds⁴` has `w`-order 0, not 1.
example (w s dw ds : ℚ) : NtX (1) (s) (w^2 - s - 1) (0) (ds) (2*w*dw - ds) = w ^ 2 * (w ^ 2 * upM0_1_1 w s * dw ^ 4 * ds ^ 0 + w ^ 1 * upM1_1_1 w s * dw ^ 3 * ds ^ 1 + w ^ 0 * upM2_1_1 w s * dw ^ 2 * ds ^ 2 + w ^ 1 * upM3_1_1 w s * dw ^ 1 * ds ^ 3 + w ^ 1 * upM4_1_1 w s * dw ^ 0 * ds ^ 4) := by simp only [NtX, Nt, upM0_1_1, upM1_1_1, upM2_1_1, upM3_1_1, upM4_1_1]; ring

-- G2 (K14-B, wrong exponent): on the centre line the denominator has `w`-order 4 (`E²`), not 2.
example (w s : ℚ) : denom (w^2) (-w^2 + 1) (s) = w ^ 2 * upU_0_0 w s := by simp only [denom, prodNC_eq, upU_0_0]; ring

-- G3 (K14-C, wrong sign): `U(0, s)` at `(1:-1:0)` is `+4096 s²(s² + 1)`.
example (s : ℚ) : r1U_1m10 0 s = -4096*s^2*(s^2 + 1) := by simp only [r1U_1m10]; ring

-- G4 (K14-C, swapped cells): at `(0:0:1)` with `ℓ_P = ℓ_(0,0)` (the middle cell `M`) and `ℓ_Q = ℓ_(1,0)` in place of `P = (-1,0)`, `Q = (1,0)`, the expansion is not K14's.
example (t s dt ds : ℚ) : NtX (2*t^2) (2*t^2*s^2 - 2*t^2) (2) (4*t*dt) (4*t*s^2*dt + 4*t^2*s*ds - 4*t*dt) (0) = t ^ 8 * (t ^ 0 * r1M0_001 t s * dt ^ 4 * ds ^ 0 + t ^ 1 * r1M1_001 t s * dt ^ 3 * ds ^ 1 + t ^ 2 * r1M2_001 t s * dt ^ 2 * ds ^ 2 + t ^ 3 * r1M3_001 t s * dt ^ 1 * ds ^ 3 + t ^ 4 * r1M4_001 t s * dt ^ 0 * ds ^ 4) := by simp only [NtX, Nt, r1M0_001, r1M1_001, r1M2_001, r1M3_001, r1M4_001]; ring

-- G5 (K14-D, κ = 1 ⇒ Γ-): K14's theorem does not give `Γ-` for `κ = 1` (its fourth component is `gam 1`): type mismatch.
example {k K : Type*} [CommRing k] [CommRing K] [IsDomain K] [Algebra k K] (Dr : Derivation k K K) (a b p u κ : K) (h3 : (3 : K) ≠ 0) (ha : Dr a = 1) (hb : Dr b = p) (hu : u = a * p - b) (hp : Dr p ≠ 0) (hF : 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0) (hκ : κ * (u ^ 2 - 1) = p * (p ^ 2 - u ^ 2)) : κ = 1 → gam (-1) 1 a b = 0 := (web_derivation_dom Dr a b p u κ h3 ha hb hu hp hF hκ).2.2.2.1

-- G6 (K14-D, κ = 1 ⇒ Γ-, counterexample): K14's control C1 point `(a, b) = (1/7, 13/14)` (κ = 1, on `Γ+`, see RefK14Checks) is not on `Γ-` (value 52/49).
example : gam (-1) (1 : ℚ) (1/7) (13/14) = 0 := by norm_num [gam]

-- G7 (K14-F, wrong kernel count): the edge lines have `2^(7-4) = 8` kernel elements, not `2^(7-5)`.
example : ∀ c ∈ edges, (kummerKer (mask (cells.erase c)) ((cellParity c).map mask)).length = 2 ^ (7 - 5) := by decide +kernel

-- G8 (K14-D, derivation hypothesis `Dr p ≠ 0` dropped): the line `b = -1` (`a = X`, `p = 0`, `u = 1` in `ℚ⟦X⟧`, all other hypotheses hold, RefK14Checks CT1) has `u² = 1`; `web_S_ne` cannot be applied without `Dr p ≠ 0` (here `Dr 0 = 0`).
example : (1 : ℚ⟦X⟧) ^ 2 - 1 ≠ 0 := web_S_ne Dq X (-1) 0 1 PowerSeries.derivative_X (by simp) (by ring) (by simp)

-- G9 (K14-H, hypothesis `λ ≠ μ` dropped): with `λ = μ = 1` the point `(0 : 1 : 1)` lies on both, and `c₁ = 0` fails.
example : (1 : ℚ) = 0 ∧ (1 : ℚ) = 0 := Kc_no_base_at_infinity 1 1 1 1 (by norm_num) (by norm_num [Kc]) (by norm_num [Kc])

-- G10 (K14-G, hypothesis `c ≠ 0` dropped): `c = 0` contains every `x`, `dx`, but `(1,0,0) × (0,1,0) = (0,0,1)` is not a multiple of `0`.
example : ∃ l : ℚ, LeanRank.M3Identities.cross ((1 : ℚ), (0 : ℚ), (0 : ℚ)) (0, 1, 0) = (l * 0, l * 0, l * 0) := tangent_parallel ((1 : ℚ), (0 : ℚ), (0 : ℚ)) (0, 1, 0) (0, 0, 0) (by norm_num) (by norm_num [LeanRank.M3Finite.dot]) (by norm_num [LeanRank.M3Finite.dot])

-- G11 (K14-I, wrong count): six cells have `i ≠ 0`, not four.
example : (LeanRank.M3Finite.cells.filter (fun c => c.1 ≠ 0)).length = 4 := by decide +kernel

-- G12 (K14-A, wrong magic sum): the first row of Lucas' square sums to `3E`, not `2E` (`E, α, β = 1, 2, 3` over `ℤ`).
example : lucas (1 : ℤ) 2 3 0 0 + lucas (1 : ℤ) 2 3 0 1 + lucas (1 : ℤ) 2 3 0 2 = 2 := by decide

-- G13 (K14-E, wrong discriminant): `2s² + 4st - t²` has discriminant 24, not 20.
example (s t : ℚ) : 4 * 2 * (2 * s ^ 2 + 4 * s * t - t ^ 2) = (4 * s + 4 * t) ^ 2 - 20 * t ^ 2 := by ring

-- G14 (K14-J, hypothesis `h ≠ 0` dropped): `h = g = 0` makes both sides 0.
example : (0 : MvPolynomial (Fin 2) ℚ) ^ 2 * ∏ c ∈ ({(1, 0)} : Finset (ℤ × ℤ)), lpoly c ≠ MvPolynomial.C 1 * 0 ^ 2 := no_square _ (by decide) ⟨(1, 0), Finset.mem_singleton_self _⟩ 0 0 1 (by simp)

-- G15 (K14-F, wrong r): the edge lines have `r = 4`, not 5 (from `table1_r`).
example : ∀ c ∈ edges, Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask (cells.erase c) :: (cellParity c).map mask))).map (Submodule.span (ZMod 2) {toVec (mask (cells.erase c))}).mkQ) = 5 := fun c hc => by rw [table1_r.2.2.2.2.2.2.2.2.2.1 c hc]

-- G16 (K14-C, wrong e): at `(0:1:0)` (on `E = 0`, `e = 4`) the denominator has `t`-order 8, not 6.
example (t s : ℚ) : denom (t^2*s^2 + t^2) (2) (t^2*s^2 - t^2) = t ^ 6 * r1U_010 t s := by simp only [denom, prodNC_eq, r1U_010]; ring
