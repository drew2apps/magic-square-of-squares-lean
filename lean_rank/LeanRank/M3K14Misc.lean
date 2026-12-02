import LeanRank.M3Identities
import LeanRank.M3Finite

/-!
# Theorem M3-12, second Lean pass (K14): Lucas' form, Lemma 2.3, the conics `Γ±` parametrised

Written by an AI model (k14, run 20) on 2 December 2026 (UTC); not read by a person.

The paper, cited as [M3] with its own numbering: D. Carlson, "Rational curves on the surface of 3×3 magic squares of
squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source read is
`Carlson_rational_curves_magic_squares_v3.tex`, SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea`. Definitions `ell` (`ℓ_c = E + iα + jβ`) and `gam`
(`Γ_σ : 4(α² - σαβ + β²) = 3E²`) are K13's (`LeanRank.M3Identities`); `cells`, `corners`, `edges` are
`LeanRank.M3Finite`'s.

**What this file checks.**

* K14-A, [M3] §1.1 ("Every 3×3 magic square … can be written in Lucas' form"), over every commutative ring: a square
  `m : Fin 3 → Fin 3 → R` whose three rows, three columns and two diagonals have one sum is Lucas' square with
  `E = m₁₁`, `α = m₀₀ - m₁₁`, `β = m₀₂ - m₁₁` (`isMagic_iff`; the sum is `3E`), and every Lucas square is magic
  (`lucas_isMagic`); the entry at position `(r, c)` is `ℓ_(lucasCell r c)` (`lucas_eq_ell`), `lucasCell` is a bijection
  from the nine positions onto the nine cells (`lucasCell_bij`), with the corner cells `(±1,0), (0,±1)` exactly at the
  corners of the square, the edge cells `(±1,±1)` at the midpoints of its sides and `(0,0)` at the centre
  (`lucas_positions`), as [M3] §1.1 says.
* K14-I, [M3] Lemma 2.3, at the level of points, over every commutative ring without zero divisors: on `α = 0`,
  `ℓ_(i,j) = E + jβ` (`ell_on_alpha0`, and `ell_on_beta0` on `β = 0`); if `z_c² = ℓ_c(E, 0, β)` for the nine cells,
  then `z_(i,j) = ±z_(0,j)`, `E = z_(0,0)²`, `E ± β = z_(0,±1)²` and `z_(0,-1)² + z_(0,1)² = 2z_(0,0)²`
  (`lemma23_points`); conversely every choice of signs `ε` and of `y` with `y_{-1}² + y_1² = 2y_0²` gives such a point
  with `z_(i,j) = ε_(i,j) y_j` (`lemma23_conics`); six cells have `i ≠ 0` (`lemma23_signs`: `2⁶ = 64` sign choices).
* K14-J (first part), [M3] §2.2: the six linear relations among the nine forms (`six_relations`), and the set cut out
  by the six quadrics is exactly the set of `z` with `z_c² = ℓ_c(x)` for some `x`, which is then unique
  (`six_quadrics_iff`), over every commutative ring.
* K14-E, [M3] Proposition 6.2 / Table 1, row `Γ±`: rational parametrisations `φ±` of `Γ±` over `ℤ`, through
  `(2 : 2 : ±1)` (`gamP_on`, `gamM_on`), birational (`gamP_inv`, `gamP_back`: `ψ(φ(s, t)) = -6s·(s, t)` and
  `φ(ψ(x)) = 12(E - α)·x + Γ±(x)·(2, 2, ±1)` for `ψ(x) = (2α - 2E, 2β ∓ E)`), and the nine cell forms pulled back
  along `φ±` (`gamP_pullbacks`, `gamM_pullbacks`): six are constants times squares of linear forms, three are binary
  quadratic forms whose discriminants `24, -12, 24` are non-zero (`gamP_disc`, `gamM_disc`, by completing the square).

**What it does not check.** In Lemma 2.3: that the 64 sets `C_ε` are conics (irreducible, smooth) and distinct, and
the identification with points of `V ⊂ ℙ⁸` (projective scaling). For `Γ±`: that the order of `φ±^*ℓ_c` at a point of
`ℙ¹` is the multiplicity of the corresponding linear factor (one line of [M3]'s argument), and that a binary quadratic
with non-zero discriminant has two distinct simple roots over an algebraically closed field of characteristic 0.
-/

namespace LeanRank.M3K14

open LeanRank.M3Identities

/-! ## K14-A: Lucas' form -/

section Lucas

variable {R : Type*} [CommRing R]

/-- A 3×3 square is magic: its three rows, its three columns and its two diagonals have one sum `S`. -/
def IsMagic (m : Fin 3 → Fin 3 → R) : Prop :=
  ∃ S, m 0 0 + m 0 1 + m 0 2 = S ∧ m 1 0 + m 1 1 + m 1 2 = S ∧ m 2 0 + m 2 1 + m 2 2 = S ∧
    m 0 0 + m 1 0 + m 2 0 = S ∧ m 0 1 + m 1 1 + m 2 1 = S ∧ m 0 2 + m 1 2 + m 2 2 = S ∧
    m 0 0 + m 1 1 + m 2 2 = S ∧ m 0 2 + m 1 1 + m 2 0 = S

/-- Lucas' form, as displayed in [M3] §1.1. -/
def lucas (E α β : R) : Fin 3 → Fin 3 → R :=
  ![![E + α, E - α - β, E + β], ![E - α + β, E, E + α - β], ![E - β, E + α + β, E - α]]

/-- The cell of each position: entry `(r, c)` of `lucas E α β` is `ℓ_(lucasCell r c)` (`lucas_eq_ell`). -/
def lucasCell : Fin 3 → Fin 3 → ℤ × ℤ :=
  ![![(1, 0), (-1, -1), (0, 1)], ![(-1, 1), (0, 0), (1, -1)], ![(0, -1), (1, 1), (-1, 0)]]

/-- [M3] §1.1: Lucas' square is magic, with sum `3E`. -/
theorem lucas_isMagic (E α β : R) : IsMagic (lucas E α β) := by
  refine ⟨3 * E, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp [lucas] <;> ring

/-- [M3] §1.1, "Every 3×3 magic square (rows, columns and both diagonals with one sum) can be written in Lucas'
form", over every commutative ring: a square is magic iff it is Lucas' square with `E = m₁₁`, `α = m₀₀ - m₁₁`,
`β = m₀₂ - m₁₁`. Certificate: the sum is `S = 3m₁₁` (rows 1 and 3 minus the middle column and the two diagonals), and
each entry is a fixed integer combination of the eight line sums. -/
theorem isMagic_iff (m : Fin 3 → Fin 3 → R) :
    IsMagic m ↔ m = lucas (m 1 1) (m 0 0 - m 1 1) (m 0 2 - m 1 1) := by
  constructor
  · rintro ⟨S, r0, r1, r2, c0, c1, c2, d1, d2⟩
    have e01 : m 0 1 = m 1 1 - (m 0 0 - m 1 1) - (m 0 2 - m 1 1) := by
      linear_combination 2 * r0 + r2 - c1 - d1 - d2
    have e10 : m 1 0 = m 1 1 - (m 0 0 - m 1 1) + (m 0 2 - m 1 1) := by linear_combination c0 - d2
    have e12 : m 1 2 = m 1 1 + (m 0 0 - m 1 1) - (m 0 2 - m 1 1) := by
      linear_combination r0 + r1 + r2 - c0 - c1 - d1
    have e20 : m 2 0 = m 1 1 - (m 0 2 - m 1 1) := by linear_combination r0 + r2 - c1 - d1
    have e21 : m 2 1 = m 1 1 + (m 0 0 - m 1 1) + (m 0 2 - m 1 1) := by linear_combination -r0 + c1
    have e22 : m 2 2 = m 1 1 - (m 0 0 - m 1 1) := by linear_combination r0 + r2 - c1 - d2
    funext i j
    fin_cases i <;> fin_cases j <;> simp [lucas, e01, e10, e12, e20, e21, e22]
  · intro h
    rw [h]
    exact lucas_isMagic _ _ _

/-- [M3] §1.1: "the nine entries are the nine linear forms `ℓ_c = E + iα + jβ`": entry `(r, c)` of Lucas' square is
`ℓ_(lucasCell r c)`. -/
theorem lucas_eq_ell (E α β : R) (r c : Fin 3) : lucas E α β r c = ell (lucasCell r c) E α β := by
  fin_cases r <;> fin_cases c <;> simp [lucas, lucasCell, ell] <;> ring

/-- `lucasCell` is a bijection from the nine positions onto the nine cells of `M3Finite.cells`. -/
theorem lucasCell_bij :
    (∀ r c : Fin 3, lucasCell r c ∈ M3Finite.cells) ∧
    (∀ r c r' c' : Fin 3, lucasCell r c = lucasCell r' c' → r = r' ∧ c = c') ∧
    (∀ x ∈ M3Finite.cells, ∃ r c : Fin 3, lucasCell r c = x) := by
  decide +kernel

/-- [M3] §1.1: "The forms with `(i,j) = (±1,0)` or `(0,±1)` occur at the corners of the displayed square, those with
`(i,j) = (±1,±1)` at the midpoints of its sides, and `(0,0)` is the centre." -/
theorem lucas_positions :
    (∀ r c : Fin 3, lucasCell r c ∈ M3Finite.corners ↔ (r ≠ 1 ∧ c ≠ 1)) ∧
    (∀ r c : Fin 3, lucasCell r c ∈ M3Finite.edges ↔ ((r = 1 ∧ c ≠ 1) ∨ (r ≠ 1 ∧ c = 1))) ∧
    (∀ r c : Fin 3, lucasCell r c = (0, 0) ↔ (r = 1 ∧ c = 1)) := by
  decide +kernel

end Lucas

/-! ## K14-I: Lemma 2.3 -/

section Lemma23

variable {R : Type*} [CommRing R]

/-- [M3], proof of Lemma 2.3: on `α = 0`, `ℓ_(i,j) = E + jβ` does not depend on `i`. -/
theorem ell_on_alpha0 (i j : ℤ) (E β : R) : ell (i, j) E 0 β = E + (j : R) * β := by
  simp only [ell]
  ring

/-- The same on `β = 0`: `ℓ_(i,j) = E + iα`. -/
theorem ell_on_beta0 (i j : ℤ) (E α : R) : ell (i, j) E α 0 = E + (i : R) * α := by
  simp only [ell]
  ring

/-- [M3], Lemma 2.3, the points over `α = 0` (over a commutative ring without zero divisors): if `z_c² = ℓ_c(E, 0, β)`
for the nine cells `c = (i, j)`, then `z_(i,j) = ±z_(0,j)`, `E = z_(0,0)²`, `E + β = z_(0,1)²`, `E - β = z_(0,-1)²`,
and `y_j = z_(0,j)` satisfy `y_{-1}² + y_1² = 2y_0²`. -/
theorem lemma23_points {K : Type*} [CommRing K] [IsDomain K] (E β : K) (z : ℤ × ℤ → K)
    (hz : ∀ c ∈ M3Finite.cells, z c ^ 2 = ell c E 0 β) :
    (∀ c ∈ M3Finite.cells, z c = z (0, c.2) ∨ z c = -z (0, c.2)) ∧
    E = z (0, 0) ^ 2 ∧ E + β = z (0, 1) ^ 2 ∧ E - β = z (0, -1) ^ 2 ∧
    z (0, -1) ^ 2 + z (0, 1) ^ 2 = 2 * z (0, 0) ^ 2 := by
  have hmem : ∀ c ∈ M3Finite.cells, ((0 : ℤ), c.2) ∈ M3Finite.cells := by decide +kernel
  have h00 := hz (0, 0) (by decide +kernel)
  have h01 := hz (0, 1) (by decide +kernel)
  have h0m := hz (0, -1) (by decide +kernel)
  simp only [ell, Int.cast_zero, Int.cast_one, Int.cast_neg] at h00 h01 h0m
  refine ⟨fun c hc => ?_, by linear_combination -h00, by linear_combination -h01, by linear_combination -h0m,
    by linear_combination h0m + h01 - 2 * h00⟩
  have h1 := hz c hc
  have h2 := hz (0, c.2) (hmem c hc)
  have e : ell c E 0 β = ell (0, c.2) E 0 β := by
    simp only [ell, Int.cast_zero]
    ring
  rw [e] at h1
  exact sq_eq_sq_iff_eq_or_eq_neg.1 (h1.trans h2.symm)

/-- [M3], Lemma 2.3, conversely: for signs `ε_c` (`ε_c² = 1`) and `y` with `y_{-1}² + y_1² = 2y_0²`, the point
`z_(i,j) = ε_(i,j) y_j` satisfies `z_c² = ℓ_c(E, 0, β)` with `E = y_0²`, `β = y_1² - y_0²`. -/
theorem lemma23_conics {K : Type*} [CommRing K] (ε : ℤ × ℤ → K) (y : ℤ → K)
    (hε : ∀ c ∈ M3Finite.cells, ε c ^ 2 = 1) (hy : y (-1) ^ 2 + y 1 ^ 2 = 2 * y 0 ^ 2) :
    ∀ c ∈ M3Finite.cells, (ε c * y c.2) ^ 2 = ell c (y 0 ^ 2) 0 (y 1 ^ 2 - y 0 ^ 2) := by
  intro c hc
  have h1 := hε c hc
  simp only [M3Finite.cells, List.mem_cons, List.mem_nil_iff, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp only [ell, Int.cast_zero, Int.cast_one, Int.cast_neg] <;>
    first
      | linear_combination y 0 ^ 2 * h1
      | linear_combination y 1 ^ 2 * h1
      | linear_combination y (-1) ^ 2 * h1 + hy

/-- [M3], Lemma 2.3: the signs `ε_(i,j)` are free on the six cells with `i ≠ 0` (`ε_(0,j) = 1`): `2⁶ = 64` choices. -/
theorem lemma23_signs : (M3Finite.cells.filter (fun c => c.1 ≠ 0)).length = 6 ∧ 2 ^ 6 = 64 := by
  decide +kernel

end Lemma23

/-! ## K14-J (first part): the six relations and the six quadrics of §2.2 -/

section Quadrics

variable {R : Type*} [CommRing R]

/-- [M3] §2.2, "the nine forms span the three-dimensional space of linear forms, so they satisfy six independent
linear relations": `ℓ_(0,0) = E`, `ℓ_(1,0) - ℓ_(0,0) = α`, `ℓ_(0,1) - ℓ_(0,0) = β` (so `ℓ_(0,0), ℓ_(1,0), ℓ_(0,1)` are a
basis), and every cell form is `ℓ_(i,j) = (1 - i - j) ℓ_(0,0) + i ℓ_(1,0) + j ℓ_(0,1)`; for the six other cells these
are six relations, independent (each involves its own `ℓ_c` with coefficient 1), and they span all relations
(`9 - 3 = 6`). -/
theorem six_relations (c : ℤ × ℤ) (E α β : R) :
    (ell (0, 0) E α β = E ∧ ell (1, 0) E α β - ell (0, 0) E α β = α ∧ ell (0, 1) E α β - ell (0, 0) E α β = β) ∧
    ell c E α β = (1 - (c.1 : R) - (c.2 : R)) * ell (0, 0) E α β + (c.1 : R) * ell (1, 0) E α β
      + (c.2 : R) * ell (0, 1) E α β := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_⟩ <;> simp only [ell, Int.cast_zero, Int.cast_one] <;> ring

/-- [M3] §2.2, "applied to the `z_c²` they give the six quadrics defining `V`", at the level of points, over every
commutative ring: `z` satisfies `z_c² = ℓ_c(E, α, β)` for the nine cells and some `(E, α, β)` iff it satisfies the
six quadrics `z_(i,j)² = (1 - i - j) z_(0,0)² + i z_(1,0)² + j z_(0,1)²` (trivial for the three cells
`(0,0), (1,0), (0,1)`); and then `(E, α, β) = (z_(0,0)², z_(1,0)² - z_(0,0)², z_(0,1)² - z_(0,0)²)`. -/
theorem six_quadrics_iff (z : ℤ × ℤ → R) :
    ((∃ E α β : R, ∀ c ∈ M3Finite.cells, z c ^ 2 = ell c E α β) ↔
      ∀ c ∈ M3Finite.cells, z c ^ 2 = (1 - (c.1 : R) - (c.2 : R)) * z (0, 0) ^ 2 + (c.1 : R) * z (1, 0) ^ 2
        + (c.2 : R) * z (0, 1) ^ 2) ∧
    ∀ E α β : R, (∀ c ∈ M3Finite.cells, z c ^ 2 = ell c E α β) →
      E = z (0, 0) ^ 2 ∧ α = z (1, 0) ^ 2 - z (0, 0) ^ 2 ∧ β = z (0, 1) ^ 2 - z (0, 0) ^ 2 := by
  have h00 : ((0 : ℤ), (0 : ℤ)) ∈ M3Finite.cells := by decide +kernel
  have h10 : ((1 : ℤ), (0 : ℤ)) ∈ M3Finite.cells := by decide +kernel
  have h01 : ((0 : ℤ), (1 : ℤ)) ∈ M3Finite.cells := by decide +kernel
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rintro ⟨E, α, β, h⟩ c hc
    rw [h c hc, h (0, 0) h00, h (1, 0) h10, h (0, 1) h01]
    exact (six_relations c E α β).2
  · intro h
    refine ⟨z (0, 0) ^ 2, z (1, 0) ^ 2 - z (0, 0) ^ 2, z (0, 1) ^ 2 - z (0, 0) ^ 2, fun c hc => ?_⟩
    rw [h c hc]
    simp only [ell]
    ring
  · intro E α β h
    have e0 := h (0, 0) h00
    have e1 := h (1, 0) h10
    have e2 := h (0, 1) h01
    obtain ⟨⟨f0, f1, f2⟩, -⟩ := six_relations (0, 0) E α β
    refine ⟨?_, ?_, ?_⟩
    · rw [e0, f0]
    · rw [e1, e0, f1]
    · rw [e2, e0, f2]

end Quadrics

/-! ## K14-E: `Γ±` parametrised over `ℤ` -/

section Gamma

variable {R : Type*} [CommRing R]

/-- A parametrisation of `Γ+ : 4(α² - αβ + β²) = 3E²` through `(2 : 2 : 1)` (`(s : t) = (0 : 1)`), from the lines
through `(2 : 2 : 1)`. -/
def gamP_phi (s t : R) : R × R × R :=
  (2 * s ^ 2 - 2 * s * t + 2 * t ^ 2, -s ^ 2 - 2 * s * t + 2 * t ^ 2, s ^ 2 - 4 * s * t + t ^ 2)

/-- The same for `Γ- : 4(α² + αβ + β²) = 3E²`, through `(2 : 2 : -1)`. -/
def gamM_phi (s t : R) : R × R × R :=
  (2 * s ^ 2 + 2 * s * t + 2 * t ^ 2, -s ^ 2 + 2 * s * t + 2 * t ^ 2, -s ^ 2 - 4 * s * t - t ^ 2)

theorem gamP_on (s t : R) : gam 1 (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 0 := by
  simp only [gam, gamP_phi]
  ring

theorem gamM_on (s t : R) : gam (-1) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = 0 := by
  simp only [gam, gamM_phi]
  ring

/-- `φ+` is birational, with inverse `ψ(E, α, β) = (2α - 2E, 2β - E)` (projection from `(2 : 2 : 1)`):
`ψ(φ+(s, t)) = -6s·(s, t)`. -/
theorem gamP_inv (s t : R) :
    2 * (gamP_phi s t).2.1 - 2 * (gamP_phi s t).1 = -6 * s * s ∧
    2 * (gamP_phi s t).2.2 - (gamP_phi s t).1 = -6 * s * t := by
  simp only [gamP_phi]
  constructor <;> ring

/-- `φ+(ψ(x)) = 12(E - α)·x + Γ+(x)·(2, 2, 1)`: on `Γ+`, `φ+ ∘ ψ` is the identity of `ℙ²` away from `E = α` (which meets
`Γ+` only at `(2 : 2 : 1)`). -/
theorem gamP_back (E α β : R) :
    (gamP_phi (2 * α - 2 * E) (2 * β - E)).1 = 12 * (E - α) * E + 2 * gam 1 E α β ∧
    (gamP_phi (2 * α - 2 * E) (2 * β - E)).2.1 = 12 * (E - α) * α + 2 * gam 1 E α β ∧
    (gamP_phi (2 * α - 2 * E) (2 * β - E)).2.2 = 12 * (E - α) * β + 1 * gam 1 E α β := by
  simp only [gamP_phi, gam]
  refine ⟨?_, ?_, ?_⟩ <;> ring

theorem gamM_inv (s t : R) :
    2 * (gamM_phi s t).2.1 - 2 * (gamM_phi s t).1 = -6 * s * s ∧
    2 * (gamM_phi s t).2.2 + (gamM_phi s t).1 = -6 * s * t := by
  simp only [gamM_phi]
  constructor <;> ring

theorem gamM_back (E α β : R) :
    (gamM_phi (2 * α - 2 * E) (2 * β + E)).1 = 12 * (E - α) * E + 2 * gam (-1) E α β ∧
    (gamM_phi (2 * α - 2 * E) (2 * β + E)).2.1 = 12 * (E - α) * α + 2 * gam (-1) E α β ∧
    (gamM_phi (2 * α - 2 * E) (2 * β + E)).2.2 = 12 * (E - α) * β - 1 * gam (-1) E α β := by
  simp only [gamM_phi, gam]
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- [M3], Proposition 6.2, row `Γ+`: the nine cell forms pulled back along `φ+`. Six are constants times squares
(cells `(-1,0)`, `(-1,1)`, `(0,-1)`, `(0,1)`, `(1,-1)`, `(1,0)`: `Γ+` is tangent to these six lines), three are
quadratics with two simple roots (cells `(-1,-1)`, `(0,0)`, `(1,1)`; `gamP_disc`). -/
theorem gamP_pullbacks (s t : R) :
    ell (-1, -1) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 2 * s ^ 2 + 4 * s * t - t ^ 2 ∧
    ell (-1, 0) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 3 * s ^ 2 ∧
    ell (-1, 1) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = (2 * s - t) ^ 2 ∧
    ell (0, -1) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = (s + t) ^ 2 ∧
    ell (0, 0) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 2 * (s ^ 2 - s * t + t ^ 2) ∧
    ell (0, 1) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 3 * (s - t) ^ 2 ∧
    ell (1, -1) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 3 * t ^ 2 ∧
    ell (1, 0) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = (s - 2 * t) ^ 2 ∧
    ell (1, 1) (gamP_phi s t).1 (gamP_phi s t).2.1 (gamP_phi s t).2.2 = 2 * s ^ 2 - 8 * s * t + 5 * t ^ 2 := by
  simp only [ell, gamP_phi, Int.cast_zero, Int.cast_one, Int.cast_neg]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- The same along `φ-`: squares on the cells `(-1,-1)`, `(-1,0)`, `(0,-1)`, `(0,1)`, `(1,0)`, `(1,1)`, quadratics on
`(-1,1)`, `(0,0)`, `(1,-1)`. -/
theorem gamM_pullbacks (s t : R) :
    ell (-1, -1) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = (2 * s + t) ^ 2 ∧
    ell (-1, 0) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = 3 * s ^ 2 ∧
    ell (-1, 1) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = 2 * s ^ 2 - 4 * s * t - t ^ 2 ∧
    ell (0, -1) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = 3 * (s + t) ^ 2 ∧
    ell (0, 0) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = 2 * (s ^ 2 + s * t + t ^ 2) ∧
    ell (0, 1) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = (s - t) ^ 2 ∧
    ell (1, -1) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = 2 * s ^ 2 + 8 * s * t + 5 * t ^ 2 ∧
    ell (1, 0) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = (s + 2 * t) ^ 2 ∧
    ell (1, 1) (gamM_phi s t).1 (gamM_phi s t).2.1 (gamM_phi s t).2.2 = 3 * t ^ 2 := by
  simp only [ell, gamM_phi, Int.cast_zero, Int.cast_one, Int.cast_neg]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- The three quadratics of `gamP_pullbacks`, completed to squares: `4A·q = (2As + Bt)² - Δt²` with discriminants
`Δ = 24, -12, 24`, non-zero; so each has two distinct simple roots on `ℙ¹` (char 0, `k` algebraically closed). -/
theorem gamP_disc (s t : R) :
    4 * 2 * (2 * s ^ 2 + 4 * s * t - t ^ 2) = (4 * s + 4 * t) ^ 2 - 24 * t ^ 2 ∧
    4 * 2 * (2 * (s ^ 2 - s * t + t ^ 2)) = (4 * s - 2 * t) ^ 2 - (-12) * t ^ 2 ∧
    4 * 2 * (2 * s ^ 2 - 8 * s * t + 5 * t ^ 2) = (4 * s - 8 * t) ^ 2 - 24 * t ^ 2 ∧
    (24 : ℤ) ≠ 0 ∧ (-12 : ℤ) ≠ 0 := by
  refine ⟨by ring, by ring, by ring, by norm_num, by norm_num⟩

theorem gamM_disc (s t : R) :
    4 * 2 * (2 * s ^ 2 - 4 * s * t - t ^ 2) = (4 * s - 4 * t) ^ 2 - 24 * t ^ 2 ∧
    4 * 2 * (2 * (s ^ 2 + s * t + t ^ 2)) = (4 * s + 2 * t) ^ 2 - (-12) * t ^ 2 ∧
    4 * 2 * (2 * s ^ 2 + 8 * s * t + 5 * t ^ 2) = (4 * s + 8 * t) ^ 2 - 24 * t ^ 2 := by
  refine ⟨by ring, by ring, by ring⟩

end Gamma

end LeanRank.M3K14

#print axioms LeanRank.M3K14.lucas_isMagic
#print axioms LeanRank.M3K14.isMagic_iff
#print axioms LeanRank.M3K14.lucas_eq_ell
#print axioms LeanRank.M3K14.lucasCell_bij
#print axioms LeanRank.M3K14.lucas_positions
#print axioms LeanRank.M3K14.ell_on_alpha0
#print axioms LeanRank.M3K14.ell_on_beta0
#print axioms LeanRank.M3K14.lemma23_points
#print axioms LeanRank.M3K14.lemma23_conics
#print axioms LeanRank.M3K14.lemma23_signs
#print axioms LeanRank.M3K14.six_relations
#print axioms LeanRank.M3K14.six_quadrics_iff
#print axioms LeanRank.M3K14.gamP_on
#print axioms LeanRank.M3K14.gamM_on
#print axioms LeanRank.M3K14.gamP_inv
#print axioms LeanRank.M3K14.gamP_back
#print axioms LeanRank.M3K14.gamM_inv
#print axioms LeanRank.M3K14.gamM_back
#print axioms LeanRank.M3K14.gamP_pullbacks
#print axioms LeanRank.M3K14.gamM_pullbacks
#print axioms LeanRank.M3K14.gamP_disc
#print axioms LeanRank.M3K14.gamM_disc
