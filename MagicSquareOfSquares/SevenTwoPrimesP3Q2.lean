import MagicSquareOfSquares.SevenTwoPrimesP4Q
import MagicSquareOfSquares.SevenTwoPrimesCert64

/-!
# Seven squares, two primes: `e = p³q²` and Theorem Hg5 (`k + l ≤ 5`)

Written by an AI model (k3 / Claude, agent K3 of run 16), not read by a person.

**What is proved here** (`K = 6`, `L = 4`, i.e. `e = p³q²`).
* `hg32_sincos`: the σ-side support `(3, 2), (3, −2), (2, 2)` of sin–cos type,
  `d₁π¹² − d₁π̄¹² + d₄π¹⁰π̄² = μσ̄⁸`, is impossible: the Bézout identity of `hg31_core` (it does not
  involve `σ`) gives `μ = ±1`, then `π¹⁰ ∣ (σ̄⁴ − κπ̄⁶)(σ̄⁴ + κπ̄⁶)` against `q⁴ ≤ 3p⁶`
  (Theorem HgSide (b), (d) for this family).
* `hg32_sigma_side`: the same for the third vector `gW(A, 4)`, `A ∈ {1, 5}`.
* `ep_pi_2b0`, `ep_pi_2bL`: the first steps of shape 2b as divisibilities (`Ep`), with the exact
  exponents; `ep_int`: `Ep` gives `p^N ∣ Re` or `Im` of `σ^(2D)` (rational integers).
* `num_box`: `p^a₁ < 2q^d₁`, `q^a₂ < 2p^d₂`, `p ≥ 5` and `a₂ + d₁ + 2d₁d₂ ≤ 2a₁a₂` are contradictory.
* `endgame2a_64`, `endgame2b_64`: the end games for `K = 6`, `L = 4`. The two supports of shape 2b
  that the sizes leave (`p⁴ < 2q³`, `q⁴ < 2p⁵`) are closed by the kernel-checked finite check
  `fin64` (`SevenTwoPrimesCert64.lean`).
* `seven_p3q2 : SevenTwoPrimeBounded 3 2` and `seven_hg5`: **Theorem Hg5**, `SevenTwoPrimeBounded k l`
  for every `k + l ≤ 5`.

**This proves nothing open.** These are necessary conditions on a hypothetical hourglass.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes
  MagicSquareOfSquares.NineTwoPrimes

/-- **The σ-side support `(3, 2), (3, −2), (2, 2)` of `e = p³q²`, sin–cos type.** The identity
`d₁ π¹² − d₁ π̄¹² + d₄ π¹⁰ π̄² = μ σ̄⁸` is impossible (`p ≥ 5`, `p ≠ q` split). -/
theorem hg32_sincos {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {d₁ d₄ μ : ℤ}
    (hd₁ : d₁ = 1 ∨ d₁ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (h : (d₁ : GaussianInt) * π ^ 12 - d₁ * star π ^ 12 + d₄ * (π ^ 10 * star π ^ 2) =
      μ * star σ ^ 8) : False := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp0 : (0 : ℤ) < p := by exact_mod_cast hpp.pos
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hp4 := le_pow_four hp5'
  have hq0 : (0 : ℤ) < q := by exact_mod_cast hqp.pos
  -- `π` does not divide the left side
  have hnd : ¬π ∣ (μ : GaussianInt) * star σ ^ 8 := by
    rw [← h]
    intro hd
    have h1 : π ∣ (d₁ : GaussianInt) * star π ^ 12 := by
      have e : (d₁ : GaussianInt) * star π ^ 12 = (d₁ * π ^ 12 + d₄ * (π ^ 10 * star π ^ 2)) -
          ((d₁ : GaussianInt) * π ^ 12 - d₁ * star π ^ 12 + d₄ * (π ^ 10 * star π ^ 2)) := by ring
      rw [e]
      exact dvd_sub (dvd_add ((dvd_pow_self π (by norm_num)).mul_left _)
        (((dvd_pow_self π (by norm_num)).mul_right _).mul_left _)) hd
    rcases hπ.dvd_or_dvd h1 with h' | h'
    · rcases hd₁ with rfl | rfl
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
    exact ⟨star π * m * star σ ^ 8, by ring⟩
  -- the size bound `q⁴ ≤ 3 p⁶`
  have hsize : (q : ℤ) ^ 4 ≤ 3 * (p : ℤ) ^ 6 := by
    have hN := congrArg Zsqrtd.norm h
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow hq _).2] at hN
    have e : (d₁ : GaussianInt) * π ^ 12 - d₁ * star π ^ 12 + d₄ * (π ^ 10 * star π ^ 2) =
        (d₁ : GaussianInt) * π ^ 12 * 1 + ((-d₁ : ℤ) : GaussianInt) * star π ^ 12 * 1 +
          (d₄ : GaussianInt) * π ^ 10 * star π ^ 2 := by
      push_cast
      ring
    rw [e] at hN
    have h2 := norm_add3_le ((d₁ : GaussianInt) * π ^ 12 * 1)
      (((-d₁ : ℤ) : GaussianInt) * star π ^ 12 * 1) ((d₄ : GaussianInt) * π ^ 10 * star π ^ 2)
    rw [hN, norm_term, norm_term, norm_term, Zsqrtd.norm_one, (norm_split_pow hp 12).1,
      (norm_split_pow hp 12).2, (norm_split_pow hp 10).1, (norm_split_pow hp 2).2] at h2
    have s1 : d₁ ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have s2 : (-d₁) ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
    have s4 : d₄ ^ 2 = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
    rw [s1, s2, s4] at h2
    have hμ1 : 1 ≤ μ * μ := by rcases lt_or_gt_of_ne hμ0 with h' | h' <;> nlinarith
    have hq4 : ((q : ℤ) ^ 4) * ((q : ℤ) ^ 4) ≤ (3 * (p : ℤ) ^ 6) * (3 * (p : ℤ) ^ 6) := by
      nlinarith [pow_pos hq0 8]
    by_contra hc
    have hc' := not_le.mp hc
    have h0 : (0 : ℤ) ≤ 3 * (p : ℤ) ^ 6 := by positivity
    have := mul_self_lt_mul_self h0 hc'
    linarith
  have hUb : (d₁ : GaussianInt) * star π ^ 12 - d₁ * π ^ 12 + d₄ * (star π ^ 10 * π ^ 2) =
      μ * σ ^ 8 := by
    have hs := congrArg star h
    simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
    exact hs
  have e1 : (d₁ : GaussianInt) * d₁ = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
  have e4 : (d₄ : GaussianInt) * d₄ = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
  -- the Bézout identity of `hg31_core`: `μ ∣ π̄²²`
  have key : (d₁ : GaussianInt) * star π ^ 22 = (μ : GaussianInt) *
      ((π ^ 8 * star π ^ 2 - d₁ * d₄ * π ^ 6 * star π ^ 4 + d₁ * d₄ * π ^ 2 * star π ^ 8 -
          star π ^ 10) * star σ ^ 8 +
        (π ^ 8 * star π ^ 2 - π ^ 4 * star π ^ 6 + d₁ * d₄ * π ^ 2 * star π ^ 8) * σ ^ 8) := by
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
  -- `π¹⁰ ∣ σ̄⁸ + μ d₁ π̄¹²`
  have hcong : π ^ 10 ∣ star σ ^ 8 + ((μ * d₁ : ℤ) : GaussianInt) * star π ^ 12 := by
    refine ⟨(μ : GaussianInt) * (d₁ * π ^ 2 + d₄ * star π ^ 2), ?_⟩
    have hμ1' : (μ : GaussianInt) * μ = 1 := by exact_mod_cast hμ1
    push_cast
    linear_combination (-(μ : GaussianInt)) * h - star σ ^ 8 * hμ1'
  obtain ⟨κ, hκ, hκn⟩ : ∃ κ : GaussianInt, κ * κ = ((-(μ * d₁) : ℤ) : GaussianInt) ∧
      κ.norm = 1 := by
    have hc : -(μ * d₁) = 1 ∨ -(μ * d₁) = -1 := by
      rcases Int.isUnit_iff.mp hu with rfl | rfl <;> rcases hd₁ with rfl | rfl <;> norm_num
    rcases hc with hc | hc
    · exact ⟨1, by rw [hc]; norm_num, Zsqrtd.norm_one⟩
    · exact ⟨gi, by rw [hc, gi_mul_gi]; norm_num, by decide⟩
  have hFF : π ^ 10 ∣ (star σ ^ 4 - κ * star π ^ 6) * (star σ ^ 4 + κ * star π ^ 6) := by
    have e : (star σ ^ 4 - κ * star π ^ 6) * (star σ ^ 4 + κ * star π ^ 6) =
        star σ ^ 8 + ((μ * d₁ : ℤ) : GaussianInt) * star π ^ 12 := by
      push_cast at hκ ⊢
      linear_combination (-(star π ^ 12)) * hκ
    rw [e]
    exact hcong
  have nσ : ¬π ∣ star σ := fun hd' => hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inr hd'))
  have nσ' : ¬star π ∣ star σ := fun hd' =>
    hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq (Or.inl (star_dvd_star.mp hd')))
  have hnot : ¬(π ∣ star σ ^ 4 - κ * star π ^ 6 ∧ π ∣ star σ ^ 4 + κ * star π ^ 6) := by
    rintro ⟨d1, d2⟩
    have h2s : π ∣ 2 * star σ ^ 4 := by
      have := dvd_add d1 d2
      rwa [show star σ ^ 4 - κ * star π ^ 6 + (star σ ^ 4 + κ * star π ^ 6) =
        2 * star σ ^ 4 by ring] at this
    rcases hπ.dvd_or_dvd h2s with h2 | h2
    · exact split_not_dvd_two hπ hπa h2
    · exact nσ (hπ.dvd_of_dvd_pow h2)
  have hne : ∀ s : GaussianInt, s = 1 ∨ s = -1 → star σ ^ 4 + s * κ * star π ^ 6 ≠ 0 := by
    intro s hs h0
    apply nσ'
    have e : star σ ^ 4 = -(s * κ) * star π ^ 6 := by linear_combination h0
    have : star π ∣ star σ ^ 4 := by
      rw [e]
      exact dvd_mul_of_dvd_right (dvd_pow_self (star π) (by norm_num)) _
    exact (prime_star hπ).dvd_of_dvd_pow this
  have hbound : ∀ s : GaussianInt, s = 1 ∨ s = -1 →
      π ^ 10 ∣ star σ ^ 4 + s * κ * star π ^ 6 → False := by
    intro s hs hdv'
    have h1 := norm_ge_of_dvd hp (hne s hs) hdv'
    have h2 := norm_add2_le (star σ ^ 4) (s * κ * star π ^ 6)
    have hsn : s.norm = 1 := by rcases hs with rfl | rfl <;> decide
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, hsn, hκn, (norm_split_pow hq 4).2,
      (norm_split_pow hp 6).2] at h2
    have h6 : (p : ℤ) ^ 10 ≤ 2 * ((q : ℤ) ^ 4 + (p : ℤ) ^ 6) := by linarith
    nlinarith [mul_le_mul_of_nonneg_right hp4 (le_of_lt (pow_pos hp0 6)), pow_pos hp0 6]
  by_cases h1 : π ∣ star σ ^ 4 - κ * star π ^ 6
  · have h2 : ¬π ∣ star σ ^ 4 + κ * star π ^ 6 := fun h2 => hnot ⟨h1, h2⟩
    have hcop : IsCoprime (π ^ 10) (star σ ^ 4 + κ * star π ^ 6) :=
      IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπ).mpr h2)
    have := hcop.dvd_of_dvd_mul_right hFF
    exact hbound (-1) (Or.inr rfl) (by rw [show star σ ^ 4 + -1 * κ * star π ^ 6 =
      star σ ^ 4 - κ * star π ^ 6 by ring]; exact this)
  · have hcop : IsCoprime (π ^ 10) (star σ ^ 4 - κ * star π ^ 6) :=
      IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hπ).mpr h1)
    have := hcop.dvd_of_dvd_mul_left hFF
    exact hbound 1 (Or.inl rfl) (by rw [show star σ ^ 4 + 1 * κ * star π ^ 6 =
      star σ ^ 4 + κ * star π ^ 6 by ring]; exact this)

/-- **The σ-side for `e = p³q²`, sin–cos type** (`K = 6`, `L = 4`, third vector `gW(A, 4)`,
`A ∈ {1, 5}`, `ε₂ = ε₁`). -/
theorem hg32_sigma_side {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp5 : 5 ≤ p) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {A : ℕ} (hA : A = 1 ∨ A = 5)
    {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1) (hε₃ : ε₃ = 1 ∨ ε₃ = -1)
    (he : ε₂ = ε₁)
    (h : ε₁ * (gW π σ 6 4 6 4).im + ε₂ * (gW π σ 6 4 6 0).im + ε₃ * (gW π σ 6 4 A 4).im = 0) :
    False := by
  obtain ⟨μ, hU⟩ := lemmaX_sigma π σ hσ hσa 6 4 A h
  rcases hA with rfl | rfl
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    have hs := congrArg star hU
    simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hs
    obtain ⟨-, hq'⟩ := split_star hσa hq
    refine hg32_sincos hπ hπa hpp hqp hp5 hpq hp hq' (d₁ := -ε₂) (d₄ := ε₃) (μ := μ)
      (sgn_neg hε₂) hε₃ ?_
    rw [star_star]
    rw [he] at hs ⊢
    push_cast at hs ⊢
    linear_combination hs
  · simp only [Nat.reduceMul, Nat.reduceSub] at hU
    rw [he] at hU
    exact hg32_sincos hπ hπa hpp hqp hp5 hpq hp hq hε₁ hε₃ hU

/-! ### The first steps of shape 2b as divisibilities -/

/-- First step at `π`, shape 2b, corner `gW(K, 0)`: `Ep π σ (2 min(A, K − A)) B`. -/
theorem ep_pi_2b0 {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π)) {p q : ℕ}
    (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hBL : B < L)
    {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1)
    (h : ε₁ * (gW π σ K L K 0).im + ε₂ * (gW π σ K L K B).im + ε₃ * (gW π σ K L A L).im = 0) :
    Ep π σ (2 * min A (K - A)) B := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have b1 := bin23 hπ hπa (e₂ := ε₁) (e₃ := ε₂) (e₄ := ε₃) h
  exact Ep_of23 hBL.le hε₁ hε₂ (hcop (2 * (L - B))).1 b1

/-- First step at `π`, shape 2b, corner `gW(K, L)`: `Ep π σ (2 min(A, K − A)) (L − B)`. -/
theorem ep_pi_2bL {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π)) {p q : ℕ}
    (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hBL : B < L)
    {ε₁ ε₂ ε₃ : ℤ} (hε₁ : ε₁ = 1 ∨ ε₁ = -1) (hε₂ : ε₂ = 1 ∨ ε₂ = -1)
    (h : ε₁ * (gW π σ K L K L).im + ε₂ * (gW π σ K L K B).im + ε₃ * (gW π σ K L A L).im = 0) :
    Ep π σ (2 * min A (K - A)) (L - B) := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have b1 := bin13 hπ hπa (e₁ := ε₁) (e₃ := ε₂) (e₄ := ε₃) h
  exact Ep_of13 hBL.le hε₁ hε₂ (hcop (2 * B)).2 b1

/-- `Ep π σ N D` makes `p^N` divide `Re σ^(2D)` or `Im σ^(2D)` (rational integers). -/
theorem ep_int {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π)) {p : ℕ}
    (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) {N D : ℕ} (h : Ep π σ N D) :
    (p : ℤ) ^ N ∣ (σ ^ (2 * D)).re ∨ (p : ℤ) ^ N ∣ (σ ^ (2 * D)).im := by
  obtain ⟨ε, hε, hd⟩ := h
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hcop2 : IsCoprime ((p : ℤ) ^ N) 2 :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hp2)
  rcases hε with rfl | rfl
  · right
    have e : σ ^ (2 * D) - ((1 : ℤ) : GaussianInt) * star σ ^ (2 * D) =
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
    exact hcop2.dvd_of_dvd_mul_left hz
  · left
    have e : σ ^ (2 * D) - ((-1 : ℤ) : GaussianInt) * star σ ^ (2 * D) =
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
    exact hcop2.dvd_of_dvd_mul_left hz

/-! ### Numerical lemmas -/

/-- `p^a₁ < 2q^d₁` and `q^a₂ < 2p^d₂` with `p ≥ 5` are contradictory when
`a₂ + d₁ + 2 d₁ d₂ ≤ 2 a₁ a₂`. -/
theorem num_box {p q a1 d1 a2 d2 : ℕ} (hp : 5 ≤ p) (h1 : p ^ a1 < 2 * q ^ d1)
    (h2 : q ^ a2 < 2 * p ^ d2) (ha2 : a2 ≠ 0) (hc : a2 + d1 + 2 * (d1 * d2) ≤ 2 * (a1 * a2)) :
    False := by
  have s1 : (p ^ a1) ^ a2 < (2 * q ^ d1) ^ a2 := Nat.pow_lt_pow_left h1 ha2
  have s2 : (q ^ a2) ^ d1 ≤ (2 * p ^ d2) ^ d1 := Nat.pow_le_pow_left h2.le d1
  have e1 : (2 * q ^ d1) ^ a2 = 2 ^ a2 * (q ^ a2) ^ d1 := by ring
  have e2 : (2 * p ^ d2) ^ d1 = 2 ^ d1 * p ^ (d1 * d2) := by ring
  have s3 : p ^ (a1 * a2) < 2 ^ (a2 + d1) * p ^ (d1 * d2) := by
    calc p ^ (a1 * a2) = (p ^ a1) ^ a2 := pow_mul p a1 a2
      _ < (2 * q ^ d1) ^ a2 := s1
      _ = 2 ^ a2 * (q ^ a2) ^ d1 := e1
      _ ≤ 2 ^ a2 * (2 * p ^ d2) ^ d1 := Nat.mul_le_mul_left _ s2
      _ = 2 ^ (a2 + d1) * p ^ (d1 * d2) := by rw [e2, pow_add, mul_assoc]
  have hle : d1 * d2 ≤ a1 * a2 := by omega
  have s4 : 2 ^ (a2 + d1) ≤ p ^ (a1 * a2 - d1 * d2) := by
    calc 2 ^ (a2 + d1) ≤ 2 ^ (2 * (a1 * a2 - d1 * d2)) :=
          Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 4 ^ (a1 * a2 - d1 * d2) := by rw [pow_mul]; norm_num
      _ ≤ p ^ (a1 * a2 - d1 * d2) := Nat.pow_le_pow_left (by omega) _
  have s5 : p ^ (a1 * a2) = p ^ (a1 * a2 - d1 * d2) * p ^ (d1 * d2) := by
    rw [← pow_add]
    congr 1
    omega
  have s6 : 2 ^ (a2 + d1) * p ^ (d1 * d2) ≤ p ^ (a1 * a2) := by
    rw [s5]
    exact Nat.mul_le_mul_right _ s4
  exact absurd (lt_of_lt_of_le s3 s6) (lt_irrefl _)

theorem num_s4 {p q : ℤ} (hp4 : 625 ≤ p ^ 4) (hp12 : 0 < p ^ 12) (h1 : q ^ 8 ≤ 9 * p ^ 12)
    (h2 : p ^ 8 < 2 * q ^ 4) : False := by
  nlinarith [mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 8) h2,
    mul_le_mul_of_nonneg_right hp4 hp12.le]

theorem num_s4' {q P : ℤ} (hq4 : 625 ≤ q ^ 4) (h1 : q ^ 8 ≤ 9 * P) (h2 : P < 2 * q ^ 4) :
    False := by
  nlinarith [mul_le_mul_of_nonneg_right hq4 (by positivity : (0 : ℤ) ≤ q ^ 4)]

theorem num_cs64 {p q : ℤ} (hp4 : 625 ≤ p ^ 4) (hp12 : 0 < p ^ 12) (h1 : p ^ 4 < 2 * q ^ 2)
    (h2 : q ^ 8 ≤ 9 * p ^ 12) : False := by
  have a1 : p ^ 8 < 4 * q ^ 4 := by
    nlinarith [mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 4) h1]
  have a2 : p ^ 16 < 16 * q ^ 8 := by
    nlinarith [mul_self_lt_mul_self (by positivity : (0 : ℤ) ≤ p ^ 8) a1]
  nlinarith [mul_le_mul_of_nonneg_right hp4 hp12.le]

theorem num_int3 {p q : ℤ} (hp : 5 ≤ p) (h1 : p ^ 4 < 2 * q ^ 4) (h2 : q ^ 4 < 2 * p ^ 3) :
    False := by
  have hp3 : 0 < p ^ 3 := pow_pos (by linarith) 3
  nlinarith [mul_le_mul_of_nonneg_right hp hp3.le]

/-! ### The end games for `K = 6`, `L = 4` -/

/-- **`Endgame2a 6 4`** (shape 2a for `e = p³q²`). -/
theorem endgame2a_64 : Endgame2a 6 4 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq a b ha hb hnc _ ε₁ ε₂ ε₃ hε₁ hε₂ hε₃ h
  have hp5 := five_le hpp hp1
  have hq5 := five_le hqp hq1
  have hp5' : (5 : ℤ) ≤ p := by exact_mod_cast hp5
  have hq5' : (5 : ℤ) ≤ q := by exact_mod_cast hq5
  have hp0 : (0 : ℤ) < p := by linarith
  have hp2 : (25 : ℤ) ≤ (p : ℤ) ^ 2 := by nlinarith
  have hp6 : (25 : ℤ) ≤ (p : ℤ) ^ 6 := by linarith [le_pow_six hp5']
  have hp4 := le_pow_four hp5'
  have hq4 := le_pow_four hq5'
  by_cases hac : a = 0 ∨ a = 6
  · -- π-side: normalise to `gW(6, B)`, `0 < B < 4`
    have hb0 : 0 < b ∧ b < 4 := by
      have : ¬(b = 0 ∨ b = 4) := fun hb' => hnc ⟨hac, hb'⟩
      omega
    obtain ⟨B, ε, hB0, hBL, hε, hrel⟩ : ∃ (B : ℕ) (ε : ℤ), 0 < B ∧ B < 4 ∧ (ε = 1 ∨ ε = -1) ∧
        ε₁ * (gW π σ 6 4 6 4).im + ε₂ * (gW π σ 6 4 6 0).im + ε * (gW π σ 6 4 6 B).im = 0 := by
      rcases hac with rfl | rfl
      · refine ⟨4 - b, -ε₃, by omega, by omega, sgn_neg hε₃, ?_⟩
        have f := im_gW_flip π σ (le_refl 6) (Nat.sub_le 4 b)
        rw [Nat.sub_self, Nat.sub_sub_self hb0.2.le] at f
        linear_combination h - ε₃ * f
      · exact ⟨b, ε₃, hb0.1, hb0.2, hε₃, h⟩
    interval_cases B
    · -- `(3, −1)`: the core of Hg21 (`l = 3`) with the primes exchanged
      obtain ⟨s1, s2, s3, -⟩ := swap_ims π σ 6 4 0 1
      have hs : ε₁ * (gW σ π 4 6 4 6).im + (-ε₂) * (gW σ π 4 6 4 0).im +
          ε * (gW σ π 4 6 1 6).im = 0 := by
        linear_combination hrel - ε₁ * s1 - ε₂ * s2 - ε * s3
      exact hg21_sigma_side hσ hσa hπ hπa hqp hpp hq5 (Ne.symm hpq) hq hp (l := 3) (by norm_num)
        (Or.inl rfl) hε₁ (sgn_neg hε₂) hε hs
    · -- `(3, 0)`: Lemma X sizes at `π` and the first step at `σ`
      have S := size_T hπ hπa hσ hσa hp hq (K := 6) (show 0 < 2 by norm_num)
        (show 2 < 4 by norm_num) hε₁ hε₂ hε hrel
      have F := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 6 by norm_num) (b := 2)
        (show 2 < 4 by norm_num) hε₁ hε₂ hrel
      have S' : ((p : ℤ) ^ 6) ^ 2 ≤ 9 * (q : ℤ) ^ 8 := by
        have e : ((p : ℤ) ^ 6) ^ 2 = (p : ℤ) ^ (2 * 6) := by ring
        rw [e]
        exact S
      have F' : (q : ℤ) ^ 8 < 2 * (p : ℤ) ^ 6 := F
      exact num_side hp6 S' F'
    · obtain ⟨s1, s2, s3, -⟩ := swap_ims π σ 6 4 0 3
      have hs : ε₁ * (gW σ π 4 6 4 6).im + (-ε₂) * (gW σ π 4 6 4 0).im +
          ε * (gW σ π 4 6 3 6).im = 0 := by
        linear_combination hrel - ε₁ * s1 - ε₂ * s2 - ε * s3
      exact hg21_sigma_side hσ hσa hπ hπa hqp hpp hq5 (Ne.symm hpq) hq hp (l := 3) (by norm_num)
        (Or.inr rfl) hε₁ (sgn_neg hε₂) hε hs
  · have ha0 : 0 < a := by omega
    have haK : a < 6 := by omega
    by_cases hbc : b = 0 ∨ b = 4
    · -- σ-side: normalise to `gW(A, 4)`
      obtain ⟨A, ε, hA0, hAK, hε, hrel⟩ : ∃ (A : ℕ) (ε : ℤ), 0 < A ∧ A < 6 ∧ (ε = 1 ∨ ε = -1) ∧
          ε₁ * (gW π σ 6 4 6 4).im + ε₂ * (gW π σ 6 4 6 0).im + ε * (gW π σ 6 4 A 4).im = 0 := by
        rcases hbc with rfl | rfl
        · refine ⟨6 - a, -ε₃, by omega, by omega, sgn_neg hε₃, ?_⟩
          have f := im_gW_flip π σ (Nat.sub_le 6 a) (le_refl 4)
          rw [Nat.sub_sub_self haK.le, Nat.sub_self] at f
          linear_combination h - ε₃ * f
        · exact ⟨a, ε₃, ha0, haK, hε₃, h⟩
      have U := size_U hπ hπa hσ hσa hp hq (L := 4) hA0 hAK hε₁ hε₂ hε hrel
      have F := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 4 by norm_num) hAK
        hε₁ hε₂ hrel
      have U' : (q : ℤ) ^ 8 ≤ 9 * (p : ℤ) ^ 12 := U
      have hd : ε₂ = ε₁ ∨ ε₁ = -ε₂ := by
        rcases hε₁ with rfl | rfl <;> rcases hε₂ with rfl | rfl <;> norm_num
      interval_cases A
      · rcases hd with hd | hd
        · exact hg32_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (Or.inl rfl) hε₁ hε₂ hε hd hrel
        · have F3 := first_pi_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (l := 2) (by norm_num)
            (show 1 < 6 by norm_num) hε₂ hd hrel
          have G : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := by
            rwa [show 2 * (2 * min 1 (6 - 1)) = 4 by omega] at F3
          exact num_cs64 hp4 (pow_pos hp0 12) G U'
      · have F' : (p : ℤ) ^ 8 < 2 * (q : ℤ) ^ 4 := F
        exact num_s4 hp4 (pow_pos hp0 12) U' F'
      · have F' : (p : ℤ) ^ 12 < 2 * (q : ℤ) ^ 4 := F
        exact num_s4' hq4 U' F'
      · have F' : (p : ℤ) ^ 8 < 2 * (q : ℤ) ^ 4 := F
        exact num_s4 hp4 (pow_pos hp0 12) U' F'
      · rcases hd with hd | hd
        · exact hg32_sigma_side hπ hπa hσ hσa hpp hqp hp5 hpq hp hq (Or.inr rfl) hε₁ hε₂ hε hd hrel
        · have F3 := first_pi_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (l := 2) (by norm_num)
            (show 5 < 6 by norm_num) hε₂ hd hrel
          have G : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := by
            rwa [show 2 * (2 * min 5 (6 - 5)) = 4 by omega] at F3
          exact num_cs64 hp4 (pow_pos hp0 12) G U'
    · -- interior: the two first steps, one of them of imaginary type
      have hb0 : 0 < b := by omega
      have hbL : b < 4 := by omega
      have F1 := first_pi_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 4 by norm_num) haK
        hε₁ hε₂ h
      have F2 := first_sigma_2a hπ hπa hσ hσa hpp hqp hpq hp hq (show 0 < 6 by norm_num) hbL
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
      have G2 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 6 :=
        lt_of_le_of_lt (mq _ (by omega)) F2
      have hs : ε₁ = ε₂ ∨ ε₁ = -ε₂ := by
        rcases hε₁ with rfl | rfl <;> rcases hε₂ with rfl | rfl <;> norm_num
      rcases hs with hs | hs
      · have F3 := first_sigma_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (k := 3) (by norm_num) hbL
          hε₂ hs h
        have G3 : (q : ℤ) ^ 4 < 2 * (p : ℤ) ^ 3 := lt_of_le_of_lt (mq _ (by omega)) F3
        exact num_int3 hp5' G1 G3
      · have F3 := first_pi_2a_im hπ hπa hσ hσa hpp hqp hpq hp hq (l := 2) (by norm_num) haK
          hε₂ hs h
        have G3 : (p : ℤ) ^ 4 < 2 * (q : ℤ) ^ 2 := lt_of_le_of_lt (mp _ (by omega)) F3
        exact num_int6 hp2 (pow_pos hp0 6) G3 G2

/-- **`Endgame2b 6 4`** (shape 2b for `e = p³q²`): the first steps with their exact exponents,
`num_box`, and for the two supports that the sizes leave, the finite check `fin64`. -/
theorem endgame2b_64 : Endgame2b 6 4 := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hp1 hq1 hpq hp hq A B b₀ hA0 hAK hB0 hBL hb₀ ε₁ ε₂ ε₃ hε₁ hε₂
    hε₃ h
  have hp5 := five_le hpp hp1
  have hn : π.norm = (p : ℤ) := norm_of_split hp
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ 6 4 A B
  rcases hb₀ with rfl | rfl
  · -- corner `gW(6, 0)`
    have Eπ := ep_pi_2b0 hπ hπa hpp hqp hpq hp hq hBL hε₁ hε₂ h
    have hs : (-ε₁) * (gW σ π 4 6 4 0).im + ε₃ * (gW σ π 4 6 4 A).im +
        ε₂ * (gW σ π 4 6 B 6).im = 0 := by
      linear_combination h - ε₁ * s2 - ε₂ * s3 - ε₃ * s4
    have Eσ := ep_pi_2b0 hσ hσa hqp hpp (Ne.symm hpq) hq hp hAK (sgn_neg hε₁) hε₃ hs
    have F1 := lemmaA hπ hπa hσ hσa hpp hqp hpq hp hq (by omega) Eπ
    have F2 := lemmaA hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp (by omega) Eσ
    have G1 : p ^ (2 * (2 * min A (6 - A))) < 2 * q ^ B := by exact_mod_cast F1
    have G2 : q ^ (2 * (2 * min B (4 - B))) < 2 * p ^ A := by exact_mod_cast F2
    have hD := ep_int hσ hσa hqp hq Eσ
    interval_cases A <;> interval_cases B
    all_goals first
      | exact num_box hp5 G1 G2 (by decide) (by decide)
      | exact fin64 hpp hqp hp1 hq1 hn G1 G2 hD
  · -- corner `gW(6, 4)`
    have Eπ := ep_pi_2bL hπ hπa hpp hqp hpq hp hq hBL hε₁ hε₂ h
    have hs : ε₁ * (gW σ π 4 6 4 6).im + ε₃ * (gW σ π 4 6 4 A).im +
        ε₂ * (gW σ π 4 6 B 6).im = 0 := by
      linear_combination h - ε₁ * s1 - ε₂ * s3 - ε₃ * s4
    have Eσ := ep_pi_2bL hσ hσa hqp hpp (Ne.symm hpq) hq hp hAK hε₁ hε₃ hs
    have F1 := lemmaA hπ hπa hσ hσa hpp hqp hpq hp hq (by omega) Eπ
    have F2 := lemmaA hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp (by omega) Eσ
    have G1 : p ^ (2 * (2 * min A (6 - A))) < 2 * q ^ (4 - B) := by exact_mod_cast F1
    have G2 : q ^ (2 * (2 * min B (4 - B))) < 2 * p ^ (6 - A) := by exact_mod_cast F2
    have hD := ep_int hσ hσa hqp hq Eσ
    interval_cases A <;> interval_cases B
    all_goals first
      | exact num_box hp5 G1 G2 (by decide) (by decide)
      | exact fin64 hpp hqp hp1 hq1 hn G1 G2 hD

/-- The end games needed for `SevenTwoPrimeBounded 3 2`. -/
theorem endgames_p3q2 : ∀ k l : ℕ, 1 ≤ k → k ≤ 3 → 1 ≤ l → l ≤ 2 →
    Endgame2a (2 * k) (2 * l) ∧ Endgame2b (2 * k) (2 * l) := by
  intro k l hk1 hk2 hl1 hl2
  interval_cases k
  · exact endgames_box 1 l le_rfl (by norm_num) hl1 hl2
  · exact endgames_box 2 l (by norm_num) le_rfl hl1 hl2
  · interval_cases l
    · exact ⟨endgame2a_62, endgame2b_62⟩
    · exact ⟨endgame2a_64, endgame2b_64⟩

/-- **No hourglass has centre root `m·p³q²`** (nor `m·p^i·q^j` with `i ≤ 3`, `j ≤ 2`; `p ≠ q` primes
`≡ 1 (mod 4)`, no other prime `≡ 1 (mod 4)` in `m`). -/
theorem seven_p3q2 : SevenTwoPrimeBounded 3 2 := bounded_of_endgames endgames_p3q2

/-- **Theorem Hg5 (formalised): no hourglass has a centre root `m·p^k·q^l` with `k + l ≤ 5`**
(`p ≠ q` primes `≡ 1 (mod 4)`, no other prime `≡ 1 (mod 4)` in `m`). A necessary condition on a
hypothetical hourglass; nothing open is decided. -/
theorem seven_hg5 {k l : ℕ} (hkl : k + l ≤ 5) : SevenTwoPrimeBounded k l := by
  by_cases h32 : k = 3 ∧ l = 2
  · obtain ⟨rfl, rfl⟩ := h32
    exact seven_p3q2
  · by_cases h23 : k = 2 ∧ l = 3
    · obtain ⟨rfl, rfl⟩ := h23
      exact bounded_swap seven_p3q2
    · exact seven_sum_le_five hkl h32 h23

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg32_sincos
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hg32_sigma_side
#print axioms MagicSquareOfSquares.SevenTwoPrimes.ep_pi_2b0
#print axioms MagicSquareOfSquares.SevenTwoPrimes.ep_pi_2bL
#print axioms MagicSquareOfSquares.SevenTwoPrimes.ep_int
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_box
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_s4
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_s4'
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_cs64
#print axioms MagicSquareOfSquares.SevenTwoPrimes.num_int3
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2a_64
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgame2b_64
#print axioms MagicSquareOfSquares.SevenTwoPrimes.endgames_p3q2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_p3q2
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_hg5
