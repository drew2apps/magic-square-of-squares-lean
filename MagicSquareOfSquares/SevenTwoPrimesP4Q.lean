import MagicSquareOfSquares.SevenTwoPrimesFinal

/-!
# Seven squares, two primes: `e = p⁴q` (Theorem Hg41) and `k + l ≤ 5` except `(3, 2)`

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

**What is proved here** (`K = 8`, `L = 2`, i.e. `e = p⁴q`).
* `hg42_core`: the σ-side support `(4, 1), (4, −1), (2, 1)` (third vector `gW(2, 2)`) is impossible:
  the proof of `hg21_core` with every exponent of `π` doubled (cos–sin: `p⁴ ∣ Im σ⁴`, so `p⁸ < 2q`;
  sin–cos: `μ = ±1` by the content, then `π̄¹² ∣ (σ̄² − κπ⁸)(σ̄² + κπ⁸)`); both against `q² ≤ 3p⁸`.
* `hg43_sincos`: the σ-side support `(4, 1), (4, −1), (3, 1)` (third vector `gW(7, 2)`) of sin–cos
  type is impossible: an explicit Bézout identity (the resultant of the two octics is `±4`,
  coefficients found with sympy, checked by `ring`) gives `μ ∣ 2π̄³⁰`, so `μ ∣ 2`; `μ` is odd because
  `U ≡ d₄π¹⁶ (mod 2)`; then `π¹⁴ ∣ (σ̄² − κπ̄⁸)(σ̄² + κπ̄⁸)` against `q² ≤ 3p⁸`.
* `hg41_cossin`: the same support of cos–sin type, `d₁π¹⁶ + d₁π̄¹⁶ + d₄π¹⁴π̄² = μσ̄⁴`, is impossible
  given `p⁴ < 2q` (the imaginary-type first step `first_pi_2a_im`). The cyclotomic factor
  `π⁴ + eπ²π̄² + π̄⁴` (`e = d₁d₄`) of the left side, the one named in Theorem Hg41 of
  `experiments/research-pairing/seven_two_primes/SEVEN_TWO_PRIMES.md` §5.2, is an odd rational
  integer of size at most `3p² < q`, so `σ̄⁴` divides the sextic cofactor `V`, and
  `q⁴ ≤ N(V) ≤ 34p¹²` contradicts `p⁴ < 2q`, `p ≥ 5`. The written proof's finite check (`p = 5`) is not
  needed with these bounds.
* `endgame2a_82`, `endgame2b_82`: the end games for `K = 8`, `L = 2`.
* `seven_p4q : SevenTwoPrimeBounded 4 1`: no hourglass has a centre root `m·p^k·q` with `k ≤ 4`.
* `seven_sum_le_five`: `SevenTwoPrimeBounded k l` for every `k + l ≤ 5` other than `(3, 2)` and
  `(2, 3)` (those two are not done here: they are `seven_p3q2` of `SevenTwoPrimesP3Q2.lean`, with the
  kernel-checked finite check of `SevenTwoPrimesCert64.lean`; `seven_hg5` there covers every `k + l ≤ 5`).

**This proves nothing open.** These are necessary conditions on a hypothetical hourglass.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes
  MagicSquareOfSquares.NineTwoPrimes

/-- **The support `(4, 1), (4, −1), (2, 1)` of `e = p⁴q`.** The identity of Lemma X,
`d₁ π¹⁶ − d₂ π̄¹⁶ + d₄ π⁴ π̄¹² = μ σ̄⁴`, is impossible (`p ≥ 5`, `p ≠ q` split). -/
theorem hg42_core {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {d₁ d₂ d₄ μ : ℤ} (hd₁ : d₁ = 1 ∨ d₁ = -1)
    (hd₂ : d₂ = 1 ∨ d₂ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (h : (d₁ : GaussianInt) * π ^ 16 - d₂ * star π ^ 16 + d₄ * (π ^ 4 * star π ^ 12) =
      μ * star σ ^ 4) : False := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp0 : (0 : ℤ) < p := by exact_mod_cast hpp.pos
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hp4' := le_pow_four hp5'
  have hp8 : (390625 : ℤ) ≤ (p : ℤ) ^ 8 := by nlinarith
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hq0 : (0 : ℤ) < q := by exact_mod_cast hqp.pos
  -- `π` does not divide the left side
  have hnd : ¬π ∣ (μ : GaussianInt) * star σ ^ 4 := by
    rw [← h]
    intro hd
    have h1 : π ∣ (d₂ : GaussianInt) * star π ^ 16 := by
      have e : (d₂ : GaussianInt) * star π ^ 16 = (d₁ * π ^ 16 + d₄ * (π ^ 4 * star π ^ 12)) -
          ((d₁ : GaussianInt) * π ^ 16 - d₂ * star π ^ 16 + d₄ * (π ^ 4 * star π ^ 12)) := by ring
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
    exact ⟨star π * m * star σ ^ 4, by ring⟩
  -- the size bound `q² ≤ 3 p⁸`
  have hsize : (q : ℤ) ^ 2 ≤ 3 * (p : ℤ) ^ 8 := by
    have hN := congrArg Zsqrtd.norm h
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow hq _).2] at hN
    have e : (d₁ : GaussianInt) * π ^ 16 - d₂ * star π ^ 16 + d₄ * (π ^ 4 * star π ^ 12) =
        (d₁ : GaussianInt) * π ^ 16 * 1 + ((-d₂ : ℤ) : GaussianInt) * star π ^ 16 * 1 +
          (d₄ : GaussianInt) * π ^ 4 * star π ^ 12 := by
      push_cast
      ring
    rw [e] at hN
    have h2 := norm_add3_le ((d₁ : GaussianInt) * π ^ 16 * 1)
      (((-d₂ : ℤ) : GaussianInt) * star π ^ 16 * 1) ((d₄ : GaussianInt) * π ^ 4 * star π ^ 12)
    rw [hN, norm_term, norm_term, norm_term, Zsqrtd.norm_one, (norm_split_pow hp 16).1,
      (norm_split_pow hp 16).2, (norm_split_pow hp 4).1, (norm_split_pow hp 12).2] at h2
    have s1 : d₁ ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have s2 : (-d₂) ^ 2 = 1 := by rcases hd₂ with rfl | rfl <;> norm_num
    have s4 : d₄ ^ 2 = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
    rw [s1, s2, s4] at h2
    have hμ1 : 1 ≤ μ * μ := by rcases lt_or_gt_of_ne hμ0 with h' | h' <;> nlinarith
    have hq4 : ((q : ℤ) ^ 2) * ((q : ℤ) ^ 2) ≤ (3 * (p : ℤ) ^ 8) * (3 * (p : ℤ) ^ 8) := by
      nlinarith [pow_pos hq0 4]
    by_contra hc
    have hc' := not_le.mp hc
    have h0 : (0 : ℤ) ≤ 3 * (p : ℤ) ^ 8 := by positivity
    have := mul_self_lt_mul_self h0 hc'
    linarith
  -- the identity in terms of `x = π⁸`
  have hmid : π ^ 4 * star π ^ 12 = (((p : ℤ) ^ 4 : ℤ) : GaussianInt) * star (π ^ 8) := by
    rw [star_pow, Int.cast_pow, hp]
    ring
  have h' : (d₁ : GaussianInt) * (π ^ 8) ^ 2 + ((-d₂ : ℤ) : GaussianInt) * star ((π ^ 8) ^ 2) +
      ((d₄ * (p : ℤ) ^ 4 : ℤ) : GaussianInt) * star (π ^ 8) = (μ : GaussianInt) * star (σ ^ 4) := by
    rw [star_pow σ 4, ← h, hmid]
    simp only [star_pow]
    push_cast
    ring
  have hre := congrArg Zsqrtd.re h'
  have him := congrArg Zsqrtd.im h'
  rw [Zsqrtd.re_add, Zsqrtd.re_add, re_intCast_mul, re_intCast_mul, re_intCast_mul,
    re_intCast_mul, Zsqrtd.re_star, Zsqrtd.re_star, Zsqrtd.re_star, re_sq] at hre
  rw [Zsqrtd.im_add, Zsqrtd.im_add, im_intCast_mul, im_intCast_mul, im_intCast_mul,
    im_intCast_mul, Zsqrtd.im_star, Zsqrtd.im_star, Zsqrtd.im_star, im_sq] at him
  have hxn := (norm_split_pow hp 8).1
  rw [Zsqrtd.norm_def] at hxn
  have hd : d₂ = d₁ ∨ d₂ = -d₁ := by
    rcases hd₁ with rfl | rfl <;> rcases hd₂ with rfl | rfl <;> norm_num
  have hcopμ : IsCoprime ((p : ℤ) ^ 4) μ :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hμp)
  rcases hd with hd | hd
  · -- sin–cos type: `μ = ±1`, then the congruence modulo `π̄⁶`
    have hcμ : IsCoprime μ (p : ℤ) := ((Prime.coprime_iff_not_dvd hpZ).mpr hμp).symm
    have hcμ4 : IsCoprime μ (d₄ * (p : ℤ) ^ 4) := by
      apply IsCoprime.mul_right
      · rcases hd₄ with rfl | rfl
        · exact isCoprime_one_right
        · exact isCoprime_one_right.neg_right
      · exact hcμ.pow_right
    have r1 : μ ∣ d₄ * (p : ℤ) ^ 4 * (π ^ 8).re := ⟨(σ ^ 4).re, by
      linear_combination hre + ((π ^ 8).re - (π ^ 8).im) * ((π ^ 8).re + (π ^ 8).im) * hd⟩
    have r2 : μ ∣ 4 * d₁ * (π ^ 8).re * (π ^ 8).im - d₄ * (p : ℤ) ^ 4 * (π ^ 8).im :=
      ⟨-(σ ^ 4).im, by linear_combination him - 2 * ((π ^ 8).re * (π ^ 8).im) * hd⟩
    have m1 : μ ∣ (π ^ 8).re := hcμ4.dvd_of_dvd_mul_left r1
    have m2 : μ ∣ (π ^ 8).im := by
      have : μ ∣ d₄ * (p : ℤ) ^ 4 * (π ^ 8).im := by
        have e : d₄ * (p : ℤ) ^ 4 * (π ^ 8).im =
            4 * d₁ * (π ^ 8).im * (π ^ 8).re - (4 * d₁ * (π ^ 8).re * (π ^ 8).im -
              d₄ * (p : ℤ) ^ 4 * (π ^ 8).im) := by ring
        rw [e]
        exact dvd_sub (dvd_mul_of_dvd_right m1 _) r2
      exact hcμ4.dvd_of_dvd_mul_left this
    have m3 : μ ∣ (p : ℤ) ^ 8 := by
      rw [← hxn]
      exact dvd_sub (dvd_mul_of_dvd_left m1 _) (dvd_mul_of_dvd_right m2 _)
    have hu : IsUnit μ := (hcμ.pow_right (n := 8)).isUnit_of_dvd' (dvd_refl μ) m3
    have hμ1 : μ * μ = 1 := by
      rcases Int.isUnit_iff.mp hu with rfl | rfl <;> norm_num
    -- `π̄¹² ∣ σ̄⁴ − c π¹⁶`, `c = μ d₁`
    have hcong : star π ^ 12 ∣ star σ ^ 4 - ((μ * d₁ : ℤ) : GaussianInt) * π ^ 16 := by
      refine ⟨(μ : GaussianInt) * (d₄ * π ^ 4 - d₂ * star π ^ 4), ?_⟩
      have hμ1' : (μ : GaussianInt) * μ = 1 := by exact_mod_cast hμ1
      push_cast
      linear_combination (-(μ : GaussianInt)) * h - star σ ^ 4 * hμ1'
    obtain ⟨κ, hκ, hκn⟩ : ∃ κ : GaussianInt, κ * κ = ((μ * d₁ : ℤ) : GaussianInt) ∧ κ.norm = 1 := by
      have hc : μ * d₁ = 1 ∨ μ * d₁ = -1 := by
        rcases Int.isUnit_iff.mp hu with rfl | rfl <;> rcases hd₁ with rfl | rfl <;> norm_num
      rcases hc with hc | hc
      · exact ⟨1, by rw [hc]; norm_num, Zsqrtd.norm_one⟩
      · exact ⟨gi, by rw [hc, gi_mul_gi]; norm_num, by decide⟩
    have hFF : star π ^ 12 ∣ (star σ ^ 2 - κ * π ^ 8) * (star σ ^ 2 + κ * π ^ 8) := by
      have e : (star σ ^ 2 - κ * π ^ 8) * (star σ ^ 2 + κ * π ^ 8) =
          star σ ^ 4 - ((μ * d₁ : ℤ) : GaussianInt) * π ^ 16 := by
        linear_combination (-(π ^ 16)) * hκ
      rw [e]
      exact hcong
    have hπs := prime_star hπ
    have hsp := split_star hπa hp
    have nσ : ¬star π ∣ star σ := fun hd' =>
      hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inl (star_dvd_star.mp hd')))
    have nσ' : ¬π ∣ star σ := fun hd' => hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inr hd'))
    have hnot : ¬(star π ∣ star σ ^ 2 - κ * π ^ 8 ∧ star π ∣ star σ ^ 2 + κ * π ^ 8) := by
      rintro ⟨d1, d2⟩
      have h2s : star π ∣ 2 * star σ ^ 2 := by
        have := dvd_add d1 d2
        rwa [show star σ ^ 2 - κ * π ^ 8 + (star σ ^ 2 + κ * π ^ 8) = 2 * star σ ^ 2 by ring] at this
      rcases hπs.dvd_or_dvd h2s with h2 | h2
      · exact split_not_dvd_two hπs hsp.1 h2
      · exact nσ (hπs.dvd_of_dvd_pow h2)
    have hne : ∀ s : GaussianInt, s = 1 ∨ s = -1 → star σ ^ 2 + s * κ * π ^ 8 ≠ 0 := by
      intro s hs h0
      apply nσ'
      have e : star σ ^ 2 = -(s * κ) * π ^ 8 := by linear_combination h0
      have : π ∣ star σ ^ 2 := by
        rw [e]
        exact dvd_mul_of_dvd_right (dvd_pow_self π (by norm_num)) _
      exact hπ.dvd_of_dvd_pow this
    have hbound : ∀ s : GaussianInt, s = 1 ∨ s = -1 →
        star π ^ 12 ∣ star σ ^ 2 + s * κ * π ^ 8 → False := by
      intro s hs hdv
      have h1 := norm_ge_of_dvd hsp.2 (hne s hs) hdv
      have h2 := norm_add2_le (star σ ^ 2) (s * κ * π ^ 8)
      have hsn : s.norm = 1 := by rcases hs with rfl | rfl <;> decide
      rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, hsn, hκn, (norm_split_pow hq 2).2,
        (norm_split_pow hp 8).1] at h2
      have h6 : (p : ℤ) ^ 12 ≤ 2 * ((q : ℤ) ^ 2 + (p : ℤ) ^ 8) := by linarith
      nlinarith [mul_le_mul_of_nonneg_right hp4' (le_of_lt (pow_pos hp0 8))]
    by_cases h1 : star π ∣ star σ ^ 2 - κ * π ^ 8
    · have h2 : ¬star π ∣ star σ ^ 2 + κ * π ^ 8 := fun h2 => hnot ⟨h1, h2⟩
      have hcop : IsCoprime (star π ^ 12) (star σ ^ 2 + κ * π ^ 8) :=
        IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπs).mpr h2)
      have := hcop.dvd_of_dvd_mul_right hFF
      exact hbound (-1) (Or.inr rfl) (by rw [show star σ ^ 2 + -1 * κ * π ^ 8 =
        star σ ^ 2 - κ * π ^ 8 by ring]; exact this)
    · have hcop : IsCoprime (star π ^ 12) (star σ ^ 2 - κ * π ^ 8) :=
        IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπs).mpr h1)
      have := hcop.dvd_of_dvd_mul_left hFF
      exact hbound 1 (Or.inl rfl) (by rw [show star σ ^ 2 + 1 * κ * π ^ 8 =
        star σ ^ 2 + κ * π ^ 8 by ring]; exact this)
  · -- cos–sin type: `p⁴ ∣ Im σ⁴`
    have hI : μ * (σ ^ 4).im = d₄ * (p : ℤ) ^ 4 * (π ^ 8).im := by
      linear_combination him - 2 * ((π ^ 8).re * (π ^ 8).im) * hd
    have hdv : (p : ℤ) ^ 4 ∣ μ * (σ ^ 4).im := ⟨d₄ * (π ^ 8).im, by rw [hI]; ring⟩
    have hdv' : (p : ℤ) ^ 4 ∣ (σ ^ 4).im := hcopμ.dvd_of_dvd_mul_left hdv
    have h4 : σ ^ 4 = (σ ^ 2) ^ 2 := by ring
    obtain ⟨-, him4⟩ := re_im_ne_zero hσ hσa (D := 2) (by norm_num)
    rw [show 2 * 2 = 4 by rfl, h4, im_sq] at him4
    rw [h4, im_sq] at hdv'
    have hcop2 : IsCoprime ((p : ℤ) ^ 4) 2 :=
      IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hp2)
    have hdv2 := hcop2.dvd_of_dvd_mul_left hdv'
    have hre2 : (σ ^ 2).re ≠ 0 := fun h0 => him4 (by rw [h0]; ring)
    have him2 : (σ ^ 2).im ≠ 0 := fun h0 => him4 (by rw [h0]; ring)
    have hn1 : ¬((p : ℤ) ∣ σ.re ∧ (p : ℤ) ∣ σ.im) := by
      have := not_dvd_re_im hπ hπa hpp hqp hpq hp hq 1
      rwa [pow_one] at this
    have hσn : σ.norm = (q : ℤ) := norm_of_split hq
    have hP4 : (p : ℤ) ^ 8 < 2 * (q : ℤ) := by
      rcases pow_dvd_or_of_mul hpZ hdv2 (not_dvd_re_im hπ hπa hpp hqp hpq hp hq 2) with h' | h'
      · have := hgA_re hpZ hp2 hn1 hre2 h'
        rw [hσn] at this
        nlinarith
      · have := hgA_im hpZ hp2 hn1 him2 h'
        rw [hσn] at this
        nlinarith
    have hq6 : (q : ℤ) < 6 := by nlinarith
    nlinarith

/-- **The support `(4, 1), (4, −1), (3, 1)` of `e = p⁴q`, sin–cos type.** The identity
`d₁ π¹⁶ − d₁ π̄¹⁶ + d₄ π¹⁴ π̄² = μ σ̄⁴` is impossible (`p ≥ 5`, `p ≠ q` split). -/
theorem hg43_sincos {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {d₁ d₄ μ : ℤ}
    (hd₁ : d₁ = 1 ∨ d₁ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (h : (d₁ : GaussianInt) * π ^ 16 - d₁ * star π ^ 16 + d₄ * (π ^ 14 * star π ^ 2) =
      μ * star σ ^ 4) : False := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp0 : (0 : ℤ) < p := by exact_mod_cast hpp.pos
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hp6 := le_pow_six hp5'
  have hq0 : (0 : ℤ) < q := by exact_mod_cast hqp.pos
  -- `π` does not divide the left side
  have hnd : ¬π ∣ (μ : GaussianInt) * star σ ^ 4 := by
    rw [← h]
    intro hd
    have h1 : π ∣ (d₁ : GaussianInt) * star π ^ 16 := by
      have e : (d₁ : GaussianInt) * star π ^ 16 = (d₁ * π ^ 16 + d₄ * (π ^ 14 * star π ^ 2)) -
          ((d₁ : GaussianInt) * π ^ 16 - d₁ * star π ^ 16 + d₄ * (π ^ 14 * star π ^ 2)) := by ring
      rw [e]
      exact dvd_sub (dvd_add ((dvd_pow_self π (by norm_num)).mul_left _)
        (((dvd_pow_self π (by norm_num)).mul_right _).mul_left _)) hd
    rcases hπ.dvd_or_dvd h1 with h' | h'
    · rcases hd₁ with rfl | rfl
      · exact hπ.not_isUnit (isUnit_of_dvd_one (by simpa using h'))
      · exact hπ.not_isUnit (isUnit_of_dvd_one (by simpa using h'))
    · exact hπa (hπ.associated_of_dvd (prime_star hπ) (hπ.dvd_of_dvd_pow h'))
  have hμp : ¬(p : ℤ) ∣ μ := by
    rintro ⟨m, hm⟩
    apply hnd
    rw [hm, Int.cast_mul, hp]
    exact ⟨star π * m * star σ ^ 4, by ring⟩
  have hμ0 : μ ≠ 0 := by
    rintro rfl
    apply hnd
    rw [Int.cast_zero, zero_mul]
    exact dvd_zero _
  -- the size bound `q² ≤ 3 p⁸`
  have hsize : (q : ℤ) ^ 2 ≤ 3 * (p : ℤ) ^ 8 := by
    have hN := congrArg Zsqrtd.norm h
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow hq _).2] at hN
    have e : (d₁ : GaussianInt) * π ^ 16 - d₁ * star π ^ 16 + d₄ * (π ^ 14 * star π ^ 2) =
        (d₁ : GaussianInt) * π ^ 16 * 1 + ((-d₁ : ℤ) : GaussianInt) * star π ^ 16 * 1 +
          (d₄ : GaussianInt) * π ^ 14 * star π ^ 2 := by
      push_cast
      ring
    rw [e] at hN
    have h2 := norm_add3_le ((d₁ : GaussianInt) * π ^ 16 * 1)
      (((-d₁ : ℤ) : GaussianInt) * star π ^ 16 * 1) ((d₄ : GaussianInt) * π ^ 14 * star π ^ 2)
    rw [hN, norm_term, norm_term, norm_term, Zsqrtd.norm_one, (norm_split_pow hp 16).1,
      (norm_split_pow hp 16).2, (norm_split_pow hp 14).1, (norm_split_pow hp 2).2] at h2
    have s1 : d₁ ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have s2 : (-d₁) ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have s4 : d₄ ^ 2 = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
    rw [s1, s2, s4] at h2
    have hμ1 : 1 ≤ μ * μ := by rcases lt_or_gt_of_ne hμ0 with h' | h' <;> nlinarith
    have hq4 : ((q : ℤ) ^ 2) * ((q : ℤ) ^ 2) ≤ (3 * (p : ℤ) ^ 8) * (3 * (p : ℤ) ^ 8) := by
      nlinarith [pow_pos hq0 4]
    by_contra hc
    have hc' := not_le.mp hc
    have h0 : (0 : ℤ) ≤ 3 * (p : ℤ) ^ 8 := by positivity
    have := mul_self_lt_mul_self h0 hc'
    linarith
  have hUb : (d₁ : GaussianInt) * star π ^ 16 - d₁ * π ^ 16 + d₄ * (star π ^ 14 * π ^ 2) =
      μ * σ ^ 4 := by
    have hs := congrArg star h
    simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
    exact hs
  have e1 : (d₁ : GaussianInt) * d₁ = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
  have e4 : (d₄ : GaussianInt) * d₄ = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
  -- the Bézout identity: `μ ∣ 2 π̄³⁰`
  have key : 2 * (d₁ : GaussianInt) * star π ^ 30 = (μ : GaussianInt) *
      ((d₁ * d₄ * π ^ 14 - d₁ * d₄ * π ^ 10 * star π ^ 4 + π ^ 8 * star π ^ 6 -
          π ^ 4 * star π ^ 10 + d₁ * d₄ * π ^ 2 * star π ^ 12 - star π ^ 14) * star σ ^ 4 +
        (d₁ * d₄ * π ^ 14 + π ^ 12 * star π ^ 2 - d₁ * d₄ * π ^ 10 * star π ^ 4 +
          d₁ * d₄ * π ^ 6 * star π ^ 8 - π ^ 4 * star π ^ 10 + star π ^ 14) * σ ^ 4) := by
    linear_combination (d₁ * d₄ * π ^ 14 - d₁ * d₄ * π ^ 10 * star π ^ 4 + π ^ 8 * star π ^ 6 -
          π ^ 4 * star π ^ 10 + d₁ * d₄ * π ^ 2 * star π ^ 12 - star π ^ 14) * h +
      (d₁ * d₄ * π ^ 14 + π ^ 12 * star π ^ 2 - d₁ * d₄ * π ^ 10 * star π ^ 4 +
          d₁ * d₄ * π ^ 6 * star π ^ 8 - π ^ 4 * star π ^ 10 + star π ^ 14) * hUb +
      (d₄ * π ^ 22 * star π ^ 8 - d₄ * π ^ 18 * star π ^ 12 - d₄ * π ^ 6 * star π ^ 24 +
          d₄ * π ^ 2 * star π ^ 28) * e1 +
      (-d₁ * π ^ 28 * star π ^ 2 + d₁ * π ^ 24 * star π ^ 6 - 2 * d₁ * π ^ 16 * star π ^ 14 +
          d₁ * π ^ 12 * star π ^ 18 - d₁ * π ^ 8 * star π ^ 22) * e4
  have hdv : (μ : GaussianInt) ∣ 2 * star π ^ 30 := by
    have h1 : (μ : GaussianInt) ∣ 2 * (d₁ : GaussianInt) * star π ^ 30 := ⟨_, key⟩
    have := dvd_mul_of_dvd_right h1 (d₁ : GaussianInt)
    rwa [show (d₁ : GaussianInt) * (2 * d₁ * star π ^ 30) = (d₁ * d₁) * (2 * star π ^ 30) by ring,
      e1, one_mul] at this
  have hm : μ ∣ 4 * (p : ℤ) ^ 30 := by
    obtain ⟨c, hc⟩ := hdv
    have hN := congrArg Zsqrtd.norm hc
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, (norm_split_pow hp 30).2, Zsqrtd.norm_intCast,
      show (2 : GaussianInt).norm = 4 by decide] at hN
    exact ⟨μ * c.norm, by rw [hN]; ring⟩
  have hcμ : IsCoprime μ (p : ℤ) := ((Prime.coprime_iff_not_dvd hpZ).mpr hμp).symm
  have hm4 : μ ∣ 4 := (hcμ.pow_right (n := 30)).dvd_of_dvd_mul_right hm
  -- `μ` is odd: `U ≡ d₄ π¹⁶ (mod 2)`
  have hodd : ¬(2 : ℤ) ∣ μ := by
    rintro ⟨t, ht⟩
    have h2π : ((2 : ℤ) : GaussianInt) ∣ π - star π := by
      refine ⟨⟨0, π.im⟩, ?_⟩
      apply Zsqrtd.ext
      · simp only [Zsqrtd.re_sub, Zsqrtd.re_star, Zsqrtd.re_mul, Zsqrtd.re_intCast,
          Zsqrtd.im_intCast]
        ring
      · simp only [Zsqrtd.im_sub, Zsqrtd.im_star, Zsqrtd.im_mul, Zsqrtd.re_intCast,
          Zsqrtd.im_intCast]
        ring
    have hU2 : ((2 : ℤ) : GaussianInt) ∣ (μ : GaussianInt) * star σ ^ 4 :=
      ⟨t * star σ ^ 4, by rw [ht]; push_cast; ring⟩
    have hdiff : ((2 : ℤ) : GaussianInt) ∣ (d₁ : GaussianInt) * π ^ 16 - d₁ * star π ^ 16 +
        d₄ * (π ^ 14 * star π ^ 2) - d₄ * π ^ 16 := by
      have e : (d₁ : GaussianInt) * π ^ 16 - d₁ * star π ^ 16 + d₄ * (π ^ 14 * star π ^ 2) -
          d₄ * π ^ 16 = d₁ * (π ^ 16 - star π ^ 16) - d₄ * π ^ 14 * (π ^ 2 - star π ^ 2) := by
        ring
      rw [e]
      exact dvd_sub (dvd_mul_of_dvd_right (h2π.trans (sub_dvd_pow_sub_pow _ _ 16)) _)
        (dvd_mul_of_dvd_right (h2π.trans (sub_dvd_pow_sub_pow _ _ 2)) _)
    rw [h] at hdiff
    have h16 : ((2 : ℤ) : GaussianInt) ∣ (d₄ : GaussianInt) * π ^ 16 := by
      have := dvd_sub hU2 hdiff
      rwa [sub_sub_cancel] at this
    have h16' : ((2 : ℤ) : GaussianInt) ∣ π ^ 16 := by
      have := dvd_mul_of_dvd_right h16 (d₄ : GaussianInt)
      rwa [← mul_assoc, e4, one_mul] at this
    have h2c : onePlusI ∣ ((2 : ℤ) : GaussianInt) := by
      rw [show ((2 : ℤ) : GaussianInt) = 2 by norm_num]
      exact onePlusI_dvd_two
    have h1 : onePlusI ∣ π := prime_onePlusI.dvd_of_dvd_pow (h2c.trans h16')
    have hass : Associated onePlusI π := prime_onePlusI.associated_of_dvd hπ h1
    exact split_not_dvd_two hπ hπa (hass.symm.dvd.trans onePlusI_dvd_two)
  have hcμ2 : IsCoprime μ 2 := ((Prime.coprime_iff_not_dvd Int.prime_two).mpr hodd).symm
  have hu : IsUnit μ := by
    have h4 : μ ∣ 2 ^ 2 := by norm_num; exact hm4
    exact (hcμ2.pow_right (n := 2)).isUnit_of_dvd' (dvd_refl μ) h4
  have hμ1 : μ * μ = 1 := by
    rcases Int.isUnit_iff.mp hu with rfl | rfl <;> norm_num
  -- `π¹⁴ ∣ σ̄⁴ + μ d₁ π̄¹⁶`
  have hcong : π ^ 14 ∣ star σ ^ 4 + ((μ * d₁ : ℤ) : GaussianInt) * star π ^ 16 := by
    refine ⟨(μ : GaussianInt) * (d₁ * π ^ 2 + d₄ * star π ^ 2), ?_⟩
    have hμ1' : (μ : GaussianInt) * μ = 1 := by exact_mod_cast hμ1
    push_cast
    linear_combination (-(μ : GaussianInt)) * h - star σ ^ 4 * hμ1'
  obtain ⟨κ, hκ, hκn⟩ : ∃ κ : GaussianInt, κ * κ = ((-(μ * d₁) : ℤ) : GaussianInt) ∧
      κ.norm = 1 := by
    have hc : -(μ * d₁) = 1 ∨ -(μ * d₁) = -1 := by
      rcases Int.isUnit_iff.mp hu with rfl | rfl <;> rcases hd₁ with rfl | rfl <;> norm_num
    rcases hc with hc | hc
    · exact ⟨1, by rw [hc]; norm_num, Zsqrtd.norm_one⟩
    · exact ⟨gi, by rw [hc, gi_mul_gi]; norm_num, by decide⟩
  have hFF : π ^ 14 ∣ (star σ ^ 2 - κ * star π ^ 8) * (star σ ^ 2 + κ * star π ^ 8) := by
    have e : (star σ ^ 2 - κ * star π ^ 8) * (star σ ^ 2 + κ * star π ^ 8) =
        star σ ^ 4 + ((μ * d₁ : ℤ) : GaussianInt) * star π ^ 16 := by
      push_cast at hκ ⊢
      linear_combination (-(star π ^ 16)) * hκ
    rw [e]
    exact hcong
  have nσ : ¬π ∣ star σ := fun hd' => hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inr hd'))
  have nσ' : ¬star π ∣ star σ := fun hd' =>
    hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inl (star_dvd_star.mp hd')))
  have hnot : ¬(π ∣ star σ ^ 2 - κ * star π ^ 8 ∧ π ∣ star σ ^ 2 + κ * star π ^ 8) := by
    rintro ⟨d1, d2⟩
    have h2s : π ∣ 2 * star σ ^ 2 := by
      have := dvd_add d1 d2
      rwa [show star σ ^ 2 - κ * star π ^ 8 + (star σ ^ 2 + κ * star π ^ 8) =
        2 * star σ ^ 2 by ring] at this
    rcases hπ.dvd_or_dvd h2s with h2 | h2
    · exact split_not_dvd_two hπ hπa h2
    · exact nσ (hπ.dvd_of_dvd_pow h2)
  have hne : ∀ s : GaussianInt, s = 1 ∨ s = -1 → star σ ^ 2 + s * κ * star π ^ 8 ≠ 0 := by
    intro s hs h0
    apply nσ'
    have e : star σ ^ 2 = -(s * κ) * star π ^ 8 := by linear_combination h0
    have : star π ∣ star σ ^ 2 := by
      rw [e]
      exact dvd_mul_of_dvd_right (dvd_pow_self (star π) (by norm_num)) _
    exact (prime_star hπ).dvd_of_dvd_pow this
  have hbound : ∀ s : GaussianInt, s = 1 ∨ s = -1 →
      π ^ 14 ∣ star σ ^ 2 + s * κ * star π ^ 8 → False := by
    intro s hs hdv'
    have h1 := norm_ge_of_dvd hp (hne s hs) hdv'
    have h2 := norm_add2_le (star σ ^ 2) (s * κ * star π ^ 8)
    have hsn : s.norm = 1 := by rcases hs with rfl | rfl <;> decide
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, hsn, hκn, (norm_split_pow hq 2).2,
      (norm_split_pow hp 8).2] at h2
    have h6 : (p : ℤ) ^ 14 ≤ 2 * ((q : ℤ) ^ 2 + (p : ℤ) ^ 8) := by linarith
    nlinarith [mul_le_mul_of_nonneg_right hp6 (le_of_lt (pow_pos hp0 8))]
  by_cases h1 : π ∣ star σ ^ 2 - κ * star π ^ 8
  · have h2 : ¬π ∣ star σ ^ 2 + κ * star π ^ 8 := fun h2 => hnot ⟨h1, h2⟩
    have hcop : IsCoprime (π ^ 14) (star σ ^ 2 + κ * star π ^ 8) :=
      IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπ).mpr h2)
    have := hcop.dvd_of_dvd_mul_right hFF
    exact hbound (-1) (Or.inr rfl) (by rw [show star σ ^ 2 + -1 * κ * star π ^ 8 =
      star σ ^ 2 - κ * star π ^ 8 by ring]; exact this)
  · have hcop : IsCoprime (π ^ 14) (star σ ^ 2 - κ * star π ^ 8) :=
      IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπ).mpr h1)
    have := hcop.dvd_of_dvd_mul_left hFF
    exact hbound 1 (Or.inl rfl) (by rw [show star σ ^ 2 + 1 * κ * star π ^ 8 =
      star σ ^ 2 + κ * star π ^ 8 by ring]; exact this)

theorem num_41 {p q V : ℤ} (hp4 : 625 ≤ p ^ 4) (h1 : p ^ 4 < 2 * q) (h2 : q ^ 4 ≤ V)
    (h3 : V ≤ 34 * p ^ 12) : False := by
  have a1 : p ^ 8 < 4 * q ^ 2 := by
    nlinarith [mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 4) h1]
  have a2 : p ^ 16 < 16 * q ^ 4 := by
    nlinarith [mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 8) a1]
  nlinarith [mul_le_mul_of_nonneg_right hp4 (by positivity : (0 : ℤ) ≤ p ^ 12),
    (by positivity : (0 : ℤ) ≤ p ^ 12)]

/-- **The cos–sin case of the support `(4, 1), (4, −1), (3, 1)` of `e = p⁴q`** (third vector
`gW(7, 2)`), given the first-step bound `p⁴ < 2q` (`first_pi_2a_im`). With `e = d₁d₄` and
`x = π²`, `y = π̄²`, the left side is `d₁ (x⁸ + e x⁷y + y⁸) = d₁ (x² + exy + y²) V` with
`V = x⁶ − x⁴y² + e x³y³ − e xy⁵ + y⁶` (the cyclotomic factor of Theorem Hg41). The factor
`n = π⁴ + e π²π̄² + π̄⁴ = 2 Re π⁴ + e p²` is an odd rational integer with `|n| ≤ 3p² < q`, so `σ̄ ∤ n`
(else `q ∣ n`); hence `σ̄⁴ ∣ d₁V` and `q⁴ ≤ N(V) ≤ 34 p¹²`, against `p⁴ < 2q` and `p ≥ 5`. No finite
check is needed. -/
theorem hg41_cossin {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hp1 : p % 4 = 1)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {d₁ d₄ μ : ℤ} (hd₁ : d₁ = 1 ∨ d₁ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (hsz : (p : ℤ) ^ 4 < 2 * (q : ℤ))
    (h : (d₁ : GaussianInt) * π ^ 16 + d₁ * star π ^ 16 + d₄ * (π ^ 14 * star π ^ 2) =
      μ * star σ ^ 4) : False := by
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast five_le hpp hp1
  have hP0 : (0 : ℤ) ≤ (p : ℤ) ^ 2 := by positivity
  have hP25 : (25 : ℤ) ≤ (p : ℤ) ^ 2 := by nlinarith
  obtain ⟨e, he, rfl⟩ : ∃ e : ℤ, (e = 1 ∨ e = -1) ∧ d₄ = d₁ * e :=
    ⟨d₁ * d₄, by rcases hd₁ with rfl | rfl <;> rcases hd₄ with rfl | rfl <;> norm_num,
      by rcases hd₁ with rfl | rfl <;> ring⟩
  push_cast at h
  have he2 : (e : GaussianInt) * e = 1 := by rcases he with rfl | rfl <;> norm_num
  have hd2 : (d₁ : GaussianInt) * d₁ = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
  -- the factorisation `U = d₁ V n`
  obtain ⟨n, hn⟩ : ∃ n : GaussianInt, n = π ^ 4 + e * (π ^ 2 * star π ^ 2) + star π ^ 4 :=
    ⟨_, rfl⟩
  obtain ⟨V, hV⟩ : ∃ V : GaussianInt, V = π ^ 12 - π ^ 8 * star π ^ 4 +
      e * (π ^ 6 * star π ^ 6) - e * (π ^ 2 * star π ^ 10) + star π ^ 12 := ⟨_, rfl⟩
  have hfac : (d₁ : GaussianInt) * V * n = μ * star σ ^ 4 := by
    rw [hn, hV]
    linear_combination h + ((d₁ : GaussianInt) * (π ^ 8 * star π ^ 8 - π ^ 4 * star π ^ 12)) * he2
  -- `n` is the rational integer `N = 2 Re π⁴ + e p²`
  obtain ⟨N, hN⟩ : ∃ N : ℤ, N = 2 * (π ^ 4).re + e * (p : ℤ) ^ 2 := ⟨_, rfl⟩
  have hnN : n = ((N : ℤ) : GaussianInt) := by
    have h1 : π ^ 4 + star π ^ 4 = (((2 * (π ^ 4).re) : ℤ) : GaussianInt) := by
      rw [← star_pow]
      apply Zsqrtd.ext
      · simp only [Zsqrtd.re_add, Zsqrtd.re_star, Zsqrtd.re_intCast]
        ring
      · simp only [Zsqrtd.im_add, Zsqrtd.im_star, Zsqrtd.im_intCast]
        ring
    have h2 : π ^ 2 * star π ^ 2 = (((p : ℤ) ^ 2 : ℤ) : GaussianInt) := by
      rw [Int.cast_pow, hp]
      ring
    have h3 : ((N : ℤ) : GaussianInt) = (((2 * (π ^ 4).re) : ℤ) : GaussianInt) +
        (e : GaussianInt) * (((p : ℤ) ^ 2 : ℤ) : GaussianInt) := by
      rw [hN, Int.cast_add, Int.cast_mul e]
    rw [hn, h3, ← h1, ← h2]
    ring
  -- `|Re π⁴| ≤ p²`, so `|N| ≤ 3p²`; and `N` is odd
  have hre : (π ^ 4).re * (π ^ 4).re ≤ (p : ℤ) ^ 2 * (p : ℤ) ^ 2 := by
    have hn4 := (norm_split_pow hp 4).1
    rw [Zsqrtd.norm_def] at hn4
    nlinarith [mul_self_nonneg (π ^ 4).im]
  have hr1 : (π ^ 4).re ≤ (p : ℤ) ^ 2 := by
    by_contra hc
    have := mul_self_lt_mul_self hP0 (not_le.mp hc)
    linarith
  have hr2 : -(p : ℤ) ^ 2 ≤ (π ^ 4).re := by
    by_contra hc
    have := mul_self_lt_mul_self hP0 (show (p : ℤ) ^ 2 < -(π ^ 4).re by linarith [not_le.mp hc])
    linarith
  have hNb : N ≤ 3 * (p : ℤ) ^ 2 ∧ -(3 * (p : ℤ) ^ 2) ≤ N := by
    rcases he with rfl | rfl <;> constructor <;> linarith
  have hN0 : N ≠ 0 := by
    obtain ⟨t, ht⟩ : ∃ t : ℤ, (p : ℤ) = 2 * t + 1 := ⟨(p : ℤ) / 2, by omega⟩
    obtain ⟨u, hu⟩ : ∃ u : ℤ, (p : ℤ) ^ 2 = 2 * u + 1 := ⟨2 * t ^ 2 + 2 * t, by rw [ht]; ring⟩
    rw [hN, hu]
    rcases he with rfl | rfl <;> omega
  -- `σ̄ ∤ n`: otherwise `q ∣ N`, but `0 < |N| ≤ 3p² < q`
  have hσn : ¬star σ ∣ n := by
    intro hd
    have hd' : σ ∣ n := by
      have := star_dvd_star.mpr hd
      rwa [star_star, hnN, star_intCast, ← hnN] at this
    have hcop : IsCoprime σ (star σ) :=
      (Prime.coprime_iff_not_dvd hσ).mpr (not_dvd_star_of_not_associated hσ hσa)
    have hqn : ((q : ℤ) : GaussianInt) ∣ ((N : ℤ) : GaussianInt) := by
      rw [hq, ← hnN]
      exact hcop.mul_dvd hd' hd
    rw [Zsqrtd.intCast_dvd_intCast] at hqn
    rcases lt_trichotomy N 0 with hlt | heq | hgt
    · have := Int.le_of_dvd (by linarith) (dvd_neg.mpr hqn)
      nlinarith [hNb.1, hNb.2, mul_le_mul_of_nonneg_right hP25 hP0]
    · exact hN0 heq
    · have := Int.le_of_dvd hgt hqn
      nlinarith [hNb.1, hNb.2, mul_le_mul_of_nonneg_right hP25 hP0]
  -- so `σ̄⁴ ∣ d₁ V`
  have hcop4 : IsCoprime (star σ ^ 4) n :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd (prime_star hσ)).mpr hσn)
  have hdv : star σ ^ 4 ∣ (d₁ : GaussianInt) * V := by
    have : star σ ^ 4 ∣ (d₁ : GaussianInt) * V * n := ⟨(μ : GaussianInt), by rw [hfac]; ring⟩
    exact hcop4.dvd_of_dvd_mul_right this
  have hV0 : (d₁ : GaussianInt) * V ≠ 0 := by
    intro h0
    have hV0' : V = 0 := by linear_combination (d₁ : GaussianInt) * h0 - V * hd2
    have hdvd : π ∣ star π ^ 12 :=
      ⟨-π ^ 11 + π ^ 7 * star π ^ 4 - e * (π ^ 5 * star π ^ 6) + e * (π * star π ^ 10), by
        linear_combination hV0' - hV⟩
    exact not_dvd_star_of_not_associated hπ hπa (hπ.dvd_of_dvd_pow hdvd)
  have hq4 : (q : ℤ) ^ 4 ≤ ((d₁ : GaussianInt) * V).norm :=
    norm_ge_of_dvd (split_star hσa hq).2 hV0 hdv
  have hnorm : ((d₁ : GaussianInt) * V).norm = V.norm := by
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast]
    rcases hd₁ with rfl | rfl <;> ring
  -- `N(V) ≤ 34 p¹²`
  have hVe : V = π ^ 12 + ((-1 : ℤ) : GaussianInt) * (π ^ 8 * star π ^ 4) +
      (e : GaussianInt) * (π ^ 6 * star π ^ 6) + ((-e : ℤ) : GaussianInt) * (π ^ 2 * star π ^ 10) +
      star π ^ 12 := by
    rw [hV]
    push_cast
    ring
  have tc : ∀ c : ℤ, (c = 1 ∨ c = -1) → ∀ a b : ℕ, a + b = 12 →
      ((c : GaussianInt) * (π ^ a * star π ^ b)).norm = (p : ℤ) ^ 12 := by
    intro c hc a b hab
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow hp a).1,
      (norm_split_pow hp b).2, ← pow_add, hab]
    rcases hc with rfl | rfl <;> ring
  have t1 : (π ^ 12).norm = (p : ℤ) ^ 12 := (norm_split_pow hp 12).1
  have t5 : (star π ^ 12).norm = (p : ℤ) ^ 12 := (norm_split_pow hp 12).2
  have t2 := tc (-1) (Or.inr rfl) 8 4 rfl
  have t3 := tc e he 6 6 rfl
  have t4 := tc (-e) (by rcases he with rfl | rfl <;> norm_num) 2 10 rfl
  have hb4 := norm_add4_le (π ^ 12) (((-1 : ℤ) : GaussianInt) * (π ^ 8 * star π ^ 4))
    ((e : GaussianInt) * (π ^ 6 * star π ^ 6)) (((-e : ℤ) : GaussianInt) * (π ^ 2 * star π ^ 10))
  have hb := norm_add2_le (π ^ 12 + ((-1 : ℤ) : GaussianInt) * (π ^ 8 * star π ^ 4) +
      (e : GaussianInt) * (π ^ 6 * star π ^ 6) + ((-e : ℤ) : GaussianInt) * (π ^ 2 * star π ^ 10))
    (star π ^ 12)
  rw [← hVe, t5] at hb
  rw [t1, t2, t3, t4] at hb4
  have hVn : V.norm ≤ 34 * (p : ℤ) ^ 12 := by linarith
  rw [hnorm] at hq4
  exact num_41 (by nlinarith [mul_le_mul_of_nonneg_right hP25 hP0]) hsz hq4 hVn

/-- **The σ-side for `e = p⁴q`, third vector `gW(A, 2)` with `A ∈ {1, 2, 6, 7}`** (the cos–sin
type of `A ∈ {1, 7}` by `hg41_cossin`, with `p⁴ < 2q` from `first_pi_2a_im`). -/
theorem hg4_sigma_side {π σ : GaussianInt} (hπ : Prime π)
    (hπa : ¬Associated π (star π)) (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ}
    (hpp : p.Prime) (hqp : q.Prime) (hp1 : p % 4 = 1) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {A : ℕ} (hA : A = 1 ∨ A = 2 ∨ A = 6 ∨ A = 7) {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1)
    (hε₂ : ε₂ = 1 ∨ ε₂ = -1) (hε₃ : ε₃ = 1 ∨ ε₃ = -1)
    (h : ε₁ * (gW π σ 8 2 8 2).im + ε₂ * (gW π σ 8 2 8 0).im + ε₃ * (gW π σ 8 2 A 2).im = 0) :
    False := by
  have hp5 := five_le hpp hp1
  obtain ⟨μ, hU⟩ := lemmaX_sigma π σ hσ hσa 8 2 A h
  obtain ⟨hσa', hq'⟩ := split_star hσa hq
  have hd : ε₂ = ε₁ ∨ ε₂ = -ε₁ := by
    rcases hε₁ with rfl | rfl <;> rcases hε₂ with rfl | rfl <;> norm_num
  rcases hA with rfl | rfl | rfl | rfl
  · -- `A = 1`: conjugate to the form of `A = 7`
    simp only [Nat.reduceMul, Nat.reduceSub] at hU
    have hs := congrArg star hU
    simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
    rcases hd with hd | hd
    · refine hg43_sincos hπ hπa hpp hqp hp5 hpq hp hq' (sgn_neg hε₂) hε₃
        (μ := μ) ?_
      rw [star_star]
      rw [hd] at hs ⊢
      push_cast at hs ⊢
      linear_combination hs
    · have F := first_pi_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (K := 8) (l := 1) (a := 1) (b := 2)
        (by norm_num) (by norm_num) hε₂ (by omega) h
      have hsz : (p : ℤ) ^ 4 < 2 * (q : ℤ) := by
        rw [show 2 * (2 * min 1 (8 - 1)) = 4 by omega, pow_one] at F
        exact F
      refine hg41_cossin hπ hπa (prime_star hσ) hσa' hpp hp1 hp hq' (d₁ := -ε₂) (d₄ := ε₃)
        (μ := μ) (sgn_neg hε₂) hε₃ hsz ?_
      rw [star_star]
      rw [hd] at hs ⊢
      push_cast at hs ⊢
      linear_combination hs
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    exact hg42_core hπ hπa hσ hσa hpp hqp hp5 hpq hp hq hε₁ hε₂ hε₃ hU
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    have hs := congrArg star hU
    simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
    refine hg42_core hπ hπa (prime_star hσ) hσa' hpp hqp hp5 hpq hp hq' (sgn_neg hε₂)
      (sgn_neg hε₁) hε₃ (μ := μ) ?_
    rw [star_star]
    push_cast
    linear_combination hs
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    rcases hd with hd | hd
    · rw [hd] at hU
      exact hg43_sincos hπ hπa hpp hqp hp5 hpq hp hq hε₁ hε₃ hU
    · have F := first_pi_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (K := 8) (l := 1) (a := 7) (b := 2)
        (by norm_num) (by norm_num) hε₂ (by omega) h
      have hsz : (p : ℤ) ^ 4 < 2 * (q : ℤ) := by
        rw [show 2 * (2 * min 7 (8 - 7)) = 4 by omega, pow_one] at F
        exact F
      refine hg41_cossin hπ hπa hσ hσa hpp hp1 hp hq (d₁ := ε₁) (d₄ := ε₃) (μ := μ) hε₁ hε₃ hsz ?_
      rw [hd] at hU
      push_cast at hU
      linear_combination hU

/-! ### The end games for `K = 8`, `L = 2` -/

theorem num_sg {q P R : ℤ} (hP : 0 ≤ P) (h1 : q ^ 4 ≤ 9 * P ^ 2) (h2 : R < 2 * q ^ 2)
    (h3 : 6 * P ≤ R) : False := by
  have hq : q ^ 2 ≤ 3 * P := by
    by_contra hc
    have hc' := not_le.mp hc
    have h0 : (0 : ℤ) ≤ 3 * P := by linarith
    have := mul_self_lt_mul_self h0 hc'
    nlinarith
  linarith

theorem num_cs8 {p q : ℤ} (hp8 : 390625 ≤ p ^ 8) (h1 : p ^ 4 < 2 * q) (h2 : q ^ 4 < 2 * p ^ 8) :
    False := by
  have a1 : p ^ 8 < 4 * q ^ 2 := by
    nlinarith [mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 4) h1]
  have a2 : p ^ 16 < 16 * q ^ 4 := by
    nlinarith [mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 8) a1]
  nlinarith [mul_le_mul_of_nonneg_right hp8 (by positivity : (0 : ℤ) ≤ p ^ 8)]

theorem num_2b8 {p q : ℕ} (hp : 5 ≤ p) (h1 : p ^ 4 < 2 * q) (h2 : q ^ 4 < 2 * p ^ 7) : False := by
  have h3 : (p ^ 4) ^ 4 < (2 * q) ^ 4 := Nat.pow_lt_pow_left h1 (by norm_num)
  have h4 : 1953125 ≤ p ^ 9 := by
    have := Nat.pow_le_pow_left hp 9
    rwa [show (5 : ℕ) ^ 9 = 1953125 by norm_num] at this
  have h5 := Nat.mul_le_mul_left (p ^ 7) h4
  have e1 : (p ^ 4) ^ 4 = p ^ 7 * p ^ 9 := by ring
  have e2 : (2 * q) ^ 4 = 16 * q ^ 4 := by ring
  have h0 : 0 < p ^ 7 := pow_pos (by omega) 7
  nlinarith

/-- **`Endgame2a 8 2`** (shape 2a for `e = p⁴q`). -/
theorem endgame2a_82 : Endgame2a 8 2 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq a b ha hb hnc _ ε₁ ε₂ ε₃ hε₁ hε₂ hε₃ h
  have hp5 := five_le hpp hp1
  have hq5 := five_le hqp hq1
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hq5' : (5 : ℤ) ≤ q := by exact_mod_cast hq5
  have hq2 : (25 : ℤ) ≤ (q : ℤ) ^ 2 := by nlinarith
  have hp4 := le_pow_four hp5'
  have hp8 : (390625 : ℤ) ≤ (p : ℤ) ^ 8 := by nlinarith
  by_cases hac : a = 0 ∨ a = 8
  · -- π-side: `b = 1`
    have hb1 : b = 1 := by
      have : ¬(b = 0 ∨ b = 2) := fun hb' => hnc ⟨hac, hb'⟩
      omega
    subst hb1
    obtain ⟨ε, hε, hrel⟩ : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧
        ε₁ * (gW π σ 8 2 8 2).im + ε₂ * (gW π σ 8 2 8 0).im + ε * (gW π σ 8 2 8 1).im = 0 := by
      rcases hac with rfl | rfl
      · refine ⟨-ε₃, sgn_neg hε₃, ?_⟩
        have f := im_gW_flip π σ (le_refl 8) (show 1 ≤ 2 by norm_num)
        rw [Nat.sub_self, show (2 : ℕ) - 1 = 1 by rfl] at f
        linear_combination h - ε₃ * f
      · exact ⟨ε₃, hε₃, h⟩
    have S := size_T hπ hπa hσ hσa hp hq (K := 8) (show 0 < 1 by norm_num)
      (show 1 < 2 by norm_num) hε₁ hε₂ hε hrel
    have F := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 8 by norm_num) (b := 1)
      (show 1 < 2 by norm_num) hε₁ hε₂ hrel
    have S' : ((p : ℤ) ^ 8) ^ 2 ≤ 9 * (q : ℤ) ^ 4 := by
      have e : ((p : ℤ) ^ 8) ^ 2 = (p : ℤ) ^ (2 * 8) := by ring
      rw [e]
      exact S
    have F' : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 8 := F
    exact num_side (by linarith) S' F'
  · have ha0 : 0 < a := by omega
    have haK : a < 8 := by omega
    by_cases hbc : b = 0 ∨ b = 2
    · obtain ⟨A, ε, hA0, hAK, hε, hrel⟩ : ∃ (A : ℕ) (ε : ℤ), 0 < A ∧ A < 8 ∧ (ε = 1 ∨ ε = -1) ∧
          ε₁ * (gW π σ 8 2 8 2).im + ε₂ * (gW π σ 8 2 8 0).im + ε * (gW π σ 8 2 A 2).im = 0 := by
        rcases hbc with rfl | rfl
        · refine ⟨8 - a, -ε₃, by omega, by omega, sgn_neg hε₃, ?_⟩
          have f := im_gW_flip π σ (Nat.sub_le 8 a) (le_refl 2)
          rw [Nat.sub_sub_self haK.le, Nat.sub_self] at f
          linear_combination h - ε₃ * f
        · exact ⟨a, ε₃, ha0, haK, hε₃, h⟩
      have U := size_U hπ hπa hσ hσa hp hq (L := 2) hA0 hAK hε₁ hε₂ hε hrel
      have F := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 2 by norm_num) hAK
        hε₁ hε₂ hrel
      have U' : (q : ℤ) ^ 4 ≤ 9 * ((p : ℤ) ^ 8) ^ 2 := by
        have e : ((p : ℤ) ^ 8) ^ 2 = (p : ℤ) ^ (2 * 8) := by ring
        rw [e]
        exact U
      interval_cases A
      · exact hg4_sigma_side hπ hπa hσ hσa hpp hqp hp1 hpq hp hq (Or.inl rfl) hε₁ hε₂ hε hrel
      · exact hg4_sigma_side hπ hπa hσ hσa hpp hqp hp1 hpq hp hq (Or.inr (Or.inl rfl))
          hε₁ hε₂ hε hrel
      · have F' : (p : ℤ) ^ 12 < 2 * (q : ℤ) ^ 2 := F
        exact num_sg (by positivity) U' F'
          (by nlinarith [mul_le_mul_of_nonneg_right hp4 (by positivity : (0 : ℤ) ≤ (p : ℤ) ^ 8)])
      · have F' : (p : ℤ) ^ 16 < 2 * (q : ℤ) ^ 2 := F
        exact num_sg (by positivity) U' F'
          (by nlinarith [mul_le_mul_of_nonneg_right hp8 (by positivity : (0 : ℤ) ≤ (p : ℤ) ^ 8)])
      · have F' : (p : ℤ) ^ 12 < 2 * (q : ℤ) ^ 2 := F
        exact num_sg (by positivity) U' F'
          (by nlinarith [mul_le_mul_of_nonneg_right hp4 (by positivity : (0 : ℤ) ≤ (p : ℤ) ^ 8)])
      · exact hg4_sigma_side hπ hπa hσ hσa hpp hqp hp1 hpq hp hq
          (Or.inr (Or.inr (Or.inl rfl))) hε₁ hε₂ hε hrel
      · exact hg4_sigma_side hπ hπa hσ hσa hpp hqp hp1 hpq hp hq
          (Or.inr (Or.inr (Or.inr rfl))) hε₁ hε₂ hε hrel
    · -- interior: `b = 1`; the first steps, one of them of imaginary type
      have hb1 : b = 1 := by omega
      subst hb1
      have F1 := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 2 by norm_num) haK
        hε₁ hε₂ h
      have F2 := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 8 by norm_num) (b := 1)
        (show 1 < 2 by norm_num) hε₁ hε₂ h
      have mp : (p : ℤ) ^ 4 ≤ (p : ℤ) ^ (2 * (2 * min a (8 - a))) := by
        have := Nat.pow_le_pow_right hpp.pos (show 4 ≤ 2 * (2 * min a (8 - a)) by omega)
        exact_mod_cast this
      have G1 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := lt_of_le_of_lt mp F1
      have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 8 := F2
      have hs : ε₁ = ε₂ ∨ ε₁ = -ε₂ := by
        rcases hε₁ with rfl | rfl <;> rcases hε₂ with rfl | rfl <;> norm_num
      rcases hs with hs | hs
      · have F3 := first_sigma_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (k := 4) (by norm_num)
          (b := 1) (show 1 < 2 by norm_num) hε₂ hs h
        have G3 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 4 := F3
        exact num_int hq2 G1 G3
      · have F3 := first_pi_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (l := 1) (by norm_num) haK
          hε₂ hs h
        have G3 : (p : ℤ) ^ 4 < 2 * (q : ℤ) := by
          have := lt_of_le_of_lt mp F3
          rwa [pow_one] at this
        exact num_cs8 hp8 G3 G2

/-- **`Endgame2b 8 2`** (shape 2b for `e = p⁴q`): `p⁴ < 2q` and `q⁴ < 2p⁷`. -/
theorem endgame2b_82 : Endgame2b 8 2 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 _ hpq hp hq A B b₀ hA0 hAK hB0 hBL hb₀ ε₁ ε₂ ε₃ hε₁ hε₂
    hε₃ h
  have hB1 : B = 1 := by omega
  subst hB1
  have F1 := first_pi_2b' hπ hπa hσ hσa hpp hqp hpq hp hq hB0 hBL hb₀ hε₁ hε₂ h
  have F2 := first_sigma_2b' hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hb₀ hε₁ hε₃ h
  have mp : (p : ℤ) ^ 4 ≤ (p : ℤ) ^ (2 * (2 * min A (8 - A))) := by
    have := Nat.pow_le_pow_right hpp.pos (show 4 ≤ 2 * (2 * min A (8 - A)) by omega)
    exact_mod_cast this
  have G1 : (p : ℤ) ^ 4 < 2 * (q : ℤ) := by
    have := lt_of_le_of_lt mp F1
    rwa [show (2 : ℕ) - 1 = 1 by rfl, pow_one] at this
  have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 7 := F2
  have G1' : p ^ 4 < 2 * q := by exact_mod_cast G1
  have G2' : q ^ 4 < 2 * p ^ 7 := by exact_mod_cast G2
  exact num_2b8 (five_le hpp hp1) G1' G2'

/-- The end games needed for `SevenTwoPrimeBounded 4 1`. -/
theorem endgames_p4q : ∀ k l : ℕ, 1 ≤ k → k ≤ 4 → 1 ≤ l → l ≤ 1 →
    Endgame2a (2 * k) (2 * l) ∧ Endgame2b (2 * k) (2 * l) := by
  intro k l hk1 hk2 hl1 hl2
  have hl : l = 1 := by omega
  subst hl
  interval_cases k
  · exact ⟨endgame2a_L2 (Or.inl rfl), endgame2b_L2 (Or.inl rfl)⟩
  · exact ⟨endgame2a_L2 (Or.inr rfl), endgame2b_L2 (Or.inr rfl)⟩
  · exact ⟨endgame2a_62, endgame2b_62⟩
  · exact ⟨endgame2a_82, endgame2b_82⟩

/-- **Theorem Hg41 (formalised): no hourglass has a centre root `m·p^k·q` with `k ≤ 4`** (`p ≠ q`
primes `≡ 1 (mod 4)`, no other prime `≡ 1 (mod 4)` in `m`). -/
theorem seven_p4q : SevenTwoPrimeBounded 4 1 :=
  bounded_of_endgames endgames_p4q

/-- **`SevenTwoPrimeBounded k l` for every `k + l ≤ 5` except `(3, 2)` and `(2, 3)`**: no hourglass
has a centre root `m·p^k·q^l` with such `k, l` (`p ≠ q` primes `≡ 1 (mod 4)`, no other prime
`≡ 1 (mod 4)` in `m`). -/
theorem seven_sum_le_five {k l : ℕ} (hkl : k + l ≤ 5) (h32 : ¬(k = 3 ∧ l = 2))
    (h23 : ¬(k = 2 ∧ l = 3)) : SevenTwoPrimeBounded k l := by
  by_cases h4 : k + l ≤ 4
  · exact seven_sum_le_four h4
  · rcases (show k = 0 ∨ k = 1 ∨ k = 4 ∨ k = 5 by omega) with rfl | rfl | rfl | rfl
    · obtain rfl : l = 5 := by omega
      exact bounded_swap (bounded_zero 5)
    · obtain rfl : l = 4 := by omega
      exact bounded_swap seven_p4q
    · obtain rfl : l = 1 := by omega
      exact seven_p4q
    · obtain rfl : l = 0 := by omega
      exact bounded_zero 5

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg42_core
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg43_sincos
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_41
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg41_cossin
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg4_sigma_side
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2a_82
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2b_82
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgames_p4q
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_p4q
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_sum_le_five
