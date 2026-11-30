import MagicSquareOfSquares.SevenTwoPrimesSmall

/-!
# Seven squares, two primes: no centre root `p^k q^l` with `k, l ≤ 2`

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

**What is proved here.**
* `lemmaA_im`: the sharper case of Lemma HgA (`SEVEN_TWO_PRIMES.md` §2, "Im, `u` even"): if
  `π^N ∣ σ^(4D) − σ̄^(4D)` then `p^(2N) < 2 q^D`. `first_pi_2a_im`, `first_sigma_2a_im`: the first
  steps of shape 2a with this bound for the type that makes the binomial an imaginary part (S2's
  (A2a): cos–sin at `π`, sin–cos at `σ`).
* `first_pi_2b'`, `first_sigma_2b'`: the first steps of shape 2b with Lemma HgA in place of Lemma S:
  `p^(4 min(A, K − A)) < 2 q^(L − 1)` and the mirror.
* `endgame2a_swap`, `endgame2b_swap`: the end games are symmetric under the exchange of the two
  primes (`gW_swap`), so `(K, L) = (2, 4)` follows from `(4, 2)`.
* `endgame2a_44`, `endgame2b_44`: the end games for `e = p²q²` (`K = L = 4`): the side vectors
  `(2, 0)`, `(0, 2)` by Lemma X sizes and a first step, the side vectors `(±1, 2)`, `(2, ±1)` by the
  core of Theorem Hg21 for `l = 2` (`hg21_core`, σ-side; π-side by the exchange of the primes),
  interior vectors by the two first steps (type-refined), shape 2b by the two first steps.
* `seven_p2q2 : SevenTwoPrimeBounded 2 2`: no hourglass has a centre root `m·p^k·q^l` with
  `k, l ≤ 2` (`p ≠ q` primes `≡ 1 (mod 4)`, no prime `≡ 1 (mod 4)` in `m`). This is four of the ten
  exponent pairs of Theorem Hg5 (`(1,1)`, `(2,1)`, `(1,2)`, `(2,2)`); `(3,1)`, `(1,3)`, `(3,2)`, `(2,3)`,
  `(4,1)`, `(1,4)` are not done here (they are in `SevenTwoPrimesP3Q.lean`, `SevenTwoPrimesP4Q.lean` and
  `SevenTwoPrimesP3Q2.lean`; `seven_hg5` covers every `k + l ≤ 5`).

**This proves nothing open.** These are necessary conditions on a hypothetical hourglass.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes
  MagicSquareOfSquares.NineTwoPrimes

/-! ### Lemma HgA, imaginary type with an even exponent -/

/-- **Lemma HgA, `Im` with even exponent.** If `π^N ∣ σ^(4D) − σ̄^(4D)` (`D ≥ 1`, `p ≠ q`), then
`p^(2N) < 2 q^D`. -/
theorem lemmaA_im {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {N D : ℕ} (hD : D ≠ 0)
    (h : π ^ N ∣ σ ^ (2 * (2 * D)) - star σ ^ (2 * (2 * D))) :
    (p : ℤ) ^ (2 * N) < 2 * (q : ℤ) ^ D := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hcop2 : IsCoprime ((p : ℤ) ^ N) 2 :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hp2)
  obtain ⟨-, him⟩ := re_im_ne_zero hσ hσa (D := 2 * D) (by omega)
  have e : σ ^ (2 * (2 * D)) - star σ ^ (2 * (2 * D)) =
      gi * ((2 * (σ ^ (2 * (2 * D))).im : ℤ) : GaussianInt) := by
    rw [← star_pow]
    apply Zsqrtd.ext
    · simp only [Zsqrtd.re_sub, Zsqrtd.re_mul, Zsqrtd.re_star,
        Zsqrtd.re_intCast, Zsqrtd.im_intCast, gi]
      ring
    · simp only [Zsqrtd.im_sub, Zsqrtd.im_mul, Zsqrtd.im_star,
        Zsqrtd.re_intCast, Zsqrtd.im_intCast, gi]
      ring
  rw [e] at h
  have hd' : π ^ N ∣ ((2 * (σ ^ (2 * (2 * D))).im : ℤ) : GaussianInt) := by
    have := h.mul_left (-gi)
    rwa [show -gi * (gi * ((2 * (σ ^ (2 * (2 * D))).im : ℤ) : GaussianInt)) =
      ((2 * (σ ^ (2 * (2 * D))).im : ℤ) : GaussianInt) by
        rw [← mul_assoc, show -gi * gi = 1 by decide, one_mul]] at this
  have hz := (pow_dvd_intCast_iff_of_split hπ hπa hp _ N).mp hd'
  have hz' := hcop2.dvd_of_dvd_mul_left hz
  have hw : σ ^ (2 * (2 * D)) = (σ ^ (2 * D)) ^ 2 := by ring
  rw [hw, im_sq] at hz' him
  have hz2 := hcop2.dvd_of_dvd_mul_left hz'
  have hre2 : (σ ^ (2 * D)).re ≠ 0 := fun h0 => him (by rw [h0]; ring)
  have him2 : (σ ^ (2 * D)).im ≠ 0 := fun h0 => him (by rw [h0]; ring)
  have hw2 : σ ^ (2 * D) = (σ ^ D) ^ 2 := by ring
  have hn := not_dvd_re_im hπ hπa hpp hqp hpq hp hq D
  have hnorm : (σ ^ D).norm = (q : ℤ) ^ D := (norm_split_pow hq D).1
  have hq0 : (0 : ℤ) < (q : ℤ) ^ D := pow_pos (by exact_mod_cast hqp.pos) D
  rw [show (p : ℤ) ^ (2 * N) = ((p : ℤ) ^ N) ^ 2 by rw [← pow_mul, mul_comm]]
  rcases pow_dvd_or_of_mul hpZ hz2 (not_dvd_re_im hπ hπa hpp hqp hpq hp hq (2 * D)) with h' | h'
  · rw [hw2] at h' hre2
    have := hgA_re hpZ hp2 hn hre2 h'
    rw [hnorm] at this
    exact this
  · rw [hw2] at h' him2
    have := hgA_im hpZ hp2 hn him2 h'
    rw [hnorm] at this
    linarith

/-- **First step at `π`, shape 2a, imaginary type** (`ε₁ = −ε₂`, `L = 2l`):
`p^(4 min(a, K − a)) < 2 q^l`. -/
theorem first_pi_2a_im {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K l a b : ℕ} (hl : 0 < l) (haK : a < K)
    {ε₁ ε₂ ε₃ : ℤ} (hε₂ : ε₂ = 1 ∨ ε₂ = -1) (he : ε₁ = -ε₂)
    (h : ε₁ * (gW π σ K (2 * l) K (2 * l)).im + ε₂ * (gW π σ K (2 * l) K 0).im +
      ε₃ * (gW π σ K (2 * l) a b).im = 0) :
    (p : ℤ) ^ (2 * (2 * min a (K - a))) < 2 * (q : ℤ) ^ l := by
  have r : ε₁ * (π ^ (2 * K) * (σ ^ (2 * (2 * l)) * star σ ^ (2 * (2 * l - 2 * l)))).im +
      ε₂ * (π ^ (2 * K) * (σ ^ (2 * 0) * star σ ^ (2 * (2 * l - 0)))).im +
      ε₃ * (π ^ (2 * a) * star π ^ (2 * (K - a)) *
        (σ ^ (2 * b) * star σ ^ (2 * (2 * l - b)))).im = 0 := by
    rw [← gW_K, ← gW_K]
    exact h
  have hb' := binom_pi hπ hπa (g := min a (K - a)) (by omega) (min_le_left _ _) (min_le_right _ _) r
  have e : (ε₁ : GaussianInt) * star (σ ^ (2 * (2 * l)) * star σ ^ (2 * (2 * l - 2 * l))) +
      (ε₂ : GaussianInt) * star (σ ^ (2 * 0) * star σ ^ (2 * (2 * l - 0))) =
      (ε₁ : GaussianInt) * star σ ^ (2 * (2 * l)) + ε₂ * σ ^ (2 * (2 * l)) := by
    simp only [star_mul', star_pow, star_star, Nat.sub_self, Nat.sub_zero]
    ring
  rw [e] at hb'
  have hb2 : π ^ (2 * min a (K - a)) ∣ σ ^ (2 * (2 * l)) - star σ ^ (2 * (2 * l)) := by
    have e2 : σ ^ (2 * (2 * l)) - star σ ^ (2 * (2 * l)) = (ε₂ : GaussianInt) *
        ((ε₁ : GaussianInt) * star σ ^ (2 * (2 * l)) + ε₂ * σ ^ (2 * (2 * l))) := by
      rw [he]
      rcases hε₂ with rfl | rfl <;> push_cast <;> ring
    rw [e2]
    exact hb'.mul_left _
  exact lemmaA_im hπ hπa hσ hσa hpp hqp hpq hp hq (by omega) hb2

/-- **First step at `σ`, shape 2a, imaginary type** (`ε₁ = ε₂`, `K = 2k`):
`q^(4 min(b, L − b)) < 2 p^k`. -/
theorem first_sigma_2a_im {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {k L a b : ℕ} (hk : 0 < k) (hbL : b < L)
    {ε₁ ε₂ ε₃ : ℤ} (hε₂ : ε₂ = 1 ∨ ε₂ = -1) (he : ε₁ = ε₂)
    (h : ε₁ * (gW π σ (2 * k) L (2 * k) L).im + ε₂ * (gW π σ (2 * k) L (2 * k) 0).im +
      ε₃ * (gW π σ (2 * k) L a b).im = 0) :
    (q : ℤ) ^ (2 * (2 * min b (L - b))) < 2 * (p : ℤ) ^ k := by
  obtain ⟨s1, s2, -, -⟩ := swap_ims π σ (2 * k) L 0 0
  have e3 : (gW π σ (2 * k) L a b).im = (gW σ π L (2 * k) b a).im := by rw [gW_swap]
  have hs : ε₁ * (gW σ π L (2 * k) L (2 * k)).im + (-ε₂) * (gW σ π L (2 * k) L 0).im +
      ε₃ * (gW σ π L (2 * k) b a).im = 0 := by
    linear_combination h - ε₁ * s1 - ε₂ * s2 - ε₃ * e3
  exact first_pi_2a_im hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hk hbL (sgn_neg hε₂)
    (by rw [he]; ring) hs

/-! ### Shape 2b with Lemma HgA -/

/-- **First step at `π`, shape 2b, with Lemma HgA:** `p^(4 min(A, K − A)) < 2 q^(L − 1)`. -/
theorem first_pi_2b' {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B b₀ : ℕ} (hB0 : 0 < B) (hBL : B < L)
    (hb₀ : b₀ = 0 ∨ b₀ = L) {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1)
    (h : ε₁ * (gW π σ K L K b₀).im + ε₂ * (gW π σ K L K B).im + ε₃ * (gW π σ K L A L).im = 0) :
    (p : ℤ) ^ (2 * (2 * min A (K - A))) < 2 * (q : ℤ) ^ (L - 1) := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have hmono : ∀ D : ℕ, D ≤ L - 1 → (q : ℤ) ^ D ≤ (q : ℤ) ^ (L - 1) := by
    intro D hD
    have := Nat.pow_le_pow_right hqp.pos hD
    exact_mod_cast this
  rcases hb₀ with h0 | h0
  · rw [h0] at h
    have b1 := bin23 hπ hπa (e₂ := ε₁) (e₃ := ε₂) (e₄ := ε₃) h
    have E := Ep_of23 hBL.le hε₁ hε₂ (hcop (2 * (L - B))).1 b1
    have := lemmaA hπ hπa hσ hσa hpp hqp hpq hp hq (by omega) E
    linarith [hmono B (by omega)]
  · rw [h0] at h
    have b1 := bin13 hπ hπa (e₁ := ε₁) (e₃ := ε₂) (e₄ := ε₃) h
    have E := Ep_of13 hBL.le hε₁ hε₂ (hcop (2 * B)).2 b1
    have := lemmaA hπ hπa hσ hσa hpp hqp hpq hp hq (by omega) E
    linarith [hmono (L - B) (by omega)]

/-- **First step at `σ`, shape 2b, with Lemma HgA** (the mirror):
`q^(4 min(B, L − B)) < 2 p^(K − 1)`. -/
theorem first_sigma_2b' {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B b₀ : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hb₀ : b₀ = 0 ∨ b₀ = L) {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₃ : ε₃ = 1 ∨ ε₃ = -1)
    (h : ε₁ * (gW π σ K L K b₀).im + ε₂ * (gW π σ K L K B).im + ε₃ * (gW π σ K L A L).im = 0) :
    (q : ℤ) ^ (2 * (2 * min B (L - B))) < 2 * (p : ℤ) ^ (K - 1) := by
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ K L A B
  rcases hb₀ with h0 | h0
  · rw [h0] at h
    have hs : (-ε₁) * (gW σ π L K L 0).im + ε₃ * (gW σ π L K L A).im +
        ε₂ * (gW σ π L K B K).im = 0 := by
      linear_combination h - ε₁ * s2 - ε₂ * s3 - ε₃ * s4
    exact first_pi_2b' hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hA0 hAK (Or.inl rfl)
      (sgn_neg hε₁) hε₃ hs
  · rw [h0] at h
    have hs : ε₁ * (gW σ π L K L K).im + ε₃ * (gW σ π L K L A).im +
        ε₂ * (gW σ π L K B K).im = 0 := by
      linear_combination h - ε₁ * s1 - ε₂ * s3 - ε₃ * s4
    exact first_pi_2b' hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hA0 hAK (Or.inr rfl) hε₁ hε₃ hs

/-! ### The exchange of the two primes -/

/-- The end game of shape 2a is symmetric in the two primes. -/
theorem endgame2a_swap {K L : ℕ} (H : Endgame2a K L) : Endgame2a L K := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq a b ha hb hnc him ε₁ ε₂ ε₃ hε₁ hε₂ hε₃ h
  have e1 : (gW π σ L K L K).im = (gW σ π K L K L).im := by rw [gW_swap π σ L K L K]
  have e2 : (gW π σ L K L 0).im = -(gW σ π K L K 0).im := by
    rw [gW_swap π σ L K L 0]
    have f := im_gW_flip σ π (le_refl K) (Nat.zero_le L)
    rw [Nat.sub_self, Nat.sub_zero] at f
    exact f
  have e3 : (gW π σ L K a b).im = (gW σ π K L b a).im := by rw [gW_swap π σ L K a b]
  refine H σ π q p hσ hσa hπ hπa hqp hpp hq1 hp1 (Ne.symm hpq) hq hp b a hb ha ?_ ?_ ε₁ (-ε₂) ε₃
    hε₁ (sgn_neg hε₂) hε₃ ?_
  · rintro ⟨h1, h2⟩
    exact hnc ⟨h2, h1⟩
  · rw [← e3]
    exact him
  · linear_combination h - ε₁ * e1 - ε₂ * e2 - ε₃ * e3

/-- The end game of shape 2b is symmetric in the two primes. -/
theorem endgame2b_swap {K L : ℕ} (H : Endgame2b K L) : Endgame2b L K := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq A B b₀ hA0 hAK hB0 hBL hb₀ ε₁ ε₂ ε₃ hε₁ hε₂
    hε₃ h
  have e2 : (gW π σ L K L B).im = (gW σ π K L B L).im := by rw [gW_swap π σ L K L B]
  have e3 : (gW π σ L K A K).im = (gW σ π K L K A).im := by rw [gW_swap π σ L K A K]
  rcases hb₀ with h0 | h0
  · rw [h0] at h
    have e1 : (gW π σ L K L 0).im = -(gW σ π K L K 0).im := by
      rw [gW_swap π σ L K L 0]
      have f := im_gW_flip σ π (le_refl K) (Nat.zero_le L)
      rw [Nat.sub_self, Nat.sub_zero] at f
      exact f
    exact H σ π q p hσ hσa hπ hπa hqp hpp hq1 hp1 (Ne.symm hpq) hq hp B A 0 hB0 hBL hA0 hAK
      (Or.inl rfl) (-ε₁) ε₃ ε₂ (sgn_neg hε₁) hε₃ hε₂
      (by linear_combination h - ε₁ * e1 - ε₂ * e2 - ε₃ * e3)
  · rw [h0] at h
    have e1 : (gW π σ L K L K).im = (gW σ π K L K L).im := by rw [gW_swap π σ L K L K]
    exact H σ π q p hσ hσa hπ hπa hqp hpp hq1 hp1 (Ne.symm hpq) hq hp B A L hB0 hBL hA0 hAK
      (Or.inr rfl) ε₁ ε₃ ε₂ hε₁ hε₃ hε₂ (by linear_combination h - ε₁ * e1 - ε₂ * e2 - ε₃ * e3)

/-! ### The end games for `e = p²q²` -/

theorem num_int2 {p q : ℤ} (hp : 25 ≤ p ^ 2) (h1 : p ^ 4 < 2 * q ^ 4) (h2 : q ^ 4 < 2 * p ^ 2) :
    False := by
  nlinarith [mul_le_mul_of_nonneg_left hp (sq_nonneg p)]

theorem num_23 {p q : ℕ} (hp : 5 ≤ p) (hq : 5 ≤ q) (h1 : p ^ 4 < 2 * q ^ 3)
    (h2 : q ^ 4 < 2 * p ^ 3) : False := by
  rcases le_total p q with h | h
  · have h3 := Nat.pow_le_pow_left h 3
    have e : q ^ 4 = q ^ 3 * q := by ring
    have h5 := Nat.mul_le_mul_left (q ^ 3) hq
    have h0 : 0 < q ^ 3 := pow_pos (by omega) 3
    linarith
  · have h3 := Nat.pow_le_pow_left h 3
    have e : p ^ 4 = p ^ 3 * p := by ring
    have h5 := Nat.mul_le_mul_left (p ^ 3) hp
    have h0 : 0 < p ^ 3 := pow_pos (by omega) 3
    linarith

/-- **`Endgame2a 4 4`** (shape 2a for `e = p²q²`). -/
theorem endgame2a_44 : Endgame2a 4 4 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq a b ha hb hnc _ ε₁ ε₂ ε₃ hε₁ hε₂ hε₃ h
  have hp5 := five_le hpp hp1
  have hq5 := five_le hqp hq1
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hq5' : (5 : ℤ) ≤ q := by exact_mod_cast hq5
  have hp2 : (25 : ℤ) ≤ (p : ℤ) ^ 2 := by nlinarith
  have hq2 : (25 : ℤ) ≤ (q : ℤ) ^ 2 := by nlinarith
  have hp4 : (25 : ℤ) ≤ (p : ℤ) ^ 4 := by linarith [le_pow_four hp5']
  have hq4 : (25 : ℤ) ≤ (q : ℤ) ^ 4 := by linarith [le_pow_four hq5']
  by_cases hac : a = 0 ∨ a = 4
  · -- π-side: normalise to `gW(4, B)`, `0 < B < 4`
    have hb0 : 0 < b ∧ b < 4 := by
      have : ¬(b = 0 ∨ b = 4) := fun hb' => hnc ⟨hac, hb'⟩
      omega
    obtain ⟨B, ε, hB0, hBL, hε, hrel⟩ : ∃ (B : ℕ) (ε : ℤ), 0 < B ∧ B < 4 ∧ (ε = 1 ∨ ε = -1) ∧
        ε₁ * (gW π σ 4 4 4 4).im + ε₂ * (gW π σ 4 4 4 0).im + ε * (gW π σ 4 4 4 B).im = 0 := by
      rcases hac with rfl | rfl
      · refine ⟨4 - b, -ε₃, by omega, by omega, sgn_neg hε₃, ?_⟩
        have f := im_gW_flip π σ (le_refl 4) (Nat.sub_le 4 b)
        rw [Nat.sub_self, Nat.sub_sub_self hb0.2.le] at f
        linear_combination h - ε₃ * f
      · exact ⟨b, ε₃, hb0.1, hb0.2, hε₃, h⟩
    interval_cases B
    · -- `(2, −1)`: the core of Hg21 with the primes exchanged
      obtain ⟨s1, s2, s3, -⟩ := swap_ims π σ 4 4 0 1
      have hs : ε₁ * (gW σ π 4 4 4 4).im + (-ε₂) * (gW σ π 4 4 4 0).im +
          ε * (gW σ π 4 4 1 4).im = 0 := by
        linear_combination hrel - ε₁ * s1 - ε₂ * s2 - ε * s3
      exact hg21_sigma_side hσ hσa hπ hπa hqp hpp hq5 (Ne.symm hpq) hq hp (l := 2) (by norm_num)
        (Or.inl rfl) hε₁ (sgn_neg hε₂) hε hs
    · -- `(2, 0)`: Lemma X sizes at `π` and the first step at `σ`
      have S := size_T hπ hπa hσ hσa hp hq (K := 4) (show 0 < 2 by norm_num)
        (show 2 < 4 by norm_num) hε₁ hε₂ hε hrel
      have F := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 4 by norm_num) (b := 2)
        (show 2 < 4 by norm_num) hε₁ hε₂ hrel
      have S' : ((p : ℤ) ^ 4) ^ 2 ≤ 9 * (q : ℤ) ^ 8 := by
        have e : ((p : ℤ) ^ 4) ^ 2 = (p : ℤ) ^ (2 * 4) := by ring
        rw [e]
        exact S
      have F' : (q : ℤ) ^ 8 < 2 * (p : ℤ) ^ 4 := F
      exact num_side hp4 S' F'
    · obtain ⟨s1, s2, s3, -⟩ := swap_ims π σ 4 4 0 3
      have hs : ε₁ * (gW σ π 4 4 4 4).im + (-ε₂) * (gW σ π 4 4 4 0).im +
          ε * (gW σ π 4 4 3 4).im = 0 := by
        linear_combination hrel - ε₁ * s1 - ε₂ * s2 - ε * s3
      exact hg21_sigma_side hσ hσa hπ hπa hqp hpp hq5 (Ne.symm hpq) hq hp (l := 2) (by norm_num)
        (Or.inr rfl) hε₁ (sgn_neg hε₂) hε hs
  · have ha0 : 0 < a := by omega
    have haK : a < 4 := by omega
    by_cases hbc : b = 0 ∨ b = 4
    · -- σ-side: normalise to `gW(A, 4)`
      obtain ⟨A, ε, hA0, hAK, hε, hrel⟩ : ∃ (A : ℕ) (ε : ℤ), 0 < A ∧ A < 4 ∧ (ε = 1 ∨ ε = -1) ∧
          ε₁ * (gW π σ 4 4 4 4).im + ε₂ * (gW π σ 4 4 4 0).im + ε * (gW π σ 4 4 A 4).im = 0 := by
        rcases hbc with rfl | rfl
        · refine ⟨4 - a, -ε₃, by omega, by omega, sgn_neg hε₃, ?_⟩
          have f := im_gW_flip π σ (Nat.sub_le 4 a) (le_refl 4)
          rw [Nat.sub_sub_self haK.le, Nat.sub_self] at f
          linear_combination h - ε₃ * f
        · exact ⟨a, ε₃, ha0, haK, hε₃, h⟩
      interval_cases A
      · exact hg21_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (l := 2) (by norm_num)
          (Or.inl rfl) hε₁ hε₂ hε hrel
      · have U := size_U hπ hπa hσ hσa hp hq (L := 4) (show 0 < 2 by norm_num)
          (show 2 < 4 by norm_num) hε₁ hε₂ hε hrel
        have F := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 4 by norm_num)
          (show 2 < 4 by norm_num) hε₁ hε₂ hrel
        have U' : ((q : ℤ) ^ 4) ^ 2 ≤ 9 * (p : ℤ) ^ 8 := by
          have e : ((q : ℤ) ^ 4) ^ 2 = (q : ℤ) ^ (2 * 4) := by ring
          rw [e]
          exact U
        have F' : (p : ℤ) ^ 8 < 2 * (q : ℤ) ^ 4 := F
        exact num_side hq4 U' F'
      · exact hg21_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (l := 2) (by norm_num)
          (Or.inr rfl) hε₁ hε₂ hε hrel
    · -- interior: the two first steps, one of them of imaginary type
      have hb0 : 0 < b := by omega
      have hbL : b < 4 := by omega
      have F1 := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 4 by norm_num) haK
        hε₁ hε₂ h
      have F2 := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 4 by norm_num) hbL
        hε₁ hε₂ h
      have mp : ∀ n : ℕ, 1 ≤ n → (p : ℤ) ^ 4 ≤ (p : ℤ) ^ (2 * (2 * n)) := by
        intro n hn
        have := Nat.pow_le_pow_right hpp.pos (show 4 ≤ 2 * (2 * n) by omega)
        exact_mod_cast this
      have mq : ∀ n : ℕ, 1 ≤ n → (q : ℤ) ^ 4 ≤ (q : ℤ) ^ (2 * (2 * n)) := by
        intro n hn
        have := Nat.pow_le_pow_right hqp.pos (show 4 ≤ 2 * (2 * n) by omega)
        exact_mod_cast this
      have G1 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 4 :=
        lt_of_le_of_lt (mp _ (by omega)) F1
      have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 4 :=
        lt_of_le_of_lt (mq _ (by omega)) F2
      have hs : ε₁ = ε₂ ∨ ε₁ = -ε₂ := by
        rcases hε₁ with rfl | rfl <;> rcases hε₂ with rfl | rfl <;> norm_num
      rcases hs with hs | hs
      · have F3 := first_sigma_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (k := 2) (by norm_num) hbL
          hε₂ hs h
        have G3 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 2 := lt_of_le_of_lt (mq _ (by omega)) F3
        exact num_int2 hp2 G1 G3
      · have F3 := first_pi_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (l := 2) (by norm_num) haK
          hε₂ hs h
        have G3 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := lt_of_le_of_lt (mp _ (by omega)) F3
        exact num_int hq2 G3 G2

/-- **`Endgame2b 4 4`** (shape 2b for `e = p²q²`): `p⁴ < 2q³` and `q⁴ < 2p³`. -/
theorem endgame2b_44 : Endgame2b 4 4 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq A B b₀ hA0 hAK hB0 hBL hb₀ ε₁ ε₂ ε₃ hε₁ hε₂
    hε₃ h
  have F1 := first_pi_2b' hπ hπa hσ hσa hpp hqp hpq hp hq hB0 hBL hb₀ hε₁ hε₂ h
  have F2 := first_sigma_2b' hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hb₀ hε₁ hε₃ h
  have mp : (p : ℤ) ^ 4 ≤ (p : ℤ) ^ (2 * (2 * min A (4 - A))) := by
    have := Nat.pow_le_pow_right hpp.pos (show 4 ≤ 2 * (2 * min A (4 - A)) by omega)
    exact_mod_cast this
  have mq : (q : ℤ) ^ 4 ≤ (q : ℤ) ^ (2 * (2 * min B (4 - B))) := by
    have := Nat.pow_le_pow_right hqp.pos (show 4 ≤ 2 * (2 * min B (4 - B)) by omega)
    exact_mod_cast this
  have G1 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 3 := lt_of_le_of_lt mp F1
  have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 3 := lt_of_le_of_lt mq F2
  have G1' : p ^ 4 < 2 * q ^ 3 := by exact_mod_cast G1
  have G2' : q ^ 4 < 2 * p ^ 3 := by exact_mod_cast G2
  exact num_23 (five_le hpp hp1) (five_le hqp hq1) G1' G2'

/-- The end games needed for `SevenTwoPrimeBounded 2 2`. -/
theorem endgames_box : ∀ k l : ℕ, 1 ≤ k → k ≤ 2 → 1 ≤ l → l ≤ 2 →
    Endgame2a (2 * k) (2 * l) ∧ Endgame2b (2 * k) (2 * l) := by
  intro k l hk1 hk2 hl1 hl2
  interval_cases k <;> interval_cases l
  · exact ⟨endgame2a_L2 (Or.inl rfl), endgame2b_L2 (Or.inl rfl)⟩
  · exact ⟨endgame2a_swap (endgame2a_L2 (Or.inr rfl)), endgame2b_swap (endgame2b_L2 (Or.inr rfl))⟩
  · exact ⟨endgame2a_L2 (Or.inr rfl), endgame2b_L2 (Or.inr rfl)⟩
  · exact ⟨endgame2a_44, endgame2b_44⟩

/-- **No hourglass has centre root `m·p^k·q^l` with `k, l ≤ 2`** (`p ≠ q` primes `≡ 1 (mod 4)`, no
prime `≡ 1 (mod 4)` in `m`): the exponent pairs `(1,1)`, `(2,1)`, `(1,2)`, `(2,2)` of Theorem Hg5.
A necessary condition on a hypothetical hourglass; nothing open is decided. -/
theorem seven_p2q2 : SevenTwoPrimeBounded 2 2 := bounded_of_endgames endgames_box

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.lemmaA_im
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_pi_2a_im
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_sigma_2a_im
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_pi_2b'
#print axioms MagicSquareOfSquares.SevenTwoPrimes.first_sigma_2b'
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2a_swap
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2b_swap
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2a_44
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2b_44
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_p2q2
