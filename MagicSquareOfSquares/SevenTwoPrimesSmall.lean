import MagicSquareOfSquares.SevenTwoPrimes

/-!
# Seven squares, two primes: no centre root `pq` or `p²q` (S2(d) and Theorem Hg21)

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

**What is proved here.**
* `lemmaA` (Lemma HgA of `experiments/research-pairing/seven_two_primes/SEVEN_TWO_PRIMES.md` §2, in
  the form used here): if `π^N ∣ σ^(2D) ∓ σ̄^(2D)` (`D ≥ 1`) then `p^(2N) < 2 q^D`. (Lemma S,
  `NineTwoPrimesEndgame.lemmaS`, gives only `p^N < q^D`.) With `σ^D = A + Bi`:
  `Re σ^(2D) = (A − B)(A + B)`, `Im σ^(2D) = 2AB`, and a power of `p` dividing the product divides
  one factor.
* The first steps of S2 §2 in the normalisation of `SevenTwoPrimes.lean` (`first_pi_2a`,
  `first_sigma_2a`, `first_pi_2b`, `first_sigma_2b`) and the size bound of Lemma X at `π`
  (`size_T`, the mirror of `NineTwoPrimesPatterns.size_U`).
* `hg21_core` (Theorem Hg21, §5.1): the support `(2, 1), (2, −1), (1, ±1)` of `e = p²q` is
  impossible, both types. Cos–sin: `μ Im σ⁴ = ±p² Im π⁴`, so `p² ∣ Im σ⁴`, so `p⁴ < 2q`, against
  `q² ≤ 3p⁴`. Sin–cos: `μ` divides `Re π⁴` and `Im π⁴`, so `μ = ±1`, and then
  `π̄⁶ ∣ (σ̄² − κπ⁴)(σ̄² + κπ⁴)` (`κ² = ±1`) gives `p⁶ ≤ 2(q² + p⁴)`, against `q² ≤ 3p⁴`.
* `endgame2a_L2`, `endgame2b_L2`: `Endgame2a K 2`, `Endgame2b K 2` for `K = 2, 4`. Every other
  support is closed by sizes alone (Lemma X sizes and the first steps with Lemma HgA); this replaces
  S2's rules F, L, I for these two exponent pairs, and needs neither Fermat's theorem on
  `X⁴ − Y⁴ = Z²` nor Euler's theorem on four squares in arithmetic progression (rule C is excluded by the
  distinctness of the seven values, rule F's supports are closed by sizes).
* `seven_pq` (`SevenTwoPrimeBounded 1 1`, S2(d)) and `seven_p2q` (`SevenTwoPrimeBounded 2 1`,
  Theorem Hg21): no hourglass has a centre root `c` whose prime factors `≡ 1 (mod 4)` are `p` and `q`
  with `p³ ∤ c`, `q² ∤ c`; i.e. `c` is not `m·pq` or `m·p²q` (and, naming the primes the other way, not
  `m·pq²`) with no prime `≡ 1 (mod 4)` in `m`. With `hourglass_two_split` (Lemma R1): not `m·p^k` either.

**This proves nothing open.** These are necessary conditions on a hypothetical hourglass (and so on a
hypothetical 3×3 magic square of nine distinct squares); they do not decide whether one exists.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes
  MagicSquareOfSquares.NineTwoPrimes

/-! ### Lemma HgA -/

theorem re_sq (w : GaussianInt) : (w ^ 2).re = (w.re - w.im) * (w.re + w.im) := by
  rw [sq, Zsqrtd.re_mul]
  ring

theorem im_sq (w : GaussianInt) : (w ^ 2).im = 2 * (w.re * w.im) := by
  rw [sq, Zsqrtd.im_mul]
  ring

theorem re_intCast_mul (n : ℤ) (w : GaussianInt) : ((n : GaussianInt) * w).re = n * w.re := by
  rw [Zsqrtd.re_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
  ring

/-- `P ∣ r ≠ 0`, `s ≠ 0`: `P² < r² + s²`. -/
theorem sq_lt_of_dvd {P r s : ℤ} (hr : r ≠ 0) (hs : s ≠ 0) (hd : P ∣ r) :
    P ^ 2 < r ^ 2 + s ^ 2 := by
  obtain ⟨k, rfl⟩ := hd
  have hk : k ≠ 0 := fun h0 => hr (by rw [h0, mul_zero])
  have hk2 : 1 ≤ k ^ 2 := by
    have h := lt_of_le_of_ne (sq_nonneg k) (Ne.symm (pow_ne_zero 2 hk))
    generalize k ^ 2 = K2 at h ⊢
    omega
  have hs2 : 1 ≤ s ^ 2 := by
    have h := lt_of_le_of_ne (sq_nonneg s) (Ne.symm (pow_ne_zero 2 hs))
    generalize s ^ 2 = S2 at h ⊢
    omega
  nlinarith [mul_le_mul_of_nonneg_left hk2 (sq_nonneg P)]

/-- A power of a prime dividing `x y`, the prime not dividing both: it divides `x` or `y`. -/
theorem pow_dvd_or_of_mul {p : ℤ} (hp : Prime p) {N : ℕ} {x y : ℤ} (h : p ^ N ∣ x * y)
    (hn : ¬(p ∣ x ∧ p ∣ y)) : p ^ N ∣ x ∨ p ^ N ∣ y := by
  by_cases hx : p ∣ x
  · have hy : ¬p ∣ y := fun hy => hn ⟨hx, hy⟩
    exact Or.inl ((IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hp).mpr hy)).dvd_of_dvd_mul_right h)
  · exact Or.inr ((IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hp).mpr hx)).dvd_of_dvd_mul_left h)

/-- **HgA, imaginary part.** If `p^N ∣ Im(w²) = 2 Re w Im w ≠ 0` (`p` an odd prime not dividing both
`Re w` and `Im w`), then `p^(2N) < N(w)`. -/
theorem hgA_im {p : ℤ} (hp : Prime p) (hp2 : ¬p ∣ 2) {N : ℕ} {w : GaussianInt}
    (hn : ¬(p ∣ w.re ∧ p ∣ w.im)) (h0 : (w ^ 2).im ≠ 0) (hd : p ^ N ∣ (w ^ 2).im) :
    (p ^ N) ^ 2 < w.norm := by
  rw [im_sq] at h0 hd
  have hcop2 : IsCoprime (p ^ N) 2 :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hp).mpr hp2)
  have hd' := hcop2.dvd_of_dvd_mul_left hd
  have hr : w.re ≠ 0 := fun h => h0 (by rw [h]; ring)
  have hs : w.im ≠ 0 := fun h => h0 (by rw [h]; ring)
  rw [Zsqrtd.norm_def]
  rcases pow_dvd_or_of_mul hp hd' hn with h | h
  · have := sq_lt_of_dvd hr hs h
    nlinarith
  · have := sq_lt_of_dvd hs hr h
    nlinarith

/-- **HgA, real part.** If `p^N ∣ Re(w²) = (Re w − Im w)(Re w + Im w) ≠ 0`, then `p^(2N) < 2 N(w)`. -/
theorem hgA_re {p : ℤ} (hp : Prime p) (hp2 : ¬p ∣ 2) {N : ℕ} {w : GaussianInt}
    (hn : ¬(p ∣ w.re ∧ p ∣ w.im)) (h0 : (w ^ 2).re ≠ 0) (hd : p ^ N ∣ (w ^ 2).re) :
    (p ^ N) ^ 2 < 2 * w.norm := by
  rw [re_sq] at h0 hd
  have h1 : w.re - w.im ≠ 0 := fun h => h0 (by rw [h, zero_mul])
  have h2 : w.re + w.im ≠ 0 := fun h => h0 (by rw [h, mul_zero])
  have hn' : ¬(p ∣ w.re - w.im ∧ p ∣ w.re + w.im) := by
    rintro ⟨d1, d2⟩
    apply hn
    have e1 : p ∣ 2 * w.re := by
      have := dvd_add d1 d2
      rwa [show w.re - w.im + (w.re + w.im) = 2 * w.re by ring] at this
    have e2 : p ∣ 2 * w.im := by
      have := dvd_sub d2 d1
      rwa [show w.re + w.im - (w.re - w.im) = 2 * w.im by ring] at this
    exact ⟨(hp.dvd_or_dvd e1).resolve_left hp2, (hp.dvd_or_dvd e2).resolve_left hp2⟩
  rw [Zsqrtd.norm_def]
  rcases pow_dvd_or_of_mul hp hd hn' with h | h
  · have := sq_lt_of_dvd h1 h2 h
    nlinarith
  · have := sq_lt_of_dvd h2 h1 h
    nlinarith

/-- For `p ≠ q`: `p` does not divide both `Re σ^n` and `Im σ^n`. -/
theorem not_dvd_re_im {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π)) {p q : ℕ}
    (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) (n : ℕ) :
    ¬((p : ℤ) ∣ (σ ^ n).re ∧ (p : ℤ) ∣ (σ ^ n).im) := by
  rintro ⟨⟨r, hr⟩, ⟨s, hs⟩⟩
  have h : ((p : ℤ) : GaussianInt) ∣ σ ^ n := by
    refine ⟨⟨r, s⟩, ?_⟩
    apply Zsqrtd.ext
    · simp [hr]
    · simp [hs]
  have h2 : π ∣ σ ^ n := by
    rw [hp] at h
    exact (dvd_mul_right π (star π)).trans h
  exact hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inl (hπ.dvd_of_dvd_pow h2)))

/-- `Re σ^(2D)` and `Im σ^(2D)` are non-zero (`D ≥ 1`). -/
theorem re_im_ne_zero {σ : GaussianInt} (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {D : ℕ}
    (hD : D ≠ 0) : (σ ^ (2 * D)).re ≠ 0 ∧ (σ ^ (2 * D)).im ≠ 0 := by
  have h2D : 2 * D ≠ 0 := by omega
  have nstar : ¬σ ∣ star σ ^ (2 * D) := fun h' =>
    hσa (hσ.associated_of_dvd (prime_star hσ) (hσ.dvd_of_dvd_pow h'))
  constructor
  · intro h0
    have hs : star σ ^ (2 * D) = -σ ^ (2 * D) := by
      rw [← star_pow]
      apply Zsqrtd.ext
      · simp only [Zsqrtd.re_star, Zsqrtd.re_neg, h0, neg_zero]
      · simp only [Zsqrtd.im_star, Zsqrtd.im_neg]
    exact nstar (by rw [hs, dvd_neg]; exact dvd_pow_self σ h2D)
  · intro h0
    have hs := star_eq_of_im_eq_zero h0
    rw [star_pow] at hs
    exact nstar (by rw [hs]; exact dvd_pow_self σ h2D)

/-- **Lemma HgA for the binomial.** If `π^N ∣ σ^(2D) − ε σ̄^(2D)` (`ε = ±1`, `D ≥ 1`, `p ≠ q`), then
`p^(2N) < 2 q^D`. -/
theorem lemmaA {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {N D : ℕ} (hD : D ≠ 0) (h : Ep π σ N D) :
    (p : ℤ) ^ (2 * N) < 2 * (q : ℤ) ^ D := by
  obtain ⟨ε, hε, hd⟩ := h
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hcop2 : IsCoprime ((p : ℤ) ^ N) 2 :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hp2)
  obtain ⟨hre, him⟩ := re_im_ne_zero hσ hσa hD
  have hw : σ ^ (2 * D) = (σ ^ D) ^ 2 := by rw [← pow_mul, mul_comm]
  have hnorm : (σ ^ D).norm = (q : ℤ) ^ D := (norm_split_pow hq D).1
  have hn := not_dvd_re_im hπ hπa hpp hqp hpq hp hq D
  have hq0 : (0 : ℤ) < (q : ℤ) ^ D := pow_pos (by exact_mod_cast hqp.pos) D
  rw [show (p : ℤ) ^ (2 * N) = ((p : ℤ) ^ N) ^ 2 by rw [← pow_mul, mul_comm]]
  rcases hε with rfl | rfl
  · have e : σ ^ (2 * D) - ((1 : ℤ) : GaussianInt) * star σ ^ (2 * D) =
        gi * ((2 * (σ ^ (2 * D)).im : ℤ) : GaussianInt) := by
      rw [← star_pow]
      apply Zsqrtd.ext
      · simp only [Zsqrtd.re_sub, Zsqrtd.re_mul, Zsqrtd.re_star, Zsqrtd.im_star,
          Zsqrtd.re_intCast, Zsqrtd.im_intCast, gi]
        ring
      · simp only [Zsqrtd.im_sub, Zsqrtd.im_mul, Zsqrtd.re_star, Zsqrtd.im_star,
          Zsqrtd.re_intCast, Zsqrtd.im_intCast, gi]
        ring
    rw [e] at hd
    have hd' : π ^ N ∣ ((2 * (σ ^ (2 * D)).im : ℤ) : GaussianInt) := by
      have := hd.mul_left (-gi)
      rwa [show -gi * (gi * ((2 * (σ ^ (2 * D)).im : ℤ) : GaussianInt)) =
        ((2 * (σ ^ (2 * D)).im : ℤ) : GaussianInt) by
          rw [← mul_assoc, show -gi * gi = 1 by decide, one_mul]] at this
    have hz := (pow_dvd_intCast_iff_of_split hπ hπa hp _ N).mp hd'
    have hz' := hcop2.dvd_of_dvd_mul_left hz
    rw [hw] at hz' him
    have := hgA_im hpZ hp2 hn him hz'
    rw [hnorm] at this
    linarith
  · have e : σ ^ (2 * D) - ((-1 : ℤ) : GaussianInt) * star σ ^ (2 * D) =
        ((2 * (σ ^ (2 * D)).re : ℤ) : GaussianInt) := by
      rw [← star_pow]
      apply Zsqrtd.ext
      · simp only [Zsqrtd.re_sub, Zsqrtd.re_mul, Zsqrtd.re_star, Zsqrtd.im_star,
          Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        ring
      · simp only [Zsqrtd.im_sub, Zsqrtd.im_mul, Zsqrtd.re_star, Zsqrtd.im_star,
          Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        ring
    rw [e] at hd
    have hz := (pow_dvd_intCast_iff_of_split hπ hπa hp _ N).mp hd
    have hz' := hcop2.dvd_of_dvd_mul_left hz
    rw [hw] at hz' hre
    have := hgA_re hpZ hp2 hn hre hz'
    rw [hnorm] at this
    exact this

/-! ### The first steps and the size bound in the normalisation -/

/-- **First step at `π`, shape 2a.** In a relation `ε₁ Im gW(K, L) + ε₂ Im gW(K, 0) + ε₃ Im gW(a, b) = 0`
with `a < K`: `p^(4 min(a, K − a)) < 2 q^L`. -/
theorem first_pi_2a {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L a b : ℕ} (hL : 0 < L)
    (haK : a < K) {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1)
    (h : ε₁ * (gW π σ K L K L).im + ε₂ * (gW π σ K L K 0).im + ε₃ * (gW π σ K L a b).im = 0) :
    (p : ℤ) ^ (2 * (2 * min a (K - a))) < 2 * (q : ℤ) ^ L := by
  have r : ε₁ * (π ^ (2 * K) * (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im +
      ε₂ * (π ^ (2 * K) * (σ ^ (2 * 0) * star σ ^ (2 * (L - 0)))).im +
      ε₃ * (π ^ (2 * a) * star π ^ (2 * (K - a)) * (σ ^ (2 * b) * star σ ^ (2 * (L - b)))).im = 0 := by
    rw [← gW_K, ← gW_K]
    exact h
  have hb' := binom_pi hπ hπa (g := min a (K - a)) (by omega) (min_le_left _ _) (min_le_right _ _) r
  have e : (ε₁ : GaussianInt) * star (σ ^ (2 * L) * star σ ^ (2 * (L - L))) +
      (ε₂ : GaussianInt) * star (σ ^ (2 * 0) * star σ ^ (2 * (L - 0))) =
      (ε₁ : GaussianInt) * star σ ^ (2 * L) + ε₂ * σ ^ (2 * L) := by
    simp only [star_mul', star_pow, star_star, Nat.sub_self, Nat.sub_zero]
    ring
  rw [e] at hb'
  exact lemmaA hπ hπa hσ hσa hpp hqp hpq hp hq (by omega) (Ep_of12 hε₁ hε₂ hb')

/-- **First step at `σ`, shape 2a** (the mirror of `first_pi_2a`): with `b < L`,
`q^(4 min(b, L − b)) < 2 p^K`. -/
theorem first_sigma_2a {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L a b : ℕ} (hK : 0 < K)
    (hbL : b < L) {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1)
    (h : ε₁ * (gW π σ K L K L).im + ε₂ * (gW π σ K L K 0).im + ε₃ * (gW π σ K L a b).im = 0) :
    (q : ℤ) ^ (2 * (2 * min b (L - b))) < 2 * (p : ℤ) ^ K := by
  obtain ⟨s1, s2, -, -⟩ := swap_ims π σ K L 0 0
  have e3 : (gW π σ K L a b).im = (gW σ π L K b a).im := by rw [gW_swap]
  have hs : ε₁ * (gW σ π L K L K).im + (-ε₂) * (gW σ π L K L 0).im +
      ε₃ * (gW σ π L K b a).im = 0 := by
    linear_combination h - ε₁ * s1 - ε₂ * s2 - ε₃ * e3
  exact first_pi_2a hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hK hbL hε₁ (sgn_neg hε₂) hs

/-- **Lemma X size at `π`** (the mirror of `size_U`): a relation
`d₁ Im gW(K, L) + d₂ Im gW(K, 0) + d₄ Im gW(K, B) = 0` (`0 < B < L`, unit coefficients) gives
`p^(2K) ≤ 9 q^(2L)`. -/
theorem size_T {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L B : ℕ} (hB0 : 0 < B) (hBL : B < L) {d₁ d₂ d₄ : ℤ} (hd₁ : d₁ = 1 ∨ d₁ = -1)
    (hd₂ : d₂ = 1 ∨ d₂ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (h : d₁ * (gW π σ K L K L).im + d₂ * (gW π σ K L K 0).im + d₄ * (gW π σ K L K B).im = 0) :
    (p : ℤ) ^ (2 * K) ≤ 9 * (q : ℤ) ^ (2 * L) := by
  obtain ⟨s1, s2, s3, -⟩ := swap_ims π σ K L 0 B
  have hs : d₁ * (gW σ π L K L K).im + (-d₂) * (gW σ π L K L 0).im +
      d₄ * (gW σ π L K B K).im = 0 := by
    linear_combination h - d₁ * s1 - d₂ * s2 - d₄ * s3
  exact size_U hσ hσa hπ hπa hq hp hB0 hBL hd₁ (sgn_neg hd₂) hd₄ hs

/-- **First step at `π`, shape 2b.** In a relation `ε₁ Im gW(K, b₀) + ε₂ Im gW(K, B) + ε₃ Im gW(A, L) = 0`
(`b₀ ∈ {0, L}`, `0 < A < K`, `0 < B < L`): `p^(2 min(A, K − A)) < q^(L − 1)`. -/
theorem first_pi_2b {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B b₀ : ℕ} (hB0 : 0 < B) (hBL : B < L)
    (hb₀ : b₀ = 0 ∨ b₀ = L) {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1)
    (h : ε₁ * (gW π σ K L K b₀).im + ε₂ * (gW π σ K L K B).im + ε₃ * (gW π σ K L A L).im = 0) :
    p ^ (2 * min A (K - A)) < q ^ (L - 1) := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  rcases hb₀ with h0 | h0
  · rw [h0] at h
    have b1 := bin23 hπ hπa (e₂ := ε₁) (e₃ := ε₂) (e₄ := ε₃) h
    have E := Ep_of23 hBL.le hε₁ hε₂ (hcop (2 * (L - B))).1 b1
    exact lt_of_lt_of_le (lemmaS hπ hπa hσ hσa hpp hp hq (by omega) E)
      (Nat.pow_le_pow_right hqp.pos (by omega))
  · rw [h0] at h
    have b1 := bin13 hπ hπa (e₁ := ε₁) (e₃ := ε₂) (e₄ := ε₃) h
    have E := Ep_of13 hBL.le hε₁ hε₂ (hcop (2 * B)).2 b1
    exact lt_of_lt_of_le (lemmaS hπ hπa hσ hσa hpp hp hq (by omega) E)
      (Nat.pow_le_pow_right hqp.pos (by omega))

/-- **First step at `σ`, shape 2b** (the mirror): `q^(2 min(B, L − B)) < p^(K − 1)`. -/
theorem first_sigma_2b {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B b₀ : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hb₀ : b₀ = 0 ∨ b₀ = L) {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₃ : ε₃ = 1 ∨ ε₃ = -1)
    (h : ε₁ * (gW π σ K L K b₀).im + ε₂ * (gW π σ K L K B).im + ε₃ * (gW π σ K L A L).im = 0) :
    q ^ (2 * min B (L - B)) < p ^ (K - 1) := by
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ K L A B
  rcases hb₀ with h0 | h0
  · rw [h0] at h
    have hs : (-ε₁) * (gW σ π L K L 0).im + ε₃ * (gW σ π L K L A).im +
        ε₂ * (gW σ π L K B K).im = 0 := by
      linear_combination h - ε₁ * s2 - ε₂ * s3 - ε₃ * s4
    exact first_pi_2b hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hA0 hAK (Or.inl rfl)
      (sgn_neg hε₁) hε₃ hs
  · rw [h0] at h
    have hs : ε₁ * (gW σ π L K L K).im + ε₃ * (gW σ π L K L A).im +
        ε₂ * (gW σ π L K B K).im = 0 := by
      linear_combination h - ε₁ * s1 - ε₂ * s3 - ε₃ * s4
    exact first_pi_2b hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hA0 hAK (Or.inr rfl) hε₁ hε₃ hs

/-! ### Theorem Hg21: the support `(2, 1), (2, −1), (1, ±1)` -/

theorem norm_add2_le (x y : GaussianInt) : (x + y).norm ≤ 2 * (x.norm + y.norm) := by
  simp only [Zsqrtd.norm_def, Zsqrtd.re_add, Zsqrtd.im_add]
  nlinarith [sq_nonneg (x.re - y.re), sq_nonneg (x.im - y.im)]

theorem le_pow_four {p : ℤ} (h : 5 ≤ p) : 625 ≤ p ^ 4 := by
  have h2 : 25 ≤ p ^ 2 := by nlinarith
  nlinarith

/-- **Theorem Hg21, the core, for every `l ≥ 1`.** For split primes `p = π π̄ ≠ q = σ σ̄`, `p ≥ 5`,
signs `d₁, d₂, d₄` and `μ ∈ ℤ`, the identity of Lemma X for the σ-side support
`(2, l), (2, −l), (1, l)` of `e = p² q^l`, `d₁ π⁸ − d₂ π̄⁸ + d₄ π² π̄⁶ = μ σ̄^(4l)`, is impossible
(`l = 1` is Theorem Hg21; for general `l` this is the family `(k, α) = (2, 1)` of Theorem HgSide). -/
theorem hg21_core {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {l : ℕ} (hl : 1 ≤ l) {d₁ d₂ d₄ μ : ℤ}
    (hd₁ : d₁ = 1 ∨ d₁ = -1) (hd₂ : d₂ = 1 ∨ d₂ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (h : (d₁ : GaussianInt) * π ^ 8 - d₂ * star π ^ 8 + d₄ * (π ^ 2 * star π ^ 6) =
      μ * star σ ^ (2 * (2 * l))) : False := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp0 : (0 : ℤ) < p := by exact_mod_cast hpp.pos
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hp4 := le_pow_four hp5'
  have hp2' : (25 : ℤ) ≤ (p : ℤ) ^ 2 := by nlinarith
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hq0 : (0 : ℤ) < q := by exact_mod_cast hqp.pos
  -- `π` does not divide the left side
  have hnd : ¬π ∣ (μ : GaussianInt) * star σ ^ (2 * (2 * l)) := by
    rw [← h]
    intro hd
    have h1 : π ∣ (d₂ : GaussianInt) * star π ^ 8 := by
      have e : (d₂ : GaussianInt) * star π ^ 8 = (d₁ * π ^ 8 + d₄ * (π ^ 2 * star π ^ 6)) -
          ((d₁ : GaussianInt) * π ^ 8 - d₂ * star π ^ 8 + d₄ * (π ^ 2 * star π ^ 6)) := by ring
      rw [e]
      exact dvd_sub (dvd_add ((dvd_pow_self π (by norm_num)).mul_left _)
        (((dvd_pow_self π (by norm_num)).mul_right _).mul_left _)) hd
    rcases hπ.dvd_or_dvd h1 with h' | h'
    · rcases hd₂ with rfl | rfl
      · exact hπ.not_isUnit (isUnit_of_dvd_one (by simpa using h'))
      · exact hπ.not_isUnit (isUnit_of_dvd_one (by simpa using h'))
    · exact hπa (hπ.associated_of_dvd (prime_star hπ) (hπ.dvd_of_dvd_pow h'))
  have hμ0 : μ ≠ 0 := by
    rintro rfl
    apply hnd
    rw [Int.cast_zero, zero_mul]
    exact dvd_zero _
  have hμp : ¬(p : ℤ) ∣ μ := by
    rintro ⟨m, hm⟩
    apply hnd
    rw [hm, Int.cast_mul, hp]
    exact ⟨star π * m * star σ ^ (2 * (2 * l)), by ring⟩
  -- the size bound `q^(2l) ≤ 3 p⁴`
  have hsize : (q : ℤ) ^ (2 * l) ≤ 3 * (p : ℤ) ^ 4 := by
    have hN := congrArg Zsqrtd.norm h
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow hq _).2] at hN
    have e : (d₁ : GaussianInt) * π ^ 8 - d₂ * star π ^ 8 + d₄ * (π ^ 2 * star π ^ 6) =
        (d₁ : GaussianInt) * π ^ 8 * 1 + ((-d₂ : ℤ) : GaussianInt) * star π ^ 8 * 1 +
          (d₄ : GaussianInt) * π ^ 2 * star π ^ 6 := by
      push_cast
      ring
    rw [e] at hN
    have h2 := norm_add3_le ((d₁ : GaussianInt) * π ^ 8 * 1)
      (((-d₂ : ℤ) : GaussianInt) * star π ^ 8 * 1) ((d₄ : GaussianInt) * π ^ 2 * star π ^ 6)
    rw [hN, norm_term, norm_term, norm_term, Zsqrtd.norm_one, (norm_split_pow hp 8).1,
      (norm_split_pow hp 8).2, (norm_split_pow hp 2).1, (norm_split_pow hp 6).2] at h2
    have s1 : d₁ ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have s2 : (-d₂) ^ 2 = 1 := by rcases hd₂ with rfl | rfl <;> norm_num
    have s4 : d₄ ^ 2 = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
    rw [s1, s2, s4] at h2
    have hμ1 : 1 ≤ μ * μ := by rcases lt_or_gt_of_ne hμ0 with h' | h' <;> nlinarith
    have e4 : (q : ℤ) ^ (2 * (2 * l)) = (q : ℤ) ^ (2 * l) * (q : ℤ) ^ (2 * l) := by ring
    rw [e4] at h2
    have hq4 : ((q : ℤ) ^ (2 * l)) * ((q : ℤ) ^ (2 * l)) ≤ (3 * (p : ℤ) ^ 4) * (3 * (p : ℤ) ^ 4) := by
      nlinarith [mul_pos (pow_pos hq0 (2 * l)) (pow_pos hq0 (2 * l))]
    by_contra hc
    have hc' := not_le.mp hc
    have h0 : (0 : ℤ) ≤ 3 * (p : ℤ) ^ 4 := by positivity
    have := mul_self_lt_mul_self h0 hc'
    linarith
  -- the identity in terms of `x = π⁴`
  have hmid : π ^ 2 * star π ^ 6 = (((p : ℤ) ^ 2 : ℤ) : GaussianInt) * star (π ^ 4) := by
    rw [star_pow, Int.cast_pow, hp]
    ring
  have h' : (d₁ : GaussianInt) * (π ^ 4) ^ 2 + ((-d₂ : ℤ) : GaussianInt) * star ((π ^ 4) ^ 2) +
      ((d₄ * (p : ℤ) ^ 2 : ℤ) : GaussianInt) * star (π ^ 4) =
        (μ : GaussianInt) * star (σ ^ (2 * (2 * l))) := by
    rw [star_pow σ (2 * (2 * l)), ← h, hmid]
    simp only [star_pow]
    push_cast
    ring
  have hre := congrArg Zsqrtd.re h'
  have him := congrArg Zsqrtd.im h'
  rw [Zsqrtd.re_add, Zsqrtd.re_add, re_intCast_mul, re_intCast_mul, re_intCast_mul,
    re_intCast_mul, Zsqrtd.re_star, Zsqrtd.re_star, Zsqrtd.re_star, re_sq] at hre
  rw [Zsqrtd.im_add, Zsqrtd.im_add, im_intCast_mul, im_intCast_mul, im_intCast_mul,
    im_intCast_mul, Zsqrtd.im_star, Zsqrtd.im_star, Zsqrtd.im_star, im_sq] at him
  have hxn := (norm_split_pow hp 4).1
  rw [Zsqrtd.norm_def] at hxn
  have hd : d₂ = d₁ ∨ d₂ = -d₁ := by
    rcases hd₁ with rfl | rfl <;> rcases hd₂ with rfl | rfl <;> norm_num
  have hcopμ : IsCoprime ((p : ℤ) ^ 2) μ :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hμp)
  rcases hd with hd | hd
  · -- sin–cos type: `μ = ±1`, then the congruence modulo `π̄⁶`
    have hcμ : IsCoprime μ (p : ℤ) := ((Prime.coprime_iff_not_dvd hpZ).mpr hμp).symm
    have hcμ4 : IsCoprime μ (d₄ * (p : ℤ) ^ 2) := by
      apply IsCoprime.mul_right
      · rcases hd₄ with rfl | rfl
        · exact isCoprime_one_right
        · exact isCoprime_one_right.neg_right
      · exact hcμ.pow_right
    have r1 : μ ∣ d₄ * (p : ℤ) ^ 2 * (π ^ 4).re := ⟨(σ ^ (2 * (2 * l))).re, by
      linear_combination hre + ((π ^ 4).re - (π ^ 4).im) * ((π ^ 4).re + (π ^ 4).im) * hd⟩
    have r2 : μ ∣ 4 * d₁ * (π ^ 4).re * (π ^ 4).im - d₄ * (p : ℤ) ^ 2 * (π ^ 4).im :=
      ⟨-(σ ^ (2 * (2 * l))).im, by linear_combination him - 2 * ((π ^ 4).re * (π ^ 4).im) * hd⟩
    have m1 : μ ∣ (π ^ 4).re := hcμ4.dvd_of_dvd_mul_left r1
    have m2 : μ ∣ (π ^ 4).im := by
      have : μ ∣ d₄ * (p : ℤ) ^ 2 * (π ^ 4).im := by
        have e : d₄ * (p : ℤ) ^ 2 * (π ^ 4).im =
            4 * d₁ * (π ^ 4).im * (π ^ 4).re - (4 * d₁ * (π ^ 4).re * (π ^ 4).im -
              d₄ * (p : ℤ) ^ 2 * (π ^ 4).im) := by ring
        rw [e]
        exact dvd_sub (dvd_mul_of_dvd_right m1 _) r2
      exact hcμ4.dvd_of_dvd_mul_left this
    have m3 : μ ∣ (p : ℤ) ^ 4 := by
      rw [← hxn]
      exact dvd_sub (dvd_mul_of_dvd_left m1 _) (dvd_mul_of_dvd_right m2 _)
    have hu : IsUnit μ := (hcμ.pow_right (n := 4)).isUnit_of_dvd' (dvd_refl μ) m3
    have hμ1 : μ * μ = 1 := by
      rcases Int.isUnit_iff.mp hu with rfl | rfl <;> norm_num
    -- `π̄⁶ ∣ σ̄^(4l) − c π⁸`, `c = μ d₁`
    have hcong : star π ^ 6 ∣ star σ ^ (2 * (2 * l)) - ((μ * d₁ : ℤ) : GaussianInt) * π ^ 8 := by
      refine ⟨(μ : GaussianInt) * (d₄ * π ^ 2 - d₂ * star π ^ 2), ?_⟩
      have hμ1' : (μ : GaussianInt) * μ = 1 := by exact_mod_cast hμ1
      push_cast
      linear_combination (-(μ : GaussianInt)) * h - star σ ^ (2 * (2 * l)) * hμ1'
    obtain ⟨κ, hκ, hκn⟩ : ∃ κ : GaussianInt, κ * κ = ((μ * d₁ : ℤ) : GaussianInt) ∧ κ.norm = 1 := by
      have hc : μ * d₁ = 1 ∨ μ * d₁ = -1 := by
        rcases Int.isUnit_iff.mp hu with rfl | rfl <;> rcases hd₁ with rfl | rfl <;> norm_num
      rcases hc with hc | hc
      · exact ⟨1, by rw [hc]; norm_num, Zsqrtd.norm_one⟩
      · exact ⟨gi, by rw [hc, gi_mul_gi]; norm_num, by decide⟩
    have hFF : star π ^ 6 ∣ (star σ ^ (2 * l) - κ * π ^ 4) * (star σ ^ (2 * l) + κ * π ^ 4) := by
      have e : (star σ ^ (2 * l) - κ * π ^ 4) * (star σ ^ (2 * l) + κ * π ^ 4) =
          star σ ^ (2 * (2 * l)) - ((μ * d₁ : ℤ) : GaussianInt) * π ^ 8 := by
        linear_combination (-(π ^ 8)) * hκ
      rw [e]
      exact hcong
    have hπs := prime_star hπ
    have hsp := split_star hπa hp
    have nσ : ¬star π ∣ star σ := fun hd' =>
      hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inl (star_dvd_star.mp hd')))
    have nσ' : ¬π ∣ star σ := fun hd' => hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inr hd'))
    have hnot : ¬(star π ∣ star σ ^ (2 * l) - κ * π ^ 4 ∧ star π ∣ star σ ^ (2 * l) + κ * π ^ 4) := by
      rintro ⟨d1, d2⟩
      have h2s : star π ∣ 2 * star σ ^ (2 * l) := by
        have := dvd_add d1 d2
        rwa [show star σ ^ (2 * l) - κ * π ^ 4 + (star σ ^ (2 * l) + κ * π ^ 4) = 2 * star σ ^ (2 * l) by ring] at this
      rcases hπs.dvd_or_dvd h2s with h2 | h2
      · exact split_not_dvd_two hπs hsp.1 h2
      · exact nσ (hπs.dvd_of_dvd_pow h2)
    have hne : ∀ s : GaussianInt, s = 1 ∨ s = -1 → star σ ^ (2 * l) + s * κ * π ^ 4 ≠ 0 := by
      intro s hs h0
      apply nσ'
      have e : star σ ^ (2 * l) = -(s * κ) * π ^ 4 := by linear_combination h0
      have : π ∣ star σ ^ (2 * l) := by
        rw [e]
        exact dvd_mul_of_dvd_right (dvd_pow_self π (by norm_num)) _
      exact hπ.dvd_of_dvd_pow this
    have hbound : ∀ s : GaussianInt, s = 1 ∨ s = -1 →
        star π ^ 6 ∣ star σ ^ (2 * l) + s * κ * π ^ 4 → False := by
      intro s hs hdv
      have h1 := norm_ge_of_dvd hsp.2 (hne s hs) hdv
      have h2 := norm_add2_le (star σ ^ (2 * l)) (s * κ * π ^ 4)
      have hsn : s.norm = 1 := by rcases hs with rfl | rfl <;> decide
      rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, hsn, hκn, (norm_split_pow hq (2 * l)).2,
        (norm_split_pow hp 4).1] at h2
      have h6 : (p : ℤ) ^ 6 ≤ 2 * ((q : ℤ) ^ (2 * l) + (p : ℤ) ^ 4) := by linarith
      nlinarith [mul_le_mul_of_nonneg_right hp2' (le_of_lt (pow_pos hp0 4))]
    by_cases h1 : star π ∣ star σ ^ (2 * l) - κ * π ^ 4
    · have h2 : ¬star π ∣ star σ ^ (2 * l) + κ * π ^ 4 := fun h2 => hnot ⟨h1, h2⟩
      have hcop : IsCoprime (star π ^ 6) (star σ ^ (2 * l) + κ * π ^ 4) :=
        IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπs).mpr h2)
      have := hcop.dvd_of_dvd_mul_right hFF
      exact hbound (-1) (Or.inr rfl) (by rw [show star σ ^ (2 * l) + -1 * κ * π ^ 4 =
        star σ ^ (2 * l) - κ * π ^ 4 by ring]; exact this)
    · have hcop : IsCoprime (star π ^ 6) (star σ ^ (2 * l) - κ * π ^ 4) :=
        IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπs).mpr h1)
      have := hcop.dvd_of_dvd_mul_left hFF
      exact hbound 1 (Or.inl rfl) (by rw [show star σ ^ (2 * l) + 1 * κ * π ^ 4 =
        star σ ^ (2 * l) + κ * π ^ 4 by ring]; exact this)
  · -- cos–sin type: `p² ∣ Im σ^(4l)`
    have hI : μ * (σ ^ (2 * (2 * l))).im = d₄ * (p : ℤ) ^ 2 * (π ^ 4).im := by
      linear_combination him - 2 * ((π ^ 4).re * (π ^ 4).im) * hd
    have hdv : (p : ℤ) ^ 2 ∣ μ * (σ ^ (2 * (2 * l))).im := ⟨d₄ * (π ^ 4).im, by rw [hI]; ring⟩
    have hdv' : (p : ℤ) ^ 2 ∣ (σ ^ (2 * (2 * l))).im := hcopμ.dvd_of_dvd_mul_left hdv
    have h4 : σ ^ (2 * (2 * l)) = (σ ^ (2 * l)) ^ 2 := by ring
    obtain ⟨-, him4⟩ := re_im_ne_zero hσ hσa (D := 2 * l) (by omega)
    rw [h4, im_sq] at him4 hdv'
    have hcop2 : IsCoprime ((p : ℤ) ^ 2) 2 :=
      IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hp2)
    have hdv2 := hcop2.dvd_of_dvd_mul_left hdv'
    have hre2 : (σ ^ (2 * l)).re ≠ 0 := fun h0 => him4 (by rw [h0]; ring)
    have him2 : (σ ^ (2 * l)).im ≠ 0 := fun h0 => him4 (by rw [h0]; ring)
    have hn1 := not_dvd_re_im hπ hπa hpp hqp hpq hp hq l
    have hσn : (σ ^ l).norm = (q : ℤ) ^ l := (norm_split_pow hq l).1
    have h2l : σ ^ (2 * l) = (σ ^ l) ^ 2 := by ring
    have hP4 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ l := by
      rcases pow_dvd_or_of_mul hpZ hdv2 (not_dvd_re_im hπ hπa hpp hqp hpq hp hq (2 * l))
        with h' | h'
      · rw [h2l] at h' hre2
        have := hgA_re hpZ hp2 hn1 hre2 h'
        rw [hσn] at this
        nlinarith
      · rw [h2l] at h' him2
        have := hgA_im hpZ hp2 hn1 him2 h'
        rw [hσn] at this
        nlinarith [pow_pos hq0 l]
    have e2l : (q : ℤ) ^ (2 * l) = (q : ℤ) ^ l * (q : ℤ) ^ l := by ring
    rw [e2l] at hsize
    have hQ := pow_pos hq0 l
    have hq6 : (q : ℤ) ^ l < 6 := by nlinarith
    nlinarith

/-- **Theorem Hg21 on the σ-side** (`K = 4`, `L = 2l`, third vector `gW(A, 2l)`, `A ∈ {1, 3}`). -/
theorem hg21_sigma_side {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {l : ℕ} (hl : 1 ≤ l) {A : ℕ} (hA : A = 1 ∨ A = 3)
    {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1) (hε₃ : ε₃ = 1 ∨ ε₃ = -1)
    (h : ε₁ * (gW π σ 4 (2 * l) 4 (2 * l)).im + ε₂ * (gW π σ 4 (2 * l) 4 0).im +
      ε₃ * (gW π σ 4 (2 * l) A (2 * l)).im = 0) :
    False := by
  obtain ⟨μ, hU⟩ := lemmaX_sigma π σ hσ hσa 4 (2 * l) A h
  rcases hA with rfl | rfl
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    exact hg21_core hπ hπa hσ hσa hpp hqp hp5 hpq hp hq hl hε₁ hε₂ hε₃ hU
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    have hs := congrArg star hU
    simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
    obtain ⟨hσa', hq'⟩ := split_star hσa hq
    refine hg21_core hπ hπa (prime_star hσ) hσa' hpp hqp hp5 hpq hp hq' hl (sgn_neg hε₂)
      (sgn_neg hε₁) hε₃ (μ := μ) ?_
    rw [star_star]
    push_cast
    linear_combination hs

/-! ### The end games for `L = 2`, `K ∈ {2, 4}` -/

theorem five_le {p : ℕ} (hp : p.Prime) (hp1 : p % 4 = 1) : 5 ≤ p := by
  have := hp.two_le
  omega

theorem num_side {X Y : ℤ} (hX : 25 ≤ X) (h1 : X ^ 2 ≤ 9 * Y) (h2 : Y < 2 * X) : False := by
  nlinarith [mul_le_mul_of_nonneg_left hX (by linarith : (0 : ℤ) ≤ X)]

theorem num_side' {q P : ℤ} (hq : 25 ≤ q ^ 2) (h1 : q ^ 4 ≤ 9 * P) (h2 : P < 2 * q ^ 2) : False := by
  nlinarith [mul_le_mul_of_nonneg_left hq (sq_nonneg q)]

theorem num_int {p q : ℤ} (hq : 25 ≤ q ^ 2) (h1 : p ^ 4 < 2 * q ^ 2) (h2 : q ^ 4 < 2 * p ^ 4) :
    False := by
  nlinarith [mul_le_mul_of_nonneg_left hq (sq_nonneg q)]

/-- **`Endgame2a K 2` for `K = 2, 4`** (shape 2a for `e = pq` and `e = p²q`). -/
theorem endgame2a_L2 {K : ℕ} (hK : K = 2 ∨ K = 4) : Endgame2a K 2 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq a b ha hb hnc _ ε₁ ε₂ ε₃ hε₁ hε₂ hε₃ h
  have hp5 := five_le hpp hp1
  have hq5 := five_le hqp hq1
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hq5' : (5 : ℤ) ≤ q := by exact_mod_cast hq5
  have hK0 : 0 < K := by omega
  have hp2 : (25 : ℤ) ≤ (p : ℤ) ^ 2 := by nlinarith
  have hq2 : (25 : ℤ) ≤ (q : ℤ) ^ 2 := by nlinarith
  have hpK : (25 : ℤ) ≤ (p : ℤ) ^ K := by
    rcases hK with rfl | rfl
    · exact hp2
    · linarith [le_pow_four hp5']
  have e2K : (p : ℤ) ^ (2 * K) = ((p : ℤ) ^ K) ^ 2 := by rw [← pow_mul, mul_comm]
  by_cases hac : a = 0 ∨ a = K
  · -- π-side: `b = 1`; normalise to `gW(K, 1)`: Lemma X at `π` and the first step at `σ`
    have hb1 : b = 1 := by
      have : ¬(b = 0 ∨ b = 2) := fun hb' => hnc ⟨hac, hb'⟩
      omega
    subst hb1
    obtain ⟨ε, hε, hrel⟩ : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧
        ε₁ * (gW π σ K 2 K 2).im + ε₂ * (gW π σ K 2 K 0).im + ε * (gW π σ K 2 K 1).im = 0 := by
      rcases hac with rfl | rfl
      · refine ⟨-ε₃, sgn_neg hε₃, ?_⟩
        have f := im_gW_flip π σ (le_refl K) (show 1 ≤ 2 by norm_num)
        rw [Nat.sub_self, show (2 : ℕ) - 1 = 1 by rfl] at f
        linear_combination h - ε₃ * f
      · exact ⟨ε₃, hε₃, h⟩
    have S := size_T hπ hπa hσ hσa hp hq (K := K) (show 0 < 1 by norm_num)
      (show 1 < 2 by norm_num) hε₁ hε₂ hε hrel
    have F := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq hK0 (b := 1)
      (show 1 < 2 by norm_num) hε₁ hε₂ hrel
    have S' : ((p : ℤ) ^ K) ^ 2 ≤ 9 * (q : ℤ) ^ 4 := by rw [← e2K]; exact S
    have F' : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ K := F
    exact num_side hpK S' F'
  · have ha0 : 0 < a := by omega
    have haK : a < K := by omega
    by_cases hbc : b = 0 ∨ b = 2
    · -- σ-side: normalise to `gW(A, 2)`
      obtain ⟨A, ε, hA0, hAK, hε, hrel⟩ : ∃ (A : ℕ) (ε : ℤ), 0 < A ∧ A < K ∧ (ε = 1 ∨ ε = -1) ∧
          ε₁ * (gW π σ K 2 K 2).im + ε₂ * (gW π σ K 2 K 0).im + ε * (gW π σ K 2 A 2).im = 0 := by
        rcases hbc with rfl | rfl
        · refine ⟨K - a, -ε₃, by omega, by omega, sgn_neg hε₃, ?_⟩
          have f := im_gW_flip π σ (Nat.sub_le K a) (le_refl 2)
          rw [Nat.sub_sub_self haK.le, Nat.sub_self] at f
          linear_combination h - ε₃ * f
        · exact ⟨a, ε₃, ha0, haK, hε₃, h⟩
      have U := size_U hπ hπa hσ hσa hp hq (L := 2) hA0 hAK hε₁ hε₂ hε hrel
      have F := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 2 by norm_num) hAK
        hε₁ hε₂ hrel
      rcases hK with rfl | rfl
      · have hA1 : A = 1 := by omega
        subst hA1
        have U' : (q : ℤ) ^ 4 ≤ 9 * (p : ℤ) ^ 4 := U
        have F' : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := F
        exact num_side' hq2 U' F'
      · interval_cases A
        · exact hg21_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (l := 1) le_rfl (Or.inl rfl)
            hε₁ hε₂ hε hrel
        · have U' : (q : ℤ) ^ 4 ≤ 9 * (p : ℤ) ^ 8 := U
          have F' : (p : ℤ) ^ 8 < 2 * (q : ℤ) ^ 2 := F
          exact num_side' hq2 U' F'
        · exact hg21_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (l := 1) le_rfl (Or.inr rfl)
            hε₁ hε₂ hε hrel
    · -- interior: `b = 1`; the first steps at `π` and at `σ`
      have hb1 : b = 1 := by omega
      subst hb1
      have F1 := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 2 by norm_num) haK
        hε₁ hε₂ h
      have F2 := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq hK0 (b := 1)
        (show 1 < 2 by norm_num) hε₁ hε₂ h
      have hle : p ^ 4 ≤ p ^ (2 * (2 * min a (K - a))) :=
        Nat.pow_le_pow_right hpp.pos (by omega)
      have hle' : (p : ℤ) ^ 4 ≤ (p : ℤ) ^ (2 * (2 * min a (K - a))) := by exact_mod_cast hle
      have G1 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := lt_of_le_of_lt hle' F1
      have F2' : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ K := F2
      have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 4 := by
        rcases hK with rfl | rfl
        · nlinarith
        · exact F2'
      exact num_int hq2 G1 G2

/-- **`Endgame2b K 2` for `K = 2, 4`** (shape 2b for `e = pq` and `e = p²q`): the first steps at
`π` and at `σ` (Lemma S) give `p² < q` and `q² < p³`. -/
theorem endgame2b_L2 {K : ℕ} (hK : K = 2 ∨ K = 4) : Endgame2b K 2 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp _ _ hpq hp hq A B b₀ hA0 hAK hB0 hBL hb₀ ε₁ ε₂ ε₃ hε₁ hε₂
    hε₃ h
  have hB1 : B = 1 := by omega
  subst hB1
  have F1 := first_pi_2b hπ hπa hσ hσa hpp hqp hpq hp hq hB0 hBL hb₀ hε₁ hε₂ h
  have F2 := first_sigma_2b hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hb₀ hε₁ hε₃ h
  have F1' : p ^ (2 * min A (K - A)) < q := by
    have := F1
    rwa [show (2 : ℕ) - 1 = 1 by rfl, pow_one] at this
  have F2' : q ^ 2 < p ^ (K - 1) := F2
  have G1 : p ^ 2 < q := lt_of_le_of_lt (Nat.pow_le_pow_right hpp.pos (by omega)) F1'
  have G2 : q ^ 2 < p ^ 3 := lt_of_lt_of_le F2' (Nat.pow_le_pow_right hpp.pos (by omega))
  have G3 : (p ^ 2) ^ 2 < q ^ 2 := Nat.pow_lt_pow_left G1 (by norm_num)
  have G4 : p ^ 3 ≤ p ^ (2 * 2) := Nat.pow_le_pow_right hpp.pos (by norm_num)
  rw [← pow_mul] at G3
  exact absurd (lt_of_lt_of_le (G3.trans G2) G4) (lt_irrefl _)

/-- The end games needed for `SevenTwoPrimeBounded k₀ 1`, `k₀ ≤ 2`. -/
theorem endgames_small {k₀ : ℕ} (hk₀ : k₀ ≤ 2) : ∀ k l : ℕ, 1 ≤ k → k ≤ k₀ → 1 ≤ l → l ≤ 1 →
    Endgame2a (2 * k) (2 * l) ∧ Endgame2b (2 * k) (2 * l) := by
  intro k l hk1 hk2 hl1 hl2
  have hl : l = 1 := by omega
  subst hl
  have hK : 2 * k = 2 ∨ 2 * k = 4 := by omega
  exact ⟨endgame2a_L2 hK, endgame2b_L2 hK⟩

/-- **S2(d): no hourglass has centre root `m·pq`** (`p ≠ q` primes `≡ 1 (mod 4)`, no prime
`≡ 1 (mod 4)` in `m`). -/
theorem seven_pq : SevenTwoPrimeBounded 1 1 := bounded_of_endgames (endgames_small (by norm_num))

/-- **Theorem Hg21: no hourglass has centre root `m·p²q`** (nor `m·pq`, `m·p`, `m·p²`, `m·q`, `m`;
`p ≠ q` primes `≡ 1 (mod 4)`, no prime `≡ 1 (mod 4)` in `m`). With the primes named the other way
round this also excludes `m·pq²`. A necessary condition on a hypothetical hourglass; nothing open is
decided. -/
theorem seven_p2q : SevenTwoPrimeBounded 2 1 := bounded_of_endgames (endgames_small le_rfl)

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.lemmaA
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_pi_2a
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_sigma_2a
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_pi_2b
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_sigma_2b
#print axioms MagicSquareOfSquares.SevenTwoPrimes.size_T
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg21_core
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg21_sigma_side
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2a_L2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2b_L2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_pq
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_p2q
