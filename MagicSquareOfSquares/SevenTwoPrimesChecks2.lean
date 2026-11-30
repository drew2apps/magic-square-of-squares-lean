import MagicSquareOfSquares.SevenTwoPrimesP3Q
import MagicSquareOfSquares.SevenTwoPrimesChecks

/-!
# Controls and forged variants for `SevenTwoPrimesBox.lean` and `SevenTwoPrimesP3Q.lean`

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

* **Non-vacuity.** `control_425_box`: the centre root `425 = 5²·17` satisfies the prime hypotheses of
  `seven_p2q2` (`5³ ∤ 425`, `17³ ∤ 425`) and of `seven_p3q` (`5⁴ ∤ 425`, `17² ∤ 425`) and has two full
  lines (`control_425`); `not_two_lines_box` and `not_two_lines_p3q`: the variants of `seven_p2q2`
  and `seven_p3q` with the third line dropped are false.
* **The Bézout certificate of `hg31_core`.** `bezout_31` (both signs `e = ±1`) is the identity used;
  `not_bezout_31_wrong` shows that the variant with `2 Y¹¹` on the right is false (`X = Y = 1`), and
  `fail_if_success` records that `ring` does not prove it.
* `seven_p3q` is not accepted as a proof of `SevenTwoPrimeBounded 4 1`, nor `seven_p2q2` of
  `SevenTwoPrimeBounded 3 2`.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

/-- **Control.** `425 = 5²·17` meets the prime hypotheses of `seven_p2q2` and `seven_p3q`. -/
theorem control_425_box : ¬(5 : ℤ) ^ (2 + 1) ∣ 425 ∧ ¬(17 : ℤ) ^ (2 + 1) ∣ 425 ∧
    ¬(5 : ℤ) ^ (3 + 1) ∣ 425 ∧ ¬(17 : ℤ) ^ (1 + 1) ∣ 425 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- The variant of `SevenTwoPrimeBounded k₀ l₀` with only two lines through the centre. -/
def TwoLinesBounded (k₀ l₀ : ℕ) : Prop :=
  ∀ c x y : ℤ, (∃ P Q : ℤ, c ^ 2 - x = P ^ 2 ∧ c ^ 2 + x = Q ^ 2) →
    (∃ P Q : ℤ, c ^ 2 - y = P ^ 2 ∧ c ^ 2 + y = Q ^ 2) → x ≠ 0 → y ≠ 0 → x ≠ y → x ≠ -y →
    ∀ p q : ℕ, p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → p ≠ q →
    (∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ c → r = p ∨ r = q) →
    ¬(p : ℤ) ^ (k₀ + 1) ∣ c → ¬(q : ℤ) ^ (l₀ + 1) ∣ c → False

theorem two_lines_refuted {k₀ l₀ : ℕ} (h5 : ¬(5 : ℤ) ^ (k₀ + 1) ∣ 425)
    (h17 : ¬(17 : ℤ) ^ (l₀ + 1) ∣ 425) : ¬TwoLinesBounded k₀ l₀ := by
  intro H
  obtain ⟨-, -, -, -, hr, -, -, p5, p17, m5, m17⟩ := control_425
  exact H 425 97104 138600 ⟨289, 527, by norm_num, by norm_num⟩
    ⟨205, 565, by norm_num, by norm_num⟩ (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    5 17 p5 p17 m5 m17 (by norm_num) hr (by exact_mod_cast h5) (by exact_mod_cast h17)

/-- **Forged variant refuted:** `seven_p2q2` without the third line is false. -/
theorem not_two_lines_box : ¬TwoLinesBounded 2 2 :=
  two_lines_refuted control_425_box.1 control_425_box.2.1

/-- **Forged variant refuted:** `seven_p3q` without the third line is false. -/
theorem not_two_lines_p3q : ¬TwoLinesBounded 3 1 :=
  two_lines_refuted control_425_box.2.2.1 control_425_box.2.2.2

/-- The Bézout identity behind `hg31_core` (`e = ±1`). -/
theorem bezout_31 (X Y : ℤ) (e : ℤ) (he : e = 1 ∨ e = -1) :
    (X ^ 4 * Y - e * X ^ 3 * Y ^ 2 + e * X * Y ^ 4 - Y ^ 5) * (X ^ 6 + e * X ^ 5 * Y - Y ^ 6) +
      (X ^ 4 * Y - X ^ 2 * Y ^ 3 + e * X * Y ^ 4) * (-X ^ 6 + e * X * Y ^ 5 + Y ^ 6) = Y ^ 11 := by
  rcases he with rfl | rfl <;> ring

/-- **Forged variant refuted:** the certificate with `2 Y¹¹` on the right is false. -/
theorem not_bezout_31_wrong : ¬∀ X Y : ℤ,
    (X ^ 4 * Y - X ^ 3 * Y ^ 2 + X * Y ^ 4 - Y ^ 5) * (X ^ 6 + X ^ 5 * Y - Y ^ 6) +
      (X ^ 4 * Y - X ^ 2 * Y ^ 3 + X * Y ^ 4) * (-X ^ 6 + X * Y ^ 5 + Y ^ 6) = 2 * Y ^ 11 :=
  fun h => by have := h 1 1; norm_num at this

example : True := by
  fail_if_success
    have _h : ∀ X Y : ℤ,
        (X ^ 4 * Y - X ^ 3 * Y ^ 2 + X * Y ^ 4 - Y ^ 5) * (X ^ 6 + X ^ 5 * Y - Y ^ 6) +
          (X ^ 4 * Y - X ^ 2 * Y ^ 3 + X * Y ^ 4) * (-X ^ 6 + X * Y ^ 5 + Y ^ 6) = 2 * Y ^ 11 := by
      intro X Y
      ring
  fail_if_success
    have _h : SevenTwoPrimeBounded 4 1 := seven_p3q
  fail_if_success
    have _h : SevenTwoPrimeBounded 3 2 := seven_p2q2
  trivial

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.control_425_box
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_two_lines_box
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_two_lines_p3q
#print axioms MagicSquareOfSquares.SevenTwoPrimes.bezout_31
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_bezout_31_wrong
