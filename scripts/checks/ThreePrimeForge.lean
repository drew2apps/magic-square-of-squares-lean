import MagicSquareOfSquares.ThreePrimeRelations

/-!
# Forged claims about `ThreePrimeRelations.lean`: the examples 1–5 and 7–9 below must be REFUSED

Written by an AI model (Claude), not read by a person. Not part of the library
(not imported by `MagicSquareOfSquares.lean`). Run from the repository root:
`lake env lean scripts/checks/ThreePrimeForge.lean` must exit non-zero and report exactly one error in each of the examples
1–5 and 7–9, at lines 36 43 49 58 66 76 83 87, and none in the examples 6 and 10.

1 Lemma R, one column (`col_twoI`), with the sign `−ε` dropped, at `ε = −1` (row 0), on the explicit primes `2 + i`,
  `3 + 2i`, `4 + i` (the kernel evaluates both sides and they differ; the honest version is an `example` in the library file)
2 the half relation with `3` in place of `2` (integer form; refused because `linarith` fails, not shown false on data: see 9)
3 Lemma R(a) with `π⁵` in place of `π⁴` (refused by a type mismatch: the proved statement is not the stronger one; no data
  show the stronger one false)
4 Lemma R(b) with `π³` in place of `π²` (the same)
5 the mod-8 step with the conclusion `p ≡ 1 (mod 8)` only (false: `p = 7`, `e = 0`, `a = 1`, `b = 9`)
6 the honest half relation (must be accepted)
7 as 1 at `ε = +1` (row 2): false on the same data
8 the half relation `p² ∣ n₄ − 2n₁` with the zero of the row in column `n₂` instead of `n₃`: false on the degenerate matrix
  `Kdeg` (columns `(v, 0, v, v)`, for which E1 and E2 hold), row 0, `p = 5`: the remainder is 24
9 as 2 on `Kdeg`: false on data (`−207552 ≠ −103776`)
10 E1 and E2 hold for `Kdeg`, and its row 0 has its zero in column `n₂` (must be accepted)

Examples 7 to 10 were added on 24 December 2026 UTC after a separate AI review (`reviews/review_revlean.md`).
-/

namespace MagicSquareOfSquares.ThreePrimes.Forge

open MagicSquareOfSquares.ThreePrimes

-- 1
example : ((step πex Kex 0 : ℤ) : GaussianInt) * twoI =
    ((Kex 0 0 : ℤ) : GaussianInt) *
      (star (πex 0) ^ 4 * Vr πex Kex 0 0 - πex 0 ^ 4 * star (Vr πex Kex 0 0)) := by
  decide +kernel

-- 2
example {π : Fin 3 → GaussianInt} {K : Pat} (h1 : E1 π K) (h2 : E2 π K) :
    step π K 3 - 3 * step π K 0 = -step π K 2 := by
  unfold E1 at h1
  unfold E2 at h2
  linarith

-- 3
example {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π * star π) {Φ : GaussianInt}
    (h : star π ^ 4 * Φ = π ^ 4 * star Φ) : ∃ t : ℤ, Φ = (t : GaussianInt) * π ^ 5 :=
  phi_eq_int_mul hπ hna hp h

-- 4
example {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} (hπ : Prime (π j))
    (hna : ¬Associated (π j) (star (π j))) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) {a b c : Fin 4} {la lb lc : ℤ}
    (ha : K j a = 1 ∨ K j a = -1) (hb : K j b = 1 ∨ K j b = -1) (hc : K j c = 0)
    (hE : la * step π K a + lb * step π K b + lc * step π K c = 0) :
    π j ^ 3 ∣ phi2 π K j a b la lb :=
  lemmaR_b hπ hna hp ha hb hc hE

-- 5
example {p : ℕ} [Fact p.Prime] (hp2 : p ≠ 2) {e a b : ℤ} (hpe : (p : ℤ) ∣ e)
    (ha : IsSquare (e ^ 2 + a)) (hb : IsSquare (e ^ 2 + b)) (hpa : ¬(p : ℤ) ∣ a)
    (hab : (p : ℤ) ∣ b - 2 * a) : p % 8 = 1 := by
  rcases two_sq_of_steps hp2 hpe ha hb hpa hab with h | h
  · exact h
  · omega

-- 6
example {π : Fin 3 → GaussianInt} {K : Pat} (h1 : E1 π K) (h2 : E2 π K) :
    step π K 3 - 2 * step π K 0 = -step π K 2 := (half_int h1 h2).1

-- 7
example : ((step πex Kex 0 : ℤ) : GaussianInt) * twoI =
    ((Kex 2 0 : ℤ) : GaussianInt) *
      (star (πex 2) ^ 4 * Vr πex Kex 2 0 - πex 2 ^ 4 * star (Vr πex Kex 2 0)) := by
  decide +kernel

/-- A degenerate pattern matrix: columns `(v, 0, v, v)` with `v = (−1, −1, 1)`. -/
def Kdeg : Pat := ![![-1, 0, -1, -1], ![-1, 0, -1, -1], ![1, 0, 1, 1]]

-- 8
example : (step πex Kdeg 3 - 2 * step πex Kdeg 0) % 25 = 0 := by
  decide +kernel

-- 9
example : step πex Kdeg 3 - 3 * step πex Kdeg 0 = -step πex Kdeg 2 := by
  decide +kernel

-- 10
example : E1 πex Kdeg ∧ E2 πex Kdeg ∧ Kdeg 0 1 = 0 := by
  unfold E1 E2
  decide +kernel

end MagicSquareOfSquares.ThreePrimes.Forge
