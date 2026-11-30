import LeanRank.GaussDescent

/-!
# `ℤ[√2]` pieces of a full 2-descent over `ℚ × ℚ(√2)`

Written by an AI model (k8, run 17); not read by a person.  Reviewed by a separate AI agent (r17n, run 17: holds).
Used by `Descent809.lean`, on which (through `NoMSS809Closed.lean`) the census counts `(809,409)` and `(609,200)`
as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5
(Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).

The analogue of `GaussDescent` for `E : y² = x(x² + ax + b)` with `a = 2a'`, `b = a'² − 2m'²` (so `x² + ax + b`
has the roots `−a' ± m'√2`), with `ℤ[√2] = Zsqrtd 2` used only as a commutative ring with explicit
components (no unique factorisation):
* `iota2_mul`: `z ↦ re z + s·im z` is a ring map modulo `p` when `p ∣ s² − 2`;
* `pyth2`: an element of `ℤ[√2]` whose norm is a square is `k·β²`, `k ∈ ℤ` dividing both components (an
  elementary parametrisation of `x² − 2y² = c²`);
* `descent2'`: `α·η̄ = r·β²`, `r` a signed product of a sublist of an explicit list of odd primes;
* the local tests `cluster2` (`p ∥ m'`), `typeI2` (`π ∣ θ`, `ρ ∤ θ`), `typeIV2` (`p ∣ a'`, `p ∣ m'`),
  `real2` (the real place: the conjugate embedding of `α` is positive), `t64_of` (residues modulo `64`).
-/

open LeanRank.RankZeroGen (prods classesOf strip)
open LeanRank.GaussDescent (qrI qrI_of qrI_of_dvd strip_all not_dvd_of_emod)

namespace LeanRank.Sqrt2Descent

/-- `ℤ[√2]`. -/
abbrev Z2 := Zsqrtd 2

/-! ### 1. Residues -/

/-- `ι_s(z) = re z + s · im z` (a ring map `ℤ[√2] → ℤ/p` when `s² ≡ 2`). -/
def iota2 (s : ℤ) (z : Z2) : ℤ := z.re + z.im * s

theorem iota2_mul {p s : ℤ} (hs : p ∣ s * s - 2) (z w : Z2) :
    iota2 s (z * w) ≡ iota2 s z * iota2 s w [ZMOD p] := by
  apply Int.modEq_iff_dvd.mpr
  have : iota2 s z * iota2 s w - iota2 s (z * w) = z.im * w.im * (s * s - 2) := by
    simp only [iota2, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
  rw [this]
  exact Dvd.dvd.mul_left hs _

theorem iota2_key {p s : ℤ} (hs : p ∣ s * s - 2) {a c β : Z2} {r : ℤ}
    (h : a * c = (r : Z2) * β ^ 2) :
    r * iota2 s β ^ 2 ≡ iota2 s a * iota2 s c [ZMOD p] := by
  have h1 := iota2_mul hs a c
  have h2 := iota2_mul hs (r : Z2) (β ^ 2)
  have h3 : iota2 s (β ^ 2) ≡ iota2 s β ^ 2 [ZMOD p] := by
    rw [sq, sq]; exact iota2_mul hs β β
  rw [h] at h1
  have hr : iota2 s (r : Z2) = r := by simp [iota2]
  rw [hr] at h2
  exact (h3.mul_left r).symm.trans (h2.symm.trans h1)

/-- `α = (n + a'e²) − m'e²·√2`. -/
def alpha2 (Ap mp n e : ℤ) : Z2 := ⟨n + Ap * e ^ 2, -(mp * e ^ 2)⟩

theorem norm_alpha2 (Ap mp n e : ℤ) :
    (alpha2 Ap mp n e).norm = (n + Ap * e ^ 2) ^ 2 - 2 * mp ^ 2 * e ^ 4 := by
  simp only [alpha2, Zsqrtd.norm_def]; ring

theorem iota2_alpha (Ap mp n e s : ℤ) : iota2 s (alpha2 Ap mp n e) = n - (-Ap + mp * s) * e ^ 2 := by
  simp only [iota2, alpha2]; ring

theorem sq_re2 (β : Z2) : (β ^ 2).re = β.re * β.re + 2 * (β.im * β.im) := by
  rw [sq, Zsqrtd.re_mul]; ring

theorem sq_im2 (β : Z2) : (β ^ 2).im = 2 * (β.re * β.im) := by
  rw [sq, Zsqrtd.im_mul]; ring

/-- An odd prime dividing both components of `β²` divides both components of `β`. -/
theorem dvd_of_dvd_sq2 {p : ℤ} (hp : Prime p) (hp2 : ¬ p ∣ 2) {β : Z2}
    (h1 : p ∣ (β ^ 2).re) (h2 : p ∣ (β ^ 2).im) : p ∣ β.re ∧ p ∣ β.im := by
  rw [sq_re2] at h1
  rw [sq_im2] at h2
  rcases hp.dvd_or_dvd h2 with h | h
  · exact absurd h hp2
  rcases hp.dvd_or_dvd h with h | h
  · refine ⟨h, ?_⟩
    have : p ∣ 2 * (β.im * β.im) := by
      have := dvd_sub h1 (Dvd.dvd.mul_right h β.re); convert this using 1; ring
    rcases hp.dvd_or_dvd this with hh | hh
    · exact absurd hh hp2
    · exact (hp.dvd_or_dvd hh).elim id id
  · refine ⟨?_, h⟩
    have : p ∣ β.re * β.re := by
      have := dvd_sub h1 (Dvd.dvd.mul_left (Dvd.dvd.mul_right h β.im) 2); convert this using 1; ring
    exact (hp.dvd_or_dvd this).elim id id

/-- `(p : ℤ[√2]) ∣ r·β²` with `p ∤ r` (odd prime) gives `β = p·β₁`. -/
theorem split_beta2 {p : ℤ} (hp : Prime p) (hp2 : ¬ p ∣ 2) {r : ℤ} (hr : ¬ p ∣ r) {β : Z2}
    (h : (p : Z2) ∣ (r : Z2) * β ^ 2) : ∃ β₁ : Z2, β = (p : Z2) * β₁ := by
  rw [Zsqrtd.intCast_dvd] at h
  obtain ⟨h1, h2⟩ := h
  simp only [Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast, mul_zero, zero_mul,
    add_zero] at h1 h2
  have h1' : p ∣ (β ^ 2).re := by
    rcases hp.dvd_or_dvd h1 with hh | hh
    · exact absurd hh hr
    · exact hh
  have h2' : p ∣ (β ^ 2).im := by
    rcases hp.dvd_or_dvd h2 with hh | hh
    · exact absurd hh hr
    · exact hh
  obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := dvd_of_dvd_sq2 hp hp2 h1' h2'
  exact ⟨⟨a, b⟩, by ext <;> simp [ha, hb]⟩

theorem cancel_int2 {p : ℤ} (hp : p ≠ 0) {a b : Z2} (h : (p : Z2) * a = (p : Z2) * b) : a = b :=
  Zsqrtd.eq_of_smul_eq_smul_left hp h

theorem dvd_mul_d2 {p d : ℤ} {a η : Z2} (hη : η * star η = (d : Z2)) (h : (p : Z2) ∣ a * star η) :
    p ∣ a.re * d ∧ p ∣ a.im * d := by
  have h' : (p : Z2) ∣ a * (d : Z2) := by
    have : a * (d : Z2) = a * star η * η := by rw [mul_assoc, mul_comm (star η), hη]
    rw [this]; exact Dvd.dvd.mul_right h _
  rw [Zsqrtd.intCast_dvd] at h'
  obtain ⟨h1, h2⟩ := h'
  simp only [Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast, mul_zero,
    add_zero, zero_add] at h1 h2
  exact ⟨h1, h2⟩

/-! ### 2. `x² − 2y² = c²` -/

theorem sq_mod8 (z : ℤ) : z ^ 2 % 8 = 0 ∨ z ^ 2 % 8 = 1 ∨ z ^ 2 % 8 = 4 := by
  have h := Int.emod_emod_of_dvd z (by norm_num : (8 : ℤ) ∣ 8)
  have h0 : 0 ≤ z % 8 := Int.emod_nonneg z (by norm_num)
  have h1 : z % 8 < 8 := Int.emod_lt_of_pos z (by norm_num)
  have e : z ^ 2 % 8 = (z % 8) ^ 2 % 8 := by rw [sq, sq, Int.mul_emod]
  rw [e]
  interval_cases (z % 8) <;> simp

/-- **The primitive case**: `x² − 2y² = c²` with `x, y` coprime gives `x + y√2 = ±β²`. -/
theorem pyth2_prim {x y c : ℤ} (h : x * x - 2 * (y * y) = c * c) (hco : IsCoprime x y) :
    ∃ σ : ℤ, (σ = 1 ∨ σ = -1) ∧ ∃ β : Z2, (⟨x, y⟩ : Z2) = (σ : Z2) * β ^ 2 := by
  -- parities: `x`, `c` odd, `y` even
  have hx : x % 2 = 1 := by
    by_contra hx
    have hx2 : x % 2 = 0 := by omega
    obtain ⟨x₁, rfl⟩ : 2 ∣ x := Int.dvd_of_emod_eq_zero hx2
    have hy : ¬ 2 ∣ y := fun hy => (Int.isUnit_iff.mp (hco.isUnit_of_dvd' (dvd_mul_right 2 x₁) hy)).elim
      (by norm_num) (by norm_num)
    have hy1 : y % 2 = 1 := by omega
    have := sq_mod8 c
    have hc : c ^ 2 = 4 * x₁ ^ 2 - 2 * y ^ 2 := by linear_combination -h
    have hy8 : y ^ 2 % 8 = 1 := by
      have : y % 8 = 1 ∨ y % 8 = 3 ∨ y % 8 = 5 ∨ y % 8 = 7 := by omega
      have e : y ^ 2 % 8 = (y % 8) ^ 2 % 8 := by rw [sq, sq, Int.mul_emod]
      rcases this with h' | h' | h' | h' <;> rw [e, h'] <;> norm_num
    have hx8 : (4 * x₁ ^ 2) % 8 = 0 ∨ (4 * x₁ ^ 2) % 8 = 4 := by
      rcases sq_mod8 x₁ with h' | h' | h' <;> omega
    omega
  have hy : y % 2 = 0 := by
    by_contra hy
    have hy1 : y % 2 = 1 := by omega
    have hc : c ^ 2 = x ^ 2 - 2 * y ^ 2 := by linear_combination -h
    have e1 : y ^ 2 % 8 = 1 := by
      have : y % 8 = 1 ∨ y % 8 = 3 ∨ y % 8 = 5 ∨ y % 8 = 7 := by omega
      have e : y ^ 2 % 8 = (y % 8) ^ 2 % 8 := by rw [sq, sq, Int.mul_emod]
      rcases this with h' | h' | h' | h' <;> rw [e, h'] <;> norm_num
    have e2 : x ^ 2 % 8 = 1 := by
      have : x % 8 = 1 ∨ x % 8 = 3 ∨ x % 8 = 5 ∨ x % 8 = 7 := by omega
      have e : x ^ 2 % 8 = (x % 8) ^ 2 % 8 := by rw [sq, sq, Int.mul_emod]
      rcases this with h' | h' | h' | h' <;> rw [e, h'] <;> norm_num
    have := sq_mod8 c
    omega
  have hc : c % 2 = 1 := by
    have hc2 : c * c % 2 = 1 := by
      have : c * c = x * x - 2 * (y * y) := h.symm
      rw [this]
      have : x * x % 2 = 1 := by rw [Int.mul_emod, hx]; norm_num
      omega
    rcases Int.emod_two_eq_zero_or_one c with h' | h'
    · rw [Int.mul_emod, h'] at hc2; norm_num at hc2
    · exact h'
  obtain ⟨w, hw⟩ : 2 ∣ y := Int.dvd_of_emod_eq_zero hy
  obtain ⟨P, hP⟩ : 2 ∣ x - c := by omega
  obtain ⟨Q, hQ⟩ : 2 ∣ x + c := by omega
  have hPQ : P * Q = 2 * w ^ 2 := by
    have : (2 * P) * (2 * Q) = 2 * (2 * w) ^ 2 := by
      rw [← hP, ← hQ, ← hw]; linear_combination h
    exact mul_left_cancel₀ (by norm_num : (4 : ℤ) ≠ 0) (by linear_combination this)
  -- `P`, `Q` coprime
  have hcopPQ : IsCoprime P Q := by
    obtain ⟨u, v, huv⟩ := hco
    -- `x = P + Q`, `c = Q − P`; a common divisor of `P, Q` divides `x` and `2y²` hence `y` up to `2`
    rw [Int.isCoprime_iff_gcd_eq_one]
    by_contra hg
    obtain ⟨q, hq, hqg⟩ := Nat.exists_prime_and_dvd hg
    have hqP : (q : ℤ) ∣ P := (Int.natCast_dvd_natCast.mpr hqg).trans (Int.gcd_dvd_left _ _)
    have hqQ : (q : ℤ) ∣ Q := (Int.natCast_dvd_natCast.mpr hqg).trans (Int.gcd_dvd_right _ _)
    have hqP' : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
    have hqx : (q : ℤ) ∣ x := by
      have : x = P + Q := by linarith
      rw [this]; exact dvd_add hqP hqQ
    have hqw : (q : ℤ) ∣ 2 * w ^ 2 := by rw [← hPQ]; exact Dvd.dvd.mul_right hqP _
    have hq2 : q ≠ 2 := by
      rintro rfl
      have : (2 : ℤ) ∣ x := by exact_mod_cast hqx
      omega
    have hq2' : ¬ (q : ℤ) ∣ 2 := by
      intro hh
      have : q ∣ 2 := by exact_mod_cast hh
      exact hq2 ((Nat.prime_dvd_prime_iff_eq hq Nat.prime_two).mp this)
    have hqw' : (q : ℤ) ∣ w := by
      rcases hqP'.dvd_or_dvd hqw with hh | hh
      · exact absurd hh hq2'
      · exact hqP'.dvd_of_dvd_pow hh
    have hqy : (q : ℤ) ∣ y := by rw [hw]; exact Dvd.dvd.mul_left hqw' 2
    exact hqP'.not_isUnit (IsCoprime.isUnit_of_dvd' ⟨u, v, huv⟩ hqx hqy)
  -- one of `P`, `Q` is even
  have hpar : 2 ∣ P ∨ 2 ∣ Q := by
    have : (2 : ℤ) ∣ P * Q := by rw [hPQ]; exact dvd_mul_right _ _
    exact Int.prime_two.dvd_or_dvd this
  have key : ∀ {A B : ℤ}, IsCoprime A B → (2 * A) * B = 2 * w ^ 2 →
      ∃ σ : ℤ, (σ = 1 ∨ σ = -1) ∧ ∃ s t : ℤ, A = σ * s ^ 2 ∧ B = σ * t ^ 2 ∧ w ^ 2 = s ^ 2 * t ^ 2 := by
    intro A B hAB hAB2
    have hAB3 : A * B = w ^ 2 :=
      mul_left_cancel₀ (by norm_num : (2 : ℤ) ≠ 0) (by linear_combination hAB2)
    obtain ⟨s, hs⟩ := Int.sq_of_isCoprime hAB hAB3
    obtain ⟨t, ht⟩ := Int.sq_of_isCoprime (c := w) hAB.symm (by rw [mul_comm]; exact hAB3)
    rcases hs with hs | hs <;> rcases ht with ht | ht
    · exact ⟨1, Or.inl rfl, s, t, by linear_combination hs, by linear_combination ht,
        by linear_combination -hAB3 + B * hs + s ^ 2 * ht⟩
    · -- `A = s²`, `B = −t²`: then `w² = −s²t²`, so `w = 0` and `s = 0` or `t = 0`
      have h0 : w ^ 2 = -(s ^ 2 * t ^ 2) := by linear_combination -hAB3 + B * hs + s ^ 2 * ht
      have hst : s ^ 2 * t ^ 2 = 0 := by nlinarith [sq_nonneg w, sq_nonneg (s * t)]
      rcases mul_eq_zero.mp hst with h1 | h1
      · have : s = 0 := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h1
        exact ⟨-1, Or.inr rfl, 0, t, by rw [hs, this]; ring, by rw [ht]; ring,
          by rw [h0, this]; ring⟩
      · have : t = 0 := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h1
        exact ⟨1, Or.inl rfl, s, 0, by rw [hs]; ring, by rw [ht, this]; ring,
          by rw [h0, this]; ring⟩
    · have h0 : w ^ 2 = -(s ^ 2 * t ^ 2) := by linear_combination -hAB3 + B * hs - s ^ 2 * ht
      have hst : s ^ 2 * t ^ 2 = 0 := by nlinarith [sq_nonneg w, sq_nonneg (s * t)]
      rcases mul_eq_zero.mp hst with h1 | h1
      · have : s = 0 := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h1
        exact ⟨1, Or.inl rfl, 0, t, by rw [hs, this]; ring, by rw [ht]; ring,
          by rw [h0, this]; ring⟩
      · have : t = 0 := pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h1
        exact ⟨-1, Or.inr rfl, s, 0, by rw [hs]; ring, by rw [ht, this]; ring,
          by rw [h0, this]; ring⟩
    · exact ⟨-1, Or.inr rfl, s, t, by linear_combination hs, by linear_combination ht,
        by linear_combination -hAB3 + B * hs - s ^ 2 * ht⟩
  have hwst : ∀ {s t : ℤ}, w ^ 2 = s ^ 2 * t ^ 2 → w = s * t ∨ w = -(s * t) := by
    intro s t hh
    have : w ^ 2 = (s * t) ^ 2 := by rw [hh]; ring
    exact sq_eq_sq_iff_eq_or_eq_neg.mp this
  rcases hpar with ⟨P₁, rfl⟩ | ⟨Q₁, rfl⟩
  · obtain ⟨σ, hσ, s, t, hs, ht, hst⟩ := key (hcopPQ.of_mul_left_right) hPQ
    refine ⟨σ, hσ, ?_⟩
    rcases hwst hst with hw' | hw'
    · refine ⟨⟨t, σ * s⟩, ?_⟩
      have hσ2 : σ * σ = 1 := by rcases hσ with rfl | rfl <;> norm_num
      ext
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        have : x = 2 * P₁ + Q := by linarith
        rw [this, hs, ht]; linear_combination (-2 * s ^ 2 * σ) * hσ2
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hw, hw']; linear_combination (-2 * s * t) * hσ2
    · refine ⟨⟨t, -(σ * s)⟩, ?_⟩
      have hσ2 : σ * σ = 1 := by rcases hσ with rfl | rfl <;> norm_num
      ext
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        have : x = 2 * P₁ + Q := by linarith
        rw [this, hs, ht]; linear_combination (-2 * s ^ 2 * σ) * hσ2
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hw, hw']; linear_combination (2 * s * t) * hσ2
  · obtain ⟨σ, hσ, s, t, hs, ht, hst⟩ := key (hcopPQ.symm.of_mul_left_right)
      (by rw [mul_comm] at hPQ; linear_combination hPQ)
    refine ⟨σ, hσ, ?_⟩
    rcases hwst hst with hw' | hw'
    · refine ⟨⟨t, σ * s⟩, ?_⟩
      have hσ2 : σ * σ = 1 := by rcases hσ with rfl | rfl <;> norm_num
      ext
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        have : x = P + 2 * Q₁ := by linarith
        rw [this, hs, ht]; linear_combination (-2 * s ^ 2 * σ) * hσ2
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hw, hw']; linear_combination (-2 * s * t) * hσ2
    · refine ⟨⟨t, -(σ * s)⟩, ?_⟩
      have hσ2 : σ * σ = 1 := by rcases hσ with rfl | rfl <;> norm_num
      ext
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        have : x = P + 2 * Q₁ := by linarith
        rw [this, hs, ht]; linear_combination (-2 * s ^ 2 * σ) * hσ2
      · simp only [sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hw, hw']; linear_combination (2 * s * t) * hσ2

/-- **`x² − 2y² = c²`**: `x + y√2 = k·β²` with `k ∣ x`, `k ∣ y`. -/
theorem pyth2 {z : Z2} {c : ℤ} (h : z.re * z.re - 2 * (z.im * z.im) = c * c) :
    ∃ k : ℤ, ∃ β : Z2, z = (k : Z2) * β ^ 2 ∧ k ∣ z.re ∧ k ∣ z.im := by
  by_cases h0 : z.re = 0 ∧ z.im = 0
  · refine ⟨0, 0, ?_, by simp [h0.1], by simp [h0.2]⟩
    ext <;> simp [h0.1, h0.2]
  · have hpos : 0 < Int.gcd z.re z.im := Int.gcd_pos_iff.mpr (not_and_or.mp h0)
    have hco := Int.isCoprime_iff_gcd_eq_one.mpr (Int.gcd_div_gcd_div_gcd hpos)
    set g : ℤ := (Int.gcd z.re z.im : ℤ) with hg
    have hg0 : g ≠ 0 := by rw [hg]; exact_mod_cast hpos.ne'
    set x₀ := z.re / g with hx₀def
    set y₀ := z.im / g with hy₀def
    have hx₀ : z.re = g * x₀ := (Int.mul_ediv_cancel' (Int.gcd_dvd_left _ _)).symm
    have hy₀ : z.im = g * y₀ := (Int.mul_ediv_cancel' (Int.gcd_dvd_right _ _)).symm
    have hgc : g ∣ c := by
      have : g ^ 2 ∣ c ^ 2 := ⟨x₀ * x₀ - 2 * (y₀ * y₀), by
        rw [show c ^ 2 = c * c by ring, ← h, hx₀, hy₀]; ring⟩
      exact (Int.pow_dvd_pow_iff (by norm_num)).mp this
    obtain ⟨c₀, hc₀⟩ := hgc
    have h' : x₀ * x₀ - 2 * (y₀ * y₀) = c₀ * c₀ := by
      have h2 := h
      rw [hx₀, hy₀, hc₀] at h2
      have : g * g * (x₀ * x₀ - 2 * (y₀ * y₀)) = g * g * (c₀ * c₀) := by linear_combination h2
      exact mul_left_cancel₀ (mul_ne_zero hg0 hg0) this
    obtain ⟨σ, hσ, β, hβ⟩ := pyth2_prim h' hco
    have hσ2 : σ * σ = 1 := by rcases hσ with rfl | rfl <;> norm_num
    refine ⟨g * σ, β, ?_, ⟨x₀ * σ, ?_⟩, ⟨y₀ * σ, ?_⟩⟩
    · have hz : z = (g : Z2) * ⟨x₀, y₀⟩ := by ext <;> simp [← hx₀, ← hy₀]
      rw [hz, hβ]; push_cast; ring
    · rw [hx₀]; linear_combination (-g * x₀) * hσ2
    · rw [hy₀]; linear_combination (-g * y₀) * hσ2

/-! ### 3. The descent in `ℤ[√2]` -/

/-- **The descent**: `α·η̄ = r·β²`, `r` a signed product of a sublist of `S` (odd primes), when
`N(η) = d`, `N(α) = d N²` with `N ≠ 0`, the primes of `m'` and of `d` are `2` or in `S`. -/
theorem descent2' {Ap mp n e d N : ℤ} {η : Z2} (S : List ℕ) (hS : ∀ p ∈ S, p.Prime)
    (hmS : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ mp → p ∈ 2 :: S)
    (hdS : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ d → p ∈ 2 :: S)
    (hd : d ≠ 0) (hN : N ≠ 0) (hne : IsCoprime n e) (hη : η * star η = (d : Z2))
    (hG : (n + Ap * e ^ 2) ^ 2 - 2 * mp ^ 2 * e ^ 4 = d * N ^ 2) :
    ∃ r ∈ classesOf S, ∃ β : Z2, alpha2 Ap mp n e * star η = (r : Z2) * β ^ 2 := by
  set z := alpha2 Ap mp n e * star η with hz
  have hηn : η.norm = d := by
    have := Zsqrtd.norm_eq_mul_conj η
    rw [hη] at this
    exact_mod_cast this
  have hzn : z.norm = (d * N) * (d * N) := by
    rw [hz, Zsqrtd.norm_mul, Zsqrtd.norm_conj, hηn, norm_alpha2, hG]; ring
  have hzc : z.re * z.re - 2 * (z.im * z.im) = (d * N) * (d * N) := by
    rw [← hzn, Zsqrtd.norm_def]; ring
  obtain ⟨k, β, hzk, hkre, hkim⟩ := pyth2 hzc
  have hz0 : z ≠ 0 := by
    intro h0
    have h1 : z.norm = 0 := by rw [h0, Zsqrtd.norm_zero]
    rw [hzn] at h1
    exact mul_ne_zero (mul_ne_zero hd hN) (mul_ne_zero hd hN) h1
  have hk0 : k ≠ 0 := by
    rintro rfl
    apply hz0; rw [hzk]; simp
  have hall : ∀ q : ℕ, q.Prime → q ∣ k.natAbs → q ∈ 2 :: S := by
    intro q hq hqk
    have hqk' : (q : ℤ) ∣ k := Int.natCast_dvd.mpr hqk
    have hqz : ((q : ℤ) : Z2) ∣ z :=
      (Zsqrtd.intCast_dvd (q : ℤ) z).mpr ⟨hqk'.trans hkre, hqk'.trans hkim⟩
    have hqad' : ((q : ℤ) : Z2) ∣ alpha2 Ap mp n e * (d : Z2) := by
      have : alpha2 Ap mp n e * (d : Z2) = z * η := by
        rw [hz, mul_assoc, mul_comm (star η), hη]
      rw [this]; exact Dvd.dvd.mul_right hqz _
    rw [Zsqrtd.intCast_dvd] at hqad'
    obtain ⟨h1, h2⟩ := hqad'
    simp only [alpha2, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast, mul_zero,
      add_zero, zero_add] at h1 h2
    have hqP : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
    by_cases hqd : (q : ℤ) ∣ d
    · exact hdS q hq hqd
    · have h1' : (q : ℤ) ∣ n + Ap * e ^ 2 := by
        rcases hqP.dvd_or_dvd h1 with hh | hh
        · exact hh
        · exact absurd hh hqd
      have h2' : (q : ℤ) ∣ mp * e ^ 2 := by
        have h2'' : (q : ℤ) ∣ d * (mp * e ^ 2) := by
          have := dvd_neg.mpr h2; convert this using 1; ring
        rcases hqP.dvd_or_dvd h2'' with hh | hh
        · exact absurd hh hqd
        · exact hh
      rcases hqP.dvd_or_dvd h2' with hh | hh
      · exact hmS q hq hh
      · exfalso
        have hqe : (q : ℤ) ∣ e := hqP.dvd_of_dvd_pow hh
        have hqn : (q : ℤ) ∣ n := by
          have := dvd_sub h1' (Dvd.dvd.mul_left (dvd_pow hqe two_ne_zero) Ap)
          convert this using 1; ring
        exact hqP.not_isUnit (hne.isUnit_of_dvd' hqn hqe)
  have hS2 : ∀ p ∈ 2 :: S, p.Prime := by
    intro p hp
    rcases List.mem_cons.mp hp with rfl | hp
    · exact Nat.prime_two
    · exact hS p hp
  obtain ⟨u, hu, w, hkw⟩ := strip_all (2 :: S) hS2 k.natAbs (Int.natAbs_ne_zero.mpr hk0) hall
  have hz1 : ∃ r : ℤ, (r = u ∨ r = -u) ∧ ∃ β' : Z2, z = (r : Z2) * β' ^ 2 := by
    rcases Int.natAbs_eq k with hk | hk
    · exact ⟨u, Or.inl rfl, (w : Z2) * β, by rw [hzk, hk, hkw]; push_cast; ring⟩
    · exact ⟨-u, Or.inr rfl, (w : Z2) * β, by rw [hzk, hk, hkw]; push_cast; ring⟩
  obtain ⟨r, hr, β', hz2⟩ := hz1
  have hu' : u ∈ prods S ∨ ∃ u' ∈ prods S, u = 2 * u' := by
    simp only [prods, List.mem_append, List.mem_map] at hu
    rcases hu with hu | ⟨u', hu', rfl⟩
    · exact Or.inl hu
    · exact Or.inr ⟨u', hu', rfl⟩
  have h2s : (2 : Z2) = Zsqrtd.sqrtd * Zsqrtd.sqrtd := by ext <;> simp
  rcases hu' with hu' | ⟨u', hu', rfl⟩
  · refine ⟨r, ?_, β', hz2⟩
    rcases hr with rfl | rfl
    · exact List.mem_append_left _ (List.mem_map_of_mem (f := fun v : ℕ => (v : ℤ)) hu')
    · exact List.mem_append_right _ (List.mem_map_of_mem (f := fun v : ℕ => -(v : ℤ)) hu')
  · rcases hr with rfl | rfl
    · refine ⟨(u' : ℤ), List.mem_append_left _ (List.mem_map_of_mem (f := fun v : ℕ => (v : ℤ)) hu'),
        Zsqrtd.sqrtd * β', ?_⟩
      rw [hz2]; push_cast
      linear_combination ((u' : Z2) * β' ^ 2) * h2s
    · refine ⟨-(u' : ℤ),
        List.mem_append_right _ (List.mem_map_of_mem (f := fun v : ℕ => -(v : ℤ)) hu'),
        Zsqrtd.sqrtd * β', ?_⟩
      rw [hz2]; push_cast
      linear_combination (-(u' : Z2) * β' ^ 2) * h2s

/-! ### 4. Local tests -/

/-- **The cluster test** (`p ∥ m'`, `p ∤ a'd`, `p` odd). -/
theorem cluster2 {Ap mp n e d u r : ℤ} {η β : Z2} {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64)
    {c1 : ℤ} (hcp : mp = p * c1) (hcp2 : ¬ (p : ℤ) ∣ c1) (hA : ¬ (p : ℤ) ∣ Ap) (hdp : ¬ (p : ℤ) ∣ d)
    (hne : IsCoprime n e) (hn : n = d * u ^ 2) (hη : η * star η = (d : Z2))
    (h : alpha2 Ap mp n e * star η = (r : Z2) * β ^ 2) :
    (¬ (p : ℤ) ∣ r ∧ qrI p d = true) ∨ ((p : ℤ) ∣ r ∧ qrI p (-Ap * d) = true) := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp2' : ¬ (p : ℤ) ∣ 2 := by
    intro h2
    have : p ∣ 2 := by exact_mod_cast h2
    exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp this)
  have hηn : η.norm = d := by
    have := Zsqrtd.norm_eq_mul_conj η
    rw [hη] at this
    exact_mod_cast this
  have hnorm : ((n + Ap * e ^ 2) ^ 2 - 2 * mp ^ 2 * e ^ 4) * d = (r * β.norm) ^ 2 := by
    have := congrArg Zsqrtd.norm h
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_conj, hηn, norm_alpha2, Zsqrtd.norm_mul, Zsqrtd.norm_intCast,
      sq β, Zsqrtd.norm_mul] at this
    rw [this]; ring
  by_cases hw : (p : ℤ) ∣ n + Ap * e ^ 2
  · right
    have hpe : ¬ (p : ℤ) ∣ e := by
      intro hpe
      have hpn : (p : ℤ) ∣ n := by
        have := dvd_sub hw (Dvd.dvd.mul_left (dvd_pow hpe two_ne_zero) Ap)
        convert this using 1; ring
      exact hP.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
    have hpu : ¬ (p : ℤ) ∣ u := by
      intro hpu
      have hpn : (p : ℤ) ∣ n := by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hpu two_ne_zero) d
      have h3 : (p : ℤ) ∣ Ap * e ^ 2 := by
        have := dvd_sub hw hpn; convert this using 1; ring
      rcases hP.dvd_or_dvd h3 with hh | hh
      · exact hA hh
      · exact hpe (hP.dvd_of_dvd_pow hh)
    refine ⟨?_, qrI_of_dvd hp hp2 hp64 (w := e) (m := d * u) ?_ ?_⟩
    · by_contra hr
      obtain ⟨W, hW⟩ := hw
      set α₁ : Z2 := ⟨W, -(c1 * e ^ 2)⟩ with hα₁
      have hαp : alpha2 Ap mp n e = ((p : ℤ) : Z2) * α₁ := by
        ext
        · simp only [alpha2, hα₁, Zsqrtd.re_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
          rw [hW]; ring
        · simp only [alpha2, hα₁, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
          rw [hcp]; ring
      have hdiv' : ((p : ℤ) : Z2) ∣ (r : Z2) * β ^ 2 := by
        rw [← h, hαp, mul_assoc]; exact Dvd.intro _ rfl
      obtain ⟨β₁, hβ₁⟩ := split_beta2 hP hp2' hr hdiv'
      have h2 : alpha2 Ap mp n e * star η =
          ((p : ℤ) : Z2) * (((p : ℤ) : Z2) * ((r : Z2) * β₁ ^ 2)) := by
        rw [h, hβ₁]; ring
      rw [hαp, mul_assoc] at h2
      have h3 := cancel_int2 (Int.natCast_ne_zero.mpr hp.ne_zero) h2
      have h4 : ((p : ℤ) : Z2) ∣ α₁ * star η := ⟨_, h3⟩
      obtain ⟨-, h5⟩ := dvd_mul_d2 hη h4
      simp only [hα₁] at h5
      have h6 : (p : ℤ) ∣ c1 * e ^ 2 * d := by
        have := dvd_neg.mpr h5; convert this using 1; ring
      rcases hP.dvd_or_dvd h6 with hh | hh
      · rcases hP.dvd_or_dvd hh with hh' | hh'
        · exact hcp2 hh'
        · exact hpe (hP.dvd_of_dvd_pow hh')
      · exact hdp hh
    · have : (d * u) ^ 2 - -Ap * d * e ^ 2 = d * (n + Ap * e ^ 2) := by rw [hn]; ring
      rw [this]; exact Dvd.dvd.mul_left hw d
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · exact hdp hh'
      · exact hpu hh'
  · left
    have key : (p : ℤ) ∣ (r * β.norm) ^ 2 - d * (n + Ap * e ^ 2) ^ 2 := by
      rw [← hnorm]
      have : ((n + Ap * e ^ 2) ^ 2 - 2 * mp ^ 2 * e ^ 4) * d - d * (n + Ap * e ^ 2) ^ 2 =
          (p : ℤ) * (-2 * c1 * mp * e ^ 4 * d) := by rw [hcp]; ring
      rw [this]; exact dvd_mul_right _ _
    have hm : ¬ (p : ℤ) ∣ r * β.norm := by
      intro hh
      have h1 : (p : ℤ) ∣ d * (n + Ap * e ^ 2) ^ 2 := by
        have := dvd_sub (dvd_pow hh two_ne_zero) key
        convert this using 1; ring
      rcases hP.dvd_or_dvd h1 with hh' | hh'
      · exact hdp hh'
      · exact hw (hP.dvd_of_dvd_pow hh')
    refine ⟨fun hr => hm (Dvd.dvd.mul_right hr _), ?_⟩
    exact qrI_of_dvd hp hp2 hp64 (w := n + Ap * e ^ 2) key hm

/-- **The test at a split prime with `π ∣ θ`, `ρ ∤ θ`**. -/
theorem typeI2 {Ap mp n e d u r : ℤ} {η β : Z2} {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {rρ rπ : ℤ} (hρ : (p : ℤ) ∣ rρ * rρ - 2)
    (hπ : (p : ℤ) ∣ rπ * rπ - 2) (hθπ : (p : ℤ) ∣ -Ap + mp * rπ) (hθρ : ¬ (p : ℤ) ∣ -Ap + mp * rρ)
    (hηρ : ¬ (p : ℤ) ∣ iota2 rρ (star η)) (hηπ : ¬ (p : ℤ) ∣ d → ¬ (p : ℤ) ∣ iota2 rπ (star η))
    (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : alpha2 Ap mp n e * star η = (r : Z2) * β ^ 2) :
    qrI p (r * iota2 rρ (star η) * (Ap - mp * rρ)) = true ∨
      qrI p (r * iota2 rπ (star η) * d) = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  by_cases hpn : (p : ℤ) ∣ n
  · left
    have hpe : ¬ (p : ℤ) ∣ e := fun hpe => hP.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
    have key := iota2_key (p := (p : ℤ)) hρ h
    rw [iota2_alpha] at key
    set θ := -Ap + mp * rρ with hθdef
    set c := iota2 rρ (star η)
    refine qrI_of_dvd hp hp2 hp64 (w := iota2 rρ β) (m := θ * e * c) ?_ ?_
    · have e1 : (θ * e * c) ^ 2 - r * c * (Ap - mp * rρ) * iota2 rρ β ^ 2 =
          θ * c ^ 2 * n + θ * c * (r * iota2 rρ β ^ 2 - (n - θ * e ^ 2) * c) := by
        have : Ap - mp * rρ = -θ := by rw [hθdef]; ring
        rw [this]; ring
      rw [e1]
      exact dvd_add (Dvd.dvd.mul_left hpn _)
        (Dvd.dvd.mul_left (Int.ModEq.dvd key.symm) _)
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · rcases hP.dvd_or_dvd hh' with h3 | h3
        · exact hθρ h3
        · exact hpe h3
      · exact hηρ hh'
  · right
    have hpd : ¬ (p : ℤ) ∣ d := fun hh => hpn (by rw [hn]; exact Dvd.dvd.mul_right hh _)
    have hpu : ¬ (p : ℤ) ∣ u := fun hh =>
      hpn (by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hh two_ne_zero) d)
    have key := iota2_key (p := (p : ℤ)) hπ h
    rw [iota2_alpha] at key
    set θ := -Ap + mp * rπ
    set c := iota2 rπ (star η)
    refine qrI_of_dvd hp hp2 hp64 (w := iota2 rπ β) (m := c * d * u) ?_ ?_
    · have e1 : (c * d * u) ^ 2 - r * c * d * iota2 rπ β ^ 2 =
          c * d * ((n - θ * e ^ 2) * c - r * iota2 rπ β ^ 2) + c * d * (θ * e ^ 2 * c) := by
        rw [hn]; ring
      rw [e1]
      exact dvd_add (Dvd.dvd.mul_left (Int.ModEq.dvd key) _)
        (Dvd.dvd.mul_left (Dvd.dvd.mul_right (Dvd.dvd.mul_right hθπ _) _) _)
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · rcases hP.dvd_or_dvd hh' with h3 | h3
        · exact hηπ hpd h3
        · exact hpd h3
      · exact hpu hh'

/-- **The test at `p ∣ a'`, `p ∣ m'`** (`a' = p A1`, `m' = p c1`, `ι_ρ(θ/p) = −A1 + c1ρ` a unit). -/
theorem typeIV2 {Ap mp n e d u r : ℤ} {η β : Z2} {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {ρ A1 c1 : ℤ} (hρ : (p : ℤ) ∣ ρ * ρ - 2) (hA : Ap = p * A1)
    (hc : mp = p * c1) (hθ : ¬ (p : ℤ) ∣ -A1 + c1 * ρ) (hdp : ¬ (p : ℤ) ∣ d)
    (hηρ : ¬ (p : ℤ) ∣ iota2 ρ (star η)) (hη : η * star η = (d : Z2))
    (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : alpha2 Ap mp n e * star η = (r : Z2) * β ^ 2) :
    qrI p (r * iota2 ρ (star η) * d) = true ∨
      ((p : ℤ) ∣ r ∧ qrI p (r / p * iota2 ρ (star η) * (A1 - c1 * ρ)) = true) := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp2' : ¬ (p : ℤ) ∣ 2 := by
    intro h2
    have : p ∣ 2 := by exact_mod_cast h2
    exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp this)
  have hp0 : (p : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hp.ne_zero
  by_cases hpn : (p : ℤ) ∣ n
  · right
    have hpe : ¬ (p : ℤ) ∣ e := fun hpe => hP.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
    have hpu : (p : ℤ) ∣ u := by
      rw [hn] at hpn
      rcases hP.dvd_or_dvd hpn with hh | hh
      · exact absurd hh hdp
      · exact hP.dvd_of_dvd_pow hh
    obtain ⟨u₁, hu₁⟩ := hpu
    set α₁ : Z2 := ⟨(p : ℤ) * d * u₁ ^ 2 + A1 * e ^ 2, -(c1 * e ^ 2)⟩ with hα₁
    have hαp : alpha2 Ap mp n e = ((p : ℤ) : Z2) * α₁ := by
      ext
      · simp only [alpha2, hα₁, Zsqrtd.re_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hn, hu₁, hA]; ring
      · simp only [alpha2, hα₁, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hc]; ring
    have hiα : iota2 ρ α₁ = (p : ℤ) * (d * u₁ ^ 2) - (-A1 + c1 * ρ) * e ^ 2 := by
      simp only [iota2, hα₁]; ring
    have hpr : (p : ℤ) ∣ r := by
      by_contra hr
      have hdiv : ((p : ℤ) : Z2) ∣ (r : Z2) * β ^ 2 := by
        rw [← h, hαp, mul_assoc]; exact Dvd.intro _ rfl
      obtain ⟨β₁, hβ₁⟩ := split_beta2 hP hp2' hr hdiv
      have h2 : alpha2 Ap mp n e * star η =
          ((p : ℤ) : Z2) * (((p : ℤ) : Z2) * ((r : Z2) * β₁ ^ 2)) := by
        rw [h, hβ₁]; ring
      rw [hαp, mul_assoc] at h2
      have h3 := cancel_int2 hp0 h2
      have h4 : ((p : ℤ) : Z2) ∣ α₁ * star η := ⟨_, h3⟩
      obtain ⟨h5, h6⟩ := dvd_mul_d2 hη h4
      simp only [hα₁] at h5 h6
      -- `p ∣ α₁` componentwise (`p ∤ d`), so `p ∣ ι_ρ(α₁) ≡ −(−A1 + c1ρ)e²`
      have h5' : (p : ℤ) ∣ (p : ℤ) * d * u₁ ^ 2 + A1 * e ^ 2 := by
        rcases hP.dvd_or_dvd h5 with hh | hh
        · exact hh
        · exact absurd hh hdp
      have h6' : (p : ℤ) ∣ -(c1 * e ^ 2) := by
        rcases hP.dvd_or_dvd h6 with hh | hh
        · exact hh
        · exact absurd hh hdp
      have h7 : (p : ℤ) ∣ (-A1 + c1 * ρ) * e ^ 2 := by
        have h8 : (p : ℤ) ∣ (p : ℤ) * d * u₁ ^ 2 := ⟨d * u₁ ^ 2, by ring⟩
        have := dvd_sub (dvd_sub h8 h5') (Dvd.dvd.mul_right h6' ρ)
        convert this using 1; ring
      rcases hP.dvd_or_dvd h7 with hh | hh
      · exact hθ hh
      · exact hpe (hP.dvd_of_dvd_pow hh)
    refine ⟨hpr, ?_⟩
    obtain ⟨r₁, hr₁⟩ := hpr
    have hrp : r / p = r₁ := by rw [hr₁]; exact Int.mul_ediv_cancel_left _ hp0
    rw [hrp]
    have h2 : ((p : ℤ) : Z2) * (α₁ * star η) = ((p : ℤ) : Z2) * ((r₁ : Z2) * β ^ 2) := by
      rw [← mul_assoc, ← hαp, h, hr₁]; push_cast; ring
    have h3 := cancel_int2 hp0 h2
    have key := iota2_key (p := (p : ℤ)) hρ h3
    rw [hiα] at key
    refine qrI_of_dvd hp hp2 hp64 (w := iota2 ρ β) (m := iota2 ρ (star η) * (A1 - c1 * ρ) * e) ?_ ?_
    · have e1 : (iota2 ρ (star η) * (A1 - c1 * ρ) * e) ^ 2 -
          r₁ * iota2 ρ (star η) * (A1 - c1 * ρ) * iota2 ρ β ^ 2 =
          iota2 ρ (star η) * (A1 - c1 * ρ) * (((p : ℤ) * (d * u₁ ^ 2) - (-A1 + c1 * ρ) * e ^ 2) *
            iota2 ρ (star η) - r₁ * iota2 ρ β ^ 2) -
          iota2 ρ (star η) * (A1 - c1 * ρ) * ((p : ℤ) * (d * u₁ ^ 2 * iota2 ρ (star η))) := by
        ring
      rw [e1]
      exact dvd_sub (Dvd.dvd.mul_left (Int.ModEq.dvd key) _)
        (Dvd.dvd.mul_left (dvd_mul_right _ _) _)
    · intro hh
      have hθ' : ¬ (p : ℤ) ∣ A1 - c1 * ρ := fun hh' => hθ (by
        have := dvd_neg.mpr hh'; convert this using 1; ring)
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · rcases hP.dvd_or_dvd hh' with h3 | h3
        · exact hηρ h3
        · exact hθ' h3
      · exact hpe hh'
  · left
    have hpu : ¬ (p : ℤ) ∣ u := fun hh =>
      hpn (by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hh two_ne_zero) d)
    have key := iota2_key (p := (p : ℤ)) hρ h
    rw [iota2_alpha] at key
    refine qrI_of_dvd hp hp2 hp64 (w := iota2 ρ β) (m := iota2 ρ (star η) * d * u) ?_ ?_
    · have e1 : (iota2 ρ (star η) * d * u) ^ 2 - r * iota2 ρ (star η) * d * iota2 ρ β ^ 2 =
          iota2 ρ (star η) * d * ((n - (-Ap + mp * ρ) * e ^ 2) * iota2 ρ (star η) -
            r * iota2 ρ β ^ 2) +
            iota2 ρ (star η) * d * ((-Ap + mp * ρ) * e ^ 2 * iota2 ρ (star η)) := by
        rw [hn]; ring
      rw [e1]
      have hθp : (p : ℤ) ∣ -Ap + mp * ρ := by
        rw [hA, hc]; exact ⟨-A1 + c1 * ρ, by ring⟩
      exact dvd_add (Dvd.dvd.mul_left (Int.ModEq.dvd key) _)
        (Dvd.dvd.mul_left (Dvd.dvd.mul_right (Dvd.dvd.mul_right hθp _) _) _)
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · rcases hP.dvd_or_dvd hh' with h3 | h3
        · exact hηρ h3
        · exact hdp h3
      · exact hpu hh'

/-- The conjugate real embedding `√2 ↦ −√2`. -/
noncomputable def sig2 : Z2 →+* ℝ :=
  Zsqrtd.lift ⟨-Real.sqrt 2, by rw [neg_mul_neg, Real.mul_self_sqrt (by norm_num)]; norm_num⟩

theorem sig2_apply (z : Z2) : sig2 z = (z.re : ℝ) + (z.im : ℝ) * (-Real.sqrt 2) :=
  Zsqrtd.lift_apply_apply _ _

/-- **The real place**: with `n > 0`, `a', m' ≥ 0` and `σ(η̄) > 0`, `r > 0`. -/
theorem real2 {Ap mp n e r : ℤ} {η β : Z2} (hn : 0 < n) (hA : 0 ≤ Ap) (hm : 0 ≤ mp)
    (hη1 : 0 < (star η).re) (hη2 : (star η).im ≤ 0)
    (h : alpha2 Ap mp n e * star η = (r : Z2) * β ^ 2) : 0 < r := by
  have hs : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg 2
  have hnR : (0 : ℝ) < n := by exact_mod_cast hn
  have hAR : (0 : ℝ) ≤ Ap := by exact_mod_cast hA
  have hmR : (0 : ℝ) ≤ mp := by exact_mod_cast hm
  have hη1R : (0 : ℝ) < (star η).re := by exact_mod_cast hη1
  have hη2R : ((star η).im : ℝ) ≤ 0 := by exact_mod_cast hη2
  have hα' : 0 < sig2 (alpha2 Ap mp n e) := by
    rw [sig2_apply]
    simp only [alpha2]
    push_cast
    nlinarith [mul_nonneg hAR (sq_nonneg (e : ℝ)), mul_nonneg (mul_nonneg hmR (sq_nonneg (e : ℝ))) hs]
  have hη' : 0 < sig2 (star η) := by
    rw [sig2_apply]
    nlinarith [mul_nonneg_of_nonpos_of_nonpos hη2R (neg_nonpos.mpr hs)]
  have h1 : sig2 (alpha2 Ap mp n e) * sig2 (star η) = (r : ℝ) * sig2 β ^ 2 := by
    rw [← map_mul, h, map_mul, map_pow, map_intCast]
  have hprod := mul_pos hα' hη'
  rw [h1] at hprod
  by_contra hr
  have hr' : (r : ℝ) ≤ 0 := by exact_mod_cast not_lt.mp hr
  have := mul_nonpos_of_nonpos_of_nonneg hr' (sq_nonneg (sig2 β))
  linarith

/-! ### 5. Residues modulo `64` -/

/-- The key of `(a, b)` modulo `64`: `64·(a mod 64) + (b mod 64) < 4096`. -/
def key64 (a b : ℤ) : ℕ := (64 * (a % 64) + b % 64).toNat

/-- The squares of `ℤ[√2]` modulo `64` as a bit mask: bit `key64 (x² + 2y²) (2xy)` for `x, y < 32`. -/
def sqMask : ℕ :=
  (List.range 32).foldl (fun m x => (List.range 32).foldl (fun m y =>
    m ||| 1 <<< key64 ((x : ℤ) * x + 2 * ((y : ℤ) * y)) (2 * ((x : ℤ) * y))) m) 0

theorem sqMask_ok : ∀ x : ℕ, x < 32 → ∀ y : ℕ, y < 32 →
    sqMask.testBit (key64 ((x : ℤ) * x + 2 * ((y : ℤ) * y)) (2 * ((x : ℤ) * y))) = true := by
  decide +kernel

/-- `z` is a square modulo `64` (one bit of `sqMask`). -/
def sq64 (z : Z2) : Bool := sqMask.testBit (key64 z.re z.im)

theorem sq64_of {z γ : Z2} (h : (64 : ℤ) ∣ (z - γ ^ 2).re ∧ (64 : ℤ) ∣ (z - γ ^ 2).im) :
    sq64 z = true := by
  obtain ⟨h1, h2⟩ := h
  rw [Zsqrtd.re_sub, sq_re2] at h1
  rw [Zsqrtd.im_sub, sq_im2] at h2
  set x := γ.re % 32 with hx
  set y := γ.im % 32 with hy
  have hx0 : 0 ≤ x := Int.emod_nonneg _ (by norm_num)
  have hx1 : x < 32 := Int.emod_lt_of_pos _ (by norm_num)
  have hy0 : 0 ≤ y := Int.emod_nonneg _ (by norm_num)
  have hy1 : y < 32 := Int.emod_lt_of_pos _ (by norm_num)
  obtain ⟨kx, hkx⟩ : (32 : ℤ) ∣ γ.re - x := (Int.mod_modEq γ.re 32).dvd
  obtain ⟨ky, hky⟩ : (32 : ℤ) ∣ γ.im - y := (Int.mod_modEq γ.im 32).dvd
  have ex : γ.re = x + 32 * kx := by linarith
  have ey : γ.im = y + 32 * ky := by linarith
  have hd1 : (64 : ℤ) ∣ x * x + 2 * (y * y) - z.re := by
    have : x * x + 2 * (y * y) - z.re = -(z.re - (γ.re * γ.re + 2 * (γ.im * γ.im))) +
        64 * (-(x * kx + 16 * kx * kx + 2 * y * ky + 32 * ky * ky)) := by rw [ex, ey]; ring
    rw [this]
    exact dvd_add (dvd_neg.mpr h1) (dvd_mul_right _ _)
  have hd2 : (64 : ℤ) ∣ 2 * (x * y) - z.im := by
    have : 2 * (x * y) - z.im = -(z.im - 2 * (γ.re * γ.im)) +
        64 * (-(x * ky + kx * y + 32 * kx * ky)) := by rw [ex, ey]; ring
    rw [this]
    exact dvd_add (dvd_neg.mpr h2) (dvd_mul_right _ _)
  have e1 : z.re % 64 = (x * x + 2 * (y * y)) % 64 :=
    (Int.modEq_iff_dvd.mpr hd1 : z.re ≡ x * x + 2 * (y * y) [ZMOD 64])
  have e2 : z.im % 64 = (2 * (x * y)) % 64 :=
    (Int.modEq_iff_dvd.mpr hd2 : z.im ≡ 2 * (x * y) [ZMOD 64])
  have hk := sqMask_ok x.toNat (by omega) y.toNat (by omega)
  rw [Int.toNat_of_nonneg hx0, Int.toNat_of_nonneg hy0] at hk
  have hkey : key64 z.re z.im = key64 (x * x + 2 * (y * y)) (2 * (x * y)) := by
    unfold key64; rw [e1, e2]
  unfold sq64
  rw [hkey]
  exact hk

/-- The residue test at `2`: for some `u` with `e = 1`, or some even `e` with `u = 1`, `α·η̄·r` is a
square modulo `64`. -/
def t64 (Ap mp d : ℤ) (η : Z2) (r : ℤ) : Bool :=
  ((List.range 64).any fun u => sq64 (alpha2 Ap mp (d * ((u : ℤ) * u)) 1 * star η * (r : Z2))) ||
    ((List.range 32).any fun k => sq64 (alpha2 Ap mp d (2 * (k : ℤ)) * star η * (r : Z2)))

theorem odd_pow16 (t : ℤ) (ht : t % 2 = 1) : t ^ 16 % 64 = 1 := by
  have h0 : 0 ≤ t % 64 := Int.emod_nonneg _ (by norm_num)
  have h1 : t % 64 < 64 := Int.emod_lt_of_pos _ (by norm_num)
  have h2 : (t % 64) % 2 = 1 := by omega
  have e : t ^ 16 % 64 = (t % 64) ^ 16 % 64 := ((Int.mod_modEq t 64).pow 16).symm
  rw [e]
  have key : ∀ k : ℕ, k < 64 → (k : ℤ) % 2 = 1 → ((k : ℤ)) ^ 16 % 64 = 1 := by decide +kernel
  obtain ⟨k, hk⟩ := Int.eq_ofNat_of_zero_le h0
  rw [hk] at h1 h2 ⊢
  exact key k (by omega) h2

theorem alpha2_scale (Ap mp n e lm : ℤ) :
    ((lm : ℤ) : Z2) ^ 2 * alpha2 Ap mp n e = alpha2 Ap mp (lm ^ 2 * n) (lm * e) := by
  ext <;> simp only [alpha2, sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast] <;>
    ring

theorem sq16_mod {t : ℤ} (ht : t % 2 = 1) : (t ^ 15 * t) ^ 2 ≡ 1 [ZMOD 64] := by
  unfold Int.ModEq
  have : (t ^ 15 * t) ^ 2 = t ^ 16 * t ^ 16 := by ring
  rw [this, Int.mul_emod, odd_pow16 t ht]
  norm_num

/-- **Soundness of `t64`**. -/
theorem t64_of {Ap mp n e d u r : ℤ} {η β : Z2} (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : alpha2 Ap mp n e * star η = (r : Z2) * β ^ 2) : t64 Ap mp d η r = true := by
  have hsq : ∀ {lm : ℤ} {z : Z2}, ((64 : ℤ) : Z2) ∣ z - (lm : Z2) ^ 2 * alpha2 Ap mp n e →
      sq64 (z * star η * (r : Z2)) = true := by
    intro lm z hz
    apply sq64_of (γ := (lm : Z2) * (r : Z2) * β)
    have e1 : z * star η * (r : Z2) - ((lm : Z2) * (r : Z2) * β) ^ 2 =
        (z - (lm : Z2) ^ 2 * alpha2 Ap mp n e) * (star η * (r : Z2)) +
          (lm : Z2) ^ 2 * (r : Z2) * (alpha2 Ap mp n e * star η - (r : Z2) * β ^ 2) := by ring
    rw [h, sub_self, mul_zero, add_zero] at e1
    have hd : ((64 : ℤ) : Z2) ∣ z * star η * (r : Z2) - ((lm : Z2) * (r : Z2) * β) ^ 2 := by
      rw [e1]; exact Dvd.dvd.mul_right hz _
    exact (Zsqrtd.intCast_dvd 64 _).mp hd
  unfold t64
  rw [Bool.or_eq_true, List.any_eq_true, List.any_eq_true]
  by_cases he : e % 2 = 1
  · left
    set lm := e ^ 15 with hlm
    have h2' : (lm * e) ^ 2 ≡ 1 [ZMOD 64] := by rw [hlm]; exact sq16_mod he
    obtain ⟨q2, hq2⟩ : (64 : ℤ) ∣ (lm * e) ^ 2 - 1 := h2'.symm.dvd
    set v := (lm * u) % 64 with hv
    have hv0 : 0 ≤ v := Int.emod_nonneg _ (by norm_num)
    have hv1 : v < 64 := Int.emod_lt_of_pos _ (by norm_num)
    obtain ⟨q1, hq1⟩ : (64 : ℤ) ∣ lm * u - v := (Int.mod_modEq (lm * u) 64).dvd
    have hvu : v = lm * u - 64 * q1 := by linarith
    have hle : (lm * e) ^ 2 = 1 + 64 * q2 := by linarith
    refine ⟨v.toNat, List.mem_range.mpr (by omega), ?_⟩
    rw [Int.toNat_of_nonneg hv0]
    apply hsq (lm := lm)
    rw [alpha2_scale, Zsqrtd.intCast_dvd]
    simp only [alpha2, Zsqrtd.re_sub, Zsqrtd.im_sub]
    rw [hn]
    constructor
    · refine ⟨-d * q1 * (v + lm * u) - Ap * q2, ?_⟩
      linear_combination (d * (v + lm * u)) * hvu - Ap * hle
    · refine ⟨mp * q2, ?_⟩
      linear_combination mp * hle
  · right
    have he0 : e % 2 = 0 := by omega
    have hu1 : u % 2 = 1 := by
      by_contra hu
      have hu0 : u % 2 = 0 := by omega
      have h2u : (2 : ℤ) ∣ u := Int.dvd_of_emod_eq_zero hu0
      have h2n : (2 : ℤ) ∣ n := by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow h2u two_ne_zero) d
      exact Int.prime_two.not_isUnit (hne.isUnit_of_dvd' h2n (Int.dvd_of_emod_eq_zero he0))
    set lm := u ^ 15 with hlm
    have h2' : (lm * u) ^ 2 ≡ 1 [ZMOD 64] := by rw [hlm]; exact sq16_mod hu1
    obtain ⟨q2, hq2⟩ : (64 : ℤ) ∣ (lm * u) ^ 2 - 1 := h2'.symm.dvd
    set v := (lm * e) % 64 with hv
    have hv0 : 0 ≤ v := Int.emod_nonneg _ (by norm_num)
    have hv1 : v < 64 := Int.emod_lt_of_pos _ (by norm_num)
    obtain ⟨q1, hq1⟩ : (64 : ℤ) ∣ lm * e - v := (Int.mod_modEq (lm * e) 64).dvd
    have hve : v = lm * e - 64 * q1 := by linarith
    have hlu : (lm * u) ^ 2 = 1 + 64 * q2 := by linarith
    obtain ⟨e₁, he₁⟩ : (2 : ℤ) ∣ e := Int.dvd_of_emod_eq_zero he0
    have hv2 : v = 2 * (lm * e₁ - 32 * q1) := by rw [hve, he₁]; ring
    set w := lm * e₁ - 32 * q1 with hw
    have hw0 : 0 ≤ w := by omega
    have hw1 : w < 32 := by omega
    refine ⟨w.toNat, List.mem_range.mpr (by omega), ?_⟩
    rw [Int.toNat_of_nonneg hw0, ← hv2]
    apply hsq (lm := lm)
    rw [alpha2_scale, Zsqrtd.intCast_dvd]
    simp only [alpha2, Zsqrtd.re_sub, Zsqrtd.im_sub]
    rw [hn]
    constructor
    · refine ⟨-d * q2 - Ap * q1 * (v + lm * e), ?_⟩
      linear_combination (-d) * hlu + (Ap * (v + lm * e)) * hve
    · refine ⟨mp * q1 * (v + lm * e), ?_⟩
      linear_combination (-mp * (v + lm * e)) * hve

end LeanRank.Sqrt2Descent

#print axioms LeanRank.Sqrt2Descent.iota2_mul
#print axioms LeanRank.Sqrt2Descent.pyth2_prim
#print axioms LeanRank.Sqrt2Descent.pyth2
#print axioms LeanRank.Sqrt2Descent.descent2'
#print axioms LeanRank.Sqrt2Descent.cluster2
#print axioms LeanRank.Sqrt2Descent.typeI2
#print axioms LeanRank.Sqrt2Descent.typeIV2
#print axioms LeanRank.Sqrt2Descent.real2
#print axioms LeanRank.Sqrt2Descent.sqMask_ok
#print axioms LeanRank.Sqrt2Descent.sq64_of
#print axioms LeanRank.Sqrt2Descent.t64_of
