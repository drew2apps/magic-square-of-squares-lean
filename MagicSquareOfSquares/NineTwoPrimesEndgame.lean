import MagicSquareOfSquares.NineTwoPrimesReduction

/-!
# Nine squares, two primes: Lemma X and the pattern AA (N9's Proposition A)

Pieces of the end game of Theorem T2 (`experiments/research-pairing/nine_two_primes_all/
NINE_TWO_PRIMES_ALL.md` §2 and §6; N9's `NINE_TWO_PRIMES.md` §3), in the normalisation of
`NineTwoPrimesReduction.lean`: `X1 = gW(K, L)`, `X2 = gW(K, 0)`, `S1 = gW(K, B)`, `S2 = gW(A, L)`.

**What is proved here.**
* `lemmaX` (T2's Lemma X, algebraic form): if `Im(π^n T) = 0` then `T = λ π̄^n` with `λ ∈ ℤ`.
  `lemmaX_pi`: a relation `c₁ Im X1 + c₂ Im X2 + c₃ Im S1 = 0` gives
  `c₁ σ^(2L) + c₂ σ̄^(2L) + c₃ σ^(2B) σ̄^(2(L−B)) = λ π̄^(2K)`; `lemmaX_sigma`: a relation
  `d₁ Im X1 + d₂ Im X2 + d₄ Im S2 = 0` gives `d₁ π^(2K) − d₂ π̄^(2K) + d₄ π^(2A) π̄^(2(K−A)) = μ σ̄^(2L)`.
* `binom_pi` (N9 §3, pattern A at `π`): modulo `π^(2g)`, `g = min(A, K − A)`, a relation through
  `S2` is a binomial in the other two vectors.
* `Ep_gcd`: if `σ^(2m) ≡ ±σ̄^(2m)` and `σ^(2n) ≡ ±σ̄^(2n)` modulo `π^N`, then the same holds for
  `gcd(m, n)`. `lemmaS` (N9's Lemma S): if `σ^(2D) ≡ ±σ̄^(2D)` modulo `π^N`, `D ≥ 1`, then
  `p^N < q^D`.
* `aa_at_pi` and `propA` (N9's Proposition A, T2 §6): if `X1` and `X2` are both `±S1 ± S2`
  (the pattern AA: `S1`, `S2` have the roles `a`, `b`), then `p^(2g) < q^gcd(L−B, B)` and, by the
  exchange of `π` and `σ` (`gW_swap`), `q^(2h) < p^gcd(K−A, A)`; together these are impossible.

**This proves nothing open.** Pattern AA is one of the four patterns of T2's end game; the
patterns BB and mixed (T2 §4, §5: Lemma H and N9's Proposition FS2) are not proved here, but in
`NineTwoPrimesPatterns.lean`.

Written by an AI model (Claude, agent L3); not read by a person.
-/

namespace MagicSquareOfSquares.NineTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes

/-! ### Lemma X -/

/-- `Im v = 0` means `v̄ = v`. -/
theorem star_eq_of_im_eq_zero {v : GaussianInt} (h : v.im = 0) : star v = v := by
  apply Zsqrtd.ext
  · simp only [Zsqrtd.re_star]
  · simp only [Zsqrtd.im_star, h, neg_zero]

/-- **Lemma X (T2 §2), algebraic form.** If `Im(π^n T) = 0` for a Gaussian prime `π` not
associated to `π̄`, then `T = λ π̄^n` with `λ` a rational integer. -/
theorem lemmaX {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {n : ℕ}
    {T : GaussianInt} (h : (π ^ n * T).im = 0) :
    ∃ l : ℤ, T = (l : GaussianInt) * star π ^ n := by
  have hs := star_eq_of_im_eq_zero h
  rw [star_mul', star_pow] at hs
  have hcop : IsCoprime (star π ^ n) (π ^ n) :=
    (((prime_star hπ).coprime_iff_not_dvd).mpr
      (fun hd => hna ((prime_star hπ).associated_of_dvd hπ hd).symm)).pow
  have hd : star π ^ n ∣ π ^ n * T := ⟨star T, hs.symm⟩
  obtain ⟨c, rfl⟩ := hcop.dvd_of_dvd_mul_left hd
  have hne : π ^ n * star π ^ n ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ hπ.ne_zero) (pow_ne_zero _ (prime_star hπ).ne_zero)
  have hc : star c = c := by
    apply mul_left_cancel₀ hne
    rw [star_mul', star_pow, star_star] at hs
    linear_combination hs
  have him : c.im = 0 := by
    have := congrArg Zsqrtd.im hc
    rw [Zsqrtd.im_star] at this
    linarith
  refine ⟨c.re, ?_⟩
  rw [mul_comm]
  congr 1
  exact Zsqrtd.ext (by simp) (by simp [him])

/-- `gW(K, b) = π^(2K) σ^(2b) σ̄^(2(L−b))`. -/
theorem gW_K (π σ : GaussianInt) (K L b : ℕ) :
    gW π σ K L K b = π ^ (2 * K) * (σ ^ (2 * b) * star σ ^ (2 * (L - b))) := by
  unfold gW
  rw [Nat.sub_self]
  ring

/-- `Im` of an integer combination. -/
theorem im_comb (V₁ V₂ V₃ : GaussianInt) (e₁ e₂ e₃ : ℤ) :
    ((e₁ : GaussianInt) * V₁ + e₂ * V₂ + e₃ * V₃).im = e₁ * V₁.im + e₂ * V₂.im + e₃ * V₃.im := by
  rw [Zsqrtd.im_add, Zsqrtd.im_add, im_intCast_mul, im_intCast_mul, im_intCast_mul]

/-- **Lemma X(i) in the normalisation.** A relation `c₁ Im X1 + c₂ Im X2 + c₃ Im S1 = 0` gives
`c₁ σ^(2L) + c₂ σ̄^(2L) + c₃ σ^(2B) σ̄^(2(L−B)) = λ π̄^(2K)` with `λ ∈ ℤ`. -/
theorem lemmaX_pi (π σ : GaussianInt) (hπ : Prime π) (hna : ¬Associated π (star π))
    (K L B : ℕ) {c₁ c₂ c₃ : ℤ}
    (h : c₁ * (gW π σ K L K L).im + c₂ * (gW π σ K L K 0).im + c₃ * (gW π σ K L K B).im = 0) :
    ∃ l : ℤ, (c₁ : GaussianInt) * σ ^ (2 * L) + c₂ * star σ ^ (2 * L) +
      c₃ * (σ ^ (2 * B) * star σ ^ (2 * (L - B))) = (l : GaussianInt) * star π ^ (2 * K) := by
  apply lemmaX hπ hna
  have e : π ^ (2 * K) * ((c₁ : GaussianInt) * σ ^ (2 * L) + c₂ * star σ ^ (2 * L) +
      c₃ * (σ ^ (2 * B) * star σ ^ (2 * (L - B)))) =
      (c₁ : GaussianInt) * gW π σ K L K L + c₂ * gW π σ K L K 0 + c₃ * gW π σ K L K B := by
    rw [gW_K, gW_K, gW_K, Nat.sub_self, Nat.sub_zero]
    ring
  rw [e, im_comb]
  exact h

/-- **Lemma X(ii) in the normalisation.** A relation `d₁ Im X1 + d₂ Im X2 + d₄ Im S2 = 0` gives
`d₁ π^(2K) − d₂ π̄^(2K) + d₄ π^(2A) π̄^(2(K−A)) = μ σ̄^(2L)` with `μ ∈ ℤ`. -/
theorem lemmaX_sigma (π σ : GaussianInt) (hσ : Prime σ) (hσa : ¬Associated σ (star σ))
    (K L A : ℕ) {d₁ d₂ d₄ : ℤ}
    (h : d₁ * (gW π σ K L K L).im + d₂ * (gW π σ K L K 0).im + d₄ * (gW π σ K L A L).im = 0) :
    ∃ l : ℤ, (d₁ : GaussianInt) * π ^ (2 * K) - d₂ * star π ^ (2 * K) +
      d₄ * (π ^ (2 * A) * star π ^ (2 * (K - A))) = (l : GaussianInt) * star σ ^ (2 * L) := by
  apply lemmaX hσ hσa
  have e : σ ^ (2 * L) * ((d₁ : GaussianInt) * π ^ (2 * K) - d₂ * star π ^ (2 * K) +
      d₄ * (π ^ (2 * A) * star π ^ (2 * (K - A)))) =
      (d₁ : GaussianInt) * gW π σ K L K L + (-d₂ : ℤ) * star (gW π σ K L K 0) +
        d₄ * gW π σ K L A L := by
    rw [gW_K, gW_K]
    unfold gW
    simp only [star_mul', star_pow, star_star, Nat.sub_self, Nat.sub_zero]
    push_cast
    ring
  rw [e, im_comb, Zsqrtd.im_star]
  linear_combination h

/-! ### Binomials modulo `π^(2g)` (N9 §3, pattern A) -/

/-- An `Im`-relation `Σ eᵢ Im Vᵢ = 0` gives `Σ eᵢ Vᵢ = Σ eᵢ V̄ᵢ`. -/
theorem rel_star {V₁ V₂ V₃ : GaussianInt} {e₁ e₂ e₃ : ℤ}
    (h : e₁ * V₁.im + e₂ * V₂.im + e₃ * V₃.im = 0) :
    (e₁ : GaussianInt) * V₁ + e₂ * V₂ + e₃ * V₃ =
      e₁ * star V₁ + e₂ * star V₂ + e₃ * star V₃ := by
  have h' : ((e₁ : GaussianInt) * V₁ + e₂ * V₂ + e₃ * V₃).im = 0 := by
    rw [im_comb]
    exact h
  have hs := star_eq_of_im_eq_zero h'
  rw [← hs]
  simp only [star_add, star_mul', star_intCast]

/-- **The binomial at `π`.** In a relation through `S2 = π^(2A) π̄^(2(K−A)) Σ₃` and two vectors
`π^(2K) Σᵢ`, modulo `π^(2g)` (`g ≤ A`, `g ≤ K − A`): `π^(2g) ∣ e₁ Σ̄₁ + e₂ Σ̄₂`. -/
theorem binom_pi {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {K A g : ℕ}
    (hgK : g ≤ K) (hgA : g ≤ A) (hgA' : g ≤ K - A) {w₁ w₂ w₃ : GaussianInt} {e₁ e₂ e₃ : ℤ}
    (h : e₁ * (π ^ (2 * K) * w₁).im + e₂ * (π ^ (2 * K) * w₂).im +
      e₃ * (π ^ (2 * A) * star π ^ (2 * (K - A)) * w₃).im = 0) :
    π ^ (2 * g) ∣ (e₁ : GaussianInt) * star w₁ + e₂ * star w₂ := by
  have H := rel_star h
  have d1 : π ^ (2 * g) ∣ π ^ (2 * K) := pow_dvd_pow _ (by omega)
  have d2 : π ^ (2 * g) ∣ π ^ (2 * A) := pow_dvd_pow _ (by omega)
  have d3 : π ^ (2 * g) ∣ π ^ (2 * (K - A)) := pow_dvd_pow _ (by omega)
  have hL : π ^ (2 * g) ∣ (e₁ : GaussianInt) * (π ^ (2 * K) * w₁) + e₂ * (π ^ (2 * K) * w₂) +
      e₃ * (π ^ (2 * A) * star π ^ (2 * (K - A)) * w₃) :=
    dvd_add (dvd_add ((d1.mul_right _).mul_left _) ((d1.mul_right _).mul_left _))
      (((d2.mul_right _).mul_right _).mul_left _)
  have h3 : π ^ (2 * g) ∣ (e₃ : GaussianInt) * star (π ^ (2 * A) * star π ^ (2 * (K - A)) * w₃) := by
    rw [star_mul', star_mul', star_pow, star_pow, star_star]
    exact ((d3.mul_left _).mul_right _).mul_left _
  have hR : π ^ (2 * g) ∣ (e₁ : GaussianInt) * star (π ^ (2 * K) * w₁) +
      e₂ * star (π ^ (2 * K) * w₂) := by
    have e : (e₁ : GaussianInt) * star (π ^ (2 * K) * w₁) + e₂ * star (π ^ (2 * K) * w₂) =
        ((e₁ : GaussianInt) * (π ^ (2 * K) * w₁) + e₂ * (π ^ (2 * K) * w₂) +
          e₃ * (π ^ (2 * A) * star π ^ (2 * (K - A)) * w₃)) -
        (e₃ : GaussianInt) * star (π ^ (2 * A) * star π ^ (2 * (K - A)) * w₃) := by
      rw [H]
      ring
    rw [e]
    exact dvd_sub hL h3
  have e2 : (e₁ : GaussianInt) * star (π ^ (2 * K) * w₁) + e₂ * star (π ^ (2 * K) * w₂) =
      star π ^ (2 * K) * ((e₁ : GaussianInt) * star w₁ + e₂ * star w₂) := by
    simp only [star_mul', star_pow]
    ring
  rw [e2] at hR
  have hcop : IsCoprime (π ^ (2 * g)) (star π ^ (2 * K)) :=
    ((hπ.coprime_iff_not_dvd).mpr (not_dvd_star_of_not_associated hπ hna)).pow
  exact hcop.dvd_of_dvd_mul_left hR

/-! ### Powers of `σ²/σ̄²` that are `±1` modulo `π^N`, and Lemma S -/

/-- `σ^(2m) ≡ ±σ̄^(2m)` modulo `π^N`. -/
def Ep (π σ : GaussianInt) (N m : ℕ) : Prop :=
  ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ π ^ N ∣ σ ^ (2 * m) - (ε : GaussianInt) * star σ ^ (2 * m)

theorem Ep_sub {π σ : GaussianInt} {N : ℕ} (hcop : ∀ k : ℕ, IsCoprime (π ^ N) (star σ ^ k))
    {m n : ℕ} (hnm : n ≤ m) (hm : Ep π σ N m) (hn : Ep π σ N n) : Ep π σ N (m - n) := by
  obtain ⟨ε, hε, h1⟩ := hm
  obtain ⟨ε', hε', h2⟩ := hn
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hnm
  rw [show n + k - n = k by omega]
  refine ⟨ε * ε', ?_, ?_⟩
  · rcases hε with rfl | rfl <;> rcases hε' with rfl | rfl <;> norm_num
  · have e' : (ε' : GaussianInt) * ε' = 1 := by
      rcases hε' with rfl | rfl <;> norm_num
    have key : (ε' : GaussianInt) * star σ ^ (2 * n) *
        (σ ^ (2 * k) - ((ε * ε' : ℤ) : GaussianInt) * star σ ^ (2 * k)) =
        (σ ^ (2 * (n + k)) - ε * star σ ^ (2 * (n + k))) -
          σ ^ (2 * k) * (σ ^ (2 * n) - ε' * star σ ^ (2 * n)) := by
      push_cast
      linear_combination (-(ε : GaussianInt) * star σ ^ (2 * n) * star σ ^ (2 * k)) * e'
    have hk : π ^ N ∣ (ε' : GaussianInt) * star σ ^ (2 * n) *
        (σ ^ (2 * k) - ((ε * ε' : ℤ) : GaussianInt) * star σ ^ (2 * k)) := by
      rw [key]
      exact dvd_sub h1 (h2.mul_left _)
    have h4 := hk.mul_left (ε' : GaussianInt)
    rw [show (ε' : GaussianInt) * ((ε' : GaussianInt) * star σ ^ (2 * n) *
        (σ ^ (2 * k) - ((ε * ε' : ℤ) : GaussianInt) * star σ ^ (2 * k))) =
        star σ ^ (2 * n) * (σ ^ (2 * k) - ((ε * ε' : ℤ) : GaussianInt) * star σ ^ (2 * k)) by
      linear_combination (star σ ^ (2 * n) *
        (σ ^ (2 * k) - ((ε * ε' : ℤ) : GaussianInt) * star σ ^ (2 * k))) * e'] at h4
    exact (hcop (2 * n)).dvd_of_dvd_mul_left h4

theorem Ep_mod {π σ : GaussianInt} {N : ℕ} (hcop : ∀ k : ℕ, IsCoprime (π ^ N) (star σ ^ k)) :
    ∀ m n : ℕ, Ep π σ N m → Ep π σ N n → Ep π σ N (m % n) := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro n hm hn
    by_cases h : n ≤ m ∧ 0 < n
    · rw [Nat.mod_eq_sub_mod h.1]
      exact ih (m - n) (by omega) n (Ep_sub hcop h.1 hm hn) hn
    · rcases Nat.lt_or_ge m n with h' | h'
      · rw [Nat.mod_eq_of_lt h']
        exact hm
      · have h0 : n = 0 := by omega
        rw [h0, Nat.mod_zero]
        exact hm

/-- `Ep` passes to the gcd of the exponents. -/
theorem Ep_gcd {π σ : GaussianInt} {N : ℕ} (hcop : ∀ k : ℕ, IsCoprime (π ^ N) (star σ ^ k))
    (m n : ℕ) (hm : Ep π σ N m) (hn : Ep π σ N n) : Ep π σ N (Nat.gcd m n) := by
  induction m, n using Nat.gcd.induction with
  | H0 n => rw [Nat.gcd_zero_left]; exact hn
  | H1 m n _ ih => rw [Nat.gcd_rec]; exact ih (Ep_mod hcop n m hn hm) hm

/-- An integer bound: `P ∣ r ≠ 0`, `s ≠ 0`, `r² + s² = Q²`, `P > 0`, `Q ≥ 0` give `P < Q`. -/
theorem lt_of_dvd_sq_add {P Q r s : ℤ} (hP : 0 < P) (hQ : 0 ≤ Q) (hr : r ≠ 0) (hs : s ≠ 0)
    (hd : P ∣ r) (hn : r ^ 2 + s ^ 2 = Q ^ 2) : P < Q := by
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
  by_contra hc
  push Not at hc
  have h1 : Q ^ 2 ≤ P ^ 2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hk2 (sq_nonneg P)]

/-- **Lemma S (N9 §3).** If `π^N ∣ σ^(2D) − ε σ̄^(2D)` (`ε = ±1`, `D ≥ 1`), then `p^N < q^D`. -/
theorem lemmaS {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {N D : ℕ} (hD : D ≠ 0) (h : Ep π σ N D) : p ^ N < q ^ D := by
  obtain ⟨ε, hε, hd⟩ := h
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hcop2 : IsCoprime ((p : ℤ) ^ N) 2 :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hpZ).mpr hp2)
  have h2D : 2 * D ≠ 0 := by omega
  have nstar : ¬σ ∣ star σ ^ (2 * D) := fun h' =>
    hσa (hσ.associated_of_dvd (prime_star hσ) (hσ.dvd_of_dvd_pow h'))
  have him : (σ ^ (2 * D)).im ≠ 0 := by
    intro h0
    have hs := star_eq_of_im_eq_zero h0
    rw [star_pow] at hs
    exact nstar (by rw [hs]; exact dvd_pow_self σ h2D)
  have hre : (σ ^ (2 * D)).re ≠ 0 := by
    intro h0
    have hs : star σ ^ (2 * D) = -σ ^ (2 * D) := by
      rw [← star_pow]
      apply Zsqrtd.ext
      · simp only [Zsqrtd.re_star, Zsqrtd.re_neg, h0, neg_zero]
      · simp only [Zsqrtd.im_star, Zsqrtd.im_neg]
    exact nstar (by rw [hs, dvd_neg]; exact dvd_pow_self σ h2D)
  have hnorm : (σ ^ (2 * D)).re ^ 2 + (σ ^ (2 * D)).im ^ 2 = ((q : ℤ) ^ D) ^ 2 := by
    have e1 : σ ^ (2 * D) * star (σ ^ (2 * D)) = (((q : ℤ) ^ (2 * D) : ℤ) : GaussianInt) := by
      rw [star_pow, ← mul_pow, Int.cast_pow, hq]
    have e2 := congrArg Zsqrtd.re e1
    simp only [Zsqrtd.re_mul, Zsqrtd.re_star, Zsqrtd.im_star, Zsqrtd.re_intCast] at e2
    rw [← pow_mul, mul_comm D 2]
    linear_combination e2
  have hP : (0 : ℤ) < (p : ℤ) ^ N := pow_pos (by exact_mod_cast hpp.pos) N
  have hQ : (0 : ℤ) ≤ (q : ℤ) ^ D := pow_nonneg (by exact_mod_cast Nat.zero_le q) D
  suffices hs : (p : ℤ) ^ N < (q : ℤ) ^ D by exact_mod_cast hs
  rcases hε with rfl | rfl
  · -- `σ^(2D) − σ̄^(2D) = 2i Im σ^(2D)`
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
    exact lt_of_dvd_sq_add hP hQ him hre (hcop2.dvd_of_dvd_mul_left hz) (by linear_combination hnorm)
  · -- `σ^(2D) + σ̄^(2D) = 2 Re σ^(2D)`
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
    exact lt_of_dvd_sq_add hP hQ hre him (hcop2.dvd_of_dvd_mul_left hz) hnorm

/-! ### The pattern AA (N9's Proposition A, T2 §6) -/

/-- **Pattern AA at `π`.** If `X1 = s₁ S1 + s₂ S2` and `X2 = s₃ S1 + s₄ S2` (imaginary parts,
`s₁, s₃ = ±1`), then `p^(2 min(A, K−A)) < q^gcd(L−B, B)`. -/
theorem aa_at_pi {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hAK : A < K) (hB0 : 0 < B)
    (hBL : B < L) {s₁ s₂ s₃ s₄ : ℤ} (hs₁ : s₁ = 1 ∨ s₁ = -1) (hs₃ : s₃ = 1 ∨ s₃ = -1)
    (h1 : (gW π σ K L K L).im = s₁ * (gW π σ K L K B).im + s₂ * (gW π σ K L A L).im)
    (h2 : (gW π σ K L K 0).im = s₃ * (gW π σ K L K B).im + s₄ * (gW π σ K L A L).im) :
    p ^ (2 * min A (K - A)) < q ^ Nat.gcd (L - B) B := by
  have hgK : min A (K - A) ≤ K := by omega
  have hgA : min A (K - A) ≤ A := min_le_left _ _
  have hgA' : min A (K - A) ≤ K - A := min_le_right _ _
  have hcopS : ∀ k : ℕ, IsCoprime (π ^ (2 * min A (K - A))) (star σ ^ k) := fun k =>
    ((hπ.coprime_iff_not_dvd).mpr (fun h' => hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq
      (Or.inr h')))).pow
  have hcopS' : ∀ k : ℕ, IsCoprime (π ^ (2 * min A (K - A))) (σ ^ k) := fun k =>
    ((hπ.coprime_iff_not_dvd).mpr (fun h' => hpq (split_eq_of_dvd hπ hπa hpp hqp hp hq
      (Or.inl h')))).pow
  have eS2 : gW π σ K L A L =
      π ^ (2 * A) * star π ^ (2 * (K - A)) * (σ ^ (2 * L) * star σ ^ (2 * (L - L))) := rfl
  -- the binomial from `h1`: `Ep (L − B)`
  have E1 : Ep π σ (2 * min A (K - A)) (L - B) := by
    have r : (1 : ℤ) * (π ^ (2 * K) * (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im +
        (-s₁) * (π ^ (2 * K) * (σ ^ (2 * B) * star σ ^ (2 * (L - B)))).im +
        (-s₂) * (π ^ (2 * A) * star π ^ (2 * (K - A)) *
          (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im = 0 := by
      rw [← gW_K, ← gW_K, ← eS2]
      linear_combination h1
    have hb := binom_pi hπ hπa hgK hgA hgA' r
    have hs : (s₁ : GaussianInt) * s₁ = 1 := by rcases hs₁ with rfl | rfl <;> norm_num
    have hL : star σ ^ (2 * L) = star σ ^ (2 * B) * star σ ^ (2 * (L - B)) := by
      rw [← pow_add]
      congr 1
      omega
    have e : ((1 : ℤ) : GaussianInt) * star (σ ^ (2 * L) * star σ ^ (2 * (L - L))) +
        ((-s₁ : ℤ) : GaussianInt) * star (σ ^ (2 * B) * star σ ^ (2 * (L - B))) =
        star σ ^ (2 * B) * (((-s₁ : ℤ) : GaussianInt) *
          (σ ^ (2 * (L - B)) - (s₁ : GaussianInt) * star σ ^ (2 * (L - B)))) := by
      simp only [star_mul', star_pow, star_star, Nat.sub_self]
      rw [hL]
      push_cast
      linear_combination (-(star σ ^ (2 * B) * star σ ^ (2 * (L - B)))) * hs
    rw [e] at hb
    have hb2 := (hcopS (2 * B)).dvd_of_dvd_mul_left hb
    have hb3 := hb2.mul_left ((-s₁ : ℤ) : GaussianInt)
    refine ⟨s₁, hs₁, ?_⟩
    rwa [show ((-s₁ : ℤ) : GaussianInt) * (((-s₁ : ℤ) : GaussianInt) *
        (σ ^ (2 * (L - B)) - (s₁ : GaussianInt) * star σ ^ (2 * (L - B)))) =
        σ ^ (2 * (L - B)) - (s₁ : GaussianInt) * star σ ^ (2 * (L - B)) by
      have hs : (s₁ : GaussianInt) * s₁ = 1 := by rcases hs₁ with rfl | rfl <;> norm_num
      push_cast
      linear_combination (σ ^ (2 * (L - B)) - (s₁ : GaussianInt) * star σ ^ (2 * (L - B))) * hs]
      at hb3
  -- the binomial from `h2`: `Ep B`
  have E2 : Ep π σ (2 * min A (K - A)) B := by
    have r : (1 : ℤ) * (π ^ (2 * K) * (σ ^ (2 * 0) * star σ ^ (2 * (L - 0)))).im +
        (-s₃) * (π ^ (2 * K) * (σ ^ (2 * B) * star σ ^ (2 * (L - B)))).im +
        (-s₄) * (π ^ (2 * A) * star π ^ (2 * (K - A)) *
          (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im = 0 := by
      rw [← gW_K, ← gW_K, ← eS2]
      linear_combination h2
    have hb := binom_pi hπ hπa hgK hgA hgA' r
    have hL : σ ^ (2 * L) = σ ^ (2 * (L - B)) * σ ^ (2 * B) := by
      rw [← pow_add]
      congr 1
      omega
    have e : ((1 : ℤ) : GaussianInt) * star (σ ^ (2 * 0) * star σ ^ (2 * (L - 0))) +
        ((-s₃ : ℤ) : GaussianInt) * star (σ ^ (2 * B) * star σ ^ (2 * (L - B))) =
        σ ^ (2 * (L - B)) * (σ ^ (2 * B) - (s₃ : GaussianInt) * star σ ^ (2 * B)) := by
      simp only [star_mul', star_pow, star_star, Nat.sub_zero]
      rw [hL]
      push_cast
      ring
    rw [e] at hb
    exact ⟨s₃, hs₃, (hcopS' (2 * (L - B))).dvd_of_dvd_mul_left hb⟩
  have E := Ep_gcd hcopS (L - B) B E1 E2
  exact lemmaS hπ hπa hσ hσa hpp hp hq (Nat.gcd_pos_of_pos_right _ hB0).ne' E

/-- **Proposition A (N9 §3, T2 §6): the pattern AA is impossible.** If `X1 = s₁ S1 + s₂ S2` and
`X2 = s₃ S1 + s₄ S2` (imaginary parts, all `sᵢ = ±1`; this is what the roles `S1, S2 ∈ {a, b}`
give), there is no such configuration: `p^(2g) < q^h` at `π` and `q^(2h) < p^g` at `σ`
(`g = min(A, K − A)`, `h = min(B, L − B)`). -/
theorem propA {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {s₁ s₂ s₃ s₄ : ℤ} (hs₁ : s₁ = 1 ∨ s₁ = -1)
    (hs₂ : s₂ = 1 ∨ s₂ = -1) (hs₃ : s₃ = 1 ∨ s₃ = -1) (hs₄ : s₄ = 1 ∨ s₄ = -1)
    (h1 : (gW π σ K L K L).im = s₁ * (gW π σ K L K B).im + s₂ * (gW π σ K L A L).im)
    (h2 : (gW π σ K L K 0).im = s₃ * (gW π σ K L K B).im + s₄ * (gW π σ K L A L).im) :
    False := by
  have a1 := aa_at_pi hπ hπa hσ hσa hpp hqp hpq hp hq hAK hB0 hBL hs₁ hs₃ h1 h2
  -- the exchange of `π` and `σ`
  have f : (gW σ π L K 0 K).im = -(gW σ π L K L 0).im := by
    have := im_gW_flip σ π (le_refl L) (Nat.zero_le K)
    rw [Nat.sub_self, Nat.sub_zero] at this
    exact this
  rw [gW_swap π σ K L K L, gW_swap π σ K L K B, gW_swap π σ K L A L] at h1
  rw [gW_swap π σ K L K 0, gW_swap π σ K L K B, gW_swap π σ K L A L, f] at h2
  have h1' : (gW σ π L K L K).im = s₂ * (gW σ π L K L A).im + s₁ * (gW σ π L K B K).im := by
    linear_combination h1
  have h2' : (gW σ π L K L 0).im = (-s₄) * (gW σ π L K L A).im + (-s₃) * (gW σ π L K B K).im := by
    linear_combination -h2
  have hs₄' : -s₄ = 1 ∨ -s₄ = -1 := by rcases hs₄ with rfl | rfl <;> norm_num
  have a2 := aa_at_pi hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hBL hA0 hAK hs₂ hs₄' h1' h2'
  -- `gcd ≤ min`
  have g1 : Nat.gcd (L - B) B ≤ min B (L - B) :=
    le_min (Nat.le_of_dvd hB0 (Nat.gcd_dvd_right _ _))
      (Nat.le_of_dvd (by omega) (Nat.gcd_dvd_left _ _))
  have g2 : Nat.gcd (K - A) A ≤ min A (K - A) :=
    le_min (Nat.le_of_dvd hA0 (Nat.gcd_dvd_right _ _))
      (Nat.le_of_dvd (by omega) (Nat.gcd_dvd_left _ _))
  have hq1 : 1 ≤ q := hqp.one_lt.le
  have hp1 : 1 ≤ p := hpp.one_lt.le
  have b1 : p ^ (2 * min A (K - A)) < q ^ min B (L - B) :=
    lt_of_lt_of_le a1 (Nat.pow_le_pow_right hq1 g1)
  have b2 : q ^ (2 * min B (L - B)) < p ^ min A (K - A) :=
    lt_of_lt_of_le a2 (Nat.pow_le_pow_right hp1 g2)
  have b3 : (p ^ (2 * min A (K - A))) ^ 2 < q ^ (2 * min B (L - B)) := by
    rw [show q ^ (2 * min B (L - B)) = (q ^ min B (L - B)) ^ 2 by ring]
    exact Nat.pow_lt_pow_left b1 (by norm_num)
  have b4 : p ^ min A (K - A) ≤ (p ^ (2 * min A (K - A))) ^ 2 := by
    rw [← pow_mul]
    exact Nat.pow_le_pow_right hp1 (by omega)
  exact lt_irrefl _ (lt_of_lt_of_le (b3.trans b2) b4)

end MagicSquareOfSquares.NineTwoPrimes

#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaX
#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaX_pi
#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaX_sigma
#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaS
#print axioms MagicSquareOfSquares.NineTwoPrimes.propA
