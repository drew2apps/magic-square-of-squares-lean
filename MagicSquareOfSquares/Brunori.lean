import MagicSquareOfSquares.Statement
import MagicSquareOfSquares.SevenSquares

/-!
# Brunori's three triangles with a common hypotenuse

Issue #8274 of `google-deepmind/formal-conjectures` (Davide Brunori) proposes the statement: no
three Pythagorean triangles with a common hypotenuse `c` have areas with `A₁ + A₂ = A₃` (the
triangles need not be distinct). `IsPythagoreanTriangle` and `BrunoriStatement` below are copied
from the issue; the areas appear doubled, as the products of the legs.

This file proves that Brunori's statement implies that there is no 3×3 magic square of distinct
positive squares, `not_openStatement_of_brunori : BrunoriStatement → ¬ OpenStatement`.

**The implication is one-way, and it is not a proof of anything open.** Brunori's statement is
itself open as far as this file is concerned; nothing here proves it or `¬ OpenStatement`. The
converse is not claimed: a magic square needs all four lines through its centre, and Brunori's
statement forbids a configuration of three triangles, so it is (if true) a stronger statement.

## The argument

The four lines through the centre `e²` of a 3×3 magic square are `e² ∓ α`, `e² ∓ β`,
`e² ∓ (α + β)`, `e² ∓ (α − β)` with `α = a² − e²` (main diagonal) and `β = c² − e²` (anti-diagonal);
the middle row and column are the last two. If `x² − d` and `x² + d` are both squares and `d ≠ 0`,
then `d = 2uv` with `u² + v² = x²` and `u, v ≠ 0` (`full_line_legs`, `SevenSquares.lean`), a
Pythagorean triangle with hypotenuse `|x|` and legs `|u|, |v|`, and `|d|` is twice the product of
its legs (`triangle_of_line`). If `α`, `β` have the same sign then `|α| + |β| = |α + β|`, and
otherwise `|α| + |β| = |α − β|`, so three of the four lines give three triangles with hypotenuse
`|e|` and `a₁b₁ + a₂b₂ = a₃b₃` (`brunori_three_lines`). Distinctness is used only for `a² ≠ e²` and
`c² ≠ e²`.

## Main results

* `triangle_of_line`: a line through a square centre with square ends is a Pythagorean triangle.
* `brunori_three_lines`: three such lines with deviations `|d₁| + |d₂| = |d₃|` contradict
  `BrunoriStatement`.
* `not_openStatement_of_brunori`: `BrunoriStatement → ¬ OpenStatement`.

Written by an AI model (Claude); not read by a person.
-/

namespace MagicSquareOfSquares

/-- A Pythagorean triangle with legs `a`, `b` and hypotenuse `c` (copied from formal-conjectures
issue #8274). -/
def IsPythagoreanTriangle (a b c : Nat) : Prop := 0 < a ∧ 0 < b ∧ a ^ 2 + b ^ 2 = c ^ 2

/-- Brunori's statement (formal-conjectures issue #8274): no three Pythagorean triangles with a
common hypotenuse `c` have (doubled) areas with `a₁ b₁ + a₂ b₂ = a₃ b₃`. Open as far as this
repository is concerned; it is a hypothesis below, never proved. -/
def BrunoriStatement : Prop :=
  ∀ (c a₁ b₁ a₂ b₂ a₃ b₃ : Nat), IsPythagoreanTriangle a₁ b₁ c → IsPythagoreanTriangle a₂ b₂ c →
    IsPythagoreanTriangle a₃ b₃ c → a₁ * b₁ + a₂ * b₂ ≠ a₃ * b₃

/-- A line `x² − d, x², x² + d` of three squares with `d ≠ 0` is a Pythagorean triangle with
hypotenuse `|x|` whose legs have product `|d| / 2`. -/
theorem triangle_of_line {x d p q : ℤ} (hd : d ≠ 0) (h1 : x ^ 2 - d = p ^ 2)
    (h2 : x ^ 2 + d = q ^ 2) :
    ∃ m n : ℕ, IsPythagoreanTriangle m n x.natAbs ∧ 2 * ((m : ℤ) * n) = |d| := by
  obtain ⟨u, v, -, -, huv, hduv⟩ := full_line_legs x d p q h1 h2
  have hu : u ≠ 0 := by
    rintro rfl
    apply hd
    rw [hduv]
    ring
  have hv : v ≠ 0 := by
    rintro rfl
    apply hd
    rw [hduv]
    ring
  refine ⟨u.natAbs, v.natAbs, ⟨Int.natAbs_pos.mpr hu, Int.natAbs_pos.mpr hv, ?_⟩, ?_⟩
  · zify
    simp only [sq_abs]
    exact huv
  · rw [hduv, Int.natCast_natAbs, Int.natCast_natAbs, abs_mul, abs_mul, abs_two]
    ring

/-- Three lines through a common square centre `x²`, each with square ends and nonzero deviation,
whose deviations satisfy `|d₁| + |d₂| = |d₃|`, contradict Brunori's statement. -/
theorem brunori_three_lines (H : BrunoriStatement) {x d₁ d₂ d₃ p₁ q₁ p₂ q₂ p₃ q₃ : ℤ}
    (hd₁ : d₁ ≠ 0) (hd₂ : d₂ ≠ 0) (hd₃ : d₃ ≠ 0)
    (h₁ : x ^ 2 - d₁ = p₁ ^ 2) (h₁' : x ^ 2 + d₁ = q₁ ^ 2)
    (h₂ : x ^ 2 - d₂ = p₂ ^ 2) (h₂' : x ^ 2 + d₂ = q₂ ^ 2)
    (h₃ : x ^ 2 - d₃ = p₃ ^ 2) (h₃' : x ^ 2 + d₃ = q₃ ^ 2)
    (hsum : |d₁| + |d₂| = |d₃|) : False := by
  obtain ⟨m₁, n₁, P₁, E₁⟩ := triangle_of_line hd₁ h₁ h₁'
  obtain ⟨m₂, n₂, P₂, E₂⟩ := triangle_of_line hd₂ h₂ h₂'
  obtain ⟨m₃, n₃, P₃, E₃⟩ := triangle_of_line hd₃ h₃ h₃'
  apply H x.natAbs m₁ n₁ m₂ n₂ m₃ n₃ P₁ P₂ P₃
  have key : ((m₁ * n₁ + m₂ * n₂ : ℕ) : ℤ) = ((m₃ * n₃ : ℕ) : ℤ) := by
    push_cast
    linarith
  exact_mod_cast key

/-- **Brunori's statement implies that there is no 3×3 magic square of distinct positive
squares.** One-way only, and not a proof of anything open: `BrunoriStatement` is a hypothesis.
Only three of the four lines through the centre are used (the two diagonals and one of the middle
row and column, depending on signs), and only two distinctness conditions (`a² ≠ e²`,
`c² ≠ e²`). -/
theorem not_openStatement_of_brunori (H : BrunoriStatement) : ¬ OpenStatement := by
  rw [openStatement_iff_exists_isMSS]
  rintro ⟨a, b, c, d, e, f, g, h, i, T, hM, hnd⟩
  have hT := hM.sum_eq
  obtain ⟨r1, r2, r3, c1, c2, c3, d1, d2⟩ := hM
  have hae : a ^ 2 ≠ e ^ 2 := by
    intro hh
    simp [hh] at hnd
  have hce : c ^ 2 ≠ e ^ 2 := by
    intro hh
    simp [hh] at hnd
  have hα : a ^ 2 - e ^ 2 ≠ 0 := sub_ne_zero.mpr hae
  have hβ : c ^ 2 - e ^ 2 ≠ 0 := sub_ne_zero.mpr hce
  -- the four lines through the centre
  have la : e ^ 2 - (a ^ 2 - e ^ 2) = i ^ 2 := by linarith
  have la' : e ^ 2 + (a ^ 2 - e ^ 2) = a ^ 2 := by ring
  have lc : e ^ 2 - (c ^ 2 - e ^ 2) = g ^ 2 := by linarith
  have lc' : e ^ 2 + (c ^ 2 - e ^ 2) = c ^ 2 := by ring
  have lp : e ^ 2 - ((a ^ 2 - e ^ 2) + (c ^ 2 - e ^ 2)) = b ^ 2 := by linarith
  have lp' : e ^ 2 + ((a ^ 2 - e ^ 2) + (c ^ 2 - e ^ 2)) = h ^ 2 := by linarith
  have lm : e ^ 2 - ((a ^ 2 - e ^ 2) - (c ^ 2 - e ^ 2)) = d ^ 2 := by linarith
  have lm' : e ^ 2 + ((a ^ 2 - e ^ 2) - (c ^ 2 - e ^ 2)) = f ^ 2 := by linarith
  rcases lt_or_gt_of_ne hα with ha | ha <;> rcases lt_or_gt_of_ne hβ with hc | hc
  · -- both negative: `|α| + |β| = |α + β|`
    have hs : (a ^ 2 - e ^ 2) + (c ^ 2 - e ^ 2) < 0 := by linarith
    refine brunori_three_lines H hα hβ (ne_of_lt hs) la la' lc lc' lp lp' ?_
    rw [abs_of_neg ha, abs_of_neg hc, abs_of_neg hs]
    ring
  · -- `α < 0 < β`: `|α| + |β| = |α − β|`
    have hs : (a ^ 2 - e ^ 2) - (c ^ 2 - e ^ 2) < 0 := by linarith
    refine brunori_three_lines H hα hβ (ne_of_lt hs) la la' lc lc' lm lm' ?_
    rw [abs_of_neg ha, abs_of_pos hc, abs_of_neg hs]
    ring
  · -- `β < 0 < α`
    have hs : 0 < (a ^ 2 - e ^ 2) - (c ^ 2 - e ^ 2) := by linarith
    refine brunori_three_lines H hα hβ (ne_of_gt hs) la la' lc lc' lm lm' ?_
    rw [abs_of_pos ha, abs_of_neg hc, abs_of_pos hs]
    ring
  · -- both positive
    have hs : 0 < (a ^ 2 - e ^ 2) + (c ^ 2 - e ^ 2) := by linarith
    refine brunori_three_lines H hα hβ (ne_of_gt hs) la la' lc lc' lp lp' ?_
    rw [abs_of_pos ha, abs_of_pos hc, abs_of_pos hs]

end MagicSquareOfSquares
