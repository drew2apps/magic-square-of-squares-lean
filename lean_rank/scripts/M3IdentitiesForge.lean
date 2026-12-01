import LeanRank.M3Identities
import LeanRank.M3Finite
import LeanRank.M3Rank

/-!
# Forged claims against `LeanRank.M3Identities`, `LeanRank.M3Finite` and `LeanRank.M3Rank` (each must FAIL)

Written by an AI model (k13, run 19); not read by a person. Not part of the library. Run with
`lake env lean scripts/M3IdentitiesForge.lean` from `lean_rank/`.

**Expected: exactly one error per forged claim F1–F26 and R1–R12, at its own line, every one a refusal, and no other
error.** R1–R12 were written by the review REFK13 (refk13, run 19; its report `reviews/review_refk13.md`) and copied
here unchanged: near-misses of sign conventions (`Γ+` against `Γ-`), transposed cell indices, the order of
`(E, α, β)`, the ambient space of a rank, a certificate coefficient, the exponent of `E` in the denominator, a
`finrank`; each was checked false in SymPy by the review.

Each claim is a deliberately false variant of a statement of the three modules: a wrong coefficient, sign, weight,
order, rank, genus, component count, incidence or matrix entry.
-/

set_option autoImplicit false

open LeanRank.M3Identities LeanRank.M3Finite LeanRank.M3Rank

-- F1: formula (1) = (2) with a wrong coefficient (`+ da² db²`).
example (a b da db : ℚ) : NtX 1 a b 0 da db = Q a b da db + da ^ 2 * db ^ 2 := by simp only [NtX, Nt, Q]; ring

-- F2: the weight is 10, not 9.
example (l dl E α β dE dα dβ : ℚ) : NtX (l * E) (l * α) (l * β) (l * dE + dl * E) (l * dα + dl * α) (l * dβ + dl * β) = l ^ 9 * NtX E α β dE dα dβ := by simp only [NtX, Nt]; ring

-- F3: `α ↦ -α` without transforming `w` does not fix `Ñ`.
example (E α β w₀ w₁ w₂ : ℚ) : Nt E (-α) β w₀ w₁ w₂ = Nt E α β w₀ w₁ w₂ := by simp only [Nt]; ring

-- F4: Computation 4.1(1), corner line: the coefficient of `df ds³` with the sign of `6` changed.
example (f s df ds : ℚ) : NtX (f - s) s 1 (df - ds) ds 0 = (-2 * f * (s - f) * (f ^ 2 - 1)) * ds ^ 4 + (-6 * f * (s - f) * (f ^ 2 - 1)) * df * ds ^ 3 + (3 * (s - f) * (-f ^ 3 - 3 * f ^ 2 * s + 2 * f * s ^ 2 + f + s)) * df ^ 2 * ds ^ 2 + (-2 * s * (s - f) * (-3 * f ^ 2 + 2 * s ^ 2 + 1)) * df ^ 3 * ds + (3 * s ^ 2 * (s - f) ^ 2) * df ^ 4 := by simp only [NtX, Nt]; ring

-- F5: Computation 4.1(1), centre line: the coefficient of `dE dγ³` is 0, not `E`.
example (E γ dE dγ : ℚ) : NtX E 1 γ dE 0 dγ = (E ^ 2 * (1 - E ^ 2)) * dγ ^ 4 + E * dE * dγ ^ 3 + (3 * E ^ 2 * (E ^ 2 + γ ^ 2 - 1)) * dE ^ 2 * dγ ^ 2 + (2 * γ * E * (1 - γ ^ 2 - 3 * E ^ 2)) * dE ^ 3 * dγ + (3 * E ^ 2 * γ ^ 2) * dE ^ 4 := by simp only [NtX, Nt]; ring

-- F6: Computation 4.1(2) at `(1:1:0)`: the part of degree 1 is not zero (`o = 2` there is false).
example (t u v du dv : ℚ) : NtX 1 (1 + t * u) (t * v) 0 du dv = t ^ 2 * (-du^4 * v^2 + 4 * du^3 * dv * u * v - 3 * du^2 * dv^2 * u^2 + 3 * du^2 * dv^2 * v^2 - 8 * du * dv^3 * u * v + 5 * dv^4 * u^2) + t ^ 3 * (-4 * du^3 * dv * v^3 + 12 * du^2 * dv^2 * u * v^2 - 12 * du * dv^3 * u^2 * v + 4 * dv^4 * u^3) + t ^ 4 * (du^4 * v^4 - 4 * du^3 * dv * u * v^3 + 6 * du^2 * dv^2 * u^2 * v^2 - 4 * du * dv^3 * u^3 * v + dv^4 * u^4) := by simp only [NtX, Nt]; ring

-- F7: Computation 4.1(2) at `(1:1:0)`: the printed lowest part with the sign of `6u du² dv²` changed.
example (u v du dv : ℚ) : low110 u v du dv = 2 * u * dv ^ 4 + 6 * u * du ^ 2 * dv ^ 2 + 4 * v * du ^ 3 * dv := by simp only [low110]; ring

-- F8: Computation 4.1(2) at `(0:0:1)`: a part of degree 1 (`o = 1` there is false).
example (t u v du dv : ℚ) : NtX (t * u) (t * v) 1 du dv 0 = t * (u * dv ^ 4) + t ^ 2 * low001 u v du dv + t ^ 4 * (3 * du^4 * u^2 * v^2 - 6 * du^3 * dv * u^3 * v - 2 * du^3 * dv * u * v^3 + 3 * du^2 * dv^2 * u^4 + 3 * du^2 * dv^2 * u^2 * v^2 - dv^4 * u^4) := by simp only [NtX, Nt, low001]; ring

-- F9: identity (3) with the sign of the second term changed.
example (a p u : ℚ) : Q a (a * p - u) 1 p = 2 * a * p * u * (p ^ 2 - 1) - (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) := by simp only [Q]; ring

-- F10: Lemma 5.2: `(p₀, u₀) = (1, 0)` is not a solution.
example : (1 : ℚ) * 0 * (1 ^ 2 - 1) = 0 ∧ ((0 : ℚ) ^ 2 - 1) * (0 ^ 2 - 3 * 1 ^ 2) = 0 := by norm_num

-- F11: Lemma 5.3 cleared of denominators, with the sign of `F` changed.
example (a p u : ℚ) : ((3 * p ^ 2 - u ^ 2) * (u ^ 2 - 1) - p * (p ^ 2 - u ^ 2) * 0) + a * ((-2 * p * u) * (u ^ 2 - 1) - p * (p ^ 2 - u ^ 2) * (2 * u)) = 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) := by ring

-- F12: Lemma 5.4: `K_{+1}` with the conic of `K_{-1}`.
example (c₀ c₁ c₂ : ℚ) : Kc 1 c₀ c₁ c₂ = (c₁ - c₂) * (c₁ ^ 2 - c₁ * c₂ + c₂ ^ 2 - c₀ ^ 2) := by simp only [Kc]; ring

-- F13: Proposition 5.5: the polar identity with the factor 4 instead of 3.
example (E α β : ℚ) : conK 1 (-3 * E) (4 * α - 2 * β) (-2 * α + 4 * β) = 4 * gam 1 E α β := by simp only [conK, gam]; ring

-- F14: Proposition 5.5: the adjugate identity with a wrong entry of `G₊` (`2` for `-2`).
example : !![(-2 : ℤ), 0, 0; 0, 2, 1; 0, 1, 2] * !![-3, 0, 0; 0, 4, 2; 0, 2, 4] = !![6, 0, 0; 0, 6, 0; 0, 0, 6] := by decide

-- F15: Table 1: `Γ+` is not tangent to `a + b = 1`.
example (a : ℚ) : gam 1 1 a (1 - a) = 3 * (2 * a - 1) ^ 2 := by simp only [gam]; ring

-- F16: Lemma 2.1: `(1:1:1)` is a double point, not a triple point.
example : (through ((1, 1, 1) : V3)).length = 3 := by decide +kernel

-- F17: Lemma 2.1: no point lies on four cell lines.
example : ∃ x ∈ allPts, (through x).length = 4 := by decide +kernel

-- F18: Computation 4.1(2): `e = 4` at `(0:0:1)`, not 3.
example : eAt (0, 0, 1) = 3 := by decide +kernel

-- F19: Proposition 6.2: the corner line has rank 5, not 4.
example : spanCard (mask (cells.erase (1, 0)) :: (cellParity (1, 0)).map mask) = 2 ^ (4 + 1) := by decide +kernel

-- F20: Table 1: the row `α + β = √3E` with rank 5 instead of 6.
example : LineRow ((⟨0, -1⟩, ⟨1, 0⟩, ⟨1, 0⟩) : Z3 × Z3 × Z3) [(⟨0, 0⟩, ⟨1, 0⟩, ⟨-1, 0⟩), (⟨1, 0⟩, ⟨1, 0⟩, ⟨-1, 1⟩), (⟨2, 0⟩, ⟨1, 1⟩, ⟨-1, 1⟩), (⟨1, 0⟩, ⟨-1, 1⟩, ⟨1, 0⟩), (⟨1, 0⟩, ⟨1, 1⟩, ⟨-1, 0⟩), (⟨2, 0⟩, ⟨-1, 1⟩, ⟨1, 1⟩), (⟨1, 0⟩, ⟨-1, 0⟩, ⟨1, 1⟩)] [[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]] 7 5 := by unfold LineRow; decide +kernel

-- F21: Table 1: the genus over a corner line is 17, not 16.
example : genus 6 5 = 16 := by norm_num [genus]

-- F22: Table 1: a corner line has 4 components over it, not 8.
example : 2 ^ (7 - 5) = 8 := by norm_num

-- F23: Table 1, `Γ±`: the span of `1` and the parity vectors has dimension 4 (`r = 3`), not 3.
example : Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells :: gamParity.map mask))) = 2 + 1 := by rw [finrank_span_eq _ 3 (by decide +kernel) row_gamma.2.2.2.2.2]

-- F24: Lemma 5.2: without the line at infinity the centre line is not among the integral lines found.
example : (fifteenLines.dropLast.filter (par (vec (0, 0)))).length = 1 := by decide +kernel

-- F25: Computation 4.1(1) on `L_(0,1)` directly: the coefficient of `ds⁴` with the wrong sign.
example (f s df ds : ℚ) : NtX (f - 1) s 1 (df) ds 0 = f * (((f - 2)*(f - 1) ^ 2) * ds ^ 4 + (0) * df * ds ^ 3) + df ^ 2 * (3*df ^ 2*f ^ 2*s ^ 2 - 6*df ^ 2*f*s ^ 2 + 3*df ^ 2*s ^ 2 - 6*df*ds*f ^ 3*s + 18*df*ds*f ^ 2*s - 2*df*ds*f*s ^ 3 - 16*df*ds*f*s + 2*df*ds*s ^ 3 + 4*df*ds*s + 3*ds ^ 2*f ^ 4 - 12*ds ^ 2*f ^ 3 + 3*ds ^ 2*f ^ 2*s ^ 2 + 15*ds ^ 2*f ^ 2 - 6*ds ^ 2*f*s ^ 2 - 6*ds ^ 2*f + 3*ds ^ 2*s ^ 2) := by simp only [NtX, Nt]; ring

-- F26: Lemma 2.1: 26 (not 24) ordered pairs of distinct cells meet in a double point.
example : (cellPairs.filter (fun p => doublePts.any (fun x => par x (LeanRank.M3Finite.cross (vec p.1 : V3) (vec p.2))))).length = 26 := by decide +kernel

-- R1-R12: from the review REFK13 (unchanged).

-- R1: `Γ+` and `Γ-` exchanged: the tangent `A₋x` of `Γ-` at the point `(2:2:1)` of `Γ+` (Ñ = -163072, not 0).
example : Nt (2 : ℤ) 2 1 (-3 * 2) (4 * 2 + 2 * 1) (2 * 2 + 4 * 1) = 0 := by norm_num [Nt]

-- R2: transposed cell indices `(i, j) ↦ (j, i)` in the printed row of the corner line `L_(1,0)`.
example : cellParity (1, 0) = [[(0, -1), (0, 0)], [(-1, 1), (1, 1)], [(-1, 0)], [(1, 0)], [(-1, -1)], [(1, -1)]] := by decide +kernel

-- R3: rank of an edge line taken in `F₂^𝓘/⟨1⟩` (all nine cells) instead of `F₂^{𝓘∖{c}}/⟨1⟩`: 2^6 elements, not 2^5.
example : spanCard (mask cells :: (cellParity (1, 1)).map mask) = 2 ^ (4 + 1) := by decide +kernel

-- R4: `Γ+`'s tangency points with `Γ-`'s transversal cells (`β ↦ -β` applied to one half only): (1,1), (-1,-1) missed.
example : ∀ c ∈ cells, c ∈ gamTransversalM ∨ ∃ x ∈ tangPts, through x = [c] := by decide +kernel

-- R5: Computation 4.1(2) at `(0:1:1)`: the lowest part with the sign of `4uv du³ dv` changed.
example (t u v du dv : ℚ) : NtX (t * u) 1 (1 + t * v) du 0 dv = t ^ 2 * (u ^ 2 * dv ^ 4 + 4 * u * v * du ^ 3 * dv + 3 * u ^ 2 * du ^ 4) + t ^ 3 * (6 * du^4 * u^2 * v - 6 * du^3 * dv * u^3 - 6 * du^3 * dv * u * v^2 + 6 * du^2 * dv^2 * u^2 * v) + t ^ 4 * (3 * du^4 * u^2 * v^2 - 6 * du^3 * dv * u^3 * v - 2 * du^3 * dv * u * v^3 + 3 * du^2 * dv^2 * u^4 + 3 * du^2 * dv^2 * u^2 * v^2 - dv^4 * u^4) := by simp only [NtX, Nt]; ring

-- R6: the exponent of the centre form in the denominator taken as 1 (e = number of lines): ν = 4 fails on `E = 0`.
example : ∀ x ∈ triplePts, 4 * oAt x + 3 * 4 = 4 * (through x).length + 4 := by decide +kernel

-- R7: the ordering of `(E, α, β)`: the chart `α = 1` read as the chart `E = 1` in formula (1) = (2).
example (a b da db : ℚ) : NtX a 1 b da 0 db = Q a b da db := by simp only [NtX, Nt, Q]; ring

-- R8: Lemma 5.4's certificate with the coefficient 9 of the cubic replaced by 3.
example (l X Y : ℚ) : 2 * (l ^ 2 - 1) = (2 - 3 * (X + l * Y) * X) * (3 * X ^ 2 - 1) + (3 * (X + l * Y) * l * Y - 2 * l ^ 2) * (3 * Y ^ 2 - 1) + 3 * (X + l * Y) * (X ^ 3 - X - l * (Y ^ 3 - Y)) := by ring

-- R9: Lemma 5.2: the line `α + β = -√3E` counted as a cell line.
example : (cells.filter (fun c => par ((⟨0, 1⟩, ⟨1, 0⟩, ⟨1, 0⟩) : Z3 × Z3 × Z3) (vec c))).length = 1 := by decide +kernel

-- R10: Lemma 5.3 cleared of denominators with `κ = p(p² - u²)/(u² + 1)` (sign in the denominator).
example (a p u : ℚ) : ((3 * p ^ 2 - u ^ 2) * (u ^ 2 + 1) - p * (p ^ 2 - u ^ 2) * 0) + a * ((-2 * p * u) * (u ^ 2 + 1) - p * (p ^ 2 - u ^ 2) * (2 * u)) = -(2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2)) := by ring

-- R11: Proposition 5.5: `Γ+` with the inverse polarity `B₋` of `Γ-`.
example (c₀ c₁ c₂ : ℚ) : gam 1 (2 * c₀) (-2 * c₁ + c₂) (c₁ - 2 * c₂) = 12 * conK 1 c₀ c₁ c₂ := by simp only [conK, gam]; ring

-- R12: Table 1, row `α - β = √3E` (not in `table1_ranks`): the span of `1` and the `v_P` has dimension 7, not 6.
example : Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells :: [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map mask))) = 5 + 1 := by rw [finrank_span_eq _ 6 (by decide +kernel) (LineRow_span row_sqrt3_pm)]
