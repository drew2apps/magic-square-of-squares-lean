import Mathlib.NumberTheory.Zsqrtd.GaussianInt

/-!
# Seven squares, two primes: the finite check of the shape-2b supports of `e = p³q²`

Written by an AI model (k3 / Claude, agent K3 of run 16), not read by a person.

For `e = p³q²` (`K = 6`, `L = 4`) two supports of shape 2b, `(3, 2), (3, −1), (−2, 2)` and
`(3, −2), (3, 1), (2, 2)` in the coordinates of S2, survive the size bounds: the first steps give
`p⁴ < 2q³` and `q⁴ < 2p⁵`, and the first step at `σ` gives `σ² ∣ π¹⁰ ∓ π̄¹⁰`, so `q²` divides
`Re π¹⁰` or `Im π¹⁰` (rational integers). The written proof (Theorem Hg5,
`experiments/research-pairing/seven_two_primes/SEVEN_TWO_PRIMES.md` §6.5) tests the bounding box
exactly. Here:

* `check64`: a Boolean checker over every Gaussian integer `a + bi` with `|a|, |b| ≤ 11` whose norm `P`
  is a prime `≡ 1 (mod 4)` below 128, and every `q < 512` with `P⁴ < 2q³`, `q⁴ < 2P⁵`, `q ≡ 1 (mod 4)` and
  no divisor in `[2, q)`: neither `Re (a + bi)¹⁰` nor `Im (a + bi)¹⁰` is divisible by `q²`.
  `check64_ok : check64 = true` is evaluated by the kernel (`decide +kernel`).
* `fin64`: the soundness statement, for every Gaussian integer `π` of prime norm `p ≡ 1 (mod 4)` and
  every prime `q ≡ 1 (mod 4)` with `p⁴ < 2q³` and `q⁴ < 2p⁵` (which force `p < 128`, `q < 512`):
  `q²` divides neither `Re π¹⁰` nor `Im π¹⁰`.

No `native_decide`. The generator of the expected answer was `conductor/k3/check64.py` (outside the
tree; it simulates the same checker in Python and is not trusted).
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

/-- `true` when `q` has a divisor `d` with `2 ≤ d < q`. -/
def hasDivB (q : ℕ) : Bool := (List.range q).any fun d => 2 ≤ d && q % d == 0

/-- `Re (a + bi)¹⁰`. -/
def re10 (a b : ℤ) : ℤ :=
  a ^ 10 - 45 * a ^ 8 * b ^ 2 + 210 * a ^ 6 * b ^ 4 - 210 * a ^ 4 * b ^ 6 + 45 * a ^ 2 * b ^ 8 - b ^ 10

/-- `Im (a + bi)¹⁰`. -/
def im10 (a b : ℤ) : ℤ :=
  10 * a ^ 9 * b - 120 * a ^ 7 * b ^ 3 + 252 * a ^ 5 * b ^ 5 - 120 * a ^ 3 * b ^ 7 + 10 * a * b ^ 9

/-- The test at one `q`. -/
def qOk64 (P : ℕ) (a b : ℤ) (q : ℕ) : Bool :=
  if 2 ≤ q ∧ P ^ 4 < 2 * q ^ 3 ∧ q ^ 4 < 2 * P ^ 5 ∧ q % 4 = 1 ∧ hasDivB q = false then
    (re10 a b % ((q : ℤ) ^ 2) != 0) && (im10 a b % ((q : ℤ) ^ 2) != 0)
  else true

/-- The test at one point `a + bi`. -/
def ptOk64 (a b : ℤ) : Bool :=
  if 2 ≤ (a ^ 2 + b ^ 2).toNat ∧ (a ^ 2 + b ^ 2).toNat < 128 ∧ (a ^ 2 + b ^ 2).toNat % 4 = 1 ∧
      hasDivB (a ^ 2 + b ^ 2).toNat = false then
    (List.range 512).all (qOk64 (a ^ 2 + b ^ 2).toNat a b)
  else true

/-- The checker: every point `a + bi` with `|a|, |b| ≤ 11`. -/
def check64 : Bool :=
  (List.range 23).all fun i => (List.range 23).all fun j => ptOk64 ((i : ℤ) - 11) ((j : ℤ) - 11)

/-- **The kernel certificate.** -/
theorem check64_ok : check64 = true := by decide +kernel

theorem hasDivB_prime {q : ℕ} (hq : q.Prime) : hasDivB q = false := by
  rw [Bool.eq_false_iff]
  intro h
  rw [hasDivB, List.any_eq_true] at h
  obtain ⟨d, hd, h2⟩ := h
  rw [List.mem_range] at hd
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at h2
  rcases hq.eq_one_or_self_of_dvd d (Nat.dvd_of_mod_eq_zero h2.2) with h1 | h1 <;> omega

theorem re_pow_ten (π : GaussianInt) : (π ^ 10).re = re10 π.re π.im := by
  rw [show π ^ 10 = π * π * π * π * π * π * π * π * π * π by ring]
  simp only [Zsqrtd.re_mul, Zsqrtd.im_mul, re10]
  ring

theorem im_pow_ten (π : GaussianInt) : (π ^ 10).im = im10 π.re π.im := by
  rw [show π ^ 10 = π * π * π * π * π * π * π * π * π * π by ring]
  simp only [Zsqrtd.re_mul, Zsqrtd.im_mul, im10]
  ring

theorem p_lt_128 {p q : ℕ} (h1 : p ^ 4 < 2 * q ^ 3) (h2 : q ^ 4 < 2 * p ^ 5) : p < 128 := by
  have s1 : (p ^ 4) ^ 4 < (2 * q ^ 3) ^ 4 := Nat.pow_lt_pow_left h1 (by norm_num)
  have s2 : (q ^ 4) ^ 3 < (2 * p ^ 5) ^ 3 := Nat.pow_lt_pow_left h2 (by norm_num)
  have e1 : (2 * q ^ 3) ^ 4 = 16 * (q ^ 4) ^ 3 := by ring
  have e2 : (2 * p ^ 5) ^ 3 = 8 * p ^ 15 := by ring
  have e3 : (p ^ 4) ^ 4 = p * p ^ 15 := by ring
  rw [e1, e3] at s1
  rw [e2] at s2
  by_contra hc
  have h4 : 128 * p ^ 15 ≤ p * p ^ 15 := Nat.mul_le_mul_right _ (by omega)
  linarith

theorem q_lt_512 {p q : ℕ} (hp : p < 128) (h2 : q ^ 4 < 2 * p ^ 5) : q < 512 := by
  by_contra hc
  have s1 := Nat.pow_le_pow_left (show 512 ≤ q by omega) 4
  have s2 := Nat.pow_le_pow_left (show p ≤ 127 by omega) 5
  have e1 : (512 : ℕ) ^ 4 = 68719476736 := by norm_num
  have e2 : (127 : ℕ) ^ 5 = 33038369407 := by norm_num
  rw [e1] at s1
  rw [e2] at s2
  linarith

/-- **Soundness of the certificate.** For a Gaussian integer `π` of prime norm `p ≡ 1 (mod 4)` and
a prime `q ≡ 1 (mod 4)` with `p⁴ < 2q³` and `q⁴ < 2p⁵`, `q²` divides neither `Re π¹⁰` nor `Im π¹⁰`. -/
theorem fin64 {π : GaussianInt} {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hp1 : p % 4 = 1)
    (hq1 : q % 4 = 1) (hn : π.norm = p) (h1 : p ^ 4 < 2 * q ^ 3) (h2 : q ^ 4 < 2 * p ^ 5)
    (hd : (q : ℤ) ^ 2 ∣ (π ^ 10).re ∨ (q : ℤ) ^ 2 ∣ (π ^ 10).im) : False := by
  have hp128 : p < 128 := p_lt_128 h1 h2
  have hq512 : q < 512 := q_lt_512 hp128 h2
  have hab : π.re ^ 2 + π.im ^ 2 = p := by
    rw [← hn, Zsqrtd.norm_def]
    ring
  have hp' : (p : ℤ) ≤ 127 := by exact_mod_cast (show p ≤ 127 by omega)
  have ha1 : π.re ≤ 11 := by nlinarith [sq_nonneg π.im]
  have ha2 : -11 ≤ π.re := by nlinarith [sq_nonneg π.im]
  have hb1 : π.im ≤ 11 := by nlinarith [sq_nonneg π.re]
  have hb2 : -11 ≤ π.im := by nlinarith [sq_nonneg π.re]
  have hc := check64_ok
  unfold check64 at hc
  simp only [List.all_eq_true, List.mem_range] at hc
  have hj := hc (π.re + 11).toNat (by omega) (π.im + 11).toNat (by omega)
  have ea : (((π.re + 11).toNat : ℕ) : ℤ) - 11 = π.re := by omega
  have eb : (((π.im + 11).toNat : ℕ) : ℤ) - 11 = π.im := by omega
  rw [ea, eb] at hj
  have hP : (π.re ^ 2 + π.im ^ 2).toNat = p := by rw [hab]; simp
  unfold ptOk64 at hj
  rw [hP, if_pos (show 2 ≤ p ∧ p < 128 ∧ p % 4 = 1 ∧ hasDivB p = false from
    ⟨hpp.two_le, hp128, hp1, hasDivB_prime hpp⟩), List.all_eq_true] at hj
  have hq := hj q (List.mem_range.mpr hq512)
  unfold qOk64 at hq
  rw [if_pos (show 2 ≤ q ∧ p ^ 4 < 2 * q ^ 3 ∧ q ^ 4 < 2 * p ^ 5 ∧ q % 4 = 1 ∧
    hasDivB q = false from ⟨hqp.two_le, h1, h2, hq1, hasDivB_prime hqp⟩)] at hq
  simp only [Bool.and_eq_true, bne_iff_ne, ne_eq] at hq
  rw [re_pow_ten, im_pow_ten] at hd
  rcases hd with hd | hd
  · exact hq.1 (Int.emod_eq_zero_of_dvd hd)
  · exact hq.2 (Int.emod_eq_zero_of_dvd hd)

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.check64_ok
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hasDivB_prime
#print axioms MagicSquareOfSquares.SevenTwoPrimes.re_pow_ten
#print axioms MagicSquareOfSquares.SevenTwoPrimes.im_pow_ten
#print axioms MagicSquareOfSquares.SevenTwoPrimes.p_lt_128
#print axioms MagicSquareOfSquares.SevenTwoPrimes.q_lt_512
#print axioms MagicSquareOfSquares.SevenTwoPrimes.fin64
