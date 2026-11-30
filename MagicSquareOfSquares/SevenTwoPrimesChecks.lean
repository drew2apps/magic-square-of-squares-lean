import MagicSquareOfSquares.SevenTwoPrimesSmall

/-!
# Controls and forged variants for `SevenTwoPrimes*.lean`

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

* **Non-vacuity (as far as it can go).** Whether an hourglass exists at all is open, so the hypotheses
  of `seven_p2q` cannot be shown jointly satisfiable. `control_425`: Bremner's centre `425 = 5²·17`
  meets every hypothesis of `seven_p2q` on the centre root (`p = 5`, `q = 17`: the primes
  `≡ 1 (mod 4)` dividing it are `5` and `17`, `5³ ∤ 425`, `17² ∤ 425`) and carries two full lines
  (`425² ∓ 97104`, `425² ∓ 138600` are squares); `two_lines_425` restates this as the refutation of
  the forged variant of `seven_p2q` with the third line dropped (`not_two_lines_variant`).
* **Forged variants refused.** `num_side` with `17` in place of `25` is false
  (`not_num_side_17`, `X = 17`, `Y = 33`) and `nlinarith` does not prove it (`fail_if_success`); the
  final size step of `hg21_core` fails for `p = 2` (`not_hg21_numeric_2`, `q = 4`), which is why
  `p ≥ 5` is needed there; `seven_p2q` is not accepted as a proof of `SevenTwoPrimeBounded 3 1`.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

/-- **Control.** The centre root `425 = 5²·17` satisfies the prime hypotheses of `seven_p2q`
(`p = 5`, `q = 17`) and has two full lines. -/
theorem control_425 :
    IsSquare ((425 : ℤ) ^ 2 - 97104) ∧ IsSquare ((425 : ℤ) ^ 2 + 97104) ∧
    IsSquare ((425 : ℤ) ^ 2 - 138600) ∧ IsSquare ((425 : ℤ) ^ 2 + 138600) ∧
    (∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ 425 → r = 5 ∨ r = 17) ∧
    ¬(5 : ℤ) ^ (2 + 1) ∣ 425 ∧ ¬(17 : ℤ) ^ (1 + 1) ∣ 425 ∧ Nat.Prime 5 ∧ Nat.Prime 17 ∧
    5 % 4 = 1 ∧ 17 % 4 = 1 := by
  refine ⟨⟨289, by norm_num⟩, ⟨527, by norm_num⟩, ⟨205, by norm_num⟩, ⟨565, by norm_num⟩, ?_,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩
  intro r hr _ hd
  have hd' : r ∣ 5 ^ 2 * 17 := by
    have h1 : ((r : ℕ) : ℤ) ∣ ((5 ^ 2 * 17 : ℕ) : ℤ) := by norm_num; exact hd
    exact Int.natCast_dvd_natCast.mp h1
  rcases (Nat.Prime.dvd_mul hr).mp hd' with h | h
  · exact Or.inl ((Nat.prime_dvd_prime_iff_eq hr (by norm_num)).mp (hr.dvd_of_dvd_pow h))
  · exact Or.inr ((Nat.prime_dvd_prime_iff_eq hr (by norm_num)).mp h)

/-- The variant of `seven_p2q` with only two lines through the centre. -/
def TwoLinesVariant : Prop :=
  ∀ c x y : ℤ, (∃ P Q : ℤ, c ^ 2 - x = P ^ 2 ∧ c ^ 2 + x = Q ^ 2) →
    (∃ P Q : ℤ, c ^ 2 - y = P ^ 2 ∧ c ^ 2 + y = Q ^ 2) → x ≠ 0 → y ≠ 0 → x ≠ y → x ≠ -y →
    ∀ p q : ℕ, p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → p ≠ q →
    (∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ c → r = p ∨ r = q) →
    ¬(p : ℤ) ^ (2 + 1) ∣ c → ¬(q : ℤ) ^ (1 + 1) ∣ c → False

/-- **Forged variant refuted:** without the third line the statement of `seven_p2q` is false
(`c = 425`, `x = 97104`, `y = 138600`, `p = 5`, `q = 17`). -/
theorem not_two_lines_variant : ¬TwoLinesVariant := by
  intro H
  obtain ⟨-, -, -, -, hr, h5, h17, p5, p17, m5, m17⟩ := control_425
  exact H 425 97104 138600 ⟨289, 527, by norm_num, by norm_num⟩
    ⟨205, 565, by norm_num, by norm_num⟩ (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    5 17 p5 p17 m5 m17 (by norm_num) (by exact_mod_cast hr) (by exact_mod_cast h5)
    (by exact_mod_cast h17)

/-- **Forged variant refuted:** `num_side` with `17` in place of `25` is false. -/
theorem not_num_side_17 : ¬∀ X Y : ℤ, 17 ≤ X → X ^ 2 ≤ 9 * Y → Y < 2 * X → False :=
  fun h => h 17 33 (by norm_num) (by norm_num) (by norm_num)

/-- **Forged variant refuted:** the last size step of `hg21_core` (`p⁶ ≤ 2(q² + p⁴)`,
`q² ≤ 3p⁴`) is consistent for `p = 2` (`q = 4`); `p ≥ 5` is needed. -/
theorem not_hg21_numeric_2 :
    ¬∀ p q : ℤ, 2 ≤ p → q ^ 2 ≤ 3 * p ^ 4 → p ^ 6 ≤ 2 * (q ^ 2 + p ^ 4) → False :=
  fun h => h 2 4 (by norm_num) (by norm_num) (by norm_num)

/-- The forged variants are not proved by the tactics and terms used for the true ones. -/
example : True := by
  fail_if_success
    have _h : ∀ X Y : ℤ, 17 ≤ X → X ^ 2 ≤ 9 * Y → Y < 2 * X → False := fun X Y _hX _h1 _h2 => by
      nlinarith [mul_le_mul_of_nonneg_left _hX (by linarith : (0 : ℤ) ≤ X)]
  fail_if_success
    have _h : SevenTwoPrimeBounded 3 1 := seven_p2q
  trivial

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.control_425
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_two_lines_variant
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_num_side_17
#print axioms MagicSquareOfSquares.SevenTwoPrimes.not_hg21_numeric_2
