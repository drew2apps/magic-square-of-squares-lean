import MagicSquareOfSquares.NineTwoPrimesEndgame

/-!
# Nine squares, two primes: Lemma H (the relation at `π` to precision `π^(2A)`)

T2's Lemma H (`experiments/research-pairing/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md` §3) in the
normalisation of `NineTwoPrimesReduction.lean` (`S2 = gW(A, L)`, `g = K − A`; T2's precision
`π^(4k−2g)` is `π^(2A)` here).

**What is proved here.**
* `lemmaH_ring`: two ring identities. `lemmaH`: from the exact relations of Lemma X,
  `T = c₁ σ^(2L) + c₂ σ̄^(2L) + c₃ σ^(2B) σ̄^(2(L−B)) = λ π̄^(2K)` and
  `U = d₁ π^(2K) − d₂ π̄^(2K) + d₄ π^(2A) π̄^(2g) = μ σ̄^(2L)`, the Gaussian integers
  `M₁ = c₃d₂ π̄^(2g) σ^(2(L−B)) + σ̄^(2(L−B)) (κ₀ π̄^(2g) − c₂d₄ π^(2g))` and
  `M₂ = c₃ σ̄^(2B) (d₁ π̄^(2g) + d₄ π^(2g)) − σ^(2B) (κ₀ π̄^(2g) − c₂d₄ π^(2g))`,
  `κ₀ = c₁d₂ − c₂d₁`, are divisible by `π^(2A)` (T2's `M` and `M2`, multiplied by units). No
  hypothesis `2A ≥ K` is needed for the congruences; they say something only when `A > g`.
* `M1_ne_zero`: `M₁ ≠ 0` when `g ≥ 1` and `p ∤ c₂d₄` (`M₁ ≡ −c₂d₄ σ̄^(2(L−B)) π^(2g)` modulo `π̄`).
* `lemmaH_bound1`, `lemmaH_bound2` (T2's Lemma H(b), with cruder constants):
  `p^(2A) ≤ 3 ((c₃d₂)² + κ₀² + (c₂d₄)²) p^(2g) q^(2(L−B))`, and, if `M₂ ≠ 0`,
  `p^(2A) ≤ 4 ((c₃d₁)² + (c₃d₄)² + κ₀² + (c₂d₄)²) p^(2g) q^(2B)` (norms; `N(x + y + z) ≤ 3(N x + N y
  + N z)` in place of the triangle inequality).

**This proves nothing open.** These are steps of T2's end game for the patterns BB and mixed;
the patterns themselves are not closed here, but in `NineTwoPrimesPatterns.lean`.

Written by an AI model (Claude, agent L3); not read by a person.
-/

namespace MagicSquareOfSquares.NineTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes

/-- The ring identities behind Lemma H (`Q = π^(2A)`, `P = π^(2g)`, `t = σ^(2B)`,
`s = σ^(2(L−B))`, bars for conjugates). -/
theorem lemmaH_ring {R : Type*} [CommRing R] {c₁ c₂ c₃ d₁ d₂ d₄ l μ s sb t tb Q Qb P Pb : R}
    (hT' : c₁ * (tb * sb) + c₂ * (t * s) + c₃ * (tb * s) = l * (Q * P))
    (hU : d₁ * (Q * P) - d₂ * (Qb * Pb) + d₄ * (Q * Pb) = μ * (tb * sb))
    (hU' : d₁ * (Qb * Pb) - d₂ * (Q * P) + d₄ * (Qb * P) = μ * (t * s)) :
    Qb * (c₃ * d₂ * Pb * s + sb * ((c₁ * d₂ - c₂ * d₁) * Pb - c₂ * d₄ * P)) =
        Q * (c₁ * d₁ * sb * P + c₁ * d₄ * sb * Pb - c₂ * d₂ * sb * P + c₃ * d₁ * s * P +
          c₃ * d₄ * s * Pb - l * μ * P * sb) ∧
    Qb * (c₃ * tb * (d₁ * Pb + d₄ * P) - t * ((c₁ * d₂ - c₂ * d₁) * Pb - c₂ * d₄ * P)) =
        Q * (l * μ * P * t - (c₁ * d₁ * t * P + c₁ * d₄ * t * Pb - c₂ * d₂ * t * P -
          c₃ * d₂ * tb * P)) :=
  ⟨by linear_combination (-c₁ * sb - c₃ * s) * hU + (-c₂ * sb) * hU' + (-μ * sb) * hT',
   by linear_combination (c₁ * t) * hU + (c₂ * t + c₃ * tb) * hU' + (μ * t) * hT'⟩

/-- **Lemma H (T2 §3), the congruences.** From the exact relations of Lemma X
(`lemmaX_pi`, `lemmaX_sigma`), with `A ≤ K`, `B ≤ L`, `g = K − A`: `π^(2A)` divides `M₁` and
`M₂`. -/
theorem lemmaH {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {K L A B : ℕ}
    (hAK : A ≤ K) (hBL : B ≤ L) {c₁ c₂ c₃ d₁ d₂ d₄ l μ : ℤ}
    (hT : (c₁ : GaussianInt) * σ ^ (2 * L) + c₂ * star σ ^ (2 * L) +
      c₃ * (σ ^ (2 * B) * star σ ^ (2 * (L - B))) = (l : GaussianInt) * star π ^ (2 * K))
    (hU : (d₁ : GaussianInt) * π ^ (2 * K) - d₂ * star π ^ (2 * K) +
      d₄ * (π ^ (2 * A) * star π ^ (2 * (K - A))) = (μ : GaussianInt) * star σ ^ (2 * L)) :
    π ^ (2 * A) ∣ (c₃ : GaussianInt) * d₂ * star π ^ (2 * (K - A)) * σ ^ (2 * (L - B)) +
        star σ ^ (2 * (L - B)) * (((c₁ : GaussianInt) * d₂ - c₂ * d₁) * star π ^ (2 * (K - A)) -
          c₂ * d₄ * π ^ (2 * (K - A))) ∧
    π ^ (2 * A) ∣ (c₃ : GaussianInt) * star σ ^ (2 * B) *
          (d₁ * star π ^ (2 * (K - A)) + d₄ * π ^ (2 * (K - A))) -
        σ ^ (2 * B) * (((c₁ : GaussianInt) * d₂ - c₂ * d₁) * star π ^ (2 * (K - A)) -
          c₂ * d₄ * π ^ (2 * (K - A))) := by
  have eK : π ^ (2 * K) = π ^ (2 * A) * π ^ (2 * (K - A)) := by
    rw [← pow_add]
    congr 1
    omega
  have eKb : star π ^ (2 * K) = star π ^ (2 * A) * star π ^ (2 * (K - A)) := by
    rw [← pow_add]
    congr 1
    omega
  have eL : σ ^ (2 * L) = σ ^ (2 * B) * σ ^ (2 * (L - B)) := by
    rw [← pow_add]
    congr 1
    omega
  have eLb : star σ ^ (2 * L) = star σ ^ (2 * B) * star σ ^ (2 * (L - B)) := by
    rw [← pow_add]
    congr 1
    omega
  have hT' := congrArg star hT
  have hU' := congrArg star hU
  simp only [star_add, star_sub, star_mul', star_pow, star_star, star_intCast] at hT' hU'
  rw [eL, eLb, eK] at hT'
  rw [eK, eKb, eLb] at hU
  rw [eK, eKb, eL] at hU'
  obtain ⟨h1, h2⟩ := lemmaH_ring hT' hU hU'
  have hcop : IsCoprime (π ^ (2 * A)) (star π ^ (2 * A)) :=
    ((hπ.coprime_iff_not_dvd).mpr (not_dvd_star_of_not_associated hπ hna)).pow
  exact ⟨hcop.dvd_of_dvd_mul_left ⟨_, h1⟩, hcop.dvd_of_dvd_mul_left ⟨_, h2⟩⟩

/-! ### Norms -/

theorem norm_pow' (x : GaussianInt) (n : ℕ) : (x ^ n).norm = x.norm ^ n := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, Zsqrtd.norm_mul, ih, pow_succ]

theorem norm_of_split {π : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π) :
    π.norm = p := by
  have h := Zsqrtd.norm_eq_mul_conj π
  rw [← hp] at h
  exact Int.cast_injective h

theorem norm_split_pow {π : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (n : ℕ) : (π ^ n).norm = (p : ℤ) ^ n ∧ (star π ^ n).norm = (p : ℤ) ^ n := by
  refine ⟨by rw [norm_pow', norm_of_split hp], ?_⟩
  rw [norm_pow', Zsqrtd.norm_conj, norm_of_split hp]

theorem norm_term (k : ℤ) (x y : GaussianInt) :
    ((k : GaussianInt) * x * y).norm = k ^ 2 * x.norm * y.norm := by
  rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, Zsqrtd.norm_intCast]
  ring

theorem norm_add3_le (x y z : GaussianInt) :
    (x + y + z).norm ≤ 3 * (x.norm + y.norm + z.norm) := by
  simp only [Zsqrtd.norm_def, Zsqrtd.re_add, Zsqrtd.im_add]
  nlinarith [sq_nonneg (x.re - y.re), sq_nonneg (y.re - z.re), sq_nonneg (x.re - z.re),
    sq_nonneg (x.im - y.im), sq_nonneg (y.im - z.im), sq_nonneg (x.im - z.im)]

theorem norm_add4_le (w x y z : GaussianInt) :
    (w + x + y + z).norm ≤ 4 * (w.norm + x.norm + y.norm + z.norm) := by
  simp only [Zsqrtd.norm_def, Zsqrtd.re_add, Zsqrtd.im_add]
  nlinarith [sq_nonneg (w.re - x.re), sq_nonneg (w.re - y.re), sq_nonneg (w.re - z.re),
    sq_nonneg (x.re - y.re), sq_nonneg (x.re - z.re), sq_nonneg (y.re - z.re),
    sq_nonneg (w.im - x.im), sq_nonneg (w.im - y.im), sq_nonneg (w.im - z.im),
    sq_nonneg (x.im - y.im), sq_nonneg (x.im - z.im), sq_nonneg (y.im - z.im)]

/-- A non-zero multiple of `π^n` has norm at least `p^n`. -/
theorem norm_ge_of_dvd {π : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π)
    {n : ℕ} {M : GaussianInt} (hM : M ≠ 0) (hd : π ^ n ∣ M) : (p : ℤ) ^ n ≤ M.norm := by
  obtain ⟨c, rfl⟩ := hd
  have hc : c ≠ 0 := fun h0 => hM (by rw [h0, mul_zero])
  rw [Zsqrtd.norm_mul, (norm_split_pow hp n).1]
  have h1 : 1 ≤ c.norm := by
    have h0 := GaussianInt.norm_pos.mpr hc
    omega
  have h2 : (0 : ℤ) ≤ (p : ℤ) ^ n := pow_nonneg (Int.natCast_nonneg p) n
  nlinarith

/-! ### Lemma H(b): the size bounds -/

/-- `M₁ ≠ 0` when `g ≥ 1`, `p ∤ c₂ d₄` and `p ≠ q`: modulo `π̄` it is `−c₂d₄ σ̄^(2(L−B)) π^(2g)`. -/
theorem M1_ne_zero {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {g m : ℕ} (hg : g ≠ 0) {c₁ c₂ c₃ d₁ d₂ d₄ : ℤ} (hc : ¬(p : ℤ) ∣ c₂ * d₄) :
    (c₃ : GaussianInt) * d₂ * star π ^ (2 * g) * σ ^ (2 * m) +
        star σ ^ (2 * m) * (((c₁ : GaussianInt) * d₂ - c₂ * d₁) * star π ^ (2 * g) -
          c₂ * d₄ * π ^ (2 * g)) ≠ 0 := by
  intro h0
  have hsπ := prime_star hπ
  obtain ⟨hna', hp'⟩ := split_star hna hp
  have h2g : 2 * g ≠ 0 := by omega
  have hd : star π ∣ ((c₂ * d₄ : ℤ) : GaussianInt) * (π ^ (2 * g) * star σ ^ (2 * m)) := by
    have e : ((c₂ * d₄ : ℤ) : GaussianInt) * (π ^ (2 * g) * star σ ^ (2 * m)) =
        star π * (star π ^ (2 * g - 1) * ((c₃ : GaussianInt) * d₂ * σ ^ (2 * m) +
          star σ ^ (2 * m) * ((c₁ : GaussianInt) * d₂ - c₂ * d₁))) -
        ((c₃ : GaussianInt) * d₂ * star π ^ (2 * g) * σ ^ (2 * m) +
          star σ ^ (2 * m) * (((c₁ : GaussianInt) * d₂ - c₂ * d₁) * star π ^ (2 * g) -
            c₂ * d₄ * π ^ (2 * g))) := by
      have es : star π ^ (2 * g) = star π * star π ^ (2 * g - 1) := by
        rw [← pow_succ']
        congr 1
        omega
      rw [es]
      push_cast
      ring
    rw [e, h0, sub_zero]
    exact dvd_mul_right _ _
  rcases hsπ.dvd_or_dvd hd with h | h
  · have := (pow_dvd_intCast_iff_of_split hsπ hna' hp' (c₂ * d₄) 1).mp (by rwa [pow_one])
    rw [pow_one] at this
    exact hc this
  · rcases hsπ.dvd_or_dvd h with h' | h'
    · exact hna (hsπ.associated_of_dvd hπ (hsπ.dvd_of_dvd_pow h')).symm
    · exact not_dvd_other hsπ hna' hpp hqp hpq hp' hq 0 (2 * m) (by rw [pow_zero, one_mul]; exact h')

/-- **Lemma H(b), exponent `L − B`.** Under the hypotheses of `lemmaH`, with `g = K − A ≥ 1` and
`p ∤ c₂d₄`: `p^(2A) ≤ 3 ((c₃d₂)² + κ₀² + (c₂d₄)²) p^(2g) q^(2(L−B))`. -/
theorem lemmaH_bound1 {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L A B : ℕ} (hAK : A < K) (hBL : B ≤ L) {c₁ c₂ c₃ d₁ d₂ d₄ l μ : ℤ}
    (hc : ¬(p : ℤ) ∣ c₂ * d₄)
    (hT : (c₁ : GaussianInt) * σ ^ (2 * L) + c₂ * star σ ^ (2 * L) +
      c₃ * (σ ^ (2 * B) * star σ ^ (2 * (L - B))) = (l : GaussianInt) * star π ^ (2 * K))
    (hU : (d₁ : GaussianInt) * π ^ (2 * K) - d₂ * star π ^ (2 * K) +
      d₄ * (π ^ (2 * A) * star π ^ (2 * (K - A))) = (μ : GaussianInt) * star σ ^ (2 * L)) :
    (p : ℤ) ^ (2 * A) ≤ 3 * ((c₃ * d₂) ^ 2 + (c₁ * d₂ - c₂ * d₁) ^ 2 + (c₂ * d₄) ^ 2) *
      (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * (L - B)) := by
  have hd := (lemmaH hπ hna hAK.le hBL hT hU).1
  have hne := M1_ne_zero hπ hna hpp hqp hpq hp hq (g := K - A) (m := L - B) (by omega)
    (c₁ := c₁) (c₃ := c₃) (d₁ := d₁) (d₂ := d₂) hc
  have h1 := norm_ge_of_dvd hp hne hd
  have e : (c₃ : GaussianInt) * d₂ * star π ^ (2 * (K - A)) * σ ^ (2 * (L - B)) +
        star σ ^ (2 * (L - B)) * (((c₁ : GaussianInt) * d₂ - c₂ * d₁) * star π ^ (2 * (K - A)) -
          c₂ * d₄ * π ^ (2 * (K - A))) =
      ((c₃ * d₂ : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) * σ ^ (2 * (L - B)) +
        ((c₁ * d₂ - c₂ * d₁ : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) *
          star σ ^ (2 * (L - B)) +
        ((-(c₂ * d₄) : ℤ) : GaussianInt) * π ^ (2 * (K - A)) * star σ ^ (2 * (L - B)) := by
    push_cast
    ring
  rw [e] at h1
  have h2 := norm_add3_le (((c₃ * d₂ : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) *
      σ ^ (2 * (L - B)))
    (((c₁ * d₂ - c₂ * d₁ : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) * star σ ^ (2 * (L - B)))
    (((-(c₂ * d₄) : ℤ) : GaussianInt) * π ^ (2 * (K - A)) * star σ ^ (2 * (L - B)))
  rw [norm_term, norm_term, norm_term, (norm_split_pow hp _).1, (norm_split_pow hp _).2,
    (norm_split_pow hq _).1, (norm_split_pow hq _).2] at h2
  have e2 : (-(c₂ * d₄)) ^ 2 = (c₂ * d₄) ^ 2 := by ring
  rw [e2] at h2
  calc (p : ℤ) ^ (2 * A) ≤ _ := h1
    _ ≤ _ := h2
    _ = _ := by ring

/-- **Lemma H(b), exponent `B`.** If moreover `M₂ ≠ 0`:
`p^(2A) ≤ 4 ((c₃d₁)² + (c₃d₄)² + κ₀² + (c₂d₄)²) p^(2g) q^(2B)`. -/
theorem lemmaH_bound2 {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p q : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L A B : ℕ} (hAK : A ≤ K) (hBL : B ≤ L) {c₁ c₂ c₃ d₁ d₂ d₄ l μ : ℤ}
    (hT : (c₁ : GaussianInt) * σ ^ (2 * L) + c₂ * star σ ^ (2 * L) +
      c₃ * (σ ^ (2 * B) * star σ ^ (2 * (L - B))) = (l : GaussianInt) * star π ^ (2 * K))
    (hU : (d₁ : GaussianInt) * π ^ (2 * K) - d₂ * star π ^ (2 * K) +
      d₄ * (π ^ (2 * A) * star π ^ (2 * (K - A))) = (μ : GaussianInt) * star σ ^ (2 * L))
    (hne : (c₃ : GaussianInt) * star σ ^ (2 * B) *
          (d₁ * star π ^ (2 * (K - A)) + d₄ * π ^ (2 * (K - A))) -
        σ ^ (2 * B) * (((c₁ : GaussianInt) * d₂ - c₂ * d₁) * star π ^ (2 * (K - A)) -
          c₂ * d₄ * π ^ (2 * (K - A))) ≠ 0) :
    (p : ℤ) ^ (2 * A) ≤ 4 * ((c₃ * d₁) ^ 2 + (c₃ * d₄) ^ 2 + (c₁ * d₂ - c₂ * d₁) ^ 2 +
      (c₂ * d₄) ^ 2) * (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * B) := by
  have hd := (lemmaH hπ hna hAK hBL hT hU).2
  have h1 := norm_ge_of_dvd hp hne hd
  have e : (c₃ : GaussianInt) * star σ ^ (2 * B) *
          (d₁ * star π ^ (2 * (K - A)) + d₄ * π ^ (2 * (K - A))) -
        σ ^ (2 * B) * (((c₁ : GaussianInt) * d₂ - c₂ * d₁) * star π ^ (2 * (K - A)) -
          c₂ * d₄ * π ^ (2 * (K - A))) =
      ((c₃ * d₁ : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) * star σ ^ (2 * B) +
        ((c₃ * d₄ : ℤ) : GaussianInt) * π ^ (2 * (K - A)) * star σ ^ (2 * B) +
        ((-(c₁ * d₂ - c₂ * d₁) : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) * σ ^ (2 * B) +
        ((c₂ * d₄ : ℤ) : GaussianInt) * π ^ (2 * (K - A)) * σ ^ (2 * B) := by
    push_cast
    ring
  rw [e] at h1
  have h2 := norm_add4_le (((c₃ * d₁ : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) *
      star σ ^ (2 * B))
    (((c₃ * d₄ : ℤ) : GaussianInt) * π ^ (2 * (K - A)) * star σ ^ (2 * B))
    (((-(c₁ * d₂ - c₂ * d₁) : ℤ) : GaussianInt) * star π ^ (2 * (K - A)) * σ ^ (2 * B))
    (((c₂ * d₄ : ℤ) : GaussianInt) * π ^ (2 * (K - A)) * σ ^ (2 * B))
  rw [norm_term, norm_term, norm_term, norm_term, (norm_split_pow hp _).1,
    (norm_split_pow hp _).2, (norm_split_pow hq _).1, (norm_split_pow hq _).2] at h2
  have e2 : (-(c₁ * d₂ - c₂ * d₁)) ^ 2 = (c₁ * d₂ - c₂ * d₁) ^ 2 := by ring
  rw [e2] at h2
  calc (p : ℤ) ^ (2 * A) ≤ _ := h1
    _ ≤ _ := h2
    _ = _ := by ring

/-! ### The non-vanishing of `M₂` -/

/-- `N(a z + b z̄) = (a + b)² (Re z)² + (a − b)² (Im z)²`. -/
theorem norm_lin (z : GaussianInt) (a b : ℤ) :
    ((a : GaussianInt) * z + b * star z).norm =
      (a + b) * (a + b) * (z.re * z.re) + (a - b) * (a - b) * (z.im * z.im) := by
  rw [Zsqrtd.norm_def]
  simp only [Zsqrtd.re_add, Zsqrtd.im_add, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast,
    Zsqrtd.im_intCast, Zsqrtd.re_star, Zsqrtd.im_star]
  ring

/-- `σ ∤ ±1 · σ̄^(2B)`, so `ε σ̄^(2B) + ε' σ^(2B) ≠ 0` for units `ε, ε' = ±1`, `B ≥ 1`. -/
theorem lin_sigma_ne_zero {σ : GaussianInt} (hσ : Prime σ) (hσa : ¬Associated σ (star σ))
    {B : ℕ} (hB : B ≠ 0) {a b : ℤ} (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) :
    (a : GaussianInt) * star σ ^ (2 * B) + b * σ ^ (2 * B) ≠ 0 := by
  intro h0
  have h2B : 2 * B ≠ 0 := by omega
  have h1 : σ ∣ (a : GaussianInt) * star σ ^ (2 * B) := by
    have e : (a : GaussianInt) * star σ ^ (2 * B) = -((b : GaussianInt) * σ ^ (2 * B)) := by
      linear_combination h0
    rw [e, dvd_neg]
    exact (dvd_pow_self σ h2B).mul_left _
  rcases hσ.dvd_or_dvd h1 with h | h
  · apply hσ.not_isUnit
    rcases ha with rfl | rfl
    · exact isUnit_of_dvd_one (by simpa using h)
    · exact isUnit_of_dvd_one (by simpa using h)
  · exact hσa (hσ.associated_of_dvd (prime_star hσ) (hσ.dvd_of_dvd_pow h))

/-- **`M₂ ≠ 0`** (T2 §3). For `c₃, d₁, d₄ = ±1`, `e ∈ {±1, ±2}`, `|κ| ≤ 3`, not `|κ| = |e| = 2`,
`g, B ≥ 1`: `c₃ σ̄^(2B) (d₁ π̄^(2g) + d₄ π^(2g)) − σ^(2B) (κ π̄^(2g) − e π^(2g)) ≠ 0`. Otherwise
the norms of the two brackets agree, which (with `u = Re π̄^(2g)`, `v = Im π̄^(2g)` non-zero and
`u² + v² = p^(2g)` odd) is impossible except in two cases, where the expression factors as
`(π̄^(2g) ± π^(2g)) (±σ̄^(2B) ± σ^(2B))`. -/
theorem M2_ne_zero {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {g B : ℕ} (hg : g ≠ 0) (hB : B ≠ 0) {c₃ d₁ d₄ κ e : ℤ} (hc₃ : c₃ = 1 ∨ c₃ = -1)
    (hd₁ : d₁ = 1 ∨ d₁ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1) (he : e = 1 ∨ e = -1 ∨ e = 2 ∨ e = -2)
    (hκ : κ = 0 ∨ κ = 1 ∨ κ = -1 ∨ κ = 2 ∨ κ = -2 ∨ κ = 3 ∨ κ = -3)
    (hκe : ¬((κ = 2 ∨ κ = -2) ∧ (e = 2 ∨ e = -2))) :
    (c₃ : GaussianInt) * star σ ^ (2 * B) * (d₁ * star π ^ (2 * g) + d₄ * π ^ (2 * g)) -
      σ ^ (2 * B) * ((κ : GaussianInt) * star π ^ (2 * g) - e * π ^ (2 * g)) ≠ 0 := by
  intro h0
  have h2g : 2 * g ≠ 0 := by omega
  have hz : star (star π ^ (2 * g)) = π ^ (2 * g) := by rw [star_pow, star_star]
  have nstar : ¬π ∣ star π ^ (2 * g) := fun h' =>
    hna (hπ.associated_of_dvd (prime_star hπ) (hπ.dvd_of_dvd_pow h'))
  have hnz := (norm_split_pow hp (2 * g)).2
  set z := star π ^ (2 * g) with hzdef
  have hu : z.re ≠ 0 := by
    intro h1
    have hs : star z = -z := by
      apply Zsqrtd.ext
      · simp only [Zsqrtd.re_star, Zsqrtd.re_neg, h1, neg_zero]
      · simp only [Zsqrtd.im_star, Zsqrtd.im_neg]
    have hz' : z = -(π ^ (2 * g)) := by rw [← hz, hs, neg_neg]
    exact nstar (by rw [hz', dvd_neg]; exact dvd_pow_self π h2g)
  have hv : z.im ≠ 0 := by
    intro h1
    have hs := star_eq_of_im_eq_zero h1
    have hz' : z = π ^ (2 * g) := by rw [← hz, hs]
    exact nstar (by rw [hz']; exact dvd_pow_self π h2g)
  by_cases hf1 : d₁ = d₄ ∧ κ = -e ∧ (e = 1 ∨ e = -1)
  · obtain ⟨h₁, h₂, he1⟩ := hf1
    rw [h₁, h₂] at h0
    have e1 : (c₃ : GaussianInt) * star σ ^ (2 * B) * (d₄ * z + d₄ * π ^ (2 * g)) -
        σ ^ (2 * B) * (((-e : ℤ) : GaussianInt) * z - e * π ^ (2 * g)) =
        (z + star z) * (((c₃ * d₄ : ℤ) : GaussianInt) * star σ ^ (2 * B) + e * σ ^ (2 * B)) := by
      rw [hz]
      push_cast
      ring
    rw [e1] at h0
    rcases mul_eq_zero.mp h0 with h | h
    · apply hu
      have := congrArg Zsqrtd.re h
      simp only [Zsqrtd.re_add, Zsqrtd.re_star, Zsqrtd.re_zero] at this
      linarith
    · have hc : c₃ * d₄ = 1 ∨ c₃ * d₄ = -1 := by
        rcases hc₃ with rfl | rfl <;> rcases hd₄ with rfl | rfl <;> norm_num
      exact lin_sigma_ne_zero hσ hσa hB hc he1 h
  by_cases hf2 : d₁ = -d₄ ∧ κ = e ∧ (e = 1 ∨ e = -1)
  · obtain ⟨h₁, h₂, he1⟩ := hf2
    rw [h₁, h₂] at h0
    have e1 : (c₃ : GaussianInt) * star σ ^ (2 * B) * (((-d₄ : ℤ) : GaussianInt) * z +
        d₄ * π ^ (2 * g)) - σ ^ (2 * B) * ((e : GaussianInt) * z - e * π ^ (2 * g)) =
        (z - star z) * (((-(c₃ * d₄)) : ℤ) * star σ ^ (2 * B) + ((-e : ℤ) : GaussianInt) *
          σ ^ (2 * B)) := by
      rw [hz]
      push_cast
      ring
    rw [e1] at h0
    rcases mul_eq_zero.mp h0 with h | h
    · apply hv
      have := congrArg Zsqrtd.im h
      simp only [Zsqrtd.im_sub, Zsqrtd.im_star, Zsqrtd.im_zero] at this
      linarith
    · have hc : -(c₃ * d₄) = 1 ∨ -(c₃ * d₄) = -1 := by
        rcases hc₃ with rfl | rfl <;> rcases hd₄ with rfl | rfl <;> norm_num
      have hk : -e = 1 ∨ -e = -1 := by rcases he1 with rfl | rfl <;> norm_num
      exact lin_sigma_ne_zero hσ hσa hB hc hk h
  -- the norms of the two brackets agree
  have h1 : (c₃ : GaussianInt) * star σ ^ (2 * B) * ((d₁ : GaussianInt) * z + d₄ * star z) =
      σ ^ (2 * B) * ((κ : GaussianInt) * z + ((-e : ℤ) : GaussianInt) * star z) := by
    rw [hz]
    push_cast
    linear_combination h0
  have h2 := congrArg Zsqrtd.norm h1
  rw [Zsqrtd.norm_mul, Zsqrtd.norm_mul, Zsqrtd.norm_mul, Zsqrtd.norm_intCast, norm_lin, norm_lin,
    (norm_split_pow hq _).1, (norm_split_pow hq _).2] at h2
  have hc2 : c₃ * c₃ = 1 := by rcases hc₃ with rfl | rfl <;> norm_num
  rw [hc2, one_mul] at h2
  have hq0 : (q : ℤ) ^ (2 * B) ≠ 0 := pow_ne_zero _ (by exact_mod_cast hqp.ne_zero)
  have key := mul_left_cancel₀ hq0 h2
  have hU : 0 < z.re * z.re := mul_self_pos.mpr hu
  have hV : 0 < z.im * z.im := mul_self_pos.mpr hv
  have hpo : Odd (p : ℤ) := by
    rcases hpp.eq_two_or_odd with h | h
    · exfalso
      apply not_dvd_two_of_split hπ hna hpp hp
      rw [h]
      norm_num
    · exact Int.odd_iff.mpr (by omega)
  have hodd : (z.re * z.re + z.im * z.im) % 2 = 1 := by
    have hsum : z.re * z.re + z.im * z.im = (p : ℤ) ^ (2 * g) := by
      rw [← hnz, Zsqrtd.norm_def]
      ring
    rw [hsum]
    exact Int.odd_iff.mp (hpo.pow)
  clear h0 h1 h2
  generalize z.re * z.re = U at key hU hodd
  generalize z.im * z.im = V at key hV hodd
  rcases hd₁ with rfl | rfl <;> rcases hd₄ with rfl | rfl <;>
    rcases he with rfl | rfl | rfl | rfl <;>
    rcases hκ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> omega

end MagicSquareOfSquares.NineTwoPrimes

#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaH
#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaH_bound1
#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaH_bound2
#print axioms MagicSquareOfSquares.NineTwoPrimes.M2_ne_zero
