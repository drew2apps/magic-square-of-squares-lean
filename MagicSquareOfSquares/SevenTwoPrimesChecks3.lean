import MagicSquareOfSquares.SevenTwoPrimesP4Q
import MagicSquareOfSquares.SevenTwoPrimesChecks2

/-!
# Controls and forged variants for `SevenTwoPrimesP4Q.lean`

Written by an AI model (k3 / Claude, agent K3 of run 16), not read by a person.

* **Non-vacuity.** `control_425_p4q`: the centre root `425 = 5²·17` meets the prime hypotheses of
  `seven_p4q` (`5⁵ ∤ 425`, `17² ∤ 425`) and has two full lines (`control_425`);
  `not_two_lines_p4q`: the variant of `seven_p4q` with the third line dropped is false.
* **The factorisation of `hg41_cossin`.** `cyclo_41` (both signs) is the identity used;
  `not_cyclo_41_wrong`: the variant with `e x y⁷` in place of `e x⁷ y` is false (`x = 2`, `y = 1`).
* **The constant of `num_41`.** `not_num_41_forty`: with `40 p¹²` in place of `34 p¹²` the size step
  fails (`p = 5`, `q = 313`, `V = 313⁴`), so the bound `N(V) ≤ 34 p¹²` (from `norm_add4_le` and
  `norm_add2_le`) is what closes the case without a finite check.
* `seven_p4q` is not accepted as a proof of `SevenTwoPrimeBounded 5 1`, nor `seven_sum_le_five` of
  `SevenTwoPrimeBounded 3 2` (`fail_if_success`).
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

/-- **Control.** `425 = 5²·17` meets the prime hypotheses of `seven_p4q`. -/
theorem control_425_p4q : ¬(5 : ℤ) ^ (4 + 1) ∣ 425 ∧ ¬(17 : ℤ) ^ (1 + 1) ∣ 425 :=
  ⟨by norm_num, by norm_num⟩

/-- **Forged variant refuted:** `seven_p4q` without the third line is false. -/
theorem not_two_lines_p4q : ¬TwoLinesBounded 4 1 :=
  two_lines_refuted control_425_p4q.1 control_425_p4q.2

/-- The cyclotomic factorisation behind `hg41_cossin` (`e = ±1`, `x = π²`, `y = π̄²`). -/
theorem cyclo_41 (x y e : ℤ) (he : e = 1 ∨ e = -1) :
    (x ^ 2 + e * x * y + y ^ 2) * (x ^ 6 - x ^ 4 * y ^ 2 + e * x ^ 3 * y ^ 3 - e * x * y ^ 5 + y ^ 6) =
      x ^ 8 + e * x ^ 7 * y + y ^ 8 := by
  rcases he with rfl | rfl <;> ring

/-- **Forged variant refuted:** the factorisation with `e x y⁷` in place of `e x⁷ y` is false. -/
theorem not_cyclo_41_wrong : ¬∀ x y : ℤ,
    (x ^ 2 + x * y + y ^ 2) * (x ^ 6 - x ^ 4 * y ^ 2 + x ^ 3 * y ^ 3 - x * y ^ 5 + y ^ 6) =
      x ^ 8 + x * y ^ 7 + y ^ 8 :=
  fun h => by have := h 2 1; norm_num at this

/-- **Forged variant refuted:** the size step of `num_41` with `40 p¹²` in place of `34 p¹²`. -/
theorem not_num_41_forty : ¬∀ p q V : ℤ, 625 ≤ p ^ 4 → p ^ 4 < 2 * q → q ^ 4 ≤ V →
    V ≤ 40 * p ^ 12 → False :=
  fun H => H 5 313 (313 ^ 4) (by norm_num) (by norm_num) le_rfl (by norm_num)

example : True := by
  fail_if_success
    have _h : SevenTwoPrimeBounded 5 1 := seven_p4q
  fail_if_success
    have _h : SevenTwoPrimeBounded 3 2 := seven_sum_le_five (by norm_num) (by omega)
      (fun h => Nat.succ_ne_self 2 h.1)
  fail_if_success
    have _h : ∀ x y : ℤ,
        (x ^ 2 + x * y + y ^ 2) * (x ^ 6 - x ^ 4 * y ^ 2 + x ^ 3 * y ^ 3 - x * y ^ 5 + y ^ 6) =
          x ^ 8 + x * y ^ 7 + y ^ 8 := by
      intro x y
      ring
  trivial

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.control_425_p4q
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_two_lines_p4q
#print axioms MagicSquareOfSquares.SevenTwoPrimes.cyclo_41
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_cyclo_41_wrong
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_num_41_forty

-- `#print axioms` for the helper theorems of the other SevenTwoPrimes files (kept here so that the
-- cached files need not be rebuilt).
#print axioms MagicSquareOfSquares.SevenTwoPrimes.sq_of_isSquare
#print axioms MagicSquareOfSquares.SevenTwoPrimes.min_of_corner
#print axioms MagicSquareOfSquares.SevenTwoPrimes.two_others3
#print axioms MagicSquareOfSquares.SevenTwoPrimes.third3
#print axioms MagicSquareOfSquares.SevenTwoPrimes.one_nonzero
#print axioms MagicSquareOfSquares.SevenTwoPrimes.sum_three
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hdist3
#print axioms MagicSquareOfSquares.SevenTwoPrimes.rel_of_three
#print axioms MagicSquareOfSquares.SevenTwoPrimes.pow_half_dvd
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_lines_descend
#print axioms MagicSquareOfSquares.SevenTwoPrimes.exp_bounds
#print axioms MagicSquareOfSquares.SevenTwoPrimes.re_sq
#print axioms MagicSquareOfSquares.SevenTwoPrimes.im_sq
#print axioms MagicSquareOfSquares.SevenTwoPrimes.re_intCast_mul
#print axioms MagicSquareOfSquares.SevenTwoPrimes.sq_lt_of_dvd
#print axioms MagicSquareOfSquares.SevenTwoPrimes.pow_dvd_or_of_mul
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hgA_im
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hgA_re
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_dvd_re_im
#print axioms MagicSquareOfSquares.SevenTwoPrimes.re_im_ne_zero
#print axioms MagicSquareOfSquares.SevenTwoPrimes.norm_add2_le
#print axioms MagicSquareOfSquares.SevenTwoPrimes.le_pow_four
#print axioms MagicSquareOfSquares.SevenTwoPrimes.five_le
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_side
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_side'
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_int
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgames_small
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_int2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_23
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgames_box
#print axioms MagicSquareOfSquares.SevenTwoPrimes.le_pow_six
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_s2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_int6
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_2b6
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgames_p3q
#print axioms MagicSquareOfSquares.SevenTwoPrimes.two_lines_refuted
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_sg
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_cs8
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_2b8
