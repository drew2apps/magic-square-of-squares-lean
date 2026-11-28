import MagicSquareOfSquares.Brunori
import MagicSquareOfSquares.GaussValuation

/-!
# Three lines through a square centre need two primes `≡ 1 (mod 4)` in the centre root

This file kernel-checks Lemma R1 of review z22 (`reviews/review_z22.md` §5), which round 8 of the
research session re-derives as the prime-power case of its Theorem S1
(`experiments/research-pairing/sunit_r1/SUNIT_R1.md`; not the Theorem S1 of `SELMER_SQUARE.md`).

**What is proved.** Let `c`, `a`, `b` be integers with `a`, `b`, `a + b` non-zero, and suppose
`c² ± a`, `c² ± b`, `c² ± (a + b)` are all squares (a seven-square configuration). Then `c` has two
distinct prime factors `≡ 1 (mod 4)` (`no_three_lines_of_le_one_split`). Consequences:

* `brunori_of_le_one_split`: Brunori's inequality `a₁b₁ + a₂b₂ ≠ a₃b₃` (formal-conjectures issue
  #8274, `BrunoriStatement` in `Brunori.lean`) holds for every common hypotenuse `c` with at most
  one prime factor `≡ 1 (mod 4)` (the three triangles may coincide).
* `centre_of_isMSS`, `centre_of_magic_square`, `centre_not_prime_pow`: in a 3×3 magic square of
  nine distinct squares (the repository's `IsMSS` with distinct entries, or the formal-conjectures
  formulation `OpenStatement` is about), the root `e` of the centre `e²` has two distinct prime
  factors `≡ 1 (mod 4)`; in particular `e ≠ 1` and `e` is not a prime power.

**This proves nothing open.** It is a necessary condition on a hypothetical magic square of
squares (or seven-square configuration); it does not decide whether one exists, and it says nothing
about centres with two or more prime factors `≡ 1 (mod 4)`. Brunori's statement in general stays
open as far as this repository is concerned.

## The argument (z22's valuation route, over `ℤ[i]`)

* `gauss_of_line`: a line `c² ∓ d` of squares gives `z ∈ ℤ[i]` with `z z̄ = c²` and `Im(z²) = d`
  (`full_line_legs`: `d = 2uv`, `u² + v² = c²`, `z = u + vi`).
* `decomp`: fix a split prime `p = π π̄` (`π` a Gaussian prime not associated to `π̄`). If every split
  Gaussian prime factor of `z ≠ 0` is associated to `π` or `π̄`, then
  `z = unit · N · π^a · π̄^b · (1 + i)^s` with `N ∈ ℤ` prime to `p` (induction over prime factors,
  `prime_cases` of `GaussValuation.lean`).
* `sq_form`: with `z z̄ = c²`, comparing norms gives `c² = p^(a+b) · N² 2^s`, so `s` is even
  (2-adic valuation), and `z² = σ M π^(2a) π̄^(2b)` with `σ = ±1`, `M = N² 2^s`, `p ∤ M`.
* `im_form`, `im_sq_form`: `Im(π^(2a) π̄^(2b)) = ±p^n Im(π^(2(a+b−n)))` with `n = 2 min(a, b)`, so
  `Im(z²) = ±p^n · M · Im(π^(2(e−n)))`, `e = a + b`; and `p ∤ Im(π^m)` for `m ≥ 1`
  (`not_dvd_im`: otherwise `π̄ ∣ π^m − π̄^m`, so `π̄ ∣ π`).
* For the three lines, `c² = p^e M` fixes `e` and `M` (`pow_mul_inj`), so each deviation is
  `±p^n g(n)` with `p ∤ g(n)` and `g` depending only on `n`; `three_terms` shows that
  `±p^{n₁} g(n₁) ± p^{n₂} g(n₂) = ±p^{n₃} g(n₃)` is impossible for an odd prime `p`.
* If `c` has no prime factor `≡ 1 (mod 4)` at all, the same argument runs with `π = 2 + i`
  (`split_five`), whose hypothesis is then vacuous.

The hypothesis "`c` has at most one prime factor `≡ 1 (mod 4)`" is used in the form
`∀ p q, p, q prime, p ≡ q ≡ 1 (mod 4), p ∣ c, q ∣ c → p = q`.

Written by an AI model (Claude); not read by a person.
-/

namespace MagicSquareOfSquares.FewSplitPrimes

open MagicSquareOfSquares.GaussValuation

/-! ### Rational integers -/

/-- If `p^m x = p^n y` with `p` prime dividing neither `x` nor `y`, then `m = n` and `x = y`. -/
theorem pow_mul_inj {p : ℤ} (hp : Prime p) {m n : ℕ} {x y : ℤ} (hx : ¬p ∣ x) (hy : ¬p ∣ y)
    (h : p ^ m * x = p ^ n * y) : m = n ∧ x = y := by
  have hp0 : p ≠ 0 := hp.ne_zero
  rcases lt_trichotomy m n with hmn | hmn | hmn
  · exfalso
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt hmn
    have h' : p ^ m * x = p ^ m * (p ^ (k + 1) * y) := by rw [h]; ring
    have hx' := mul_left_cancel₀ (pow_ne_zero m hp0) h'
    exact hx ⟨p ^ k * y, by rw [hx']; ring⟩
  · subst hmn
    exact ⟨rfl, mul_left_cancel₀ (pow_ne_zero m hp0) h⟩
  · exfalso
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt hmn
    have h' : p ^ n * y = p ^ n * (p ^ (k + 1) * x) := by rw [← h]; ring
    have hy' := mul_left_cancel₀ (pow_ne_zero n hp0) h'
    exact hy ⟨p ^ k * x, by rw [hy']; ring⟩

/-- `±x` is divisible by `p` only if `x` is. -/
theorem not_dvd_unit_mul {p τ x : ℤ} (hτ : τ = 1 ∨ τ = -1) (hx : ¬p ∣ x) : ¬p ∣ τ * x := by
  rcases hτ with rfl | rfl
  · rwa [one_mul]
  · rwa [neg_one_mul, dvd_neg]

/-- `three_terms` when `t₁ < t₂`. -/
theorem three_terms_lt {p : ℤ} (hp : Prime p) (hp2 : ¬p ∣ 2) {t₁ t₂ t₃ : ℕ}
    {g₁ g₂ g₃ τ₁ τ₂ τ₃ : ℤ} (hτ₁ : τ₁ = 1 ∨ τ₁ = -1) (hτ₂ : τ₂ = 1 ∨ τ₂ = -1)
    (hτ₃ : τ₃ = 1 ∨ τ₃ = -1) (hg₁ : ¬p ∣ g₁) (hg₂ : ¬p ∣ g₂) (hg₃ : ¬p ∣ g₃)
    (h13 : t₁ = t₃ → g₁ = g₃) (hlt : t₁ < t₂)
    (h : τ₁ * p ^ t₁ * g₁ + τ₂ * p ^ t₂ * g₂ = τ₃ * p ^ t₃ * g₃) : False := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt hlt
  have hpk : p ∣ p ^ (k + 1) := dvd_pow_self p (Nat.succ_ne_zero k)
  have hy : ¬p ∣ τ₁ * g₁ + p ^ (k + 1) * (τ₂ * g₂) := by
    intro hd
    apply not_dvd_unit_mul hτ₁ hg₁
    have e : τ₁ * g₁ = τ₁ * g₁ + p ^ (k + 1) * (τ₂ * g₂) - p ^ (k + 1) * (τ₂ * g₂) := by ring
    rw [e]
    exact dvd_sub hd (dvd_mul_of_dvd_left hpk _)
  have E : p ^ t₁ * (τ₁ * g₁ + p ^ (k + 1) * (τ₂ * g₂)) = p ^ t₃ * (τ₃ * g₃) := by
    linear_combination h
  obtain ⟨h1, h2⟩ := pow_mul_inj hp hy (not_dvd_unit_mul hτ₃ hg₃) E
  rw [← h13 h1] at h2
  have h0 : p ^ (k + 1) * (τ₂ * g₂) = (τ₃ - τ₁) * g₁ := by linear_combination h2
  have zero_case : p ^ (k + 1) * (τ₂ * g₂) = 0 → False := by
    intro hz
    have h' : τ₂ * g₂ = 0 := (mul_eq_zero.mp hz).resolve_left (pow_ne_zero _ hp.ne_zero)
    apply not_dvd_unit_mul hτ₂ hg₂
    rw [h']
    exact dvd_zero p
  have two_case : p ∣ 2 * g₁ → False := fun hd => (hp.dvd_or_dvd hd).elim hp2 hg₁
  have hd0 : p ∣ (τ₃ - τ₁) * g₁ := by
    rw [← h0]
    exact dvd_mul_of_dvd_left hpk _
  rcases hτ₁ with rfl | rfl <;> rcases hτ₃ with rfl | rfl
  · exact zero_case (by rw [h0]; ring)
  · apply two_case
    rw [show (2 : ℤ) * g₁ = -((-1 - 1) * g₁) by ring]
    exact dvd_neg.mpr hd0
  · apply two_case
    rw [show (2 : ℤ) * g₁ = (1 - -1) * g₁ by ring]
    exact hd0
  · exact zero_case (by rw [h0]; ring)

/-- `three_terms` when `t₁ = t₂`. -/
theorem three_terms_eq {p : ℤ} (hp : Prime p) (hp2 : ¬p ∣ 2) {t t₃ : ℕ}
    {g₁ g₂ g₃ τ₁ τ₂ τ₃ : ℤ} (hτ₁ : τ₁ = 1 ∨ τ₁ = -1) (hτ₂ : τ₂ = 1 ∨ τ₂ = -1)
    (hτ₃ : τ₃ = 1 ∨ τ₃ = -1) (hg₁ : ¬p ∣ g₁) (hg₃ : ¬p ∣ g₃) (h12 : g₁ = g₂)
    (h13 : t = t₃ → g₁ = g₃)
    (h : τ₁ * p ^ t * g₁ + τ₂ * p ^ t * g₂ = τ₃ * p ^ t₃ * g₃) : False := by
  rw [← h12] at h
  have hg₃' := not_dvd_unit_mul hτ₃ hg₃
  have hne3 : τ₃ * g₃ ≠ 0 := fun h0 => hg₃' (by rw [h0]; exact dvd_zero p)
  have hpt : p ^ t₃ * (τ₃ * g₃) ≠ 0 := mul_ne_zero (pow_ne_zero t₃ hp.ne_zero) hne3
  have h2 : ¬p ∣ 2 * g₁ := fun hd => (hp.dvd_or_dvd hd).elim hp2 hg₁
  have h2' : ¬p ∣ -(2 * g₁) := by rwa [dvd_neg]
  have g0 : g₁ = 0 → False := fun h0 => hg₁ (by rw [h0]; exact dvd_zero p)
  rcases hτ₁ with rfl | rfl <;> rcases hτ₂ with rfl | rfl
  · have E : p ^ t * (2 * g₁) = p ^ t₃ * (τ₃ * g₃) := by linear_combination h
    obtain ⟨h1, hx⟩ := pow_mul_inj hp h2 hg₃' E
    rw [← h13 h1] at hx
    apply g0
    rcases hτ₃ with rfl | rfl <;> linarith
  · exact hpt (by linear_combination -h)
  · exact hpt (by linear_combination -h)
  · have E : p ^ t * (-(2 * g₁)) = p ^ t₃ * (τ₃ * g₃) := by linear_combination h
    obtain ⟨h1, hx⟩ := pow_mul_inj hp h2' hg₃' E
    rw [← h13 h1] at hx
    apply g0
    rcases hτ₃ with rfl | rfl <;> linarith

/-- **The valuation step.** For a prime `p` not dividing `2`, signs `τᵢ = ±1` and integers `gᵢ`
prime to `p` with `gᵢ = gⱼ` whenever `tᵢ = tⱼ`:
`τ₁ p^{t₁} g₁ + τ₂ p^{t₂} g₂ ≠ τ₃ p^{t₃} g₃`. -/
theorem three_terms {p : ℤ} (hp : Prime p) (hp2 : ¬p ∣ 2) {t₁ t₂ t₃ : ℕ}
    {g₁ g₂ g₃ τ₁ τ₂ τ₃ : ℤ} (hτ₁ : τ₁ = 1 ∨ τ₁ = -1) (hτ₂ : τ₂ = 1 ∨ τ₂ = -1)
    (hτ₃ : τ₃ = 1 ∨ τ₃ = -1) (hg₁ : ¬p ∣ g₁) (hg₂ : ¬p ∣ g₂) (hg₃ : ¬p ∣ g₃)
    (h12 : t₁ = t₂ → g₁ = g₂) (h13 : t₁ = t₃ → g₁ = g₃) (h23 : t₂ = t₃ → g₂ = g₃)
    (h : τ₁ * p ^ t₁ * g₁ + τ₂ * p ^ t₂ * g₂ = τ₃ * p ^ t₃ * g₃) : False := by
  rcases lt_trichotomy t₁ t₂ with hlt | heq | hgt
  · exact three_terms_lt hp hp2 hτ₁ hτ₂ hτ₃ hg₁ hg₂ hg₃ h13 hlt h
  · exact three_terms_eq hp hp2 hτ₁ hτ₂ hτ₃ hg₁ hg₃ (h12 heq) h13
      (by rw [← heq] at h; exact h)
  · exact three_terms_lt hp hp2 hτ₂ hτ₁ hτ₃ hg₂ hg₁ hg₃ h23 hgt (by linear_combination h)

/-- If `2^s X² O = Y²` with `X ≠ 0` and `O` odd, then `s` is even. -/
theorem even_of_eq_sq {s X O Y : ℕ} (hX : X ≠ 0) (hO : ¬2 ∣ O) (h : 2 ^ s * X ^ 2 * O = Y ^ 2) :
    Even s := by
  have hO0 : O ≠ 0 := by
    rintro rfl
    exact hO (dvd_zero 2)
  have h' := congrArg (padicValNat 2) h
  rw [padicValNat.mul (mul_ne_zero (pow_ne_zero _ two_ne_zero) (pow_ne_zero _ hX)) hO0,
    padicValNat.mul (pow_ne_zero _ two_ne_zero) (pow_ne_zero _ hX), padicValNat.prime_pow,
    padicValNat.pow, padicValNat.pow, padicValNat.eq_zero_of_not_dvd hO] at h'
  exact ⟨padicValNat 2 Y - padicValNat 2 X, by omega⟩

/-! ### Gaussian integers -/

theorem im_intCast_mul (n : ℤ) (w : GaussianInt) : ((n : GaussianInt) * w).im = n * w.im := by
  rw [Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
  ring

theorem unit_mul_star {u : GaussianInt} (hu : IsUnit u) : u * star u = 1 := by
  rw [← Zsqrtd.norm_eq_mul_conj, (Zsqrtd.norm_eq_one_iff' (by norm_num) u).mpr hu, Int.cast_one]

theorem onePlusI_mul_star : onePlusI * star onePlusI = 2 := by decide

/-- A line `c² ∓ d` of squares gives `z ∈ ℤ[i]` with `z z̄ = c²` and `Im(z²) = d`. -/
theorem gauss_of_line {c d P Q : ℤ} (h1 : c ^ 2 - d = P ^ 2) (h2 : c ^ 2 + d = Q ^ 2) :
    ∃ z : GaussianInt, z * star z = ((c ^ 2 : ℤ) : GaussianInt) ∧ (z ^ 2).im = d := by
  obtain ⟨u, v, -, -, huv, hd⟩ := full_line_legs c d P Q h1 h2
  refine ⟨⟨u, v⟩, ?_, ?_⟩
  · apply Zsqrtd.ext
    · simp only [Zsqrtd.re_mul, Zsqrtd.re_star, Zsqrtd.im_star, Zsqrtd.re_intCast]
      linear_combination huv
    · simp only [Zsqrtd.im_mul, Zsqrtd.re_star, Zsqrtd.im_star, Zsqrtd.im_intCast]
      ring
  · rw [sq]
    simp only [Zsqrtd.im_mul]
    linear_combination -hd

/-- For a split prime `p = π π̄`, `p ∤ 2` in `ℤ`. -/
theorem not_dvd_two_of_split {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p : ℕ} (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) : ¬(p : ℤ) ∣ 2 := by
  intro h
  have h' : p ∣ 2 := by exact_mod_cast h
  have hp2 : p = 2 := (Nat.prime_dvd_prime_iff_eq hpp Nat.prime_two).mp h'
  subst hp2
  exact split_not_dvd_two hπ hna ⟨star π, by rw [← hp]; norm_num⟩

/-- For a split prime `p = π π̄` and `m ≥ 1`: `p ∤ Im(π^m)`. -/
theorem not_dvd_im {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π * star π) {m : ℕ} (hm : m ≠ 0) :
    ¬(p : ℤ) ∣ (π ^ m).im := by
  rintro ⟨k, hk⟩
  have e : π ^ m - star (π ^ m) = ((p : ℤ) : GaussianInt) * ⟨0, 2 * k⟩ := by
    apply Zsqrtd.ext
    · simp only [Zsqrtd.re_sub, Zsqrtd.re_star, Zsqrtd.re_mul, Zsqrtd.re_intCast,
        Zsqrtd.im_intCast]
      ring
    · simp only [Zsqrtd.im_sub, Zsqrtd.im_star, Zsqrtd.im_mul, Zsqrtd.re_intCast,
        Zsqrtd.im_intCast]
      rw [hk]
      ring
  have h1 : star π ∣ π ^ m - star (π ^ m) := by
    rw [e, hp]
    exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  have h2 : star π ∣ star (π ^ m) := by
    rw [star_pow]
    exact dvd_pow_self _ hm
  have h3 : star π ∣ π ^ m := by
    have := dvd_add h1 h2
    rwa [sub_add_cancel] at this
  have h4 : star π ∣ π := (prime_star hπ).dvd_of_dvd_pow h3
  exact hna ((prime_star hπ).associated_of_dvd hπ h4).symm

/-- **Decomposition.** Let `p = π π̄` be a split prime. A non-zero Gaussian integer `z` all of whose
split prime factors are associated to `π` or `π̄` is `u · N · π^a · π̄^b · (1 + i)^s` with `u` a
unit and `N` a rational integer prime to `p`. -/
theorem decomp {π : GaussianInt} (hπ : Prime π) {p : ℕ} (hpp : p.Prime)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (z : GaussianInt) :
    z ≠ 0 → (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π)) →
    ∃ (u : GaussianInt) (N : ℤ) (a b s : ℕ), IsUnit u ∧ ¬(p : ℤ) ∣ N ∧
      z = u * (N : GaussianInt) * π ^ a * star π ^ b * onePlusI ^ s := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  induction z using UniqueFactorizationMonoid.induction_on_prime with
  | h₁ => intro h; exact absurd rfl h
  | h₂ x hx =>
    intro _ _
    exact ⟨x, 1, 0, 0, 0, hx, hpZ.not_dvd_one, by simp⟩
  | h₃ x ϖ hx0 hϖ ih =>
    intro _ H
    have H' : ∀ ϖ' : GaussianInt, Prime ϖ' → ϖ' ∣ x → ¬Associated ϖ' (star ϖ') →
        Associated ϖ' π ∨ Associated ϖ' (star π) :=
      fun ϖ' h1 h2 h3 => H ϖ' h1 (dvd_mul_of_dvd_right h2 ϖ) h3
    obtain ⟨u, N, a, b, s, hu, hN, rfl⟩ := ih hx0 H'
    rcases prime_cases hϖ with h1 | ⟨q, hq, hq3, h1⟩ | ⟨p', -, -, hna'⟩
    · obtain ⟨w, hw⟩ := h1.symm
      refine ⟨(w : GaussianInt) * u, N, a, b, s + 1, w.isUnit.mul hu, hN, ?_⟩
      rw [← hw]
      ring
    · obtain ⟨w, hw⟩ := h1.symm
      refine ⟨(w : GaussianInt) * u, (q : ℤ) * N, a, b, s, w.isUnit.mul hu, ?_, ?_⟩
      · intro hd
        rcases hpZ.dvd_or_dvd hd with h | h
        · have h' : p ∣ q := by exact_mod_cast h
          have hpq : p = q := (Nat.prime_dvd_prime_iff_eq hpp hq).mp h'
          rw [← hpq] at hq3
          have : Fact p.Prime := ⟨hpp⟩
          have hP := prime_of_mod_four_eq_three p hq3
          rw [hp] at hP
          rcases hP.irreducible.isUnit_or_isUnit rfl with h2 | h2
          · exact hπ.not_isUnit h2
          · exact (prime_star hπ).not_isUnit h2
        · exact hN h
      · rw [← hw]
        push_cast
        ring
    · rcases H ϖ hϖ (dvd_mul_right ϖ _) hna' with h2 | h2
      · obtain ⟨w, hw⟩ := h2.symm
        refine ⟨(w : GaussianInt) * u, N, a + 1, b, s, w.isUnit.mul hu, hN, ?_⟩
        rw [← hw]
        ring
      · obtain ⟨w, hw⟩ := h2.symm
        refine ⟨(w : GaussianInt) * u, N, a, b + 1, s, w.isUnit.mul hu, hN, ?_⟩
        rw [← hw]
        ring

/-- **The square of `z`.** With `p = π π̄` split, `z z̄ = c²` (`c ≠ 0`) and every split prime
factor of `z` associated to `π` or `π̄`: `z² = σ M π^(2a) π̄^(2b)` with `σ = ±1`, `M ∈ ℤ` prime to
`p`, and `c² = p^(a+b) M`. -/
theorem sq_form {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) {c : ℤ} (hc : c ≠ 0)
    {z : GaussianInt} (hz : z * star z = ((c ^ 2 : ℤ) : GaussianInt))
    (H : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π)) :
    ∃ (σ M : ℤ) (a b : ℕ), (σ = 1 ∨ σ = -1) ∧ ¬(p : ℤ) ∣ M ∧ c ^ 2 = (p : ℤ) ^ (a + b) * M ∧
      z ^ 2 = (σ : GaussianInt) * (M : GaussianInt) * π ^ (2 * a) * star π ^ (2 * b) := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp2 : ¬(p : ℤ) ∣ 2 := not_dvd_two_of_split hπ hna hpp hp
  have hz0 : z ≠ 0 := by
    rintro rfl
    rw [zero_mul] at hz
    exact hc (pow_eq_zero_iff two_ne_zero |>.mp (Int.cast_eq_zero.mp hz.symm))
  obtain ⟨u, N, a, b, s, hu, hN, hzd⟩ := decomp hπ hpp hp z hz0 H
  have hzz : z * star z = (u * star u) * (N : GaussianInt) ^ 2 * (π * star π) ^ (a + b) *
      (onePlusI * star onePlusI) ^ s := by
    rw [hzd]
    simp only [star_mul', star_pow, star_intCast, star_star]
    ring
  rw [unit_mul_star hu, ← hp, onePlusI_mul_star, hz] at hzz
  have hc2 : c ^ 2 = (p : ℤ) ^ (a + b) * (N ^ 2 * 2 ^ s) := by
    have h : ((c ^ 2 : ℤ) : GaussianInt) =
        (((p : ℤ) ^ (a + b) * (N ^ 2 * 2 ^ s) : ℤ) : GaussianInt) := by
      rw [hzz]
      push_cast
      ring
    exact Int.cast_injective h
  have hN0 : N ≠ 0 := by
    rintro rfl
    exact hN (dvd_zero _)
  have hs : Even s := by
    apply even_of_eq_sq (X := N.natAbs) (O := p ^ (a + b)) (Y := c.natAbs)
    · exact Int.natAbs_ne_zero.mpr hN0
    · intro h2
      have h2p : 2 = p := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hpp).mp
        (Nat.prime_two.dvd_of_dvd_pow h2)
      apply hp2
      rw [← h2p]
      norm_num
    · zify
      simp only [sq_abs]
      linear_combination -hc2
  obtain ⟨r, hr⟩ := hs
  have h2gi : onePlusI ^ 2 = 2 * gi := by decide
  have hgi : gi ^ 2 = -1 := by rw [sq, gi_mul_gi]
  have hz2 : z ^ 2 = u ^ 2 * (gi ^ 2) ^ r * ((N ^ 2 * 2 ^ s : ℤ) : GaussianInt) * π ^ (2 * a) *
      star π ^ (2 * b) := by
    have e1 : z ^ 2 = u ^ 2 * (N : GaussianInt) ^ 2 * (onePlusI ^ 2) ^ s * π ^ (2 * a) *
        star π ^ (2 * b) := by
      rw [hzd]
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
  rcases sq_of_isUnit hu with hu2 | hu2
  · refine ⟨(-1) ^ r, N ^ 2 * 2 ^ s, a, b, neg_one_pow_eq_or ℤ r, hM, hc2, ?_⟩
    rw [hz2, hu2]
    push_cast
    ring
  · refine ⟨-(-1) ^ r, N ^ 2 * 2 ^ s, a, b, ?_, hM, hc2, ?_⟩
    · rcases neg_one_pow_eq_or ℤ r with h | h <;> rw [h] <;> norm_num
    · rw [hz2, hu2]
      push_cast
      ring

/-- `Im(π^(2a) π̄^(2b)) = ±p^n Im(π^(2(a+b−n)))` with `n = 2 min(a, b) ≤ a + b`. -/
theorem im_form {π : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (a b : ℕ) :
    ∃ (τ : ℤ) (n : ℕ), (τ = 1 ∨ τ = -1) ∧ n ≤ a + b ∧
      (π ^ (2 * a) * star π ^ (2 * b)).im = τ * (p : ℤ) ^ n * (π ^ (2 * (a + b - n))).im := by
  rcases le_total b a with hba | hab
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hba
    refine ⟨1, 2 * b, Or.inl rfl, by omega, ?_⟩
    have e : π ^ (2 * (b + k)) * star π ^ (2 * b) =
        ((p : ℤ) : GaussianInt) ^ (2 * b) * π ^ (2 * k) := by
      rw [hp]
      ring
    rw [e, ← Int.cast_pow, im_intCast_mul, show b + k + b - 2 * b = k by omega]
    ring
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hab
    refine ⟨-1, 2 * a, Or.inr rfl, by omega, ?_⟩
    have e : π ^ (2 * a) * star π ^ (2 * (a + k)) =
        ((p : ℤ) : GaussianInt) ^ (2 * a) * star (π ^ (2 * k)) := by
      rw [star_pow, hp]
      ring
    rw [e, ← Int.cast_pow, im_intCast_mul, Zsqrtd.im_star,
      show a + (a + k) - 2 * a = k by omega]
    ring

/-- **The deviation of a line.** Under the hypotheses of `sq_form`:
`Im(z²) = τ p^n (M Im(π^(2(e−n))))` with `τ = ±1`, `n ≤ e`, `c² = p^e M`, `p ∤ M`. -/
theorem im_sq_form {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) {c : ℤ} (hc : c ≠ 0)
    {z : GaussianInt} (hz : z * star z = ((c ^ 2 : ℤ) : GaussianInt))
    (H : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π)) :
    ∃ (τ M : ℤ) (e n : ℕ), (τ = 1 ∨ τ = -1) ∧ ¬(p : ℤ) ∣ M ∧ c ^ 2 = (p : ℤ) ^ e * M ∧
      n ≤ e ∧ (z ^ 2).im = τ * (p : ℤ) ^ n * (M * (π ^ (2 * (e - n))).im) := by
  obtain ⟨σ, M, a, b, hσ, hM, hc2, hz2⟩ := sq_form hπ hna hpp hp hc hz H
  obtain ⟨τ, n, hτ, hn, him⟩ := im_form hp a b
  refine ⟨σ * τ, M, a + b, n, ?_, hM, hc2, hn, ?_⟩
  · rcases hσ with rfl | rfl <;> rcases hτ with rfl | rfl <;> norm_num
  · have e1 : z ^ 2 = ((σ * M : ℤ) : GaussianInt) * (π ^ (2 * a) * star π ^ (2 * b)) := by
      rw [hz2]
      push_cast
      ring
    rw [e1, im_intCast_mul, him]
    ring

/-- **The core.** Fix a split prime `p = π π̄` such that every split Gaussian prime dividing `c` is
associated to `π` or `π̄`. Then there are no `z₁, z₂, z₃` with `zᵢ z̄ᵢ = c²`, `Im(zᵢ²) ≠ 0` and
`Im(z₁²) + Im(z₂²) = Im(z₃²)`. -/
theorem false_of_split {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) {c : ℤ} (hc : c ≠ 0)
    (H : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ (c : GaussianInt) → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π))
    {z₁ z₂ z₃ : GaussianInt} (h₁ : z₁ * star z₁ = ((c ^ 2 : ℤ) : GaussianInt))
    (h₂ : z₂ * star z₂ = ((c ^ 2 : ℤ) : GaussianInt))
    (h₃ : z₃ * star z₃ = ((c ^ 2 : ℤ) : GaussianInt))
    (hd₁ : (z₁ ^ 2).im ≠ 0) (hd₂ : (z₂ ^ 2).im ≠ 0) (hd₃ : (z₃ ^ 2).im ≠ 0)
    (hsum : (z₁ ^ 2).im + (z₂ ^ 2).im = (z₃ ^ 2).im) : False := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp2 := not_dvd_two_of_split hπ hna hpp hp
  have Hz : ∀ {z : GaussianInt}, z * star z = ((c ^ 2 : ℤ) : GaussianInt) →
      ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ¬Associated ϖ (star ϖ) →
        Associated ϖ π ∨ Associated ϖ (star π) := by
    intro z hz ϖ hϖ hdz hs
    have h : ϖ ∣ (c : GaussianInt) ^ 2 := by
      rw [← Int.cast_pow, ← hz]
      exact dvd_mul_of_dvd_left hdz _
    exact H ϖ hϖ (hϖ.dvd_of_dvd_pow h) hs
  obtain ⟨τ₁, M₁, e₁, n₁, hτ₁, hM₁, hc₁, hn₁, hz₁⟩ := im_sq_form hπ hna hpp hp hc h₁ (Hz h₁)
  obtain ⟨τ₂, M₂, e₂, n₂, hτ₂, hM₂, hc₂, hn₂, hz₂⟩ := im_sq_form hπ hna hpp hp hc h₂ (Hz h₂)
  obtain ⟨τ₃, M₃, e₃, n₃, hτ₃, hM₃, hc₃, hn₃, hz₃⟩ := im_sq_form hπ hna hpp hp hc h₃ (Hz h₃)
  obtain ⟨he₂, hM₂'⟩ := pow_mul_inj hpZ hM₂ hM₁ (hc₂.symm.trans hc₁)
  obtain ⟨he₃, hM₃'⟩ := pow_mul_inj hpZ hM₃ hM₁ (hc₃.symm.trans hc₁)
  rw [he₂, hM₂'] at hz₂
  rw [he₂] at hn₂
  rw [he₃, hM₃'] at hz₃
  rw [he₃] at hn₃
  have hG : ∀ {w τ : ℤ} {n : ℕ}, n ≤ e₁ →
      w = τ * (p : ℤ) ^ n * (M₁ * (π ^ (2 * (e₁ - n))).im) → w ≠ 0 →
      ¬(p : ℤ) ∣ M₁ * (π ^ (2 * (e₁ - n))).im := by
    intro w τ n hn hw h0 hd
    have hne : n ≠ e₁ := by
      rintro rfl
      apply h0
      rw [hw]
      simp [Zsqrtd.im_one]
    rcases hpZ.dvd_or_dvd hd with h | h
    · exact hM₁ h
    · exact not_dvd_im hπ hna hp (by omega) h
  exact three_terms (t₁ := n₁) (t₂ := n₂) (t₃ := n₃) hpZ hp2 hτ₁ hτ₂ hτ₃
    (hG hn₁ hz₁ hd₁) (hG hn₂ hz₂ hd₂) (hG hn₃ hz₃ hd₃)
    (by rintro rfl; rfl) (by rintro rfl; rfl) (by rintro rfl; rfl)
    (by linear_combination hsum - hz₁ - hz₂ + hz₃)

/-- A split Gaussian prime dividing a rational integer `c` lies over a rational prime
`q ≡ 1 (mod 4)` dividing `c`. -/
theorem split_prime_dvd {ϖ : GaussianInt} (hϖ : Prime ϖ) (hna : ¬Associated ϖ (star ϖ)) {c : ℤ}
    (hc : ϖ ∣ (c : GaussianInt)) :
    ∃ q : ℕ, q.Prime ∧ q % 4 = 1 ∧ (q : ℤ) ∣ c ∧ ((q : ℤ) : GaussianInt) = ϖ * star ϖ := by
  rcases prime_cases hϖ with h | ⟨q, -, -, h⟩ | ⟨q, hq, hqe, -⟩
  · have h3 : Associated (star ϖ) (star onePlusI) := h.map (starMulAut (R := GaussianInt))
    exact absurd (h.trans (associated_star_onePlusI.trans h3.symm)) hna
  · have h3 : Associated (star ϖ) (star ((q : ℤ) : GaussianInt)) :=
      h.map (starMulAut (R := GaussianInt))
    rw [star_intCast] at h3
    exact absurd (h.trans h3.symm) hna
  · refine ⟨q, hq, ?_, ?_, hqe⟩
    · have hq2 : q ≠ 2 := by
        rintro rfl
        exact split_not_dvd_two hϖ hna ⟨star ϖ, by rw [← hqe]; norm_num⟩
      have hq3 : q % 4 ≠ 3 := by
        intro h3
        have : Fact q.Prime := ⟨hq⟩
        have hP := prime_of_mod_four_eq_three q h3
        rw [hqe] at hP
        rcases hP.irreducible.isUnit_or_isUnit rfl with h | h
        · exact hϖ.not_isUnit h
        · exact (prime_star hϖ).not_isUnit h
      rcases hq.eq_two_or_odd with h | h
      · exact absurd h hq2
      · omega
    · have h1 : star ϖ ∣ (c : GaussianInt) := by
        have := star_dvd_star.mpr hc
        rwa [star_intCast] at this
      have hcop : IsCoprime ϖ (star ϖ) :=
        (hϖ.coprime_iff_not_dvd).mpr (not_dvd_star_of_not_associated hϖ hna)
      have h2 : ((q : ℤ) : GaussianInt) ∣ (c : GaussianInt) := by
        rw [hqe]
        exact hcop.mul_dvd hc h1
      exact (Zsqrtd.intCast_dvd_intCast _ _).mp h2

/-- A rational prime `p ≡ 1 (mod 4)` is `π π̄` for a Gaussian prime `π` not associated to `π̄`. -/
theorem exists_split_of_mod_four {p : ℕ} (hp : p.Prime) (hp1 : p % 4 = 1) :
    ∃ π : GaussianInt, Prime π ∧ ¬Associated π (star π) ∧
      ((p : ℤ) : GaussianInt) = π * star π := by
  have : Fact p.Prime := ⟨hp⟩
  obtain ⟨x, y, hxy⟩ := Nat.Prime.sq_add_sq (p := p) (by omega)
  have hxy' : (x : ℤ) ^ 2 + (y : ℤ) ^ 2 = p := by exact_mod_cast hxy
  have hn : (⟨x, y⟩ : GaussianInt).norm = p := by
    rw [Zsqrtd.norm_def]
    simp only
    linear_combination hxy'
  refine ⟨⟨x, y⟩, prime_of_norm_eq hp hn, ?_, ?_⟩
  · intro h
    obtain ⟨u, hu⟩ := associated_onePlusI_of_associated_star hp hn h
    have hn' := congrArg Zsqrtd.norm hu
    rw [Zsqrtd.norm_mul, hn, (Zsqrtd.norm_eq_one_iff' (by norm_num) _).mpr u.isUnit,
      norm_onePlusI] at hn'
    omega
  · rw [← hn, Zsqrtd.norm_eq_mul_conj]

/-! ### The theorems -/

/-- Lemma R1 with the hypothesis "at most one prime `≡ 1 (mod 4)` divides `c`" in the form
`∀ p q, … → p = q`: no seven-square configuration `c², c² ± a, c² ± b, c² ± (a + b)` with
`a, b, a + b ≠ 0`. -/
theorem false_of_le_one_split {c a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) (hab : a + b ≠ 0)
    {p₁ q₁ p₂ q₂ p₃ q₃ : ℤ}
    (h₁ : c ^ 2 - a = p₁ ^ 2) (h₁' : c ^ 2 + a = q₁ ^ 2)
    (h₂ : c ^ 2 - b = p₂ ^ 2) (h₂' : c ^ 2 + b = q₂ ^ 2)
    (h₃ : c ^ 2 - (a + b) = p₃ ^ 2) (h₃' : c ^ 2 + (a + b) = q₃ ^ 2)
    (H : ∀ p q : ℕ, p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → (p : ℤ) ∣ c → (q : ℤ) ∣ c →
      p = q) :
    False := by
  have hc : c ≠ 0 := by
    rintro rfl
    exact absurd (H 5 13 (by norm_num) (by norm_num) (by norm_num) (by norm_num) (dvd_zero _)
      (dvd_zero _)) (by norm_num)
  obtain ⟨z₁, hz₁, hi₁⟩ := gauss_of_line h₁ h₁'
  obtain ⟨z₂, hz₂, hi₂⟩ := gauss_of_line h₂ h₂'
  obtain ⟨z₃, hz₃, hi₃⟩ := gauss_of_line h₃ h₃'
  have key : ∀ (π : GaussianInt) (p : ℕ), Prime π → ¬Associated π (star π) → p.Prime →
      ((p : ℤ) : GaussianInt) = π * star π →
      (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ (c : GaussianInt) → ¬Associated ϖ (star ϖ) →
        Associated ϖ π ∨ Associated ϖ (star π)) → False :=
    fun π p hπ hna hpp hp Hc => false_of_split hπ hna hpp hp hc Hc hz₁ hz₂ hz₃
      (by rw [hi₁]; exact ha) (by rw [hi₂]; exact hb) (by rw [hi₃]; exact hab)
      (by rw [hi₁, hi₂, hi₃])
  by_cases hex : ∃ p : ℕ, p.Prime ∧ p % 4 = 1 ∧ (p : ℤ) ∣ c
  · obtain ⟨p, hpp, hp1, hpc⟩ := hex
    obtain ⟨π, hπ, hna, hp⟩ := exists_split_of_mod_four hpp hp1
    refine key π p hπ hna hpp hp ?_
    intro ϖ hϖ hdc hs
    obtain ⟨q, hq, hq1, hqc, hqe⟩ := split_prime_dvd hϖ hs hdc
    have hpq : q = p := H q p hq hpp hq1 hp1 hqc hpc
    rw [hpq, hp] at hqe
    have hd : ϖ ∣ π * star π := ⟨star ϖ, hqe⟩
    rcases hϖ.dvd_or_dvd hd with h | h
    · exact Or.inl (hϖ.associated_of_dvd hπ h)
    · exact Or.inr (hϖ.associated_of_dvd (prime_star hπ) h)
  · obtain ⟨h5, h5e, h5na⟩ := split_five
    refine key ⟨2, 1⟩ 5 h5 h5na (by norm_num) (by exact_mod_cast h5e) ?_
    intro ϖ hϖ hdc hs
    obtain ⟨q, hq, hq1, hqc, -⟩ := split_prime_dvd hϖ hs hdc
    exact absurd ⟨q, hq, hq1, hqc⟩ hex

/-- **Lemma R1 (review z22 §5; the prime-power case of Theorem S1 of research round 8,
`sunit_r1/SUNIT_R1.md`).** If `a`, `b`, `a + b` are non-zero integers and `c² ± a`, `c² ± b`,
`c² ± (a + b)` are all squares, then `c` has two distinct prime factors `≡ 1 (mod 4)`. No primitivity and
no sign condition is assumed; the hypotheses force `c ≠ 0`. A necessary condition on a hypothetical
seven-square configuration; it decides nothing open. -/
theorem no_three_lines_of_le_one_split {c a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) (hab : a + b ≠ 0)
    {p₁ q₁ p₂ q₂ p₃ q₃ : ℤ}
    (h₁ : c ^ 2 - a = p₁ ^ 2) (h₁' : c ^ 2 + a = q₁ ^ 2)
    (h₂ : c ^ 2 - b = p₂ ^ 2) (h₂' : c ^ 2 + b = q₂ ^ 2)
    (h₃ : c ^ 2 - (a + b) = p₃ ^ 2) (h₃' : c ^ 2 + (a + b) = q₃ ^ 2) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧ (p : ℤ) ∣ c ∧ (q : ℤ) ∣ c := by
  by_contra hne
  apply false_of_le_one_split ha hb hab h₁ h₁' h₂ h₂' h₃ h₃'
  intro p q hp hq hp1 hq1 hpc hqc
  by_contra hpq
  exact hne ⟨p, q, hp, hq, hp1, hq1, hpq, hpc, hqc⟩

/-- **Brunori's statement for hypotenuses with at most one prime factor `≡ 1 (mod 4)`.** For three
Pythagorean triangles (formal-conjectures issue #8274's `IsPythagoreanTriangle`, the triangles may
coincide) with a common hypotenuse `c` that has at most one prime factor `≡ 1 (mod 4)`:
`a₁b₁ + a₂b₂ ≠ a₃b₃`. This is `BrunoriStatement` restricted to such `c`. `BrunoriStatement` itself is
not proved; nothing open is decided. -/
theorem brunori_of_le_one_split (c a₁ b₁ a₂ b₂ a₃ b₃ : ℕ)
    (H : ∀ p q : ℕ, p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → p ∣ c → q ∣ c → p = q)
    (T₁ : IsPythagoreanTriangle a₁ b₁ c) (T₂ : IsPythagoreanTriangle a₂ b₂ c)
    (T₃ : IsPythagoreanTriangle a₃ b₃ c) : a₁ * b₁ + a₂ * b₂ ≠ a₃ * b₃ := by
  intro hsum
  obtain ⟨ha₁, hb₁, e₁⟩ := T₁
  obtain ⟨ha₂, hb₂, e₂⟩ := T₂
  obtain ⟨ha₃, hb₃, e₃⟩ := T₃
  have line : ∀ {x y : ℕ}, x ^ 2 + y ^ 2 = c ^ 2 →
      (c : ℤ) ^ 2 - 2 * ((x : ℤ) * y) = ((x : ℤ) - y) ^ 2 ∧
        (c : ℤ) ^ 2 + 2 * ((x : ℤ) * y) = ((x : ℤ) + y) ^ 2 := by
    intro x y h
    have h' : (x : ℤ) ^ 2 + (y : ℤ) ^ 2 = (c : ℤ) ^ 2 := by exact_mod_cast h
    constructor <;> linear_combination -h'
  have pos : ∀ {x y : ℕ}, 0 < x → 0 < y → (0 : ℤ) < 2 * ((x : ℤ) * y) := by
    intro x y hx hy
    have hx' : (0 : ℤ) < x := by exact_mod_cast hx
    have hy' : (0 : ℤ) < y := by exact_mod_cast hy
    exact mul_pos two_pos (mul_pos hx' hy')
  have hsum' : 2 * ((a₁ : ℤ) * b₁) + 2 * ((a₂ : ℤ) * b₂) = 2 * ((a₃ : ℤ) * b₃) := by
    have h : ((a₁ * b₁ + a₂ * b₂ : ℕ) : ℤ) = ((a₃ * b₃ : ℕ) : ℤ) := by rw [hsum]
    push_cast at h
    linear_combination 2 * h
  apply false_of_le_one_split (c := (c : ℤ)) (pos ha₁ hb₁).ne' (pos ha₂ hb₂).ne'
    (by rw [hsum']; exact (pos ha₃ hb₃).ne') (line e₁).1 (line e₁).2 (line e₂).1 (line e₂).2
    (by rw [hsum']; exact (line e₃).1) (by rw [hsum']; exact (line e₃).2)
  intro p q hp hq hp1 hq1 hpc hqc
  exact H p q hp hq hp1 hq1 (Int.natCast_dvd_natCast.mp hpc) (Int.natCast_dvd_natCast.mp hqc)

/-- **The centre of a magic square of distinct squares.** If the nine squares of `IsMSS a … i T`
are distinct, the centre root `e` has two distinct prime factors `≡ 1 (mod 4)`. Uses the two
diagonals and the middle column, and of the distinctness only `a² ≠ e²`, `b² ≠ e²`, `c² ≠ e²`. A necessary
condition on a hypothetical square; it does not decide whether one exists. -/
theorem centre_of_isMSS {a b c d e f g h i T : ℤ} (hM : IsMSS a b c d e f g h i T)
    (hnd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧ (p : ℤ) ∣ e ∧ (q : ℤ) ∣ e := by
  have hT := hM.sum_eq
  obtain ⟨r1, r2, r3, c1, c2, c3, d1, d2⟩ := hM
  have hae : a ^ 2 ≠ e ^ 2 := by
    intro hh
    simp [hh] at hnd
  have hce : c ^ 2 ≠ e ^ 2 := by
    intro hh
    simp [hh] at hnd
  have hbe : b ^ 2 ≠ e ^ 2 := by
    intro hh
    simp [hh] at hnd
  have la : e ^ 2 - (a ^ 2 - e ^ 2) = i ^ 2 := by linarith
  have la' : e ^ 2 + (a ^ 2 - e ^ 2) = a ^ 2 := by ring
  have lc : e ^ 2 - (c ^ 2 - e ^ 2) = g ^ 2 := by linarith
  have lc' : e ^ 2 + (c ^ 2 - e ^ 2) = c ^ 2 := by ring
  have lp : e ^ 2 - ((a ^ 2 - e ^ 2) + (c ^ 2 - e ^ 2)) = b ^ 2 := by linarith
  have lp' : e ^ 2 + ((a ^ 2 - e ^ 2) + (c ^ 2 - e ^ 2)) = h ^ 2 := by linarith
  have hab : (a ^ 2 - e ^ 2) + (c ^ 2 - e ^ 2) ≠ 0 := by
    intro h0
    apply hbe
    linarith
  exact no_three_lines_of_le_one_split (sub_ne_zero.mpr hae) (sub_ne_zero.mpr hce) hab
    la la' lc lc' lp lp'

/-- **The centre in the formal-conjectures formulation.** If `m` satisfies the conditions of
`OpenStatement` (nine distinct positive squares, rows, columns and diagonals with sum `t`) and
`m 1 1 = e²`, then `e` has two distinct prime factors `≡ 1 (mod 4)`. A necessary condition on a
hypothetical square; `OpenStatement` itself is not decided. -/
theorem centre_of_magic_square {m : Fin 3 → Fin 3 → ℕ} {t : ℕ} (hinj : m.Injective2)
    (hsq : ∀ i j, 0 < m i j ∧ IsSquare (m i j)) (hrow : ∀ i, ∑ j, m i j = t)
    (hcol : ∀ j, ∑ i, m i j = t) (hdiag : m 0 0 + m 1 1 + m 2 2 = t)
    (hanti : m 0 2 + m 1 1 + m 2 0 = t) {e : ℕ} (he : m 1 1 = e ^ 2) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧ p ∣ e ∧ q ∣ e := by
  have H : IsMagicSquareOfSquares m t := ⟨fun i j => (hsq i j).2, hrow, hcol, hdiag, hanti⟩
  obtain ⟨r, hr, HR⟩ := H.exists_roots
  have hnd0 : ([(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)] :
      List (Fin 3 × Fin 3)).Nodup := by decide
  have hinj' : Function.Injective (fun q : Fin 3 × Fin 3 => ((m q.1 q.2 : ℕ) : ℤ)) := by
    rintro ⟨u, v⟩ ⟨u', v'⟩ hq
    have hq' : ((m u v : ℕ) : ℤ) = (m u' v' : ℕ) := hq
    obtain ⟨h1, h2⟩ := hinj (Nat.cast_injective hq')
    rw [h1, h2]
  have hmap := hnd0.map hinj'
  obtain ⟨p, q, hp, hq, hp1, hq1, hpq, hpe, hqe⟩ := centre_of_isMSS HR (by simpa [hr] using hmap)
  have hre : r 1 1 = e := Nat.pow_left_injective two_ne_zero ((hr 1 1).symm.trans he)
  refine ⟨p, q, hp, hq, hp1, hq1, hpq, ?_, ?_⟩
  · rw [← hre]
    exact Int.natCast_dvd_natCast.mp hpe
  · rw [← hre]
    exact Int.natCast_dvd_natCast.mp hqe

/-- **In particular** the centre root `e` of a magic square as in `centre_of_magic_square` is not
`1` and not a prime power. A necessary condition on a hypothetical square; it decides nothing
open. -/
theorem centre_not_prime_pow {m : Fin 3 → Fin 3 → ℕ} {t : ℕ} (hinj : m.Injective2)
    (hsq : ∀ i j, 0 < m i j ∧ IsSquare (m i j)) (hrow : ∀ i, ∑ j, m i j = t)
    (hcol : ∀ j, ∑ i, m i j = t) (hdiag : m 0 0 + m 1 1 + m 2 2 = t)
    (hanti : m 0 2 + m 1 1 + m 2 0 = t) {e : ℕ} (he : m 1 1 = e ^ 2) :
    e ≠ 1 ∧ ¬IsPrimePow e := by
  obtain ⟨p, q, hp, hq, -, -, hpq, hpe, hqe⟩ :=
    centre_of_magic_square hinj hsq hrow hcol hdiag hanti he
  constructor
  · rintro rfl
    exact hp.one_lt.ne' (Nat.dvd_one.mp hpe)
  · rintro ⟨r, k, hr, -, rfl⟩
    have hr' : r.Prime := Nat.prime_iff.mpr hr
    have h1 := (Nat.prime_dvd_prime_iff_eq hp hr').mp (hp.dvd_of_dvd_pow hpe)
    have h2 := (Nat.prime_dvd_prime_iff_eq hq hr').mp (hq.dvd_of_dvd_pow hqe)
    exact hpq (h1.trans h2.symm)

end MagicSquareOfSquares.FewSplitPrimes

#print axioms MagicSquareOfSquares.FewSplitPrimes.no_three_lines_of_le_one_split
#print axioms MagicSquareOfSquares.FewSplitPrimes.brunori_of_le_one_split
#print axioms MagicSquareOfSquares.FewSplitPrimes.centre_of_isMSS
#print axioms MagicSquareOfSquares.FewSplitPrimes.centre_of_magic_square
#print axioms MagicSquareOfSquares.FewSplitPrimes.centre_not_prime_pow
