import MagicSquareOfSquares.SevenTwoPrimesP3Q

/-!
# Seven squares, two primes: the centre root is not `m·p^k·q^l` with `k + l ≤ 4`

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

**What is proved here.**
* `bounded_mono`, `bounded_swap`, `bounded_zero`: `SevenTwoPrimeBounded k₀ l₀` is monotone in both
  exponents, symmetric in them (rename the two primes), and holds when one exponent is `0` (then at
  most one prime `≡ 1 (mod 4)` divides the centre root: Lemma R1, `hourglass_two_split`).
* `seven_sum_le_four`: `SevenTwoPrimeBounded k l` for every `k + l ≤ 4`, from `seven_p3q` (`(3,1)`),
  `seven_p2q2` (`(2,2)`) and the three lemmas. In words: **no hourglass (seven distinct squares
  `c², c² ± a, c² ± b, c² ± (a + b)`) has a centre root `c = m·p^k·q^l` with `p ≠ q` primes
  `≡ 1 (mod 4)`, `k + l ≤ 4` and no prime `≡ 1 (mod 4)` in `m`.** The written Theorem Hg5
  (`experiments/research-pairing/seven_two_primes/SEVEN_TWO_PRIMES.md` §6.5, tier C) claims `k + l ≤ 5`;
  the pairs `(4,1)`, `(1,4)` are proved in `SevenTwoPrimesP4Q.lean` (`seven_p4q`, and `seven_sum_le_five`
  for every `k + l ≤ 5` except `(3,2)`, `(2,3)`); `(3,2)` and `(2,3)` are proved in `SevenTwoPrimesP3Q2.lean`
  (`seven_p3q2`, with the kernel-checked finite check `check64_ok`, `fin64` of `SevenTwoPrimesCert64.lean`, and
  `bounded_swap`), so `seven_hg5` there covers every `k + l ≤ 5`, `(3,2)` and `(2,3)` included. The full
  two-prime statement (`SevenTwoPrimeStatement`) is open.

**This proves nothing open.** It is a necessary condition on a hypothetical hourglass (and on a
hypothetical 3×3 magic square of nine distinct squares); it decides nothing about existence.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

theorem bounded_mono {k₀ l₀ k₁ l₁ : ℕ} (H : SevenTwoPrimeBounded k₀ l₀) (hk : k₁ ≤ k₀)
    (hl : l₁ ≤ l₀) : SevenTwoPrimeBounded k₁ l₁ := by
  intro c a b h p q hp hq hp1 hq1 hpq Hpq hpk hql
  exact H c a b h p q hp hq hp1 hq1 hpq Hpq
    (fun hd => hpk ((pow_dvd_pow _ (by omega)).trans hd))
    (fun hd => hql ((pow_dvd_pow _ (by omega)).trans hd))

theorem bounded_swap {k l : ℕ} (H : SevenTwoPrimeBounded k l) : SevenTwoPrimeBounded l k := by
  intro c a b h p q hp hq hp1 hq1 hpq Hpq hpk hql
  exact H c a b h q p hq hp hq1 hp1 (Ne.symm hpq)
    (fun r hr hr1 hrc => (Hpq r hr hr1 hrc).symm) hql hpk

theorem bounded_zero (k : ℕ) : SevenTwoPrimeBounded k 0 := by
  intro c a b h p q _ _ _ _ _ Hpq _ hql
  obtain ⟨r, s, hr, hs, hr1, hs1, hrs, hrc, hsc⟩ := hourglass_two_split h
  have hq : (q : ℤ) ∣ c := by
    rcases Hpq r hr hr1 hrc with h1 | h1 <;> rcases Hpq s hs hs1 hsc with h2 | h2
    · exact absurd (h1.trans h2.symm) hrs
    · rw [← h2]; exact hsc
    · rw [← h1]; exact hrc
    · exact absurd (h1.trans h2.symm) hrs
  exact hql (by rw [zero_add, pow_one]; exact hq)

/-- **No hourglass has a centre root `m·p^k·q^l` with `k + l ≤ 4`** (`p ≠ q` primes `≡ 1 (mod 4)`,
no prime `≡ 1 (mod 4)` in `m`). A necessary condition on a hypothetical hourglass; nothing open is
decided. -/
theorem seven_sum_le_four {k l : ℕ} (hkl : k + l ≤ 4) : SevenTwoPrimeBounded k l := by
  rcases Nat.eq_zero_or_pos l with rfl | hl
  · exact bounded_zero k
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · exact bounded_swap (bounded_zero l)
  by_cases h1 : l = 1
  · subst h1
    exact bounded_mono seven_p3q (by omega) le_rfl
  by_cases h2 : k = 1
  · subst h2
    exact bounded_swap (bounded_mono seven_p3q (by omega) le_rfl)
  exact bounded_mono seven_p2q2 (by omega) (by omega)

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.bounded_mono
#print axioms MagicSquareOfSquares.SevenTwoPrimes.bounded_swap
#print axioms MagicSquareOfSquares.SevenTwoPrimes.bounded_zero
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_sum_le_four
