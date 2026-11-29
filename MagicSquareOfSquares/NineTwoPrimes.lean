import MagicSquareOfSquares.FewSplitPrimes

/-!
# Nine squares, two primes `≡ 1 (mod 4)`: the set-up (parametrisation, Step U, support)

Kernel-checked pieces of the set-up of agent N9 (`experiments/research-pairing/nine_two_primes/
NINE_TWO_PRIMES.md` §1.1–§1.4) on which the research session's Theorem T2
(`experiments/research-pairing/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md`) rests.

**What is proved here.** Let `p ≠ q` be primes `≡ 1 (mod 4)`, `p = π π̄`, `q = σ σ̄` with Gaussian
primes `π`, `σ`, and let `e ≠ 0` be an integer every split Gaussian prime factor of which is
associated to `π`, `π̄`, `σ` or `σ̄` (so `e = m p^k q^l` with no prime `≡ 1 (mod 4)` in `m`).

* `line_form` (two-prime parametrisation): if `e² − y` and `e² + y` are squares, then
  `e² = p^K q^L M` with `p, q ∤ M`, `M` a square, and
  `y = ±M · Im(π^(2a) π̄^(2(K−a)) σ^(2b) σ̄^(2(L−b)))` with `a ≤ K`, `b ≤ L`
  (`M = m²` in the notation above; `K = 2k`, `L = 2l`). `exps_unique`: `K`, `L`, `M` are the same for
  every line.
* `im_dvd`, `im_not_dvd`, `dev_dvd`, `dev_not_dvd` (the valuations of N9 §1.2):
  `p^(2 min(a, K−a))` divides `y`, and, when `a ≠ K − a`, `p^(2 min(a, K−a) + 1)` does not.
* `stepU_pi`, `stepU_sigma` (Step U, N9 §1.3): in a relation `c₁y₁ + c₂y₂ + c₃y₃ = 0` with
  `p ∤ c₁` (the coefficients `±1, ±2` of the magic square), `min(a₁, K − a₁)` is not smaller than both
  `min(a₂, K − a₂)` and `min(a₃, K − a₃)`; the same at `σ`.

**This proves nothing open.** These are steps towards a necessary condition on a hypothetical
magic square of squares; nothing here decides whether one exists.

Written by an AI model (Claude, agent L3); not read by a person.
-/

namespace MagicSquareOfSquares.NineTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes

/-! ### Helpers -/

/-- A split prime `p = π π̄` does not divide an inert prime `r ≡ 3 (mod 4)`. -/
theorem split_not_dvd_inert {π : GaussianInt} (hπ : Prime π) {p : ℕ} (hpp : p.Prime)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) {r : ℕ} (hr : r.Prime) (hr3 : r % 4 = 3) :
    ¬(p : ℤ) ∣ (r : ℤ) := by
  intro h
  have h' : p ∣ r := by exact_mod_cast h
  have hpr : p = r := (Nat.prime_dvd_prime_iff_eq hpp hr).mp h'
  rw [← hpr] at hr3
  have : Fact p.Prime := ⟨hpp⟩
  have hP := prime_of_mod_four_eq_three p hr3
  rw [hp] at hP
  rcases hP.irreducible.isUnit_or_isUnit rfl with h2 | h2
  · exact hπ.not_isUnit h2
  · exact (prime_star hπ).not_isUnit h2

/-- If `π ∣ σ` or `π ∣ σ̄` for split primes `p = π π̄`, `q = σ σ̄`, then `p = q`. -/
theorem split_eq_of_dvd {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) (h : π ∣ σ ∨ π ∣ star σ) : p = q := by
  have h1 : π ^ 1 ∣ ((q : ℤ) : GaussianInt) := by
    rw [pow_one, hq]
    rcases h with h | h
    · exact dvd_mul_of_dvd_left h _
    · exact dvd_mul_of_dvd_right h _
  have h2 := (pow_dvd_intCast_iff_of_split hπ hna hp (q : ℤ) 1).mp h1
  rw [pow_one] at h2
  exact (Nat.prime_dvd_prime_iff_eq hpp hqp).mp (by exact_mod_cast h2)

/-- For split primes `p ≠ q`: `π` divides no `σ^c σ̄^d`. -/
theorem not_dvd_other {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    (c d : ℕ) : ¬π ∣ σ ^ c * star σ ^ d := by
  intro h
  rcases hπ.dvd_or_dvd h with h1 | h1
  · exact hpq (split_eq_of_dvd hπ hna hpp hqp hp hq (Or.inl (hπ.dvd_of_dvd_pow h1)))
  · exact hpq (split_eq_of_dvd hπ hna hpp hqp hp hq (Or.inr (hπ.dvd_of_dvd_pow h1)))

/-- `v − v̄ = n · 2ki` when `Im v = n k`. -/
theorem sub_star_eq_of_im {v : GaussianInt} {n k : ℤ} (hk : v.im = n * k) :
    v - star v = (n : GaussianInt) * ⟨0, 2 * k⟩ := by
  apply Zsqrtd.ext
  · simp only [Zsqrtd.re_sub, Zsqrtd.re_star, Zsqrtd.re_mul, Zsqrtd.re_intCast,
      Zsqrtd.im_intCast]
    ring
  · simp only [Zsqrtd.im_sub, Zsqrtd.im_star, Zsqrtd.im_mul, Zsqrtd.re_intCast,
      Zsqrtd.im_intCast]
    rw [hk]
    ring

/-- For a split prime `p = π π̄`, `m ≥ 1` and `π̄ ∤ w`: `p ∤ Im(π^m w)`. -/
theorem not_dvd_im_mul {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π * star π) {m : ℕ} (hm : m ≠ 0) {w : GaussianInt}
    (hw : ¬star π ∣ w) : ¬(p : ℤ) ∣ (π ^ m * w).im := by
  rintro ⟨k, hk⟩
  have e := sub_star_eq_of_im hk
  have h1 : star π ∣ π ^ m * w - star (π ^ m * w) := by
    rw [e, hp]
    exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  have h2 : star π ∣ star (π ^ m * w) := by
    rw [star_mul', star_pow]
    exact dvd_mul_of_dvd_left (dvd_pow_self _ hm) _
  have h3 : star π ∣ π ^ m * w := by
    have := dvd_add h1 h2
    rwa [sub_add_cancel] at this
  rcases (prime_star hπ).dvd_or_dvd h3 with h4 | h4
  · exact hna ((prime_star hπ).associated_of_dvd hπ ((prime_star hπ).dvd_of_dvd_pow h4)).symm
  · exact hw h4

/-- `Im(π^(2a) π̄^(2b) w)` as `±p^(2 min(a,b))` times the imaginary part of `π^(2|a−b|)` times
`w` or `w̄`. -/
theorem im_split {π : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (a b : ℕ) (w : GaussianInt) :
    (b ≤ a → (π ^ (2 * a) * star π ^ (2 * b) * w).im =
        (p : ℤ) ^ (2 * b) * (π ^ (2 * (a - b)) * w).im) ∧
    (a ≤ b → (π ^ (2 * a) * star π ^ (2 * b) * w).im =
        -((p : ℤ) ^ (2 * a) * (π ^ (2 * (b - a)) * star w).im)) := by
  constructor
  · intro h
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
    have e : π ^ (2 * (b + k)) * star π ^ (2 * b) * w =
        ((p : ℤ) : GaussianInt) ^ (2 * b) * (π ^ (2 * k) * w) := by
      rw [hp]
      ring
    rw [e, ← Int.cast_pow, im_intCast_mul, show b + k - b = k by omega]
  · intro h
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
    have e : π ^ (2 * a) * star π ^ (2 * (a + k)) * w =
        ((p : ℤ) : GaussianInt) ^ (2 * a) * star (π ^ (2 * k) * star w) := by
      rw [star_mul', star_star, star_pow, hp]
      ring
    rw [e, ← Int.cast_pow, im_intCast_mul, Zsqrtd.im_star, show a + k - a = k by omega]
    ring

/-- `p^(2 min(a, b))` divides `Im(π^(2a) π̄^(2b) w)`. -/
theorem im_dvd {π : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (a b : ℕ) (w : GaussianInt) :
    (p : ℤ) ^ (2 * min a b) ∣ (π ^ (2 * a) * star π ^ (2 * b) * w).im := by
  rcases le_total b a with h | h
  · rw [(im_split hp a b w).1 h, min_eq_right h]
    exact dvd_mul_right _ _
  · rw [(im_split hp a b w).2 h, min_eq_left h, dvd_neg]
    exact dvd_mul_right _ _

/-- If `a ≠ b` and `π`, `π̄` do not divide `w`, then `p^(2 min(a, b) + 1)` does not divide
`Im(π^(2a) π̄^(2b) w)`. -/
theorem im_not_dvd {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) {a b : ℕ} (hab : a ≠ b)
    {w : GaussianInt} (hw : ¬π ∣ w) (hw' : ¬star π ∣ w) :
    ¬(p : ℤ) ^ (2 * min a b + 1) ∣ (π ^ (2 * a) * star π ^ (2 * b) * w).im := by
  have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hpp.ne_zero
  rcases le_total b a with h | h
  · rw [(im_split hp a b w).1 h, min_eq_right h, pow_succ]
    intro hd
    have hd' := (mul_dvd_mul_iff_left (pow_ne_zero (2 * b) hp0)).mp hd
    exact not_dvd_im_mul hπ hna hp (by omega) hw' hd'
  · rw [(im_split hp a b w).2 h, min_eq_left h, pow_succ, dvd_neg]
    intro hd
    have hd' := (mul_dvd_mul_iff_left (pow_ne_zero (2 * a) hp0)).mp hd
    have hw2 : ¬star π ∣ star w := by
      rwa [star_dvd_star]
    exact not_dvd_im_mul hπ hna hp (by omega) hw2 hd'

/-! ### Two split primes: decomposition and the square of a Gaussian integer -/

/-- **Decomposition with two split primes.** A non-zero Gaussian integer `z` all of whose split
prime factors are associated to `π`, `π̄`, `σ` or `σ̄` is `u · N · π^a π̄^b σ^c σ̄^d (1 + i)^s` with
`u` a unit and `N` a rational integer prime to `p` and `q`. -/
theorem decomp₂ {π σ : GaussianInt} (hπ : Prime π) (hσ : Prime σ) {p q : ℕ} (hpp : p.Prime)
    (hqp : q.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) (z : GaussianInt) :
    z ≠ 0 → (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π) ∨ Associated ϖ σ ∨ Associated ϖ (star σ)) →
    ∃ (u : GaussianInt) (N : ℤ) (a b c d s : ℕ), IsUnit u ∧ ¬(p : ℤ) ∣ N ∧ ¬(q : ℤ) ∣ N ∧
      z = u * (N : GaussianInt) * π ^ a * star π ^ b * σ ^ c * star σ ^ d * onePlusI ^ s := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hqZ : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hqp
  induction z using UniqueFactorizationMonoid.induction_on_prime with
  | h₁ => intro h; exact absurd rfl h
  | h₂ x hx =>
    intro _ _
    exact ⟨x, 1, 0, 0, 0, 0, 0, hx, hpZ.not_dvd_one, hqZ.not_dvd_one, by simp⟩
  | h₃ x ϖ hx0 hϖ ih =>
    intro _ H
    have H' : ∀ ϖ' : GaussianInt, Prime ϖ' → ϖ' ∣ x → ¬Associated ϖ' (star ϖ') →
        Associated ϖ' π ∨ Associated ϖ' (star π) ∨ Associated ϖ' σ ∨
          Associated ϖ' (star σ) :=
      fun ϖ' h1 h2 h3 => H ϖ' h1 (dvd_mul_of_dvd_right h2 ϖ) h3
    obtain ⟨u, N, a, b, c, d, s, hu, hN, hNq, rfl⟩ := ih hx0 H'
    rcases prime_cases hϖ with h1 | ⟨r, hr, hr3, h1⟩ | ⟨p', -, -, hna'⟩
    · obtain ⟨w, hw⟩ := h1.symm
      refine ⟨(w : GaussianInt) * u, N, a, b, c, d, s + 1, w.isUnit.mul hu, hN, hNq, ?_⟩
      rw [← hw]
      ring
    · obtain ⟨w, hw⟩ := h1.symm
      refine ⟨(w : GaussianInt) * u, (r : ℤ) * N, a, b, c, d, s, w.isUnit.mul hu, ?_, ?_, ?_⟩
      · intro hd
        rcases hpZ.dvd_or_dvd hd with h | h
        · exact split_not_dvd_inert hπ hpp hp hr hr3 h
        · exact hN h
      · intro hd
        rcases hqZ.dvd_or_dvd hd with h | h
        · exact split_not_dvd_inert hσ hqp hq hr hr3 h
        · exact hNq h
      · rw [← hw]
        push_cast
        ring
    · rcases H ϖ hϖ (dvd_mul_right ϖ _) hna' with h2 | h2 | h2 | h2
      · obtain ⟨w, hw⟩ := h2.symm
        refine ⟨(w : GaussianInt) * u, N, a + 1, b, c, d, s, w.isUnit.mul hu, hN, hNq, ?_⟩
        rw [← hw]
        ring
      · obtain ⟨w, hw⟩ := h2.symm
        refine ⟨(w : GaussianInt) * u, N, a, b + 1, c, d, s, w.isUnit.mul hu, hN, hNq, ?_⟩
        rw [← hw]
        ring
      · obtain ⟨w, hw⟩ := h2.symm
        refine ⟨(w : GaussianInt) * u, N, a, b, c + 1, d, s, w.isUnit.mul hu, hN, hNq, ?_⟩
        rw [← hw]
        ring
      · obtain ⟨w, hw⟩ := h2.symm
        refine ⟨(w : GaussianInt) * u, N, a, b, c, d + 1, s, w.isUnit.mul hu, hN, hNq, ?_⟩
        rw [← hw]
        ring

/-- **The square of `z`, two split primes.** If `z z̄ = e²` (`e ≠ 0`) and every split prime factor of
`z` is associated to `π`, `π̄`, `σ` or `σ̄`: `z² = τ M π^(2a) π̄^(2b) σ^(2c) σ̄^(2d)` with `τ = ±1`,
`M = n²` prime to `p` and `q`, and `e² = p^(a+b) q^(c+d) M`. -/
theorem sq_form₂ {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {e : ℤ} (he : e ≠ 0) {z : GaussianInt} (hz : z * star z = ((e ^ 2 : ℤ) : GaussianInt))
    (H : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π) ∨ Associated ϖ σ ∨ Associated ϖ (star σ)) :
    ∃ (τ M n : ℤ) (a b c d : ℕ), (τ = 1 ∨ τ = -1) ∧ ¬(p : ℤ) ∣ M ∧ ¬(q : ℤ) ∣ M ∧ M = n ^ 2 ∧
      e ^ 2 = (p : ℤ) ^ (a + b) * ((q : ℤ) ^ (c + d) * M) ∧
      z ^ 2 = ((τ * M : ℤ) : GaussianInt) *
        (π ^ (2 * a) * star π ^ (2 * b) * (σ ^ (2 * c) * star σ ^ (2 * d))) := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hqZ : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hqp
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hπa hpp hp
  have hq2 : ¬(q : ℤ) ∣ 2 := not_dvd_two_of_split hσ hσa hqp hq
  have hz0 : z ≠ 0 := by
    rintro rfl
    rw [zero_mul] at hz
    exact he (pow_eq_zero_iff two_ne_zero |>.mp (Int.cast_eq_zero.mp hz.symm))
  obtain ⟨u, N, a, b, c, d, s, hu, hN, hNq, hzd⟩ := decomp₂ hπ hσ hpp hqp hp hq z hz0 H
  have hzz : z * star z = (u * star u) * (N : GaussianInt) ^ 2 * (π * star π) ^ (a + b) *
      (σ * star σ) ^ (c + d) * (onePlusI * star onePlusI) ^ s := by
    rw [hzd]
    simp only [star_mul', star_pow, star_intCast, star_star]
    ring
  rw [unit_mul_star hu, ← hp, ← hq, onePlusI_mul_star, hz] at hzz
  have hc2 : e ^ 2 = (p : ℤ) ^ (a + b) * ((q : ℤ) ^ (c + d) * (N ^ 2 * 2 ^ s)) := by
    have h : ((e ^ 2 : ℤ) : GaussianInt) =
        (((p : ℤ) ^ (a + b) * ((q : ℤ) ^ (c + d) * (N ^ 2 * 2 ^ s)) : ℤ) : GaussianInt) := by
      rw [hzz]
      push_cast
      ring
    exact Int.cast_injective h
  have hN0 : N ≠ 0 := by
    rintro rfl
    exact hN (dvd_zero _)
  have hs : Even s := by
    apply even_of_eq_sq (X := N.natAbs) (O := p ^ (a + b) * q ^ (c + d)) (Y := e.natAbs)
    · exact Int.natAbs_ne_zero.mpr hN0
    · intro h2
      rcases (Nat.prime_two.dvd_mul).mp h2 with h3 | h3
      · have h2p : 2 = p := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hpp).mp
          (Nat.prime_two.dvd_of_dvd_pow h3)
        apply hp2
        rw [← h2p]
        norm_num
      · have h2q : 2 = q := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hqp).mp
          (Nat.prime_two.dvd_of_dvd_pow h3)
        apply hq2
        rw [← h2q]
        norm_num
    · zify
      simp only [sq_abs]
      linear_combination -hc2
  obtain ⟨r, hr⟩ := hs
  have h2gi : onePlusI ^ 2 = 2 * gi := by decide
  have hgi : gi ^ 2 = -1 := by rw [sq, gi_mul_gi]
  set W := π ^ (2 * a) * star π ^ (2 * b) * (σ ^ (2 * c) * star σ ^ (2 * d)) with hW
  have hz2 : z ^ 2 = u ^ 2 * (gi ^ 2) ^ r * ((N ^ 2 * 2 ^ s : ℤ) : GaussianInt) * W := by
    have e1 : z ^ 2 = u ^ 2 * (N : GaussianInt) ^ 2 * (onePlusI ^ 2) ^ s * W := by
      rw [hzd, hW]
      ring
    rw [e1, h2gi, hr]
    push_cast
    ring
  rw [hgi] at hz2
  have hM : ¬(p : ℤ) ∣ N ^ 2 * 2 ^ s := by
    intro hd
    rcases hpZ.dvd_or_dvd hd with h | h
    · exact hN (hpZ.dvd_of_dvd_pow h)
    · exact hp2 (hpZ.dvd_of_dvd_pow h)
  have hMq : ¬(q : ℤ) ∣ N ^ 2 * 2 ^ s := by
    intro hd
    rcases hqZ.dvd_or_dvd hd with h | h
    · exact hNq (hqZ.dvd_of_dvd_pow h)
    · exact hq2 (hqZ.dvd_of_dvd_pow h)
  have hsq : N ^ 2 * 2 ^ s = (N * 2 ^ r) ^ 2 := by
    rw [hr]
    ring
  rcases sq_of_isUnit hu with hu2 | hu2
  · refine ⟨(-1) ^ r, N ^ 2 * 2 ^ s, N * 2 ^ r, a, b, c, d, neg_one_pow_eq_or ℤ r, hM, hMq,
      hsq, hc2, ?_⟩
    rw [hz2, hu2]
    push_cast
    ring
  · refine ⟨-(-1) ^ r, N ^ 2 * 2 ^ s, N * 2 ^ r, a, b, c, d, ?_, hM, hMq, hsq, hc2, ?_⟩
    · rcases neg_one_pow_eq_or ℤ r with h | h <;> rw [h] <;> norm_num
    · rw [hz2, hu2]
      push_cast
      ring

/-! ### The deviation of a line -/

/-- The Gaussian integer `π^(2a) π̄^(2(K−a)) σ^(2b) σ̄^(2(L−b))` (N9's `G²`, with `K = 2k`,
`L = 2l`, `a = k + α`, `b = l + β`). -/
def gW (π σ : GaussianInt) (K L a b : ℕ) : GaussianInt :=
  π ^ (2 * a) * star π ^ (2 * (K - a)) * (σ ^ (2 * b) * star σ ^ (2 * (L - b)))

/-- The same Gaussian integer with the roles of `π` and `σ` exchanged. -/
theorem gW_swap (π σ : GaussianInt) (K L a b : ℕ) : gW π σ K L a b = gW σ π L K b a := by
  unfold gW
  ring

/-- Conjugation: `conj gW(a, b) = gW(K − a, L − b)`. -/
theorem star_gW (π σ : GaussianInt) {K L a b : ℕ} (ha : a ≤ K) (hb : b ≤ L) :
    star (gW π σ K L a b) = gW π σ K L (K - a) (L - b) := by
  unfold gW
  simp only [star_mul', star_pow, star_star]
  rw [show K - (K - a) = a by omega, show L - (L - b) = b by omega]
  ring

/-- `Im gW(K − a, L − b) = −Im gW(a, b)`. -/
theorem im_gW_flip (π σ : GaussianInt) {K L a b : ℕ} (ha : a ≤ K) (hb : b ≤ L) :
    (gW π σ K L (K - a) (L - b)).im = -(gW π σ K L a b).im := by
  rw [← star_gW π σ ha hb, Zsqrtd.im_star]

/-- **Two-prime parametrisation (N9 §1.2).** Let `p ≠ q` be split primes, `p = π π̄`,
`q = σ σ̄`, and `e ≠ 0` an integer every split Gaussian prime factor of which is associated to `π`,
`π̄`, `σ` or `σ̄`. If `e² − y` and `e² + y` are squares, then `e² = p^K q^L M` with `M` a square
prime to `p` and `q`, and `y = τ · M · Im(π^(2a) π̄^(2(K−a)) σ^(2b) σ̄^(2(L−b)))` with `τ = ±1`,
`a ≤ K`, `b ≤ L`. -/
theorem line_form {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {e : ℤ} (he : e ≠ 0)
    (H : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ (e : GaussianInt) → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π) ∨ Associated ϖ σ ∨ Associated ϖ (star σ))
    {y P Q : ℤ} (h1 : e ^ 2 - y = P ^ 2) (h2 : e ^ 2 + y = Q ^ 2) :
    ∃ (τ M n : ℤ) (K L a b : ℕ), (τ = 1 ∨ τ = -1) ∧ ¬(p : ℤ) ∣ M ∧ ¬(q : ℤ) ∣ M ∧
      M = n ^ 2 ∧ a ≤ K ∧ b ≤ L ∧ e ^ 2 = (p : ℤ) ^ K * ((q : ℤ) ^ L * M) ∧
      y = τ * M * (gW π σ K L a b).im := by
  obtain ⟨z, hz, hzi⟩ := gauss_of_line h1 h2
  have Hz : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π) ∨ Associated ϖ σ ∨ Associated ϖ (star σ) := by
    intro ϖ hϖ hdz hs
    have h : ϖ ∣ (e : GaussianInt) ^ 2 := by
      rw [← Int.cast_pow, ← hz]
      exact dvd_mul_of_dvd_left hdz _
    exact H ϖ hϖ (hϖ.dvd_of_dvd_pow h) hs
  obtain ⟨τ, M, n, a, b, c, d, hτ, hM, hMq, hMn, he2, hz2⟩ :=
    sq_form₂ hπ hπa hσ hσa hpp hqp hp hq he hz Hz
  refine ⟨τ, M, n, a + b, c + d, a, c, hτ, hM, hMq, hMn, by omega, by omega, he2, ?_⟩
  rw [← hzi, hz2, im_intCast_mul]
  unfold gW
  rw [show a + b - a = b by omega, show c + d - c = d by omega]

/-- For primes `p ≠ q`, `e² = p^K q^L M` determines `K`, `L` and `M` (`p, q ∤ M`). -/
theorem exps_unique {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q) {K L K' L' : ℕ}
    {M M' : ℤ} (hM : ¬(p : ℤ) ∣ M) (hMq : ¬(q : ℤ) ∣ M) (hM' : ¬(p : ℤ) ∣ M')
    (hMq' : ¬(q : ℤ) ∣ M')
    (h : (p : ℤ) ^ K * ((q : ℤ) ^ L * M) = (p : ℤ) ^ K' * ((q : ℤ) ^ L' * M')) :
    K = K' ∧ L = L' ∧ M = M' := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hqZ : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hqp
  have hpq' : ¬(p : ℤ) ∣ (q : ℤ) := by
    intro h'
    exact hpq ((Nat.prime_dvd_prime_iff_eq hpp hqp).mp (by exact_mod_cast h'))
  have nd : ∀ {L : ℕ} {M : ℤ}, ¬(p : ℤ) ∣ M → ¬(p : ℤ) ∣ (q : ℤ) ^ L * M := by
    intro L M hM hd
    rcases hpZ.dvd_or_dvd hd with h' | h'
    · exact hpq' (hpZ.dvd_of_dvd_pow h')
    · exact hM h'
  obtain ⟨hK, h2⟩ := pow_mul_inj hpZ (nd hM) (nd hM') h
  obtain ⟨hL, h3⟩ := pow_mul_inj hqZ hMq hMq' h2
  exact ⟨hK, hL, h3⟩

/-! ### Valuations of a deviation (N9 §1.2) -/

/-- `p^(2 min(a, K − a))` divides `τ M Im gW(a, b)`. -/
theorem dev_dvd {π σ : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (K L a b : ℕ) (τ M : ℤ) :
    (p : ℤ) ^ (2 * min a (K - a)) ∣ τ * M * (gW π σ K L a b).im := by
  unfold gW
  exact dvd_mul_of_dvd_right (im_dvd hp a (K - a) _) _

/-- If `a ≠ K − a`, `p^(2 min(a, K − a) + 1)` does not divide `τ M Im gW(a, b)` (`τ = ±1`,
`p ∤ M`, `p ≠ q`). -/
theorem dev_not_dvd {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L a b : ℕ} (hab : a ≠ K - a) {τ M : ℤ} (hτ : τ = 1 ∨ τ = -1) (hM : ¬(p : ℤ) ∣ M) :
    ¬(p : ℤ) ^ (2 * min a (K - a) + 1) ∣ τ * M * (gW π σ K L a b).im := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hcop : IsCoprime ((p : ℤ) ^ (2 * min a (K - a) + 1)) (τ * M) := by
    apply IsCoprime.pow_left
    rw [Prime.coprime_iff_not_dvd hpZ]
    exact not_dvd_unit_mul hτ hM
  intro hd
  have hd' := hcop.dvd_of_dvd_mul_left hd
  unfold gW at hd'
  refine im_not_dvd hπ hπa hpp hp hab ?_ ?_ hd'
  · exact not_dvd_other hπ hπa hpp hqp hpq hp hq _ _
  · exact not_dvd_other (prime_star hπ) (split_star hπa hp).1 hpp hqp hpq (split_star hπa hp).2
      hq _ _

/-- `q^(2 min(b, L − b))` divides `τ M Im gW(a, b)`. -/
theorem dev_dvd_sigma {π σ : GaussianInt} {q : ℕ} (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    (K L a b : ℕ) (τ M : ℤ) :
    (q : ℤ) ^ (2 * min b (L - b)) ∣ τ * M * (gW π σ K L a b).im := by
  rw [gW_swap]
  exact dev_dvd hq L K b a τ M

/-- If `b ≠ L − b`, `q^(2 min(b, L − b) + 1)` does not divide `τ M Im gW(a, b)`. -/
theorem dev_not_dvd_sigma {π σ : GaussianInt} (hσ : Prime σ) (hσa : ¬Associated σ (star σ))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L a b : ℕ} (hab : b ≠ L - b) {τ M : ℤ} (hτ : τ = 1 ∨ τ = -1) (hM : ¬(q : ℤ) ∣ M) :
    ¬(q : ℤ) ^ (2 * min b (L - b) + 1) ∣ τ * M * (gW π σ K L a b).im := by
  rw [gW_swap]
  exact dev_not_dvd hσ hσa hqp hpp (Ne.symm hpq) hq hp hab hτ hM

/-! ### Step U (N9 §1.3) -/

/-- **Step U, the valuation step.** If `c₁y₁ + c₂y₂ + c₃y₃ = 0` with `p ∤ c₁` and `p^(t+1)`
divides `y₂` and `y₃`, it divides `y₁`. -/
theorem stepU {p : ℤ} (hp : Prime p) {c₁ c₂ c₃ y₁ y₂ y₃ : ℤ} (hc : ¬p ∣ c₁) {t : ℕ}
    (h : c₁ * y₁ + c₂ * y₂ + c₃ * y₃ = 0) (h2 : p ^ (t + 1) ∣ y₂) (h3 : p ^ (t + 1) ∣ y₃) :
    p ^ (t + 1) ∣ y₁ := by
  have hcop : IsCoprime (p ^ (t + 1)) c₁ :=
    IsCoprime.pow_left ((Prime.coprime_iff_not_dvd hp).mpr hc)
  have h1 : p ^ (t + 1) ∣ c₁ * y₁ := by
    have e : c₁ * y₁ = -(c₂ * y₂ + c₃ * y₃) := by linear_combination h
    rw [e, dvd_neg]
    exact dvd_add (dvd_mul_of_dvd_right h2 _) (dvd_mul_of_dvd_right h3 _)
  exact hcop.dvd_of_dvd_mul_left h1

/-- **Step U at `π` (N9 §1.3).** Three deviations `yᵢ = τᵢ M Im gW(aᵢ, bᵢ)` (with the same `K`,
`L`, `M`, `p ∤ M`) in a relation `c₁y₁ + c₂y₂ + c₃y₃ = 0` with `p ∤ c₁`: the nominal valuation
`min(a₁, K − a₁)` of `y₁` is not smaller than both of the others. -/
theorem stepU_pi {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L a₁ b₁ a₂ b₂ a₃ b₃ : ℕ} {τ₁ τ₂ τ₃ M c₁ c₂ c₃ : ℤ} (hτ₁ : τ₁ = 1 ∨ τ₁ = -1)
    (hM : ¬(p : ℤ) ∣ M) (hc : ¬(p : ℤ) ∣ c₁)
    (h : c₁ * (τ₁ * M * (gW π σ K L a₁ b₁).im) + c₂ * (τ₂ * M * (gW π σ K L a₂ b₂).im) +
      c₃ * (τ₃ * M * (gW π σ K L a₃ b₃).im) = 0)
    (h12 : min a₁ (K - a₁) < min a₂ (K - a₂)) (h13 : min a₁ (K - a₁) < min a₃ (K - a₃)) :
    False := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hne : a₁ ≠ K - a₁ := by omega
  apply dev_not_dvd hπ hπa hpp hqp hpq hp hq (L := L) (b := b₁) hne hτ₁ hM
  refine stepU hpZ hc h ?_ ?_
  · exact (pow_dvd_pow _ (by omega)).trans (dev_dvd hp K L a₂ b₂ τ₂ M)
  · exact (pow_dvd_pow _ (by omega)).trans (dev_dvd hp K L a₃ b₃ τ₃ M)

/-- **Step U at `σ`.** The same with `min(bᵢ, L − bᵢ)` and `q ∤ c₁`. -/
theorem stepU_sigma {π σ : GaussianInt} (hσ : Prime σ) (hσa : ¬Associated σ (star σ))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L a₁ b₁ a₂ b₂ a₃ b₃ : ℕ} {τ₁ τ₂ τ₃ M c₁ c₂ c₃ : ℤ} (hτ₁ : τ₁ = 1 ∨ τ₁ = -1)
    (hM : ¬(q : ℤ) ∣ M) (hc : ¬(q : ℤ) ∣ c₁)
    (h : c₁ * (τ₁ * M * (gW π σ K L a₁ b₁).im) + c₂ * (τ₂ * M * (gW π σ K L a₂ b₂).im) +
      c₃ * (τ₃ * M * (gW π σ K L a₃ b₃).im) = 0)
    (h12 : min b₁ (L - b₁) < min b₂ (L - b₂)) (h13 : min b₁ (L - b₁) < min b₃ (L - b₃)) :
    False := by
  rw [gW_swap π σ K L a₁ b₁, gW_swap π σ K L a₂ b₂, gW_swap π σ K L a₃ b₃] at h
  exact stepU_pi hσ hσa hqp hpp (Ne.symm hpq) hq hp hτ₁ hM hc h h12 h13

/-! ### The support (N9 §1.4) -/

/-- `±1` and `−2` are prime to an odd prime. -/
theorem coef_ok {p : ℤ} (hp : Prime p) (hp2 : ¬p ∣ 2) : ¬p ∣ 1 ∧ ¬p ∣ -1 ∧ ¬p ∣ -2 :=
  ⟨hp.not_dvd_one, by rw [dvd_neg]; exact hp.not_dvd_one, by rw [dvd_neg]; exact hp2⟩

/-- Step U with minimum `0`: if `x = 0` is not smaller than both `y` and `z`, one of them is `0`. -/
theorem spread {x y z : ℕ} (h : ¬(x < y ∧ x < z)) (hx : x = 0) : y = 0 ∨ z = 0 := by omega

/-- `min(a, K − a) = 0` with `a ≤ K` means `a = 0` or `a = K`. -/
theorem corner_of_min {a K : ℕ} (ha : a ≤ K) (h : min a (K - a) = 0) : a = 0 ∨ a = K := by
  rcases Nat.le_total a (K - a) with h' | h'
  · rw [Nat.min_eq_left h'] at h
    omega
  · rw [Nat.min_eq_right h'] at h
    omega

/-- `min(a, K − a) ≠ 0` with `a ≤ K` means `0 < a < K`. -/
theorem mid_of_min {a K : ℕ} (ha : a ≤ K) (h : min a (K - a) ≠ 0) : 0 < a ∧ a < K := by
  rcases Nat.le_total a (K - a) with h' | h'
  · rw [Nat.min_eq_left h'] at h
    omega
  · rw [Nat.min_eq_right h'] at h
    omega

/-- A corner deviation (`a ∈ {0, K}`, `b ∈ {0, L}`) is `±M Im gW(K, L)` or `±M Im gW(K, 0)`. -/
theorem corner_val (π σ : GaussianInt) {K L a b : ℕ} (ha : a = 0 ∨ a = K) (hb : b = 0 ∨ b = L)
    {τ : ℤ} (hτ : τ = 1 ∨ τ = -1) (M : ℤ) :
    τ * M * (gW π σ K L a b).im = M * (gW π σ K L K L).im ∨
      τ * M * (gW π σ K L a b).im = -(M * (gW π σ K L K L).im) ∨
      τ * M * (gW π σ K L a b).im = M * (gW π σ K L K 0).im ∨
      τ * M * (gW π σ K L a b).im = -(M * (gW π σ K L K 0).im) := by
  have f1 := im_gW_flip π σ (le_refl K) (le_refl L)
  have f2 := im_gW_flip π σ (le_refl K) (Nat.zero_le L)
  rw [Nat.sub_self, Nat.sub_self] at f1
  rw [Nat.sub_self, Nat.sub_zero] at f2
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> rcases hτ with rfl | rfl
  all_goals first | rw [f1] | rw [f2] | skip
  all_goals first | (left; ring1) | (right; left; ring1) | (right; right; left; ring1) |
    (right; right; right; ring1)

/-- Three values in `{±c₁, ±c₂}` cannot have pairwise distinct absolute values. -/
theorem no_three_vals {y₁ y₂ y₃ c₁ c₂ : ℤ} (h₁ : y₁ = c₁ ∨ y₁ = -c₁ ∨ y₁ = c₂ ∨ y₁ = -c₂)
    (h₂ : y₂ = c₁ ∨ y₂ = -c₁ ∨ y₂ = c₂ ∨ y₂ = -c₂) (h₃ : y₃ = c₁ ∨ y₃ = -c₁ ∨ y₃ = c₂ ∨ y₃ = -c₂)
    (d₁₂ : y₁ ≠ y₂ ∧ y₁ ≠ -y₂) (d₁₃ : y₁ ≠ y₃ ∧ y₁ ≠ -y₃) (d₂₃ : y₂ ≠ y₃ ∧ y₂ ≠ -y₃) :
    False := by
  rcases h₁ with rfl | rfl | rfl | rfl <;> rcases h₂ with rfl | rfl | rfl | rfl <;>
    rcases h₃ with rfl | rfl | rfl | rfl <;> omega

/-- Among four naturals with at most one non-zero, three are zero. -/
theorem three_zero (u : Fin 4 → ℕ) (uz : ∀ i j, i ≠ j → u i = 0 ∨ u j = 0) :
    ∃ i j k : Fin 4, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧ u i = 0 ∧ u j = 0 ∧ u k = 0 := by
  by_cases h0 : u 0 = 0
  · by_cases h1 : u 1 = 0
    · rcases uz 2 3 (by decide) with h2 | h3
      · exact ⟨0, 1, 2, by decide, by decide, by decide, h0, h1, h2⟩
      · exact ⟨0, 1, 3, by decide, by decide, by decide, h0, h1, h3⟩
    · exact ⟨0, 2, 3, by decide, by decide, by decide, h0,
        (uz 1 2 (by decide)).resolve_left h1, (uz 1 3 (by decide)).resolve_left h1⟩
  · exact ⟨1, 2, 3, by decide, by decide, by decide, (uz 0 1 (by decide)).resolve_left h0,
      (uz 0 2 (by decide)).resolve_left h0, (uz 0 3 (by decide)).resolve_left h0⟩

/-- Three indices other than a given one. -/
theorem three_others (j : Fin 4) :
    ∃ i₁ i₂ i₃ : Fin 4, i₁ ≠ i₂ ∧ i₁ ≠ i₃ ∧ i₂ ≠ i₃ ∧ i₁ ≠ j ∧ i₂ ≠ j ∧ i₃ ≠ j := by
  fin_cases j
  · exact ⟨1, 2, 3, by decide, by decide, by decide, by decide, by decide, by decide⟩
  · exact ⟨0, 2, 3, by decide, by decide, by decide, by decide, by decide, by decide⟩
  · exact ⟨0, 1, 3, by decide, by decide, by decide, by decide, by decide, by decide⟩
  · exact ⟨0, 1, 2, by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- **The support (N9 §1.4).** Four deviations `y₀ = a`, `y₁ = b`, `y₂ = a + b`, `y₃ = a − b` of
the form `yᵢ = τᵢ M Im gW(aᵢ, bᵢ)` (common `K`, `L`, `M`, `p, q ∤ M`), with pairwise distinct
absolute values, and such that neither `p²` nor `q²` divides both `y₀` and `y₁`. Then exactly two
of them are corners (`aᵢ ∈ {0, K}`, `bᵢ ∈ {0, L}`), one (`S1`, index `j₁`) has `aᵢ ∈ {0, K}` and
`0 < bᵢ < L`, and one (`S2`, index `j₂`) has `0 < aᵢ < K` and `bᵢ ∈ {0, L}`. -/
theorem support {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L : ℕ} {M : ℤ} (hM : ¬(p : ℤ) ∣ M)
    (hMq : ¬(q : ℤ) ∣ M) (a b : Fin 4 → ℕ) (τ y : Fin 4 → ℤ) (hτ : ∀ i, τ i = 1 ∨ τ i = -1)
    (ha : ∀ i, a i ≤ K) (hb : ∀ i, b i ≤ L)
    (hy : ∀ i, y i = τ i * M * (gW π σ K L (a i) (b i)).im)
    (h2 : y 2 = y 0 + y 1) (h3 : y 3 = y 0 - y 1)
    (hdist : ∀ i j, i ≠ j → y i ≠ y j ∧ y i ≠ -y j)
    (hrp : ¬((p : ℤ) ^ 2 ∣ y 0 ∧ (p : ℤ) ^ 2 ∣ y 1))
    (hrq : ¬((q : ℤ) ^ 2 ∣ y 0 ∧ (q : ℤ) ^ 2 ∣ y 1)) :
    ∃ j₁ j₂ : Fin 4, j₁ ≠ j₂ ∧ (a j₁ = 0 ∨ a j₁ = K) ∧ 0 < b j₁ ∧ b j₁ < L ∧
      0 < a j₂ ∧ a j₂ < K ∧ (b j₂ = 0 ∨ b j₂ = L) ∧
      ∀ i, i ≠ j₁ → i ≠ j₂ → (a i = 0 ∨ a i = K) ∧ (b i = 0 ∨ b i = L) := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hqZ : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hqp
  have p2 := not_dvd_two_of_split hπ hπa hpp hp
  have q2 := not_dvd_two_of_split hσ hσa hqp hq
  obtain ⟨p1, pm1, pm2⟩ := coef_ok hpZ p2
  obtain ⟨q1, qm1, qm2⟩ := coef_ok hqZ q2
  obtain ⟨t, ht⟩ : ∃ t : Fin 4 → ℕ, ∀ i, t i = min (a i) (K - a i) := ⟨_, fun _ => rfl⟩
  obtain ⟨u, hu⟩ : ∃ u : Fin 4 → ℕ, ∀ i, u i = min (b i) (L - b i) := ⟨_, fun _ => rfl⟩
  have SU : ∀ i j k : Fin 4, ∀ c₁ c₂ c₃ : ℤ, ¬(p : ℤ) ∣ c₁ →
      c₁ * y i + c₂ * y j + c₃ * y k = 0 → ¬(t i < t j ∧ t i < t k) := by
    intro i j k c₁ c₂ c₃ hc h ⟨h12, h13⟩
    rw [hy i, hy j, hy k] at h
    simp only [ht] at h12 h13
    exact stepU_pi hπ hπa hpp hqp hpq hp hq (hτ i) hM hc h h12 h13
  have SV : ∀ i j k : Fin 4, ∀ c₁ c₂ c₃ : ℤ, ¬(q : ℤ) ∣ c₁ →
      c₁ * y i + c₂ * y j + c₃ * y k = 0 → ¬(u i < u j ∧ u i < u k) := by
    intro i j k c₁ c₂ c₃ hc h ⟨h12, h13⟩
    rw [hy i, hy j, hy k] at h
    simp only [hu] at h12 h13
    exact stepU_sigma hσ hσa hpp hqp hpq hp hq (hτ i) hMq hc h h12 h13
  -- some deviation has `a ∈ {0, K}`: otherwise `p²` divides every deviation
  have hz : t 0 = 0 ∨ t 1 = 0 := by
    by_contra hc
    push Not at hc
    apply hrp
    constructor
    · rw [hy 0]
      exact (pow_dvd_pow (p : ℤ) (show 2 ≤ 2 * min (a 0) (K - a 0) by rw [← ht]; omega)).trans
        (dev_dvd hp K L (a 0) (b 0) (τ 0) M)
    · rw [hy 1]
      exact (pow_dvd_pow (p : ℤ) (show 2 ≤ 2 * min (a 1) (K - a 1) by rw [← ht]; omega)).trans
        (dev_dvd hp K L (a 1) (b 1) (τ 1) M)
  have hz' : u 0 = 0 ∨ u 1 = 0 := by
    by_contra hc
    push Not at hc
    apply hrq
    constructor
    · rw [hy 0]
      exact (pow_dvd_pow (q : ℤ) (show 2 ≤ 2 * min (b 0) (L - b 0) by rw [← hu]; omega)).trans
        (dev_dvd_sigma hq K L (a 0) (b 0) (τ 0) M)
    · rw [hy 1]
      exact (pow_dvd_pow (q : ℤ) (show 2 ≤ 2 * min (b 1) (L - b 1) by rw [← hu]; omega)).trans
        (dev_dvd_sigma hq K L (a 1) (b 1) (τ 1) M)
  -- Step U on the triples (coefficients `±1`, `−2`)
  have f012 := SU 0 1 2 (-1) (-1) 1 pm1 (by linarith)
  have f013 := SU 0 1 3 (-1) 1 1 pm1 (by linarith)
  have f023 := SU 0 2 3 (-2) 1 1 pm2 (by linarith)
  have f102 := SU 1 0 2 (-1) (-1) 1 pm1 (by linarith)
  have f103 := SU 1 0 3 1 (-1) 1 p1 (by linarith)
  have f123 := SU 1 2 3 (-2) 1 (-1) pm2 (by linarith)
  have g012 := SV 0 1 2 (-1) (-1) 1 qm1 (by linarith)
  have g013 := SV 0 1 3 (-1) 1 1 qm1 (by linarith)
  have g023 := SV 0 2 3 (-2) 1 1 qm2 (by linarith)
  have g102 := SV 1 0 2 (-1) (-1) 1 qm1 (by linarith)
  have g103 := SV 1 0 3 1 (-1) 1 q1 (by linarith)
  have g123 := SV 1 2 3 (-2) 1 (-1) qm2 (by linarith)
  have tz01 : t 0 = 0 ∨ t 1 = 0 := hz
  have tz02 : t 0 = 0 ∨ t 2 = 0 := hz.elim Or.inl (spread f102)
  have tz03 : t 0 = 0 ∨ t 3 = 0 := hz.elim Or.inl (spread f103)
  have tz12 : t 1 = 0 ∨ t 2 = 0 := hz.elim (spread f012) Or.inl
  have tz13 : t 1 = 0 ∨ t 3 = 0 := hz.elim (spread f013) Or.inl
  have tz23 : t 2 = 0 ∨ t 3 = 0 := hz.elim (spread f023) (spread f123)
  have uz01 : u 0 = 0 ∨ u 1 = 0 := hz'
  have uz02 : u 0 = 0 ∨ u 2 = 0 := hz'.elim Or.inl (spread g102)
  have uz03 : u 0 = 0 ∨ u 3 = 0 := hz'.elim Or.inl (spread g103)
  have uz12 : u 1 = 0 ∨ u 2 = 0 := hz'.elim (spread g012) Or.inl
  have uz13 : u 1 = 0 ∨ u 3 = 0 := hz'.elim (spread g013) Or.inl
  have uz23 : u 2 = 0 ∨ u 3 = 0 := hz'.elim (spread g023) (spread g123)
  have tz : ∀ i j : Fin 4, i ≠ j → t i = 0 ∨ t j = 0 := by
    intro i j hij
    fin_cases i <;> fin_cases j <;>
      first | exact absurd rfl hij | assumption | exact Or.symm (by assumption)
  have uz : ∀ i j : Fin 4, i ≠ j → u i = 0 ∨ u j = 0 := by
    intro i j hij
    fin_cases i <;> fin_cases j <;>
      first | exact absurd rfl hij | assumption | exact Or.symm (by assumption)
  -- at most two corners (two corners in one class have equal `|y|`)
  have cv : ∀ i, t i = 0 → u i = 0 →
      (y i = M * (gW π σ K L K L).im ∨ y i = -(M * (gW π σ K L K L).im) ∨
        y i = M * (gW π σ K L K 0).im ∨ y i = -(M * (gW π σ K L K 0).im)) := by
    intro i h1 h2
    rw [hy i]
    exact corner_val π σ (corner_of_min (ha i) (by rw [← ht i]; exact h1))
      (corner_of_min (hb i) (by rw [← hu i]; exact h2)) (hτ i) M
  have nc : ∀ i j k : Fin 4, i ≠ j → i ≠ k → j ≠ k → t i = 0 → u i = 0 → t j = 0 → u j = 0 →
      t k = 0 → u k = 0 → False := by
    intro i j k hij hik hjk a1 a2 a3 a4 a5 a6
    exact no_three_vals (cv i a1 a2) (cv j a3 a4) (cv k a5 a6) (hdist i j hij) (hdist i k hik)
      (hdist j k hjk)
  have hnt : ¬∀ i, t i = 0 := by
    intro hall
    obtain ⟨i, j, k, hij, hik, hjk, hi, hj, hk⟩ := three_zero u uz
    exact nc i j k hij hik hjk (hall i) hi (hall j) hj (hall k) hk
  have hnu : ¬∀ i, u i = 0 := by
    intro hall
    obtain ⟨i, j, k, hij, hik, hjk, hi, hj, hk⟩ := three_zero t tz
    exact nc i j k hij hik hjk hi (hall i) hj (hall j) hk (hall k)
  push Not at hnt hnu
  obtain ⟨j₂, hj₂⟩ := hnt
  obtain ⟨j₁, hj₁⟩ := hnu
  have hne : j₁ ≠ j₂ := by
    rintro rfl
    obtain ⟨i₁, i₂, i₃, h12, h13, h23, h1, h2', h3'⟩ := three_others j₁
    exact nc i₁ i₂ i₃ h12 h13 h23 ((tz i₁ j₁ h1).resolve_right hj₂)
      ((uz i₁ j₁ h1).resolve_right hj₁) ((tz i₂ j₁ h2').resolve_right hj₂)
      ((uz i₂ j₁ h2').resolve_right hj₁) ((tz i₃ j₁ h3').resolve_right hj₂)
      ((uz i₃ j₁ h3').resolve_right hj₁)
  have m1 := mid_of_min (hb j₁) (by rw [← hu j₁]; exact hj₁)
  have m2 := mid_of_min (ha j₂) (by rw [← ht j₂]; exact hj₂)
  refine ⟨j₁, j₂, hne, corner_of_min (ha j₁) ?_, m1.1, m1.2, m2.1, m2.2,
    corner_of_min (hb j₂) ?_, ?_⟩
  · rw [← ht j₁]
    exact (tz j₁ j₂ hne).resolve_right hj₂
  · rw [← hu j₂]
    exact (uz j₂ j₁ (Ne.symm hne)).resolve_right hj₁
  · intro i h1 h2'
    exact ⟨corner_of_min (ha i) (by rw [← ht i]; exact (tz i j₂ h2').resolve_right hj₂),
      corner_of_min (hb i) (by rw [← hu i]; exact (uz i j₁ h1).resolve_right hj₁)⟩

end MagicSquareOfSquares.NineTwoPrimes

#print axioms MagicSquareOfSquares.NineTwoPrimes.line_form
#print axioms MagicSquareOfSquares.NineTwoPrimes.stepU_pi
#print axioms MagicSquareOfSquares.NineTwoPrimes.stepU_sigma
#print axioms MagicSquareOfSquares.NineTwoPrimes.support
