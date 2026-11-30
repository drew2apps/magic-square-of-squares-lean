import MagicSquareOfSquares.SevenTwoPrimesP3Q2
import MagicSquareOfSquares.SevenTwoPrimesChecks2

/-!
# Controls and forged variants for `SevenTwoPrimesP3Q2.lean` and `SevenTwoPrimesCert64.lean`

Written by an AI model (k3 / Claude, agent K3 of run 16), not read by a person.

* **Non-vacuity.** `control_425_p3q2`: the centre root `425 = 5²·17` meets the prime hypotheses of
  `seven_p3q2` (`5⁴ ∤ 425`, `17³ ∤ 425`) and has two full lines (`control_425`);
  `not_two_lines_p3q2`: the variant of `seven_p3q2` with the third line dropped is false.
* **The certificate needs the lower bound `p⁴ < 2q³`.** `check64NoLower` is the checker of
  `SevenTwoPrimesCert64.lean` with that bound removed; `check64NoLower_false` (kernel) shows that it
  fails, and `dvd_without_lower` exhibits the failure: `5²` divides `Re (−10 − 3i)¹⁰` or
  `Im (−10 − 3i)¹⁰` (`p = 109`, `q = 5`).
* `seven_hg5` is not accepted for `k + l = 6` (`fail_if_success`).
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

/-- **Control.** `425 = 5²·17` meets the prime hypotheses of `seven_p3q2`. -/
theorem control_425_p3q2 : ¬(5 : ℤ) ^ (3 + 1) ∣ 425 ∧ ¬(17 : ℤ) ^ (2 + 1) ∣ 425 :=
  ⟨by norm_num, by norm_num⟩

/-- **Forged variant refuted:** `seven_p3q2` without the third line is false. -/
theorem not_two_lines_p3q2 : ¬TwoLinesBounded 3 2 :=
  two_lines_refuted control_425_p3q2.1 control_425_p3q2.2

/-- The test at one `q` without the lower bound `P⁴ < 2q³`. -/
def qOk64NoLower (P : ℕ) (a b : ℤ) (q : ℕ) : Bool :=
  if 2 ≤ q ∧ q ^ 4 < 2 * P ^ 5 ∧ q % 4 = 1 ∧ hasDivB q = false then
    (re10 a b % ((q : ℤ) ^ 2) != 0) && (im10 a b % ((q : ℤ) ^ 2) != 0)
  else true

/-- The checker without the lower bound. -/
def check64NoLower : Bool :=
  (List.range 23).all fun i => (List.range 23).all fun j =>
    let a : ℤ := (i : ℤ) - 11
    let b : ℤ := (j : ℤ) - 11
    if 2 ≤ (a ^ 2 + b ^ 2).toNat ∧ (a ^ 2 + b ^ 2).toNat < 128 ∧ (a ^ 2 + b ^ 2).toNat % 4 = 1 ∧
        hasDivB (a ^ 2 + b ^ 2).toNat = false then
      (List.range 512).all (qOk64NoLower (a ^ 2 + b ^ 2).toNat a b)
    else true

/-- **Forged certificate refuted:** without the lower bound the check fails. -/
theorem check64NoLower_false : check64NoLower = false := by decide +kernel

/-- The failure: `p = 109 = 10² + 3²`, `q = 5`. -/
theorem dvd_without_lower : (5 : ℤ) ^ 2 ∣ re10 (-10) (-3) ∨ (5 : ℤ) ^ 2 ∣ im10 (-10) (-3) := by
  norm_num [re10, im10]

example : True := by
  fail_if_success
    have _h : SevenTwoPrimeBounded 4 2 := seven_hg5 (by omega)
  fail_if_success
    have _h : SevenTwoPrimeBounded 3 3 := seven_hg5 (by omega)
  trivial

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.control_425_p3q2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_two_lines_p3q2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.check64NoLower_false
#print axioms MagicSquareOfSquares.SevenTwoPrimes.dvd_without_lower
