import MagicSquareOfSquares.SevenTwoPrimesBox

/-!
# Seven squares, two primes: no centre root `p³q` (Theorem Hgl1 for `k = 3`)

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

**What is proved here.**
* `hg31_core`: for `e = p³q` (`K = 6`, `L = 2`) the σ-side support `(3, 1), (3, −1), (2, 1)` (third
  vector `gW(5, 2)`) is impossible. Lemma X gives `U = d₁ π¹² − d₂ π̄¹² + d₄ π¹⁰ π̄² = μ σ̄⁴`, and
  `q² ≤ 3p⁶` from the sizes.
  - cos–sin (`d₂ = −d₁`): `μ Im σ⁴ = −d₄ p² Im π⁸`, so `p² ∣ Im σ⁴`, so `p⁴ < 2q`
    (Lemma HgA twice), against `q² ≤ 3p⁶`. (The written proof, `SEVEN_TWO_PRIMES.md` §6.4, uses
    Corollary HgSide, `α < 3k/4`; this route needs no `|μ| ≥ 3`.)
  - sin–cos (`d₂ = d₁`): with `X = π²`, `Y = π̄²`, `U = d₁(X⁶ + e X⁵ Y − Y⁶)` and
    `Ū = d₁(−X⁶ + e X Y⁵ + Y⁶)`, `e = d₁d₄`; the explicit Bézout identity
    `(X⁴Y − eX³Y² + eXY⁴ − Y⁵) U + (X⁴Y − X²Y³ + eXY⁴) Ū = d₁ Y¹¹` (the resultant of the two
    sextics is `±1`; the coefficients were found with sympy, the identity is checked by `ring`) shows
    `μ ∣ π̄²²`, so `μ = ±1` (this is Theorem HgSide(d) for `(k, α) = (3, 2)`: `gcd(P, P*) = 1`).
    Then `π¹⁰ ∣ (σ̄² − κπ̄⁶)(σ̄² + κπ̄⁶)`, `κ² = ±1`, gives `p¹⁰ ≤ 2(q² + p⁶)` (Theorem
    HgSide(b)), against `q² ≤ 3p⁶`.
* `endgame2a_62`, `endgame2b_62`: the end games for `K = 6`, `L = 2`; every other support is closed
  by the sizes and the first steps.
* `seven_p3q : SevenTwoPrimeBounded 3 1`: no hourglass has a centre root `m·p^k·q` with `k ≤ 3`
  (`p ≠ q` primes `≡ 1 (mod 4)`, no prime `≡ 1 (mod 4)` in `m`): with `seven_p2q2`, the exponent
  pairs `(1,1)`, `(2,1)`, `(1,2)`, `(2,2)`, `(3,1)` (and `(1,3)`, naming the primes the other way) of
  Theorem Hg5. `(3,2)`, `(2,3)`, `(4,1)`, `(1,4)` are not done here (they are in `SevenTwoPrimesP4Q.lean`
  and `SevenTwoPrimesP3Q2.lean`; `seven_hg5` covers every `k + l ≤ 5`).

**This proves nothing open.** These are necessary conditions on a hypothetical hourglass.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes
  MagicSquareOfSquares.NineTwoPrimes

theorem le_pow_six {p : ℤ} (h : 5 ≤ p) : 15625 ≤ p ^ 6 := by
  have h2 : 25 ≤ p ^ 2 := by nlinarith
  have h4 : 625 ≤ p ^ 4 := le_pow_four h
  nlinarith

/-- **The core for `e = p³q`.** For split primes `p = π π̄ ≠ q = σ σ̄`, `p ≥ 5`, signs `d₁, d₂, d₄`
and `μ ∈ ℤ`, the identity `d₁ π¹² − d₂ π̄¹² + d₄ π¹⁰ π̄² = μ σ̄⁴` of Lemma X for the support
`(3, 1), (3, −1), (2, 1)` is impossible. -/
theorem hg31_core {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {d₁ d₂ d₄ μ : ℤ}
    (hd₁ : d₁ = 1 ∨ d₁ = -1) (hd₂ : d₂ = 1 ∨ d₂ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (h : (d₁ : GaussianInt) * π ^ 12 - d₂ * star π ^ 12 + d₄ * (π ^ 10 * star π ^ 2) =
      μ * star σ ^ 4) : False := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp0 : (0 : ℤ) < p := by exact_mod_cast hpp.pos
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hp4 := le_pow_four hp5'
  have hp6 := le_pow_six hp5'
  have hp2' : (25 : ℤ) ≤ (p : ℤ) ^ 2 := by nlinarith
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hq0 : (0 : ℤ) < q := by exact_mod_cast hqp.pos
  -- `π` does not divide the left side
  have hnd : ¬π ∣ (μ : GaussianInt) * star σ ^ 4 := by
    rw [← h]
    intro hd
    have h1 : π ∣ (d₂ : GaussianInt) * star π ^ 12 := by
      have e : (d₂ : GaussianInt) * star π ^ 12 = (d₁ * π ^ 12 + d₄ * (π ^ 10 * star π ^ 2)) -
          ((d₁ : GaussianInt) * π ^ 12 - d₂ * star π ^ 12 + d₄ * (π ^ 10 * star π ^ 2)) := by ring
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
  -- the size bound `q² ≤ 3 p⁶`
  have hsize : (q : ℤ) ^ 2 ≤ 3 * (p : ℤ) ^ 6 := by
    have hN := congrArg Zsqrtd.norm h
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow hq _).2] at hN
    have e : (d₁ : GaussianInt) * π ^ 12 - d₂ * star π ^ 12 + d₄ * (π ^ 10 * star π ^ 2) =
        (d₁ : GaussianInt) * π ^ 12 * 1 + ((-d₂ : ℤ) : GaussianInt) * star π ^ 12 * 1 +
          (d₄ : GaussianInt) * π ^ 10 * star π ^ 2 := by
      push_cast
      ring
    rw [e] at hN
    have h2 := norm_add3_le ((d₁ : GaussianInt) * π ^ 12 * 1)
      (((-d₂ : ℤ) : GaussianInt) * star π ^ 12 * 1) ((d₄ : GaussianInt) * π ^ 10 * star π ^ 2)
    rw [hN, norm_term, norm_term, norm_term, Zsqrtd.norm_one, (norm_split_pow hp 12).1,
      (norm_split_pow hp 12).2, (norm_split_pow hp 10).1, (norm_split_pow hp 2).2] at h2
    have s1 : d₁ ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have s2 : (-d₂) ^ 2 = 1 := by rcases hd₂ with rfl | rfl <;> norm_num
    have s4 : d₄ ^ 2 = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
    rw [s1, s2, s4] at h2
    have hμ1 : 1 ≤ μ * μ := by rcases lt_or_gt_of_ne hμ0 with h' | h' <;> nlinarith
    have hq4 : ((q : ℤ) ^ 2) * ((q : ℤ) ^ 2) ≤ (3 * (p : ℤ) ^ 6) * (3 * (p : ℤ) ^ 6) := by
      nlinarith [pow_pos hq0 4]
    by_contra hc
    have hc' := not_le.mp hc
    have h0 : (0 : ℤ) ≤ 3 * (p : ℤ) ^ 6 := by positivity
    have := mul_self_lt_mul_self h0 hc'
    linarith
  have hd : d₂ = d₁ ∨ d₂ = -d₁ := by
    rcases hd₁ with rfl | rfl <;> rcases hd₂ with rfl | rfl <;> norm_num
  have hcopμ : IsCoprime ((p : ℤ) ^ 2) μ :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hμp)
  rcases hd with hd | hd
  · -- sin–cos type: the Bézout identity gives `μ = ±1`; then the congruence modulo `π¹⁰`
    have hUb : (d₁ : GaussianInt) * star π ^ 12 - d₂ * π ^ 12 + d₄ * (star π ^ 10 * π ^ 2) =
        μ * σ ^ 4 := by
      have hs := congrArg star h
      simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
      exact hs
    have e1 : (d₁ : GaussianInt) * d₁ = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have e4 : (d₄ : GaussianInt) * d₄ = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
    rw [hd] at h hUb
    have key : (d₁ : GaussianInt) * star π ^ 22 = (μ : GaussianInt) *
        ((π ^ 8 * star π ^ 2 - d₁ * d₄ * π ^ 6 * star π ^ 4 + d₁ * d₄ * π ^ 2 * star π ^ 8 -
            star π ^ 10) * star σ ^ 4 +
          (π ^ 8 * star π ^ 2 - π ^ 4 * star π ^ 6 + d₁ * d₄ * π ^ 2 * star π ^ 8) * σ ^ 4) := by
      linear_combination (π ^ 8 * star π ^ 2 - d₁ * d₄ * π ^ 6 * star π ^ 4 +
          d₁ * d₄ * π ^ 2 * star π ^ 8 - star π ^ 10) * h +
        (π ^ 8 * star π ^ 2 - π ^ 4 * star π ^ 6 + d₁ * d₄ * π ^ 2 * star π ^ 8) * hUb +
        (d₄ * π ^ 18 * star π ^ 4 - d₄ * π ^ 6 * star π ^ 16) * e1 +
        (d₁ * π ^ 16 * star π ^ 6 - d₁ * π ^ 12 * star π ^ 10 - d₁ * π ^ 4 * star π ^ 18) * e4
    have hdv : (μ : GaussianInt) ∣ star π ^ 22 := by
      have h1 : (μ : GaussianInt) ∣ (d₁ : GaussianInt) * star π ^ 22 := ⟨_, key⟩
      have := dvd_mul_of_dvd_right h1 (d₁ : GaussianInt)
      rwa [← mul_assoc, e1, one_mul] at this
    have hm : μ ∣ (p : ℤ) ^ 22 := by
      obtain ⟨c, hc⟩ := hdv
      have hN := congrArg Zsqrtd.norm hc
      rw [(norm_split_pow hp 22).2, Zsqrtd.norm_mul, Zsqrtd.norm_intCast] at hN
      exact ⟨μ * c.norm, by rw [hN]; ring⟩
    have hcμ : IsCoprime μ (p : ℤ) := ((Prime.coprime_iff_not_dvd hpZ).mpr hμp).symm
    have hu : IsUnit μ := (hcμ.pow_right (n := 22)).isUnit_of_dvd' (dvd_refl μ) hm
    have hμ1 : μ * μ = 1 := by
      rcases Int.isUnit_iff.mp hu with rfl | rfl <;> norm_num
    -- `π¹⁰ ∣ σ̄⁴ + μ d₁ π̄¹²`
    have hcong : π ^ 10 ∣ star σ ^ 4 + ((μ * d₁ : ℤ) : GaussianInt) * star π ^ 12 := by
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
    have hFF : π ^ 10 ∣ (star σ ^ 2 - κ * star π ^ 6) * (star σ ^ 2 + κ * star π ^ 6) := by
      have e : (star σ ^ 2 - κ * star π ^ 6) * (star σ ^ 2 + κ * star π ^ 6) =
          star σ ^ 4 + ((μ * d₁ : ℤ) : GaussianInt) * star π ^ 12 := by
        push_cast at hκ ⊢
        linear_combination (-(star π ^ 12)) * hκ
      rw [e]
      exact hcong
    have nσ : ¬π ∣ star σ := fun hd' => hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inr hd'))
    have nσ' : ¬star π ∣ star σ := fun hd' =>
      hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inl (star_dvd_star.mp hd')))
    have hnot : ¬(π ∣ star σ ^ 2 - κ * star π ^ 6 ∧ π ∣ star σ ^ 2 + κ * star π ^ 6) := by
      rintro ⟨d1, d2⟩
      have h2s : π ∣ 2 * star σ ^ 2 := by
        have := dvd_add d1 d2
        rwa [show star σ ^ 2 - κ * star π ^ 6 + (star σ ^ 2 + κ * star π ^ 6) =
          2 * star σ ^ 2 by ring] at this
      rcases hπ.dvd_or_dvd h2s with h2 | h2
      · exact split_not_dvd_two hπ hπa h2
      · exact nσ (hπ.dvd_of_dvd_pow h2)
    have hne : ∀ s : GaussianInt, s = 1 ∨ s = -1 → star σ ^ 2 + s * κ * star π ^ 6 ≠ 0 := by
      intro s hs h0
      apply nσ'
      have e : star σ ^ 2 = -(s * κ) * star π ^ 6 := by linear_combination h0
      have : star π ∣ star σ ^ 2 := by
        rw [e]
        exact dvd_mul_of_dvd_right (dvd_pow_self (star π) (by norm_num)) _
      exact (prime_star hπ).dvd_of_dvd_pow this
    have hbound : ∀ s : GaussianInt, s = 1 ∨ s = -1 →
        π ^ 10 ∣ star σ ^ 2 + s * κ * star π ^ 6 → False := by
      intro s hs hdv'
      have h1 := norm_ge_of_dvd hp (hne s hs) hdv'
      have h2 := norm_add2_le (star σ ^ 2) (s * κ * star π ^ 6)
      have hsn : s.norm = 1 := by rcases hs with rfl | rfl <;> decide
      rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, hsn, hκn, (norm_split_pow hq 2).2,
        (norm_split_pow hp 6).2] at h2
      have h6 : (p : ℤ) ^ 10 ≤ 2 * ((q : ℤ) ^ 2 + (p : ℤ) ^ 6) := by linarith
      nlinarith [mul_le_mul_of_nonneg_right hp4 (le_of_lt (pow_pos hp0 6))]
    by_cases h1 : π ∣ star σ ^ 2 - κ * star π ^ 6
    · have h2 : ¬π ∣ star σ ^ 2 + κ * star π ^ 6 := fun h2 => hnot ⟨h1, h2⟩
      have hcop : IsCoprime (π ^ 10) (star σ ^ 2 + κ * star π ^ 6) :=
        IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπ).mpr h2)
      have := hcop.dvd_of_dvd_mul_right hFF
      exact hbound (-1) (Or.inr rfl) (by rw [show star σ ^ 2 + -1 * κ * star π ^ 6 =
        star σ ^ 2 - κ * star π ^ 6 by ring]; exact this)
    · have hcop : IsCoprime (π ^ 10) (star σ ^ 2 - κ * star π ^ 6) :=
        IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπ).mpr h1)
      have := hcop.dvd_of_dvd_mul_left hFF
      exact hbound 1 (Or.inl rfl) (by rw [show star σ ^ 2 + 1 * κ * star π ^ 6 =
        star σ ^ 2 + κ * star π ^ 6 by ring]; exact this)
  · -- cos–sin type: `μ Im σ⁴ = −d₄ p² Im π⁸`, so `p² ∣ Im σ⁴`
    have hmid : π ^ 10 * star π ^ 2 = (((p : ℤ) ^ 2 : ℤ) : GaussianInt) * π ^ 8 := by
      rw [Int.cast_pow, hp]
      ring
    have h' : (d₁ : GaussianInt) * π ^ 12 + ((-d₂ : ℤ) : GaussianInt) * star (π ^ 12) +
        ((d₄ * (p : ℤ) ^ 2 : ℤ) : GaussianInt) * π ^ 8 = (μ : GaussianInt) * star (σ ^ 4) := by
      rw [star_pow σ 4, ← h, hmid]
      simp only [star_pow]
      push_cast
      ring
    have him := congrArg Zsqrtd.im h'
    rw [Zsqrtd.im_add, Zsqrtd.im_add, im_intCast_mul, im_intCast_mul, im_intCast_mul,
      im_intCast_mul, Zsqrtd.im_star, Zsqrtd.im_star] at him
    have hI : μ * (σ ^ 4).im = -(d₄ * (p : ℤ) ^ 2 * (π ^ 8).im) := by
      linear_combination him - (π ^ 12).im * hd
    have hdv : (p : ℤ) ^ 2 ∣ μ * (σ ^ 4).im := ⟨-(d₄ * (π ^ 8).im), by rw [hI]; ring⟩
    have hdv' : (p : ℤ) ^ 2 ∣ (σ ^ 4).im := hcopμ.dvd_of_dvd_mul_left hdv
    have h4 : σ ^ 4 = (σ ^ 2) ^ 2 := by ring
    obtain ⟨-, him4⟩ := re_im_ne_zero hσ hσa (D := 2) (by norm_num)
    rw [show 2 * 2 = 4 by rfl, h4, im_sq] at him4
    rw [h4, im_sq] at hdv'
    have hcop2 : IsCoprime ((p : ℤ) ^ 2) 2 :=
      IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hp2)
    have hdv2 := hcop2.dvd_of_dvd_mul_left hdv'
    have hre2 : (σ ^ 2).re ≠ 0 := fun h0 => him4 (by rw [h0]; ring)
    have him2 : (σ ^ 2).im ≠ 0 := fun h0 => him4 (by rw [h0]; ring)
    have hn1 : ¬((p : ℤ) ∣ σ.re ∧ (p : ℤ) ∣ σ.im) := by
      have := not_dvd_re_im hπ hπa hpp hqp hpq hp hq 1
      rwa [pow_one] at this
    have hσn : σ.norm = (q : ℤ) := norm_of_split hq
    have hP4 : (p : ℤ) ^ 4 < 2 * (q : ℤ) := by
      rcases pow_dvd_or_of_mul hpZ hdv2 (not_dvd_re_im hπ hπa hpp hqp hpq hp hq 2) with h' | h'
      · have := hgA_re hpZ hp2 hn1 hre2 h'
        rw [hσn] at this
        nlinarith
      · have := hgA_im hpZ hp2 hn1 him2 h'
        rw [hσn] at this
        nlinarith
    have hsq := mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ (p : ℤ) ^ 4) hP4
    nlinarith [mul_le_mul_of_nonneg_right hp2' (le_of_lt (pow_pos hp0 6))]

/-- **The σ-side for `e = p³q`** (`K = 6`, `L = 2`, third vector `gW(A, 2)`, `A ∈ {1, 5}`). -/
theorem hg31_sigma_side {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {A : ℕ} (hA : A = 1 ∨ A = 5)
    {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1) (hε₃ : ε₃ = 1 ∨ ε₃ = -1)
    (h : ε₁ * (gW π σ 6 2 6 2).im + ε₂ * (gW π σ 6 2 6 0).im + ε₃ * (gW π σ 6 2 A 2).im = 0) :
    False := by
  obtain ⟨μ, hU⟩ := lemmaX_sigma π σ hσ hσa 6 2 A h
  rcases hA with rfl | rfl
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    have hs := congrArg star hU
    simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
    obtain ⟨hσa', hq'⟩ := split_star hσa hq
    refine hg31_core hπ hπa (prime_star hσ) hσa' hpp hqp hp5 hpq hp hq' (sgn_neg hε₂)
      (sgn_neg hε₁) hε₃ (μ := μ) ?_
    rw [star_star]
    push_cast
    linear_combination hs
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    exact hg31_core hπ hπa hσ hσa hpp hqp hp5 hpq hp hq hε₁ hε₂ hε₃ hU

/-! ### The end games for `K = 6`, `L = 2` -/

theorem num_s2 {p q : ℤ} (hp : 25 ≤ p ^ 2) (hp6 : 0 < p ^ 6) (h1 : q ^ 4 ≤ 9 * p ^ 12)
    (h2 : p ^ 8 < 2 * q ^ 2) : False := by
  have hq : q ^ 2 ≤ 3 * p ^ 6 := by
    by_contra hc
    have hc' := not_le.mp hc
    have h0 : (0 : ℤ) ≤ 3 * p ^ 6 := by linarith
    have := mul_self_lt_mul_self h0 hc'
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hp (le_of_lt hp6)]

theorem num_int6 {p q : ℤ} (hp : 25 ≤ p ^ 2) (hp6 : 0 < p ^ 6) (h1 : p ^ 4 < 2 * q ^ 2)
    (h2 : q ^ 4 < 2 * p ^ 6) : False := by
  have hsq := mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 4) h1
  nlinarith [mul_le_mul_of_nonneg_right hp (le_of_lt hp6)]

theorem num_2b6 {p q : ℕ} (hp : 5 ≤ p) (h1 : p ^ 4 < 2 * q) (h2 : q ^ 4 < 2 * p ^ 5) : False := by
  have h3 : (p ^ 4) ^ 4 < (2 * q) ^ 4 := Nat.pow_lt_pow_left h1 (by norm_num)
  have h4 : 48828125 ≤ p ^ 11 := by
    have := Nat.pow_le_pow_left hp 11
    rwa [show (5 : ℕ) ^ 11 = 48828125 by norm_num] at this
  have h5 := Nat.mul_le_mul_left (p ^ 5) h4
  have e1 : (p ^ 4) ^ 4 = p ^ 5 * p ^ 11 := by ring
  have e2 : (2 * q) ^ 4 = 16 * q ^ 4 := by ring
  have h0 : 0 < p ^ 5 := pow_pos (by omega) 5
  nlinarith

/-- **`Endgame2a 6 2`** (shape 2a for `e = p³q`). -/
theorem endgame2a_62 : Endgame2a 6 2 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq a b ha hb hnc _ ε₁ ε₂ ε₃ hε₁ hε₂ hε₃ h
  have hp5 := five_le hpp hp1
  have hq5 := five_le hqp hq1
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hq5' : (5 : ℤ) ≤ q := by exact_mod_cast hq5
  have hp0 : (0 : ℤ) < p := by linarith
  have hp2 : (25 : ℤ) ≤ (p : ℤ) ^ 2 := by nlinarith
  have hq2 : (25 : ℤ) ≤ (q : ℤ) ^ 2 := by nlinarith
  have hp6 : (25 : ℤ) ≤ (p : ℤ) ^ 6 := by linarith [le_pow_six hp5']
  by_cases hac : a = 0 ∨ a = 6
  · -- π-side: `b = 1`
    have hb1 : b = 1 := by
      have : ¬(b = 0 ∨ b = 2) := fun hb' => hnc ⟨hac, hb'⟩
      omega
    subst hb1
    obtain ⟨ε, hε, hrel⟩ : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧
        ε₁ * (gW π σ 6 2 6 2).im + ε₂ * (gW π σ 6 2 6 0).im + ε * (gW π σ 6 2 6 1).im = 0 := by
      rcases hac with rfl | rfl
      · refine ⟨-ε₃, sgn_neg hε₃, ?_⟩
        have f := im_gW_flip π σ (le_refl 6) (show 1 ≤ 2 by norm_num)
        rw [Nat.sub_self, show (2 : ℕ) - 1 = 1 by rfl] at f
        linear_combination h - ε₃ * f
      · exact ⟨ε₃, hε₃, h⟩
    have S := size_T hπ hπa hσ hσa hp hq (K := 6) (show 0 < 1 by norm_num)
      (show 1 < 2 by norm_num) hε₁ hε₂ hε hrel
    have F := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 6 by norm_num) (b := 1)
      (show 1 < 2 by norm_num) hε₁ hε₂ hrel
    have S' : ((p : ℤ) ^ 6) ^ 2 ≤ 9 * (q : ℤ) ^ 4 := by
      have e : ((p : ℤ) ^ 6) ^ 2 = (p : ℤ) ^ (2 * 6) := by ring
      rw [e]
      exact S
    have F' : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 6 := F
    exact num_side hp6 S' F'
  · have ha0 : 0 < a := by omega
    have haK : a < 6 := by omega
    by_cases hbc : b = 0 ∨ b = 2
    · obtain ⟨A, ε, hA0, hAK, hε, hrel⟩ : ∃ (A : ℕ) (ε : ℤ), 0 < A ∧ A < 6 ∧ (ε = 1 ∨ ε = -1) ∧
          ε₁ * (gW π σ 6 2 6 2).im + ε₂ * (gW π σ 6 2 6 0).im + ε * (gW π σ 6 2 A 2).im = 0 := by
        rcases hbc with rfl | rfl
        · refine ⟨6 - a, -ε₃, by omega, by omega, sgn_neg hε₃, ?_⟩
          have f := im_gW_flip π σ (Nat.sub_le 6 a) (le_refl 2)
          rw [Nat.sub_sub_self haK.le, Nat.sub_self] at f
          linear_combination h - ε₃ * f
        · exact ⟨a, ε₃, ha0, haK, hε₃, h⟩
      have U := size_U hπ hπa hσ hσa hp hq (L := 2) hA0 hAK hε₁ hε₂ hε hrel
      have F := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 2 by norm_num) hAK
        hε₁ hε₂ hrel
      have U' : (q : ℤ) ^ 4 ≤ 9 * (p : ℤ) ^ 12 := U
      interval_cases A
      · exact hg31_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (Or.inl rfl) hε₁ hε₂ hε hrel
      · have F' : (p : ℤ) ^ 8 < 2 * (q : ℤ) ^ 2 := F
        exact num_s2 hp2 (pow_pos hp0 6) U' F'
      · have F' : (p : ℤ) ^ 12 < 2 * (q : ℤ) ^ 2 := F
        exact num_side' hq2 U' F'
      · have F' : (p : ℤ) ^ 8 < 2 * (q : ℤ) ^ 2 := F
        exact num_s2 hp2 (pow_pos hp0 6) U' F'
      · exact hg31_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (Or.inr rfl) hε₁ hε₂ hε hrel
    · -- interior: `b = 1`
      have hb1 : b = 1 := by omega
      subst hb1
      have F1 := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 2 by norm_num) haK
        hε₁ hε₂ h
      have F2 := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 6 by norm_num) (b := 1)
        (show 1 < 2 by norm_num) hε₁ hε₂ h
      have hle : p ^ 4 ≤ p ^ (2 * (2 * min a (6 - a))) :=
        Nat.pow_le_pow_right hpp.pos (by omega)
      have hle' : (p : ℤ) ^ 4 ≤ (p : ℤ) ^ (2 * (2 * min a (6 - a))) := by exact_mod_cast hle
      have G1 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := lt_of_le_of_lt hle' F1
      have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 6 := F2
      exact num_int6 hp2 (pow_pos hp0 6) G1 G2

/-- **`Endgame2b 6 2`** (shape 2b for `e = p³q`): `p⁴ < 2q` and `q⁴ < 2p⁵`. -/
theorem endgame2b_62 : Endgame2b 6 2 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 _ hpq hp hq A B b₀ hA0 hAK hB0 hBL hb₀ ε₁ ε₂ ε₃ hε₁ hε₂
    hε₃ h
  have hB1 : B = 1 := by omega
  subst hB1
  have F1 := first_pi_2b' hπ hπa hσ hσa hpp hqp hpq hp hq hB0 hBL hb₀ hε₁ hε₂ h
  have F2 := first_sigma_2b' hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hb₀ hε₁ hε₃ h
  have mp : (p : ℤ) ^ 4 ≤ (p : ℤ) ^ (2 * (2 * min A (6 - A))) := by
    have := Nat.pow_le_pow_right hpp.pos (show 4 ≤ 2 * (2 * min A (6 - A)) by omega)
    exact_mod_cast this
  have G1 : (p : ℤ) ^ 4 < 2 * (q : ℤ) := by
    have := lt_of_le_of_lt mp F1
    rwa [show (2 : ℕ) - 1 = 1 by rfl, pow_one] at this
  have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 5 := F2
  have G1' : p ^ 4 < 2 * q := by exact_mod_cast G1
  have G2' : q ^ 4 < 2 * p ^ 5 := by exact_mod_cast G2
  exact num_2b6 (five_le hpp hp1) G1' G2'

/-- The end games needed for `SevenTwoPrimeBounded 3 1`. -/
theorem endgames_p3q : ∀ k l : ℕ, 1 ≤ k → k ≤ 3 → 1 ≤ l → l ≤ 1 →
    Endgame2a (2 * k) (2 * l) ∧ Endgame2b (2 * k) (2 * l) := by
  intro k l hk1 hk2 hl1 hl2
  have hl : l = 1 := by omega
  subst hl
  interval_cases k
  · exact ⟨endgame2a_L2 (Or.inl rfl), endgame2b_L2 (Or.inl rfl)⟩
  · exact ⟨endgame2a_L2 (Or.inr rfl), endgame2b_L2 (Or.inr rfl)⟩
  · exact ⟨endgame2a_62, endgame2b_62⟩

/-- **No hourglass has centre root `m·p^k·q` with `k ≤ 3`** (`p ≠ q` primes `≡ 1 (mod 4)`, no prime
`≡ 1 (mod 4)` in `m`): Theorem Hgl1 for `k ≤ 3`. A necessary condition on a hypothetical hourglass;
nothing open is decided. -/
theorem seven_p3q : SevenTwoPrimeBounded 3 1 := bounded_of_endgames endgames_p3q

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg31_core
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg31_sigma_side
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2a_62
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2b_62
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_p3q
