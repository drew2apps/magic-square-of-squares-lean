import LeanRank.Sqrt2Descent

/-!
# A full 2-descent over `ℚ × ℚ(√D)` for any squarefree `D`: the `ℤ[√D]` pieces

Written by an AI model (k12, run 18); not read by a person.  Generalises K8's `GaussDescent` (`D = −1`) and
`Sqrt2Descent` (`D = 2`) to one ring `ℤ[√D] = Zsqrtd D` (used only as a commutative ring with explicit
components: no unique factorisation, no units, no class group).

For `E : y² = x(x² + ax + b)` with `a² − 4b = f²D`, a rational point with `x = n/e²` (`n, e` coprime) gives
`α = (2n + ae²) − fe²·√D` (`alpha`), with `ι(α) = 2e²(x − θ)` for the root `θ = (−a + f√D)/2` of `x² + ax + b`,
and `N(α) = 4(n² + ane² + be⁴)`.  The classes:
* `h90` (Hilbert's Theorem 90, by hand): if `N(z)` is a square, `k·z = β²` for an integer `k ≠ 0`;
* `reduce`: `k` can be taken without square factors (`D` without square factors);
* `prime_of_k`: a prime factor of such a `k` divides `2·D·d·c·f`, where `N(η) = d·c²` and `z = α·η̄`;
* `descentQ`: hence `k·α·η̄ = β²` with `k` in an explicit list (`cands`), normalised by one prime `q₀ ∣ D`
  (`k` prime to `q₀`) or, for `D = −1`, by the sign (`k > 0`).
So the class of `x − θ` in `Kˣ/(Kˣ)²` is that of `2·k·d·η` (`QuadCert.lean`).  Local tests on `(d, k)`, each
with a soundness theorem:
* `eqT` (an odd prime `p`, residue maps `ι_s`, `s² ≡ D`): Euler's criterion in each of the cases `p ∣ e`,
  `p ∣ u`, `p ∤ ue` (generalises K8's `typeI`);
* `clT` (`p ∥ f`): K8's `cluster`;
* `t4T` (`p ∣ a`, `p ∣ f`, `θ/p` a unit at `ι_s`): K8's `typeIV` and `typeIV2`;
* `reT` (the real place, `D > 0`): the trace of `k·α·η̄` is positive;
* `tMT` (residues modulo `M = 2H`, a power of `2`, a square mask of `ℤ[√D]/M`): K8's `t64`;
* `tPT` (residues modulo a power `M` of any prime `p`, the full square table of `ℤ[√D]/M`).
-/

open LeanRank.RankZeroGen (prods classesOf)
open LeanRank.GaussDescent (qrI qrI_of_dvd strip_all not_dvd_of_emod)

namespace LeanRank.QuadDescent

variable {D : ℤ}

/-! ### 1. Components, residue maps -/

theorem re_sq (β : Zsqrtd D) : (β ^ 2).re = β.re * β.re + D * (β.im * β.im) := by
  rw [sq, Zsqrtd.re_mul]; ring

theorem im_sq (β : Zsqrtd D) : (β ^ 2).im = 2 * (β.re * β.im) := by
  rw [sq, Zsqrtd.im_mul]; ring

theorem re_icm (k : ℤ) (z : Zsqrtd D) : ((k : Zsqrtd D) * z).re = k * z.re := by
  simp [Zsqrtd.re_mul]

theorem im_icm (k : ℤ) (z : Zsqrtd D) : ((k : Zsqrtd D) * z).im = k * z.im := by
  simp [Zsqrtd.im_mul]

/-- `ι_s(z) = re z + s · im z` (a ring map `ℤ[√D] → ℤ/p` when `s² ≡ D`). -/
def iq (s : ℤ) (z : Zsqrtd D) : ℤ := z.re + z.im * s

theorem iq_mul {p s : ℤ} (hs : p ∣ s * s - D) (z w : Zsqrtd D) :
    iq s (z * w) ≡ iq s z * iq s w [ZMOD p] := by
  apply Int.modEq_iff_dvd.mpr
  have : iq s z * iq s w - iq s (z * w) = z.im * w.im * (s * s - D) := by
    simp only [iq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
  rw [this]
  exact Dvd.dvd.mul_left hs _

theorem iq_intCast (s k : ℤ) : iq s ((k : Zsqrtd D)) = k := by simp [iq]

/-- From `k·(a·c) = β²`: `k·ι(a)·ι(c) ≡ ι(β)²`. -/
theorem iq_key {p s : ℤ} (hs : p ∣ s * s - D) {k : ℤ} {a c β : Zsqrtd D}
    (h : (k : Zsqrtd D) * (a * c) = β ^ 2) :
    k * (iq s a * iq s c) ≡ iq s β ^ 2 [ZMOD p] := by
  have h1 := iq_mul hs (k : Zsqrtd D) (a * c)
  have h2 := iq_mul hs a c
  have h3 := iq_mul hs β β
  rw [h, iq_intCast] at h1
  calc k * (iq s a * iq s c) ≡ k * iq s (a * c) [ZMOD p] := h2.symm.mul_left k
    _ ≡ iq s (β ^ 2) [ZMOD p] := h1.symm
    _ = iq s (β * β) := by rw [sq]
    _ ≡ iq s β * iq s β [ZMOD p] := h3
    _ = iq s β ^ 2 := by ring

/-- `α = (2n + ae²) − fe²·√D`. -/
def alpha (a f n e : ℤ) : Zsqrtd D := ⟨2 * n + a * e ^ 2, -(f * e ^ 2)⟩

theorem norm_alpha (a f n e : ℤ) :
    (alpha (D := D) a f n e).norm = (2 * n + a * e ^ 2) ^ 2 - D * (f * e ^ 2) ^ 2 := by
  simp only [alpha, Zsqrtd.norm_def]; ring

theorem iq_alpha (a f n e s : ℤ) : iq s (alpha (D := D) a f n e) = 2 * n + (a - f * s) * e ^ 2 := by
  simp only [iq, alpha]; ring

/-! ### 2. Divisibility -/

theorem not_dvd_two {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) : ¬ (p : ℤ) ∣ 2 := by
  intro h2
  have : p ∣ 2 := by exact_mod_cast h2
  exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp this)

/-- An odd prime `p ∤ D` dividing both components of `β²` divides both components of `β`. -/
theorem dvd_of_dvd_sq {p : ℤ} (hp : Prime p) (hp2 : ¬ p ∣ 2) (hpD : ¬ p ∣ D) {β : Zsqrtd D}
    (h1 : p ∣ (β ^ 2).re) (h2 : p ∣ (β ^ 2).im) : p ∣ β.re ∧ p ∣ β.im := by
  rw [re_sq] at h1
  rw [im_sq] at h2
  rcases hp.dvd_or_dvd h2 with h | h
  · exact absurd h hp2
  rcases hp.dvd_or_dvd h with h | h
  · refine ⟨h, ?_⟩
    have : p ∣ D * (β.im * β.im) := by
      have := dvd_sub h1 (Dvd.dvd.mul_right h β.re); convert this using 1; ring
    rcases hp.dvd_or_dvd this with hh | hh
    · exact absurd hh hpD
    · exact (hp.dvd_or_dvd hh).elim id id
  · refine ⟨?_, h⟩
    have : p ∣ β.re * β.re := by
      have := dvd_sub h1 (Dvd.dvd.mul_left (Dvd.dvd.mul_right h β.im) D); convert this using 1; ring
    exact (hp.dvd_or_dvd this).elim id id

/-- `q² ∣ β²` (both components) and `q² ∤ D` give `q ∣ β`. -/
theorem dvd_of_sq_dvd_sq {q : ℕ} (hq : q.Prime) (hD : ¬ ((q : ℤ) * q ∣ D)) {β : Zsqrtd D}
    (h1 : (q : ℤ) * q ∣ (β ^ 2).re) (h2 : (q : ℤ) * q ∣ (β ^ 2).im) :
    (q : ℤ) ∣ β.re ∧ (q : ℤ) ∣ β.im := by
  have hP : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
  have hq0 : (q : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hq.ne_zero
  rw [re_sq] at h1
  rw [im_sq] at h2
  have h1' : (q : ℤ) ∣ β.re * β.re + D * (β.im * β.im) := (dvd_mul_right _ _).trans h1
  have hre : (q : ℤ) ∣ β.re := by
    by_cases him : (q : ℤ) ∣ β.im
    · have : (q : ℤ) ∣ β.re * β.re := by
        have := dvd_sub h1' (Dvd.dvd.mul_left (Dvd.dvd.mul_right him β.im) D)
        convert this using 1; ring
      exact (hP.dvd_or_dvd this).elim id id
    · have hX : (q : ℤ) ∣ β.re * β.im := by
        rcases hq.eq_two_or_odd' with rfl | hodd
        · obtain ⟨t, ht⟩ := h2
          exact ⟨t, by push_cast at ht ⊢; linarith⟩
        · have hq2 : q ≠ 2 := by
            rintro rfl
            exact absurd hodd (by decide)
          rcases hP.dvd_or_dvd ((dvd_mul_right _ _).trans h2) with h | h
          · exact absurd h (not_dvd_two hq hq2)
          · exact h
      rcases hP.dvd_or_dvd hX with h | h
      · exact h
      · exact absurd h him
  refine ⟨hre, ?_⟩
  by_contra him
  have hqq : (q : ℤ) * q ∣ D * (β.im * β.im) := by
    have := dvd_sub h1 (mul_dvd_mul hre hre); convert this using 1; ring
  have hqD : (q : ℤ) ∣ D := by
    rcases hP.dvd_or_dvd ((dvd_mul_right _ _).trans hqq) with h | h
    · exact h
    · exact absurd ((hP.dvd_or_dvd h).elim id id) him
  obtain ⟨D₁, hD₁⟩ := hqD
  have h3 : (q : ℤ) ∣ D₁ * (β.im * β.im) := by
    have e : D * (β.im * β.im) = (q : ℤ) * (D₁ * (β.im * β.im)) := by
      linear_combination (β.im * β.im) * hD₁
    rw [e] at hqq
    exact (mul_dvd_mul_iff_left hq0).mp hqq
  rcases hP.dvd_or_dvd h3 with h | h
  · exact hD (by rw [hD₁]; exact mul_dvd_mul_left _ h)
  · exact him ((hP.dvd_or_dvd h).elim id id)

/-- An odd prime `p ∤ D` with `p ∣ k`, `p² ∤ k`, `k·z = β²`: `p` divides both components of `z`. -/
theorem dvd_z_of_dvd_k {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hpD : ¬ (p : ℤ) ∣ D) {k : ℤ}
    (hk : ¬ ((p : ℤ) * p ∣ k)) (hpk : (p : ℤ) ∣ k) {z β : Zsqrtd D}
    (h : (k : Zsqrtd D) * z = β ^ 2) : (p : ℤ) ∣ z.re ∧ (p : ℤ) ∣ z.im := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hp.ne_zero
  have e1 : (β ^ 2).re = k * z.re := by rw [← h, re_icm]
  have e2 : (β ^ 2).im = k * z.im := by rw [← h, im_icm]
  obtain ⟨hr, hi⟩ := dvd_of_dvd_sq hP (not_dvd_two hp hp2) hpD
    (by rw [e1]; exact Dvd.dvd.mul_right hpk _) (by rw [e2]; exact Dvd.dvd.mul_right hpk _)
  have hpp1 : (p : ℤ) * p ∣ (β ^ 2).re := by
    rw [re_sq]; exact dvd_add (mul_dvd_mul hr hr) (Dvd.dvd.mul_left (mul_dvd_mul hi hi) D)
  have hpp2 : (p : ℤ) * p ∣ (β ^ 2).im := by
    rw [im_sq]; exact Dvd.dvd.mul_left (mul_dvd_mul hr hi) 2
  obtain ⟨k₁, rfl⟩ := hpk
  have hk₁ : ¬ (p : ℤ) ∣ k₁ := fun hh => hk (mul_dvd_mul_left _ hh)
  rw [e1, mul_assoc] at hpp1
  rw [e2, mul_assoc] at hpp2
  have h1 := (mul_dvd_mul_iff_left hp0).mp hpp1
  have h2 := (mul_dvd_mul_iff_left hp0).mp hpp2
  exact ⟨(hP.dvd_or_dvd h1).resolve_left hk₁, (hP.dvd_or_dvd h2).resolve_left hk₁⟩

/-- `z = a·η̄`, `N(η) = m`: `z·η = a·m`. -/
theorem z_mul_eta {a η : Zsqrtd D} {m : ℤ} (hη : η.norm = m) : a * star η * η = a * (m : Zsqrtd D) := by
  rw [← hη, Zsqrtd.norm_eq_mul_conj, mul_assoc, mul_comm (star η) η]

/-- A prime dividing both components of `a·η̄` (with `N(η) = m`) divides both components of `a·m`. -/
theorem dvd_mul_norm {p : ℤ} {a η : Zsqrtd D} {m : ℤ} (hη : η.norm = m)
    (h1 : p ∣ (a * star η).re) (h2 : p ∣ (a * star η).im) : p ∣ a.re * m ∧ p ∣ a.im * m := by
  have hd : ((p : ℤ) : Zsqrtd D) ∣ a * star η := (Zsqrtd.intCast_dvd p _).mpr ⟨h1, h2⟩
  have hd' : ((p : ℤ) : Zsqrtd D) ∣ a * (m : Zsqrtd D) := by
    rw [← z_mul_eta hη]; exact Dvd.dvd.mul_right hd _
  rw [Zsqrtd.intCast_dvd] at hd'
  obtain ⟨h3, h4⟩ := hd'
  simp only [Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast, mul_zero,
    add_zero, zero_add] at h3 h4
  exact ⟨h3, h4⟩

/-- A prime `p ∤ m` dividing both components of `α·η̄` divides `2n + ae²` and `fe²`. -/
theorem dvd_alpha {p : ℕ} (hp : p.Prime) {a f n e m : ℤ} {η : Zsqrtd D} (hη : η.norm = m)
    (hm : ¬ (p : ℤ) ∣ m) (h1 : (p : ℤ) ∣ (alpha a f n e * star η).re)
    (h2 : (p : ℤ) ∣ (alpha a f n e * star η).im) :
    (p : ℤ) ∣ 2 * n + a * e ^ 2 ∧ (p : ℤ) ∣ f * e ^ 2 := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  obtain ⟨h3, h4⟩ := dvd_mul_norm hη h1 h2
  simp only [alpha] at h3 h4
  refine ⟨(hP.dvd_or_dvd h3).resolve_right hm, ?_⟩
  have := (hP.dvd_or_dvd h4).resolve_right hm
  exact dvd_neg.mp this

/-! ### 3. Hilbert 90 and the classes -/

/-- **Hilbert 90 by hand**: if `N(z) = m²` and `z ≠ 0` then `k·z = β²` for an integer `k ≠ 0`
(`β = (re z ± m) + im z·√D`, `k = 2(re z ± m)`). -/
theorem h90 {z : Zsqrtd D} {m : ℤ} (hD : D ≠ 0) (h : z.norm = m * m) (hz : z ≠ 0) :
    ∃ k : ℤ, k ≠ 0 ∧ ∃ β : Zsqrtd D, (k : Zsqrtd D) * z = β ^ 2 := by
  rw [Zsqrtd.norm_def] at h
  by_cases h1 : z.re + m = 0
  · by_cases h2 : z.re - m = 0
    · exfalso
      have hre : z.re = 0 := by linarith
      have hm : m = 0 := by linarith
      rw [hre, hm] at h
      have : D * (z.im * z.im) = 0 := by linarith
      rcases mul_eq_zero.mp this with h3 | h3
      · exact hD h3
      · have him : z.im = 0 := mul_self_eq_zero.mp h3
        exact hz (Zsqrtd.ext hre him)
    · refine ⟨2 * (z.re - m), by intro h0; apply h2; linarith, ⟨z.re - m, z.im⟩, ?_⟩
      ext
      · rw [re_icm, re_sq]; linear_combination h
      · rw [im_icm, im_sq]; ring
  · refine ⟨2 * (z.re + m), by intro h0; apply h1; linarith, ⟨z.re + m, z.im⟩, ?_⟩
    ext
    · rw [re_icm, re_sq]; linear_combination h
    · rw [im_icm, im_sq]; ring

/-- **Removing square factors from `k`** (`D` has none). -/
theorem reduce (hD : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ D)) {z : Zsqrtd D} :
    ∀ (N : ℕ) (k : ℤ) (β : Zsqrtd D), k.natAbs ≤ N → k ≠ 0 → (k : Zsqrtd D) * z = β ^ 2 →
      ∃ k' : ℤ, k' ≠ 0 ∧ k' ∣ k ∧ (∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ k')) ∧
        ∃ β' : Zsqrtd D, (k' : Zsqrtd D) * z = β' ^ 2 := by
  intro N
  induction N with
  | zero =>
    intro k β hk hk0
    exact absurd (Int.natAbs_eq_zero.mp (Nat.le_zero.mp hk)) hk0
  | succ N ih =>
    intro k β hk hk0 h
    by_cases hex : ∃ q : ℕ, q.Prime ∧ (q : ℤ) * q ∣ k
    · obtain ⟨q, hq, k₁, hk₁⟩ := hex
      have hq0 : (q : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hq.ne_zero
      have e1 : (β ^ 2).re = k * z.re := by rw [← h, re_icm]
      have e2 : (β ^ 2).im = k * z.im := by rw [← h, im_icm]
      obtain ⟨⟨b1, hb1⟩, ⟨b2, hb2⟩⟩ := dvd_of_sq_dvd_sq hq (hD q hq)
        (by rw [e1, hk₁]; exact Dvd.dvd.mul_right (dvd_mul_right _ _) _)
        (by rw [e2, hk₁]; exact Dvd.dvd.mul_right (dvd_mul_right _ _) _)
      have hk₁0 : k₁ ≠ 0 := by rintro rfl; apply hk0; rw [hk₁, mul_zero]
      have hβ : β = (q : Zsqrtd D) * ⟨b1, b2⟩ := by ext <;> simp [hb1, hb2]
      have h' : ((q * q : ℤ) : Zsqrtd D) * ((k₁ : Zsqrtd D) * z) =
          ((q * q : ℤ) : Zsqrtd D) * (⟨b1, b2⟩ ^ 2) := by
        rw [← mul_assoc, ← Int.cast_mul, ← hk₁, h, hβ]; push_cast; ring
      have h'' := Zsqrtd.eq_of_smul_eq_smul_left (mul_ne_zero hq0 hq0) h'
      have hlt : k₁.natAbs ≤ N := by
        have : k.natAbs = (q * q) * k₁.natAbs := by
          rw [hk₁, Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_natCast]
        have h2 : 2 ≤ q := hq.two_le
        have h3 : 0 < k₁.natAbs := Int.natAbs_pos.mpr hk₁0
        have h4 : 4 ≤ q * q := by nlinarith
        have h5 : 4 * k₁.natAbs ≤ q * q * k₁.natAbs := Nat.mul_le_mul_right _ h4
        omega
      obtain ⟨k', hk', hdk', hsq, β', hβ'⟩ := ih k₁ ⟨b1, b2⟩ hlt hk₁0 h''
      exact ⟨k', hk', hdk'.trans ⟨q * q, by rw [hk₁]; ring⟩, hsq, β', hβ'⟩
    · exact ⟨k, hk0, dvd_rfl, fun q hq hqk => hex ⟨q, hq, hqk⟩, β, h⟩

/-- `k·z = β²` gives `(k·D)·z = (√D·β)²`. -/
theorem twist {k : ℤ} {z β : Zsqrtd D} (h : (k : Zsqrtd D) * z = β ^ 2) :
    ((k * D : ℤ) : Zsqrtd D) * z = (Zsqrtd.sqrtd * β) ^ 2 := by
  have hs : (Zsqrtd.sqrtd : Zsqrtd D) ^ 2 = (D : Zsqrtd D) := by ext <;> simp [sq]
  rw [mul_pow, hs, ← h]; push_cast; ring

/-- The candidates for `k`: signed products of `S` prime to `q₀` (`q₀ > 0`), or the positive products
(`q₀ = 0`, used for `D = −1`). -/
def cands (S : List ℕ) (q0 : ℕ) : List ℤ :=
  if q0 = 0 then (prods S).map (fun v : ℕ => (v : ℤ)) else (classesOf S).filter (fun k => k % (q0 : ℤ) != 0)

/-- The normalisation prime: `D = −1` and `q₀ = 0`, or `q₀` a prime dividing `D`. -/
def NormP (D : ℤ) (q0 : ℕ) : Prop := (q0 = 0 ∧ D = -1) ∨ (q0.Prime ∧ (q0 : ℤ) ∣ D)

/-- The prime factors of a square-free `k` with `k·α·η̄ = β²` divide `2·D·d·c·f`. -/
theorem prime_of_k {a f n e d c k : ℤ} {η β : Zsqrtd D} (hne : IsCoprime n e) (hη : η.norm = d * c ^ 2)
    (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2)
    (hsq : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ k)) {q : ℕ} (hq : q.Prime) (hqk : (q : ℤ) ∣ k) :
    (q : ℤ) ∣ 2 * D * d * c * f := by
  have hP : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
  by_contra hn
  have hq2 : q ≠ 2 := by rintro rfl; exact hn (by exact Dvd.dvd.mul_right (Dvd.dvd.mul_right
    (Dvd.dvd.mul_right (Dvd.dvd.mul_right (by norm_num) _) _) _) _)
  have hqD : ¬ (q : ℤ) ∣ D := fun hh => hn (Dvd.dvd.mul_right (Dvd.dvd.mul_right
    (Dvd.dvd.mul_right (Dvd.dvd.mul_left hh 2) _) _) _)
  have hqd : ¬ (q : ℤ) ∣ d := fun hh => hn (Dvd.dvd.mul_right (Dvd.dvd.mul_right
    (Dvd.dvd.mul_left hh _) _) _)
  have hqc : ¬ (q : ℤ) ∣ c := fun hh => hn (Dvd.dvd.mul_right (Dvd.dvd.mul_left hh _) _)
  have hqf : ¬ (q : ℤ) ∣ f := fun hh => hn (Dvd.dvd.mul_left hh _)
  obtain ⟨h1, h2⟩ := dvd_z_of_dvd_k hq hq2 hqD (hsq q hq) hqk h
  have hm : ¬ (q : ℤ) ∣ d * c ^ 2 := by
    intro hh
    rcases hP.dvd_or_dvd hh with hh | hh
    · exact hqd hh
    · exact hqc (hP.dvd_of_dvd_pow hh)
  obtain ⟨h3, h4⟩ := dvd_alpha hq hη hm h1 h2
  have hqe : (q : ℤ) ∣ e := by
    rcases hP.dvd_or_dvd h4 with hh | hh
    · exact absurd hh hqf
    · exact hP.dvd_of_dvd_pow hh
  have hqn : (q : ℤ) ∣ n := by
    have h5 : (q : ℤ) ∣ 2 * n := by
      have := dvd_sub h3 (Dvd.dvd.mul_left (dvd_pow hqe two_ne_zero) a); convert this using 1; ring
    exact (hP.dvd_or_dvd h5).resolve_left (not_dvd_two hq hq2)
  exact hP.not_isUnit (hne.isUnit_of_dvd' hqn hqe)

/-- A square-free `k` whose prime factors are in `S`, up to sign: `k ∈ classesOf S`. -/
theorem mem_classesOf {S : List ℕ} (hS : ∀ p ∈ S, p.Prime) {k : ℤ} (hk0 : k ≠ 0)
    (hsq : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ k)) (hall : ∀ q : ℕ, q.Prime → q ∣ k.natAbs → q ∈ S) :
    k ∈ classesOf S ∧ k.natAbs ∈ prods S := by
  obtain ⟨u, hu, w, hkw⟩ := strip_all S hS k.natAbs (Int.natAbs_ne_zero.mpr hk0) hall
  have hw : w = 1 := by
    by_contra hw1
    obtain ⟨q, hq, hqw⟩ := Nat.exists_prime_and_dvd hw1
    apply hsq q hq
    have : q * q ∣ k.natAbs := by rw [hkw, sq]; exact Dvd.dvd.mul_left (mul_dvd_mul hqw hqw) _
    exact Int.natAbs_dvd_natAbs.mp (by rw [Int.natAbs_mul, Int.natAbs_natCast]; exact this)
  rw [hw, one_pow, mul_one] at hkw
  refine ⟨?_, hkw ▸ hu⟩
  unfold classesOf
  rcases Int.natAbs_eq k with hk | hk
  · exact List.mem_append_left _ (List.mem_map.mpr ⟨u, hu, by rw [hk, hkw]⟩)
  · exact List.mem_append_right _ (List.mem_map.mpr ⟨u, hu, by rw [hk, hkw]⟩)

/-- **The descent over `ℚ(√D)`**: `k·α·η̄ = β²` with `k ∈ cands S q₀`. -/
theorem descentQ {a f n e d c M : ℤ} {η : Zsqrtd D} {q0 : ℕ} (S : List ℕ) (hS : ∀ p ∈ S, p.Prime)
    (hcov : ∀ q : ℕ, q.Prime → (q : ℤ) ∣ 2 * D * d * c * f → q ∈ S)
    (hD : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ D)) (hD0 : D ≠ 0) (hq0 : NormP D q0)
    (hne : IsCoprime n e) (hη : η.norm = d * c ^ 2) (hdcM : d * c * M ≠ 0)
    (hM : (alpha (D := D) a f n e).norm = d * M ^ 2) :
    ∃ k ∈ cands S q0, k ≠ 0 ∧ (∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ k)) ∧
      ∃ β : Zsqrtd D, (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2 := by
  set z := alpha a f n e * star η with hz
  have hzn : z.norm = (d * M * c) * (d * M * c) := by
    rw [hz, Zsqrtd.norm_mul, Zsqrtd.norm_conj, hM, hη]; ring
  have hz0 : z ≠ 0 := by
    intro h0
    rw [h0, Zsqrtd.norm_zero] at hzn
    have : d * M * c ≠ 0 := by
      have : d * M * c = d * c * M := by ring
      rw [this]; exact hdcM
    exact this (mul_self_eq_zero.mp hzn.symm)
  obtain ⟨k₀, hk₀, β₀, h₀⟩ := h90 hD0 hzn hz0
  obtain ⟨k₁, hk₁, -, hsq₁, β₁, h₁⟩ := reduce hD k₀.natAbs k₀ β₀ le_rfl hk₀ h₀
  -- normalise
  have key : ∃ k₂ : ℤ, k₂ ≠ 0 ∧ (∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ k₂)) ∧
      (q0 = 0 → 0 < k₂) ∧ (0 < q0 → ¬ (q0 : ℤ) ∣ k₂) ∧
      ∃ β₂ : Zsqrtd D, (k₂ : Zsqrtd D) * z = β₂ ^ 2 := by
    rcases hq0 with ⟨hq00, hDm⟩ | ⟨hq0p, hq0D⟩
    · subst hq00
      rcases lt_or_gt_of_ne hk₁ with hneg | hpos
      · refine ⟨k₁ * D, ?_, ?_, fun _ => ?_, fun h => absurd h (lt_irrefl 0), _, twist h₁⟩
        · rw [hDm]; simpa using hk₁
        · intro q hq hqk
          apply hsq₁ q hq
          rw [hDm] at hqk
          have : k₁ = -(k₁ * -1) := by ring
          rw [this]; exact dvd_neg.mpr hqk
        · rw [hDm]; linarith
      · exact ⟨k₁, hk₁, hsq₁, fun _ => hpos, fun h => absurd h (lt_irrefl 0), β₁, h₁⟩
    · by_cases hdiv : (q0 : ℤ) ∣ k₁
      · -- `k₁·D/q₀²`
        have hP : Prime (q0 : ℤ) := Nat.prime_iff_prime_int.mp hq0p
        have hq00 : (q0 : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hq0p.ne_zero
        obtain ⟨k', hk'⟩ := hdiv
        obtain ⟨D', hD'⟩ := hq0D
        have hk'0 : k' ≠ 0 := by rintro rfl; apply hk₁; rw [hk', mul_zero]
        have hD'0 : D' ≠ 0 := by rintro rfl; apply hD0; rw [hD', mul_zero]
        have h2 := twist h₁
        -- `√D·β₁` is divisible by `q₀`
        have e1 : (β₁ ^ 2).re = k₁ * z.re := by rw [← h₁, re_icm]
        have hb : (q0 : ℤ) ∣ β₁.re := by
          have : (q0 : ℤ) ∣ β₁.re * β₁.re := by
            have h3 : (q0 : ℤ) ∣ (β₁ ^ 2).re := by rw [e1, hk']; exact Dvd.dvd.mul_right (dvd_mul_right _ _) _
            rw [re_sq] at h3
            have := dvd_sub h3 (Dvd.dvd.mul_right (show (q0 : ℤ) ∣ D from ⟨D', hD'⟩) (β₁.im * β₁.im))
            convert this using 1; ring
          exact (hP.dvd_or_dvd this).elim id id
        obtain ⟨b1, hb1⟩ := hb
        set γ : Zsqrtd D := ⟨D' * β₁.im, b1⟩ with hγ
        have hsγ : Zsqrtd.sqrtd * β₁ = ((q0 : ℤ) : Zsqrtd D) * γ := by
          have e1 : (Zsqrtd.sqrtd * β₁).re = D * β₁.im := by simp [Zsqrtd.re_mul]
          have e2 : (Zsqrtd.sqrtd * β₁).im = β₁.re := by simp [Zsqrtd.im_mul]
          ext
          · rw [e1, re_icm, hγ]; linear_combination β₁.im * hD'
          · rw [e2, im_icm, hγ]; exact hb1
        have h3 : ((q0 * q0 : ℤ) : Zsqrtd D) * (((k' * D' : ℤ) : Zsqrtd D) * z) =
            ((q0 * q0 : ℤ) : Zsqrtd D) * γ ^ 2 := by
          have e : k₁ * D = ((q0 : ℤ) * q0) * (k' * D') := by
            linear_combination D * hk' + (q0 : ℤ) * k' * hD'
          have : ((k₁ * D : ℤ) : Zsqrtd D) = ((q0 * q0 : ℤ) : Zsqrtd D) * ((k' * D' : ℤ) : Zsqrtd D) := by
            rw [e]; push_cast; ring
          rw [this, hsγ] at h2
          rw [← mul_assoc, h2]; push_cast; ring
        have h4 := Zsqrtd.eq_of_smul_eq_smul_left (mul_ne_zero hq00 hq00) h3
        have hk'D' : k' * D' ≠ 0 := mul_ne_zero hk'0 hD'0
        obtain ⟨k₂, hk₂, hdk₂, hsq₂, β₂, h₅⟩ := reduce hD (k' * D').natAbs (k' * D') γ le_rfl hk'D' h4
        refine ⟨k₂, hk₂, hsq₂, fun h => absurd h (Nat.Prime.ne_zero hq0p), fun _ => ?_, β₂, h₅⟩
        intro hq0k₂
        have h6 : (q0 : ℤ) ∣ k' * D' := hq0k₂.trans hdk₂
        rcases hP.dvd_or_dvd h6 with h7 | h7
        · exact hsq₁ q0 hq0p (by rw [hk']; exact mul_dvd_mul_left _ h7)
        · exact hD q0 hq0p (by rw [hD']; exact mul_dvd_mul_left _ h7)
      · exact ⟨k₁, hk₁, hsq₁, fun h => absurd h (Nat.Prime.ne_zero hq0p), fun _ => hdiv, β₁, h₁⟩
  obtain ⟨k₂, hk₂, hsq₂, hpos, hcop, β₂, h₂⟩ := key
  have hall : ∀ q : ℕ, q.Prime → q ∣ k₂.natAbs → q ∈ S := by
    intro q hq hqk
    exact hcov q hq (prime_of_k hne hη h₂ hsq₂ hq (Int.natCast_dvd.mpr hqk))
  obtain ⟨hcl, hpr⟩ := mem_classesOf hS hk₂ hsq₂ hall
  refine ⟨k₂, ?_, hk₂, hsq₂, β₂, h₂⟩
  unfold cands
  by_cases hq00 : q0 = 0
  · rw [ite_eq_left hq00]
    refine List.mem_map.mpr ⟨k₂.natAbs, hpr, ?_⟩
    exact Int.natAbs_of_nonneg (hpos hq00).le
  · rw [ite_eq_right hq00, List.mem_filter]
    refine ⟨hcl, ?_⟩
    have h0 := hcop (Nat.pos_of_ne_zero hq00)
    simp only [bne_iff_ne, ne_eq]
    exact fun hh => h0 (Int.dvd_of_emod_eq_zero hh)

/-! ### 4. Local tests on `(d, k)` -/

/-- `v ≡ 0` or `v` a residue modulo `p`. -/
def ok1 (p : ℕ) (v : ℤ) : Bool := v % (p : ℤ) == 0 || qrI p v

theorem ok1_of {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {v w m : ℤ}
    (h : (p : ℤ) ∣ m ^ 2 - v * w ^ 2) (hw : ¬ (p : ℤ) ∣ w) : ok1 p v = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  unfold ok1
  by_cases hv : (p : ℤ) ∣ v
  · simp [Int.emod_eq_zero_of_dvd hv]
  · rw [qrI_of_dvd hp hp2 hp64 h ?_]
    · simp
    · intro hm
      have : (p : ℤ) ∣ v * w ^ 2 := by
        have := dvd_sub (dvd_pow hm two_ne_zero) h; convert this using 1; ring
      rcases hP.dvd_or_dvd this with hh | hh
      · exact hv hh
      · exact hw (hP.dvd_of_dvd_pow hh)

/-- `ok1` knowing the valuation of `k` at `p`: if `p ∣ k` then `p ∣ X` (the value cannot be a unit),
otherwise `k·X ≡ 0` or a residue. -/
def okk (p : ℕ) (k X : ℤ) : Bool := if k % (p : ℤ) = 0 then X % (p : ℤ) == 0 else ok1 p (k * X)

theorem okk_of {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {k X w m : ℤ}
    (h : (p : ℤ) ∣ m ^ 2 - k * X * w ^ 2) (hw : ¬ (p : ℤ) ∣ w) (hz : (p : ℤ) ∣ k → (p : ℤ) ∣ X * w ^ 2) :
    okk p k X = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  unfold okk
  by_cases hk : k % (p : ℤ) = 0
  · rw [ite_eq_left hk]
    have := hz (Int.dvd_of_emod_eq_zero hk)
    rcases hP.dvd_or_dvd this with hh | hh
    · simpa using Int.emod_eq_zero_of_dvd hh
    · exact absurd (hP.dvd_of_dvd_pow hh) hw
  · rw [ite_eq_right hk]
    exact ok1_of hp hp2 hp64 h hw

/-- If `p ∣ k` (`p² ∤ k`, `p ∤ 2D`) then `p ∣ ι_s(α)·ι_s(η̄)`. -/
theorem dvd_iq_of_dvd_k {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hpD : ¬ (p : ℤ) ∣ D) {s k : ℤ}
    (hs : (p : ℤ) ∣ s * s - D) (hsq : ¬ ((p : ℤ) * p ∣ k)) {a c β : Zsqrtd D}
    (h : (k : Zsqrtd D) * (a * c) = β ^ 2) (hk : (p : ℤ) ∣ k) : (p : ℤ) ∣ iq s a * iq s c := by
  obtain ⟨h1, h2⟩ := dvd_z_of_dvd_k hp hp2 hpD hsq hk h
  have h3 : (p : ℤ) ∣ iq s (a * c) := dvd_add h1 (Dvd.dvd.mul_right h2 s)
  exact (Int.ModEq.dvd (iq_mul hs a c).symm |> fun hh => by
    have := dvd_sub h3 hh; convert this using 1; ring)

/-- **The Euler test with the valuation of `k`** at an odd prime `p ∤ D`: the three cases `p ∣ e`, `p ∣ u`,
`p ∤ ue`, for every residue map `s ∈ ss`. -/
def eqKE (p : ℕ) (d k h : ℤ) : Bool := d % (p : ℤ) != 0 && okk p k (2 * d * h)

def eqKU (p : ℕ) (k h w : ℤ) : Bool := okk p k (w * h)

def eqKG (p : ℕ) (d k h w : ℤ) : Bool :=
  if d % (p : ℤ) = 0 then okk p k (w * h) else if w % (p : ℤ) = 0 then okk p k (2 * d * h) else true

def eqK (p : ℕ) (ss : List ℤ) (a f d k : ℤ) (η : Zsqrtd D) : Bool :=
  ss.all (fun s => eqKE p d k (iq s (star η))) || ss.all (fun s => eqKU p k (iq s (star η)) (a - f * s)) ||
    ss.all (fun s => eqKG p d k (iq s (star η)) (a - f * s))

theorem eqK_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) (hpD : ¬ (p : ℤ) ∣ D)
    {ss : List ℤ} (hss : ∀ s ∈ ss, (p : ℤ) ∣ s * s - D) {a f n e d u k : ℤ} {η β : Zsqrtd D}
    (hne : IsCoprime n e) (hn : n = d * u ^ 2) (hsq : ¬ ((p : ℤ) * p ∣ k))
    (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2) : eqK p ss a f d k η = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have key : ∀ s ∈ ss, (p : ℤ) ∣ iq s β ^ 2 - k * (iq s (star η)) * (2 * d * u ^ 2 + (a - f * s) * e ^ 2) := by
    intro s hs
    have := (iq_key (hss s hs) h).dvd
    rw [iq_alpha, hn] at this
    convert this using 1; ring
  have hz : ∀ s ∈ ss, (p : ℤ) ∣ k → (p : ℤ) ∣ (2 * d * u ^ 2 + (a - f * s) * e ^ 2) * iq s (star η) := by
    intro s hs hk
    have := dvd_iq_of_dvd_k hp hp2 hpD (hss s hs) hsq h hk
    rw [iq_alpha, hn] at this
    convert this using 1; ring
  unfold eqK
  simp only [Bool.or_eq_true, List.all_eq_true]
  by_cases he : (p : ℤ) ∣ e
  · left; left
    intro s hs
    have hpn : ¬ (p : ℤ) ∣ n := fun hpn => hP.not_isUnit (hne.isUnit_of_dvd' hpn he)
    have hpd : ¬ (p : ℤ) ∣ d := fun hh => hpn (by rw [hn]; exact Dvd.dvd.mul_right hh _)
    have hpu : ¬ (p : ℤ) ∣ u := fun hh => hpn (by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hh two_ne_zero) _)
    unfold eqKE
    rw [Bool.and_eq_true]
    refine ⟨by simpa [bne_iff_ne] using fun h0 => hpd (Int.dvd_of_emod_eq_zero h0), ?_⟩
    have hE : (p : ℤ) ∣ (a - f * s) * e ^ 2 * iq s (star η) :=
      Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_pow he two_ne_zero) _) _
    apply okk_of hp hp2 hp64 (w := u) (m := iq s β) _ hpu
    · intro hk
      have := dvd_sub (hz s hs hk) hE; convert this using 1; ring
    · have := dvd_add (key s hs) (Dvd.dvd.mul_left hE k); convert this using 1; ring
  · by_cases hu : (p : ℤ) ∣ u
    · left; right
      intro s hs
      have hU : (p : ℤ) ∣ 2 * d * u ^ 2 * iq s (star η) :=
        Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_pow hu two_ne_zero) _) _
      apply okk_of hp hp2 hp64 (w := e) (m := iq s β) _ he
      · intro hk
        have := dvd_sub (hz s hs hk) hU; convert this using 1; ring
      · have := dvd_add (key s hs) (Dvd.dvd.mul_left hU k); convert this using 1; ring
    · right
      intro s hs
      unfold eqKG
      by_cases hd : d % (p : ℤ) = 0
      · rw [ite_eq_left hd]
        obtain ⟨d₁, hd₁⟩ := Int.dvd_of_emod_eq_zero hd
        have hU : (p : ℤ) ∣ 2 * d * u ^ 2 * iq s (star η) := by
          rw [hd₁]; exact ⟨2 * d₁ * u ^ 2 * iq s (star η), by ring⟩
        apply okk_of hp hp2 hp64 (w := e) (m := iq s β) _ he
        · intro hk
          have := dvd_sub (hz s hs hk) hU; convert this using 1; ring
        · have := dvd_add (key s hs) (Dvd.dvd.mul_left hU k); convert this using 1; ring
      · rw [ite_eq_right hd]
        by_cases hw : (a - f * s) % (p : ℤ) = 0
        · rw [ite_eq_left hw]
          obtain ⟨w₁, hw₁⟩ := Int.dvd_of_emod_eq_zero hw
          have hE : (p : ℤ) ∣ (a - f * s) * e ^ 2 * iq s (star η) := by
            rw [hw₁]; exact ⟨w₁ * e ^ 2 * iq s (star η), by ring⟩
          apply okk_of hp hp2 hp64 (w := u) (m := iq s β) _ hu
          · intro hk
            have := dvd_sub (hz s hs hk) hE; convert this using 1; ring
          · have := dvd_add (key s hs) (Dvd.dvd.mul_left hE k); convert this using 1; ring
        · rw [ite_eq_right hw]

/-- The three cases at an odd prime `p` and a residue map `ι_s` (`h = ι_s(η̄)`, `w = a − f·s`):
`p ∣ e`, `p ∣ u` (`p ∤ e`), `p ∤ ue`. -/
def eqE (p : ℕ) (d k h : ℤ) : Bool := d % (p : ℤ) != 0 && ok1 p (2 * k * d * h)

def eqU (p : ℕ) (k h w : ℤ) : Bool := ok1 p (k * w * h)

def eqG (p : ℕ) (d k h w : ℤ) : Bool :=
  if d % (p : ℤ) = 0 then ok1 p (k * w * h) else if w % (p : ℤ) = 0 then ok1 p (2 * k * d * h) else true

/-- **The Euler test** at `p` for the residue maps `s ∈ ss`: one case holds for every `s`. -/
def eqT (p : ℕ) (ss : List ℤ) (a f d k : ℤ) (η : Zsqrtd D) : Bool :=
  ss.all (fun s => eqE p d k (iq s (star η))) || ss.all (fun s => eqU p k (iq s (star η)) (a - f * s)) ||
    ss.all (fun s => eqG p d k (iq s (star η)) (a - f * s))

theorem eqT_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {ss : List ℤ}
    (hss : ∀ s ∈ ss, (p : ℤ) ∣ s * s - D) {a f n e d u k : ℤ} {η β : Zsqrtd D}
    (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2) : eqT p ss a f d k η = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have key : ∀ s ∈ ss, (p : ℤ) ∣ iq s β ^ 2 - k * (iq s (star η)) * (2 * d * u ^ 2 + (a - f * s) * e ^ 2) := by
    intro s hs
    have := (iq_key (hss s hs) h).dvd
    rw [iq_alpha, hn] at this
    convert this using 1; ring
  unfold eqT
  simp only [Bool.or_eq_true, List.all_eq_true]
  by_cases he : (p : ℤ) ∣ e
  · -- `p ∣ e`: `p ∤ n`
    left; left
    intro s hs
    have hpn : ¬ (p : ℤ) ∣ n := fun hpn => hP.not_isUnit (hne.isUnit_of_dvd' hpn he)
    have hpd : ¬ (p : ℤ) ∣ d := fun hh => hpn (by rw [hn]; exact Dvd.dvd.mul_right hh _)
    have hpu : ¬ (p : ℤ) ∣ u := fun hh => hpn (by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hh two_ne_zero) _)
    unfold eqE
    rw [Bool.and_eq_true]
    refine ⟨by simpa [bne_iff_ne] using fun h0 => hpd (Int.dvd_of_emod_eq_zero h0), ?_⟩
    apply ok1_of hp hp2 hp64 (w := u) (m := iq s β) _ hpu
    have h1 := key s hs
    have : iq s β ^ 2 - 2 * k * d * iq s (star η) * u ^ 2 =
        (iq s β ^ 2 - k * iq s (star η) * (2 * d * u ^ 2 + (a - f * s) * e ^ 2)) +
          k * iq s (star η) * (a - f * s) * e ^ 2 := by ring
    rw [this]
    exact dvd_add h1 (Dvd.dvd.mul_left (dvd_pow he two_ne_zero) _)
  · by_cases hu : (p : ℤ) ∣ u
    · left; right
      intro s hs
      apply ok1_of hp hp2 hp64 (w := e) (m := iq s β) _ he
      have h1 := key s hs
      have : iq s β ^ 2 - k * (a - f * s) * iq s (star η) * e ^ 2 =
          (iq s β ^ 2 - k * iq s (star η) * (2 * d * u ^ 2 + (a - f * s) * e ^ 2)) +
            2 * k * d * iq s (star η) * u ^ 2 := by ring
      rw [this]
      exact dvd_add h1 (Dvd.dvd.mul_left (dvd_pow hu two_ne_zero) _)
    · right
      intro s hs
      have h1 := key s hs
      unfold eqG
      by_cases hd : d % (p : ℤ) = 0
      · rw [ite_eq_left hd]
        apply ok1_of hp hp2 hp64 (w := e) (m := iq s β) _ he
        obtain ⟨d₁, hd₁⟩ := Int.dvd_of_emod_eq_zero hd
        have : iq s β ^ 2 - k * (a - f * s) * iq s (star η) * e ^ 2 =
            (iq s β ^ 2 - k * iq s (star η) * (2 * d * u ^ 2 + (a - f * s) * e ^ 2)) +
              (p : ℤ) * (2 * k * d₁ * iq s (star η) * u ^ 2) := by rw [hd₁]; ring
        rw [this]
        exact dvd_add h1 (dvd_mul_right _ _)
      · rw [ite_eq_right hd]
        by_cases hw : (a - f * s) % (p : ℤ) = 0
        · rw [ite_eq_left hw]
          apply ok1_of hp hp2 hp64 (w := u) (m := iq s β) _ hu
          obtain ⟨w₁, hw₁⟩ := Int.dvd_of_emod_eq_zero hw
          have : iq s β ^ 2 - 2 * k * d * iq s (star η) * u ^ 2 =
              (iq s β ^ 2 - k * iq s (star η) * (2 * d * u ^ 2 + (a - f * s) * e ^ 2)) +
                (p : ℤ) * (k * iq s (star η) * w₁ * e ^ 2) := by rw [hw₁]; ring
          rw [this]
          exact dvd_add h1 (dvd_mul_right _ _)
        · rw [ite_eq_right hw]

/-- **The cluster test** (`p ∥ f`, `p ∤ 2·D·a·d·c`): `p ∤ k` and `d` a residue, or `p ∣ k` and `−2ad` a
residue. -/
def clT (p : ℕ) (a d k : ℤ) : Bool :=
  (k % (p : ℤ) != 0 && qrI p d) || (k % (p : ℤ) == 0 && qrI p (-2 * a * d))

theorem clT_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64)
    {a f n e d u k c M f₁ : ℤ} {η β : Zsqrtd D} (hpD : ¬ (p : ℤ) ∣ D) (hf : f = p * f₁)
    (hf₁ : ¬ (p : ℤ) ∣ f₁) (hpa : ¬ (p : ℤ) ∣ a) (hpd : ¬ (p : ℤ) ∣ d) (hpc : ¬ (p : ℤ) ∣ c)
    (hne : IsCoprime n e) (hn : n = d * u ^ 2) (hη : η.norm = d * c ^ 2)
    (hM : (alpha (D := D) a f n e).norm = d * M ^ 2)
    (hsq : ¬ ((p : ℤ) * p ∣ k)) (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2) :
    clT p a d k = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hp.ne_zero
  have hm : ¬ (p : ℤ) ∣ d * c ^ 2 := by
    intro hh
    rcases hP.dvd_or_dvd hh with hh | hh
    · exact hpd hh
    · exact hpc (hP.dvd_of_dvd_pow hh)
  unfold clT
  simp only [Bool.or_eq_true, Bool.and_eq_true, bne_iff_ne, ne_eq, beq_iff_eq]
  by_cases hw : (p : ℤ) ∣ 2 * n + a * e ^ 2
  · right
    have hpe : ¬ (p : ℤ) ∣ e := by
      intro hpe
      have hpn : (p : ℤ) ∣ n := by
        have h2 : (p : ℤ) ∣ 2 * n := by
          have := dvd_sub hw (Dvd.dvd.mul_left (dvd_pow hpe two_ne_zero) a); convert this using 1; ring
        exact (hP.dvd_or_dvd h2).resolve_left (not_dvd_two hp hp2)
      exact hP.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
    have hpu : ¬ (p : ℤ) ∣ u := by
      intro hpu
      have h3 : (p : ℤ) ∣ a * e ^ 2 := by
        have := dvd_sub hw (Dvd.dvd.mul_left (dvd_pow hpu two_ne_zero) (2 * d)); convert this using 1
        rw [hn]; ring
      rcases hP.dvd_or_dvd h3 with hh | hh
      · exact hpa hh
      · exact hpe (hP.dvd_of_dvd_pow hh)
    refine ⟨?_, qrI_of_dvd hp hp2 hp64 (w := e) (m := 2 * d * u) ?_ ?_⟩
    · -- `p ∣ k`
      by_contra hk
      obtain ⟨W, hW⟩ := hw
      set α₁ : Zsqrtd D := ⟨W, -(f₁ * e ^ 2)⟩ with hα₁
      have hαp : alpha a f n e = ((p : ℤ) : Zsqrtd D) * α₁ := by
        ext
        · simp [alpha, hα₁, hW]
        · simp [alpha, hα₁, hf]; ring
      have hd1 : (p : ℤ) ∣ (β ^ 2).re := by
        rw [← h, re_icm, hαp, mul_assoc, re_icm]; exact Dvd.dvd.mul_left (dvd_mul_right _ _) _
      have hd2 : (p : ℤ) ∣ (β ^ 2).im := by
        rw [← h, im_icm, hαp, mul_assoc, im_icm]; exact Dvd.dvd.mul_left (dvd_mul_right _ _) _
      obtain ⟨⟨b1, hb1⟩, ⟨b2, hb2⟩⟩ := dvd_of_dvd_sq hP (not_dvd_two hp hp2) hpD hd1 hd2
      have hβ : β = ((p : ℤ) : Zsqrtd D) * ⟨b1, b2⟩ := by ext <;> simp [hb1, hb2]
      have h2 : ((p : ℤ) : Zsqrtd D) * ((k : Zsqrtd D) * (α₁ * star η)) =
          ((p : ℤ) : Zsqrtd D) * (((p : ℤ) : Zsqrtd D) * ⟨b1, b2⟩ ^ 2) := by
        rw [← h.trans (by rw [hβ]; ring : β ^ 2 = ((p : ℤ) : Zsqrtd D) * (((p : ℤ) : Zsqrtd D) * ⟨b1, b2⟩ ^ 2)), hαp]
        ring
      have h3 := Zsqrtd.eq_of_smul_eq_smul_left hp0 h2
      have h4 : (p : ℤ) ∣ ((k : Zsqrtd D) * (α₁ * star η)).re ∧
          (p : ℤ) ∣ ((k : Zsqrtd D) * (α₁ * star η)).im := by
        rw [h3, re_icm, im_icm]; exact ⟨dvd_mul_right _ _, dvd_mul_right _ _⟩
      rw [re_icm, im_icm] at h4
      have hk' : ¬ (p : ℤ) ∣ k := fun hh => hk (Int.emod_eq_zero_of_dvd hh)
      have h5 : (p : ℤ) ∣ (α₁ * star η).re := (hP.dvd_or_dvd h4.1).resolve_left hk'
      have h6 : (p : ℤ) ∣ (α₁ * star η).im := (hP.dvd_or_dvd h4.2).resolve_left hk'
      obtain ⟨-, h7⟩ := dvd_mul_norm hη h5 h6
      have h8 : (p : ℤ) ∣ f₁ * e ^ 2 := by
        have := (hP.dvd_or_dvd h7).resolve_right hm
        simp only [hα₁] at this
        exact dvd_neg.mp this
      rcases hP.dvd_or_dvd h8 with hh | hh
      · exact hf₁ hh
      · exact hpe (hP.dvd_of_dvd_pow hh)
    · have : (2 * d * u) ^ 2 - -2 * a * d * e ^ 2 = 2 * d * (2 * n + a * e ^ 2) := by rw [hn]; ring
      rw [this]; exact Dvd.dvd.mul_left hw _
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · rcases hP.dvd_or_dvd hh' with h3 | h3
        · exact not_dvd_two hp hp2 h3
        · exact hpd h3
      · exact hpu hh'
  · left
    refine ⟨?_, qrI_of_dvd hp hp2 hp64 (w := M) (m := 2 * n + a * e ^ 2) ?_ hw⟩
    · intro hk
      have hpk : (p : ℤ) ∣ k := Int.dvd_of_emod_eq_zero hk
      obtain ⟨h1, h2⟩ := dvd_z_of_dvd_k hp hp2 hpD hsq hpk h
      exact hw (dvd_alpha hp hη hm h1 h2).1
    · have : (2 * n + a * e ^ 2) ^ 2 - d * M ^ 2 = D * (f * e ^ 2) ^ 2 := by
        rw [← hM, norm_alpha]; ring
      rw [this, hf]
      exact Dvd.dvd.mul_left (Dvd.dvd.pow (Dvd.dvd.mul_right (dvd_mul_right _ _) _) two_ne_zero) _

/-- **The test at `p ∣ a`, `p ∣ f`** (`a = p·a₁`, `f = p·f₁`, one residue map `ι_s` with `ι_s(θ/p)` a unit,
`h = ι_s(η̄)`): K8's `typeIV` (`p² ∣ f`) and `typeIV2` (`p ∥ f`). -/
def t4T (p : ℕ) (a₁ f₁ s d k h : ℤ) : Bool :=
  okk p k (2 * d * h) || (k % (p : ℤ) == 0 && ok1 p (k / (p : ℤ) * (a₁ - f₁ * s) * h))

theorem t4T_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64)
    {s a f n e d u k c a₁ f₁ : ℤ} {η β : Zsqrtd D} (hs : (p : ℤ) ∣ s * s - D) (hpD : ¬ (p : ℤ) ∣ D)
    (ha : a = p * a₁) (hf : f = p * f₁) (hθ : ¬ (p : ℤ) ∣ a₁ - f₁ * s) (hpd : ¬ (p : ℤ) ∣ d)
    (hpc : ¬ (p : ℤ) ∣ c) (hne : IsCoprime n e) (hn : n = d * u ^ 2) (hη : η.norm = d * c ^ 2)
    (hsq : ¬ ((p : ℤ) * p ∣ k)) (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2) :
    t4T p a₁ f₁ s d k (iq s (star η)) = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hp.ne_zero
  have hm : ¬ (p : ℤ) ∣ d * c ^ 2 := by
    intro hh
    rcases hP.dvd_or_dvd hh with hh | hh
    · exact hpd hh
    · exact hpc (hP.dvd_of_dvd_pow hh)
  unfold t4T
  simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq]
  by_cases hpn : (p : ℤ) ∣ n
  · right
    have hpe : ¬ (p : ℤ) ∣ e := fun hpe => hP.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
    have hpu : (p : ℤ) ∣ u := by
      rw [hn] at hpn
      rcases hP.dvd_or_dvd hpn with hh | hh
      · exact absurd hh hpd
      · exact hP.dvd_of_dvd_pow hh
    obtain ⟨u₁, hu₁⟩ := hpu
    set α₁ : Zsqrtd D := ⟨2 * p * d * u₁ ^ 2 + a₁ * e ^ 2, -(f₁ * e ^ 2)⟩ with hα₁
    have hαp : alpha a f n e = ((p : ℤ) : Zsqrtd D) * α₁ := by
      ext
      · simp [alpha, hα₁, hn, hu₁, ha]; ring
      · simp [alpha, hα₁, hf]; ring
    have hi : iq s α₁ = (p : ℤ) * (2 * d * u₁ ^ 2) + (a₁ - f₁ * s) * e ^ 2 := by
      simp only [iq, hα₁]; ring
    -- `p ∣ k`
    have hpk : (p : ℤ) ∣ k := by
      by_contra hk
      have hd1 : (p : ℤ) ∣ (β ^ 2).re := by
        rw [← h, re_icm, hαp, mul_assoc, re_icm]; exact Dvd.dvd.mul_left (dvd_mul_right _ _) _
      have hd2 : (p : ℤ) ∣ (β ^ 2).im := by
        rw [← h, im_icm, hαp, mul_assoc, im_icm]; exact Dvd.dvd.mul_left (dvd_mul_right _ _) _
      obtain ⟨⟨b1, hb1⟩, ⟨b2, hb2⟩⟩ := dvd_of_dvd_sq hP (not_dvd_two hp hp2) hpD hd1 hd2
      have hβ : β = ((p : ℤ) : Zsqrtd D) * ⟨b1, b2⟩ := by ext <;> simp [hb1, hb2]
      have h2 : ((p : ℤ) : Zsqrtd D) * ((k : Zsqrtd D) * (α₁ * star η)) =
          ((p : ℤ) : Zsqrtd D) * (((p : ℤ) : Zsqrtd D) * ⟨b1, b2⟩ ^ 2) := by
        rw [← h.trans (by rw [hβ]; ring : β ^ 2 = ((p : ℤ) : Zsqrtd D) * (((p : ℤ) : Zsqrtd D) * ⟨b1, b2⟩ ^ 2)),
          hαp]
        ring
      have h3 := Zsqrtd.eq_of_smul_eq_smul_left hp0 h2
      have h4 : (p : ℤ) ∣ ((k : Zsqrtd D) * (α₁ * star η)).re ∧
          (p : ℤ) ∣ ((k : Zsqrtd D) * (α₁ * star η)).im := by
        rw [h3, re_icm, im_icm]; exact ⟨dvd_mul_right _ _, dvd_mul_right _ _⟩
      rw [re_icm, im_icm] at h4
      have h5 : (p : ℤ) ∣ (α₁ * star η).re := (hP.dvd_or_dvd h4.1).resolve_left hk
      have h6 : (p : ℤ) ∣ (α₁ * star η).im := (hP.dvd_or_dvd h4.2).resolve_left hk
      obtain ⟨h7, h8⟩ := dvd_mul_norm hη h5 h6
      have h9 : (p : ℤ) ∣ iq s α₁ :=
        dvd_add ((hP.dvd_or_dvd h7).resolve_right hm) (Dvd.dvd.mul_right ((hP.dvd_or_dvd h8).resolve_right hm) s)
      rw [hi] at h9
      have h10 : (p : ℤ) ∣ (a₁ - f₁ * s) * e ^ 2 := by
        have := dvd_sub h9 (dvd_mul_right (p : ℤ) (2 * d * u₁ ^ 2)); convert this using 1; ring
      rcases hP.dvd_or_dvd h10 with hh | hh
      · exact hθ hh
      · exact hpe (hP.dvd_of_dvd_pow hh)
    obtain ⟨k₁, hk₁⟩ := hpk
    refine ⟨Int.emod_eq_zero_of_dvd ⟨k₁, hk₁⟩, ?_⟩
    have hkp : k / (p : ℤ) = k₁ := by rw [hk₁]; exact Int.mul_ediv_cancel_left _ hp0
    rw [hkp]
    -- `p²·k₁·α₁·η̄ = β²`, so `β = p·β₁` and `k₁·α₁·η̄ = β₁²`
    have hd1 : (p : ℤ) ∣ (β ^ 2).re := by
      rw [← h, re_icm, hk₁]; exact Dvd.dvd.mul_right (dvd_mul_right _ _) _
    have hd2 : (p : ℤ) ∣ (β ^ 2).im := by
      rw [← h, im_icm, hk₁]; exact Dvd.dvd.mul_right (dvd_mul_right _ _) _
    obtain ⟨⟨b1, hb1⟩, ⟨b2, hb2⟩⟩ := dvd_of_dvd_sq hP (not_dvd_two hp hp2) hpD hd1 hd2
    set β₁ : Zsqrtd D := ⟨b1, b2⟩ with hβ₁
    have hβ : β = ((p : ℤ) : Zsqrtd D) * β₁ := by ext <;> simp [hβ₁, hb1, hb2]
    have h2 : ((p * p : ℤ) : Zsqrtd D) * ((k₁ : Zsqrtd D) * (α₁ * star η)) =
        ((p * p : ℤ) : Zsqrtd D) * β₁ ^ 2 := by
      have := h
      rw [hk₁, hαp, hβ] at this
      push_cast at this ⊢
      linear_combination this
    have h3 := Zsqrtd.eq_of_smul_eq_smul_left (mul_ne_zero hp0 hp0) h2
    have key := (iq_key hs h3).dvd
    rw [hi] at key
    apply ok1_of hp hp2 hp64 (w := e) (m := iq s β₁) _ hpe
    have : iq s β₁ ^ 2 - k₁ * (a₁ - f₁ * s) * iq s (star η) * e ^ 2 =
        (iq s β₁ ^ 2 - k₁ * (((p : ℤ) * (2 * d * u₁ ^ 2) + (a₁ - f₁ * s) * e ^ 2) * iq s (star η))) +
          (p : ℤ) * (k₁ * (2 * d * u₁ ^ 2) * iq s (star η)) := by ring
    rw [this]
    exact dvd_add key (dvd_mul_right _ _)
  · left
    have hpu : ¬ (p : ℤ) ∣ u := fun hh =>
      hpn (by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hh two_ne_zero) d)
    have key := (iq_key hs h).dvd
    rw [iq_alpha, hn] at key
    have hE : (p : ℤ) ∣ (a - f * s) * e ^ 2 * iq s (star η) := by
      rw [ha, hf]; exact ⟨(a₁ - f₁ * s) * e ^ 2 * iq s (star η), by ring⟩
    apply okk_of hp hp2 hp64 (w := u) (m := iq s β) _ hpu
    · intro hk
      have h1 := dvd_iq_of_dvd_k hp hp2 hpD hs hsq h hk
      rw [iq_alpha, hn] at h1
      have := dvd_sub h1 hE; convert this using 1; ring
    · have := dvd_add key (Dvd.dvd.mul_left hE k); convert this using 1; ring

/-- **The real place** (`D > 0`): with `η = h₁ + h₂√D`, the trace of `k·α·η̄`,
`2(2kdh₁·u² + k(ah₁ + Dfh₂)·e²)`, is positive. -/
def reT (a f d k h₁ h₂ : ℤ) : Bool := decide (0 < 2 * k * d * h₁) || decide (0 < k * (a * h₁ + D * f * h₂))

theorem reT_sound (hD : 0 < D) {a f n e d u k : ℤ} {η β : Zsqrtd D} (hn : n = d * u ^ 2)
    (hz : (k : Zsqrtd D) * (alpha a f n e * star η) ≠ 0)
    (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2) : reT (D := D) a f d k η.re η.im = true := by
  unfold reT
  by_contra hc
  simp only [Bool.or_eq_true, decide_eq_true_eq, not_or, not_lt] at hc
  obtain ⟨h1, h2⟩ := hc
  have e1 : ((k : Zsqrtd D) * (alpha a f n e * star η)).re =
      2 * k * d * η.re * u ^ 2 + k * (a * η.re + D * f * η.im) * e ^ 2 := by
    rw [re_icm]
    have hs1 : (star η).re = η.re := rfl
    have hs2 : (star η).im = -η.im := rfl
    simp only [alpha, Zsqrtd.re_mul, hs1, hs2, hn]
    ring
  have hle : ((k : Zsqrtd D) * (alpha a f n e * star η)).re ≤ 0 := by
    rw [e1]
    have := mul_nonpos_of_nonpos_of_nonneg h1 (sq_nonneg u)
    have := mul_nonpos_of_nonpos_of_nonneg h2 (sq_nonneg e)
    linarith
  rw [h, re_sq] at hle
  have hr : β.re = 0 := by nlinarith [mul_self_nonneg β.re, mul_self_nonneg β.im]
  have hi : β.im = 0 := by
    have : D * (β.im * β.im) = 0 := by nlinarith [mul_self_nonneg β.re, mul_self_nonneg β.im]
    rcases mul_eq_zero.mp this with h3 | h3
    · exact absurd h3 hD.ne'
    · exact mul_self_eq_zero.mp h3
  apply hz
  rw [h, show β = 0 from Zsqrtd.ext hr hi]
  ring

/-! ### 5. Residues modulo a power of `2` -/

/-- The key of `(x, y)` modulo `M`. -/
def keyM (M : ℕ) (x y : ℤ) : ℕ := ((M : ℤ) * (x % (M : ℤ)) + y % (M : ℤ)).toNat

/-- `z` is a square modulo `M` (one bit of the mask). -/
def sqM (M mask : ℕ) (z : Zsqrtd D) : Bool := mask.testBit (keyM M z.re z.im)

/-- The mask holds every square of `ℤ[√D]` modulo `M = 2H`. -/
def MaskOK (D : ℤ) (H mask : ℕ) : Prop :=
  ∀ x : ℕ, x < H → ∀ y : ℕ, y < H →
    mask.testBit (keyM (2 * H) ((x : ℤ) * x + D * ((y : ℤ) * y)) (2 * ((x : ℤ) * y))) = true

theorem sqM_of {H mask : ℕ} (hH : 0 < H) (hH2 : 2 ∣ H) (hM : MaskOK D H mask) {z γ : Zsqrtd D}
    (h : ((2 * H : ℕ) : ℤ) ∣ (z - γ ^ 2).re ∧ ((2 * H : ℕ) : ℤ) ∣ (z - γ ^ 2).im) :
    sqM (2 * H) mask z = true := by
  obtain ⟨h1, h2⟩ := h
  rw [Zsqrtd.re_sub, re_sq] at h1
  rw [Zsqrtd.im_sub, im_sq] at h2
  have hHz : (0 : ℤ) < H := by exact_mod_cast hH
  obtain ⟨H₁, hH₁⟩ := hH2
  set x := γ.re % (H : ℤ) with hx
  set y := γ.im % (H : ℤ) with hy
  have hx0 : 0 ≤ x := Int.emod_nonneg _ hHz.ne'
  have hx1 : x < H := Int.emod_lt_of_pos _ hHz
  have hy0 : 0 ≤ y := Int.emod_nonneg _ hHz.ne'
  have hy1 : y < H := Int.emod_lt_of_pos _ hHz
  obtain ⟨kx, hkx⟩ : (H : ℤ) ∣ γ.re - x := (Int.mod_modEq γ.re H).dvd
  obtain ⟨ky, hky⟩ : (H : ℤ) ∣ γ.im - y := (Int.mod_modEq γ.im H).dvd
  have ex : γ.re = x + H * kx := by linarith
  have ey : γ.im = y + H * ky := by linarith
  have hHH : ((H : ℕ) : ℤ) = 2 * H₁ := by rw [hH₁]; push_cast; ring
  have hd1 : ((2 * H : ℕ) : ℤ) ∣ x * x + D * (y * y) - z.re := by
    have : x * x + D * (y * y) - z.re = -(z.re - (γ.re * γ.re + D * (γ.im * γ.im))) +
        ((2 * H : ℕ) : ℤ) * (-(x * kx + H₁ * kx * kx + D * y * ky + D * H₁ * ky * ky)) := by
      rw [ex, ey]; push_cast; rw [hHH]; ring
    rw [this]
    exact dvd_add (dvd_neg.mpr h1) (dvd_mul_right _ _)
  have hd2 : ((2 * H : ℕ) : ℤ) ∣ 2 * (x * y) - z.im := by
    have : 2 * (x * y) - z.im = -(z.im - 2 * (γ.re * γ.im)) +
        ((2 * H : ℕ) : ℤ) * (-(x * ky + kx * y + H * kx * ky)) := by
      rw [ex, ey]; push_cast; ring
    rw [this]
    exact dvd_add (dvd_neg.mpr h2) (dvd_mul_right _ _)
  have e1 : z.re % ((2 * H : ℕ) : ℤ) = (x * x + D * (y * y)) % ((2 * H : ℕ) : ℤ) :=
    (Int.modEq_iff_dvd.mpr hd1 : z.re ≡ x * x + D * (y * y) [ZMOD ((2 * H : ℕ) : ℤ)])
  have e2 : z.im % ((2 * H : ℕ) : ℤ) = (2 * (x * y)) % ((2 * H : ℕ) : ℤ) :=
    (Int.modEq_iff_dvd.mpr hd2 : z.im ≡ 2 * (x * y) [ZMOD ((2 * H : ℕ) : ℤ)])
  have hk := hM x.toNat (by omega) y.toNat (by omega)
  rw [Int.toNat_of_nonneg hx0, Int.toNat_of_nonneg hy0] at hk
  have hkey : keyM (2 * H) z.re z.im = keyM (2 * H) (x * x + D * (y * y)) (2 * (x * y)) := by
    unfold keyM; rw [e1, e2]
  unfold sqM
  rw [hkey]
  exact hk

/-- The residue test at `2`, modulo `M = 2H`: for some `u < M` with `e = 1`, or some even `e < M` with
`u = 1`, `k·α·η̄` is a square modulo `M`. -/
def tMT (H mask : ℕ) (a f d k : ℤ) (η : Zsqrtd D) : Bool :=
  ((List.range (2 * H)).any fun u => sqM (2 * H) mask ((k : Zsqrtd D) * (alpha a f (d * ((u : ℤ) * u)) 1 * star η))) ||
    ((List.range H).any fun j => sqM (2 * H) mask ((k : Zsqrtd D) * (alpha a f d (2 * (j : ℤ)) * star η)))

theorem alpha_scale (a f n e lm : ℤ) :
    ((lm : ℤ) : Zsqrtd D) ^ 2 * alpha a f n e = alpha a f (lm ^ 2 * n) (lm * e) := by
  ext <;> simp only [alpha, sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast] <;>
    ring

/-- `t^R` squared is `1` modulo `M` for every odd `t` (from a table of the residues). -/
theorem pow_sq_of_table {M R : ℕ} (hM : 0 < M) (hM2 : 2 ∣ M)
    (htab : ∀ t : ℕ, t < M → t % 2 = 1 → ((t : ℤ) ^ R * (t : ℤ) ^ R) % (M : ℤ) = 1) {t : ℤ}
    (ht : t % 2 = 1) : (t ^ R) ^ 2 ≡ 1 [ZMOD (M : ℤ)] := by
  have hMz : (0 : ℤ) < M := by exact_mod_cast hM
  set r := t % (M : ℤ) with hr
  have hr0 : 0 ≤ r := Int.emod_nonneg _ hMz.ne'
  have hr1 : r < M := Int.emod_lt_of_pos _ hMz
  have hr2 : r % 2 = 1 := by
    have : (2 : ℤ) ∣ (M : ℤ) := by exact_mod_cast hM2
    rw [hr, Int.emod_emod_of_dvd t this]; exact ht
  have hmod : t ≡ r [ZMOD (M : ℤ)] := (Int.mod_modEq t M).symm
  have h1 : (t ^ R) ^ 2 ≡ (r ^ R) ^ 2 [ZMOD (M : ℤ)] := (hmod.pow R).pow 2
  refine h1.trans ?_
  obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le hr0
  rw [hn] at hr1 hr2 ⊢
  have := htab n (by exact_mod_cast hr1) (by omega)
  have hM1 : (1 : ℤ) < M := by
    have : 2 ≤ M := Nat.le_of_dvd hM hM2
    exact_mod_cast this
  show ((n : ℤ) ^ R) ^ 2 % (M : ℤ) = 1 % (M : ℤ)
  rw [sq, this, Int.emod_eq_of_lt (by norm_num) hM1]

theorem tMT_sound {H mask R : ℕ} (hH : 0 < H) (hH2 : 2 ∣ H) (hR : 0 < R) (hM : MaskOK D H mask)
    (htab : ∀ t : ℕ, t < 2 * H → t % 2 = 1 → ((t : ℤ) ^ R * (t : ℤ) ^ R) % ((2 * H : ℕ) : ℤ) = 1)
    {a f n e d u k : ℤ} {η β : Zsqrtd D} (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2) : tMT H mask a f d k η = true := by
  set M : ℕ := 2 * H with hMdef
  have hM0 : 0 < M := by omega
  have hM2 : 2 ∣ M := ⟨H, rfl⟩
  have hMz : (0 : ℤ) < M := by exact_mod_cast hM0
  have hsq : ∀ {lm : ℤ} {w : Zsqrtd D}, ((M : ℤ) : Zsqrtd D) ∣ w - (lm : Zsqrtd D) ^ 2 * alpha a f n e →
      sqM M mask ((k : Zsqrtd D) * (w * star η)) = true := by
    intro lm w hw
    apply sqM_of hH hH2 hM (γ := (lm : Zsqrtd D) * β)
    have e1 : (k : Zsqrtd D) * (w * star η) - ((lm : Zsqrtd D) * β) ^ 2 =
        (w - (lm : Zsqrtd D) ^ 2 * alpha a f n e) * ((k : Zsqrtd D) * star η) +
          (lm : Zsqrtd D) ^ 2 * ((k : Zsqrtd D) * (alpha a f n e * star η) - β ^ 2) := by ring
    rw [h, sub_self, mul_zero, add_zero] at e1
    have hd : ((M : ℤ) : Zsqrtd D) ∣ (k : Zsqrtd D) * (w * star η) - ((lm : Zsqrtd D) * β) ^ 2 := by
      rw [e1]; exact Dvd.dvd.mul_right hw _
    exact (Zsqrtd.intCast_dvd (M : ℤ) _).mp hd
  unfold tMT
  rw [Bool.or_eq_true, List.any_eq_true, List.any_eq_true]
  by_cases he : e % 2 = 1
  · left
    set lm := e ^ (R - 1) with hlm
    have h2' : (lm * e) ^ 2 ≡ 1 [ZMOD (M : ℤ)] := by
      have : lm * e = e ^ R := by rw [hlm, ← pow_succ, Nat.sub_add_cancel hR]
      rw [this]; exact pow_sq_of_table hM0 hM2 htab he
    obtain ⟨q2, hq2⟩ : (M : ℤ) ∣ (lm * e) ^ 2 - 1 := h2'.symm.dvd
    set v := (lm * u) % (M : ℤ) with hv
    have hv0 : 0 ≤ v := Int.emod_nonneg _ hMz.ne'
    have hv1 : v < M := Int.emod_lt_of_pos _ hMz
    obtain ⟨q1, hq1⟩ : (M : ℤ) ∣ lm * u - v := (Int.mod_modEq (lm * u) M).dvd
    have hvu : v = lm * u - M * q1 := by linarith
    have hle : (lm * e) ^ 2 = 1 + M * q2 := by linarith
    refine ⟨v.toNat, List.mem_range.mpr (by omega), ?_⟩
    rw [Int.toNat_of_nonneg hv0]
    apply hsq (lm := lm)
    rw [alpha_scale, Zsqrtd.intCast_dvd]
    simp only [alpha, Zsqrtd.re_sub, Zsqrtd.im_sub]
    rw [hn]
    constructor
    · refine ⟨-2 * d * q1 * (v + lm * u) - a * q2, ?_⟩
      linear_combination (2 * d * (v + lm * u)) * hvu - a * hle
    · refine ⟨f * q2, ?_⟩
      linear_combination f * hle
  · right
    have he0 : e % 2 = 0 := by omega
    have hu1 : u % 2 = 1 := by
      by_contra hu
      have hu0 : u % 2 = 0 := by omega
      have h2u : (2 : ℤ) ∣ u := Int.dvd_of_emod_eq_zero hu0
      have h2n : (2 : ℤ) ∣ n := by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow h2u two_ne_zero) d
      exact Int.prime_two.not_isUnit (hne.isUnit_of_dvd' h2n (Int.dvd_of_emod_eq_zero he0))
    set lm := u ^ (R - 1) with hlm
    have h2' : (lm * u) ^ 2 ≡ 1 [ZMOD (M : ℤ)] := by
      have : lm * u = u ^ R := by rw [hlm, ← pow_succ, Nat.sub_add_cancel hR]
      rw [this]; exact pow_sq_of_table hM0 hM2 htab hu1
    obtain ⟨q2, hq2⟩ : (M : ℤ) ∣ (lm * u) ^ 2 - 1 := h2'.symm.dvd
    set v := (lm * e) % (M : ℤ) with hv
    have hv0 : 0 ≤ v := Int.emod_nonneg _ hMz.ne'
    have hv1 : v < M := Int.emod_lt_of_pos _ hMz
    obtain ⟨q1, hq1⟩ : (M : ℤ) ∣ lm * e - v := (Int.mod_modEq (lm * e) M).dvd
    have hve : v = lm * e - M * q1 := by linarith
    have hlu : (lm * u) ^ 2 = 1 + M * q2 := by linarith
    obtain ⟨e₁, he₁⟩ : (2 : ℤ) ∣ e := Int.dvd_of_emod_eq_zero he0
    have hMH : (M : ℤ) = 2 * H := by rw [hMdef]; push_cast; ring
    have hv2 : v = 2 * (lm * e₁ - H * q1) := by rw [hve, he₁, hMH]; ring
    set w := lm * e₁ - H * q1 with hw
    have hw0 : 0 ≤ w := by omega
    have hw1 : w < H := by omega
    refine ⟨w.toNat, List.mem_range.mpr (by omega), ?_⟩
    rw [Int.toNat_of_nonneg hw0, ← hv2]
    apply hsq (lm := lm)
    rw [alpha_scale, Zsqrtd.intCast_dvd]
    simp only [alpha, Zsqrtd.re_sub, Zsqrtd.im_sub]
    rw [hn]
    constructor
    · refine ⟨-2 * d * q2 - a * q1 * (v + lm * e), ?_⟩
      linear_combination (-2 * d) * hlu + (a * (v + lm * e)) * hve
    · refine ⟨f * q1 * (v + lm * e), ?_⟩
      linear_combination (-f * (v + lm * e)) * hve

/-! ### 6. Residues modulo a prime power, full square table -/

/-- The mask holds every square of `ℤ[√D]` modulo `M` (all residues `x, y < M`). -/
def MaskOKF (D : ℤ) (M mask : ℕ) : Prop :=
  ∀ x : ℕ, x < M → ∀ y : ℕ, y < M →
    mask.testBit (keyM M ((x : ℤ) * x + D * ((y : ℤ) * y)) (2 * ((x : ℤ) * y))) = true

theorem sqMF_of {M mask : ℕ} (hM : 0 < M) (hMk : MaskOKF D M mask) {z γ : Zsqrtd D}
    (h : (M : ℤ) ∣ (z - γ ^ 2).re ∧ (M : ℤ) ∣ (z - γ ^ 2).im) : sqM M mask z = true := by
  obtain ⟨h1, h2⟩ := h
  rw [Zsqrtd.re_sub, re_sq] at h1
  rw [Zsqrtd.im_sub, im_sq] at h2
  have hMz : (0 : ℤ) < M := by exact_mod_cast hM
  set x := γ.re % (M : ℤ) with hx
  set y := γ.im % (M : ℤ) with hy
  have hx0 : 0 ≤ x := Int.emod_nonneg _ hMz.ne'
  have hx1 : x < M := Int.emod_lt_of_pos _ hMz
  have hy0 : 0 ≤ y := Int.emod_nonneg _ hMz.ne'
  have hy1 : y < M := Int.emod_lt_of_pos _ hMz
  obtain ⟨kx, hkx⟩ : (M : ℤ) ∣ γ.re - x := (Int.mod_modEq γ.re M).dvd
  obtain ⟨ky, hky⟩ : (M : ℤ) ∣ γ.im - y := (Int.mod_modEq γ.im M).dvd
  have ex : γ.re = x + M * kx := by linarith
  have ey : γ.im = y + M * ky := by linarith
  have hd1 : (M : ℤ) ∣ x * x + D * (y * y) - z.re := by
    have : x * x + D * (y * y) - z.re = -(z.re - (γ.re * γ.re + D * (γ.im * γ.im))) +
        (M : ℤ) * (-(2 * x * kx + M * kx * kx + D * (2 * y * ky + M * ky * ky))) := by rw [ex, ey]; ring
    rw [this]
    exact dvd_add (dvd_neg.mpr h1) (dvd_mul_right _ _)
  have hd2 : (M : ℤ) ∣ 2 * (x * y) - z.im := by
    have : 2 * (x * y) - z.im = -(z.im - 2 * (γ.re * γ.im)) +
        (M : ℤ) * (-(2 * x * ky + 2 * kx * y + 2 * M * kx * ky)) := by rw [ex, ey]; ring
    rw [this]
    exact dvd_add (dvd_neg.mpr h2) (dvd_mul_right _ _)
  have e1 : z.re % (M : ℤ) = (x * x + D * (y * y)) % (M : ℤ) :=
    (Int.modEq_iff_dvd.mpr hd1 : z.re ≡ x * x + D * (y * y) [ZMOD (M : ℤ)])
  have e2 : z.im % (M : ℤ) = (2 * (x * y)) % (M : ℤ) :=
    (Int.modEq_iff_dvd.mpr hd2 : z.im ≡ 2 * (x * y) [ZMOD (M : ℤ)])
  have hk := hMk x.toNat (by omega) y.toNat (by omega)
  rw [Int.toNat_of_nonneg hx0, Int.toNat_of_nonneg hy0] at hk
  have hkey : keyM M z.re z.im = keyM M (x * x + D * (y * y)) (2 * (x * y)) := by
    unfold keyM; rw [e1, e2]
  unfold sqM
  rw [hkey]
  exact hk

/-- `t^R` squared is `1` modulo `M` for every `t` prime to `p` (from a table of the residues; `p ∣ M`). -/
theorem pow_sq_of_tableP {p M R : ℕ} (hM : 0 < M) (hpM : p ∣ M)
    (htab : ∀ t : ℕ, t < M → t % p ≠ 0 → ((t : ℤ) ^ R * (t : ℤ) ^ R) % (M : ℤ) = 1) {t : ℤ}
    (ht : ¬ (p : ℤ) ∣ t) : (t ^ R) ^ 2 ≡ 1 [ZMOD (M : ℤ)] := by
  have hMz : (0 : ℤ) < M := by exact_mod_cast hM
  set r := t % (M : ℤ) with hr
  have hr0 : 0 ≤ r := Int.emod_nonneg _ hMz.ne'
  have hr1 : r < M := Int.emod_lt_of_pos _ hMz
  have hpMz : (p : ℤ) ∣ (M : ℤ) := by exact_mod_cast hpM
  have hrp : ¬ (p : ℤ) ∣ r := by
    intro hh
    apply ht
    have h1 : (p : ℤ) ∣ t - r := hpMz.trans (Int.mod_modEq t M).dvd
    have := dvd_add h1 hh
    simpa using this
  have hmod : t ≡ r [ZMOD (M : ℤ)] := (Int.mod_modEq t M).symm
  have h1 : (t ^ R) ^ 2 ≡ (r ^ R) ^ 2 [ZMOD (M : ℤ)] := (hmod.pow R).pow 2
  refine h1.trans ?_
  obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le hr0
  rw [hn] at hr1 hrp ⊢
  have hnp : n % p ≠ 0 := by
    intro h0
    exact hrp (Int.natCast_dvd_natCast.mpr (Nat.dvd_of_mod_eq_zero h0))
  have := htab n (by exact_mod_cast hr1) hnp
  have hM1 : (1 : ℤ) < M ∨ M = 1 := by
    rcases Nat.lt_or_ge 1 M with h | h
    · left; exact_mod_cast h
    · right; omega
  show ((n : ℤ) ^ R) ^ 2 % (M : ℤ) = 1 % (M : ℤ)
  rcases hM1 with hM1 | hM1
  · rw [sq, this, Int.emod_eq_of_lt (by norm_num) hM1]
  · subst hM1; simp

/-- The residue test modulo `M` (a power of the prime `p`), with the full square table: for some `u < M` with
`e = 1`, or some `e = p·j < M` with `u = 1`, `k·α·η̄` is a square modulo `M`. -/
def tPT (p M mask : ℕ) (a f d k : ℤ) (η : Zsqrtd D) : Bool :=
  ((List.range M).any fun u => sqM M mask ((k : Zsqrtd D) * (alpha a f (d * ((u : ℤ) * u)) 1 * star η))) ||
    ((List.range (M / p)).any fun j =>
      sqM M mask ((k : Zsqrtd D) * (alpha a f d ((p : ℤ) * (j : ℤ)) * star η)))

theorem tPT_sound {p M mask R : ℕ} (hp : p.Prime) (hM : 0 < M) (hpM : p ∣ M) (hR : 0 < R)
    (hMk : MaskOKF D M mask)
    (htab : ∀ t : ℕ, t < M → t % p ≠ 0 → ((t : ℤ) ^ R * (t : ℤ) ^ R) % (M : ℤ) = 1)
    {a f n e d u k : ℤ} {η β : Zsqrtd D} (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : (k : Zsqrtd D) * (alpha a f n e * star η) = β ^ 2) : tPT p M mask a f d k η = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hMz : (0 : ℤ) < M := by exact_mod_cast hM
  obtain ⟨Q, hQ⟩ := hpM
  have hsq : ∀ {lm : ℤ} {w : Zsqrtd D}, ((M : ℤ) : Zsqrtd D) ∣ w - (lm : Zsqrtd D) ^ 2 * alpha a f n e →
      sqM M mask ((k : Zsqrtd D) * (w * star η)) = true := by
    intro lm w hw
    apply sqMF_of hM hMk (γ := (lm : Zsqrtd D) * β)
    have e1 : (k : Zsqrtd D) * (w * star η) - ((lm : Zsqrtd D) * β) ^ 2 =
        (w - (lm : Zsqrtd D) ^ 2 * alpha a f n e) * ((k : Zsqrtd D) * star η) +
          (lm : Zsqrtd D) ^ 2 * ((k : Zsqrtd D) * (alpha a f n e * star η) - β ^ 2) := by ring
    rw [h, sub_self, mul_zero, add_zero] at e1
    have hd : ((M : ℤ) : Zsqrtd D) ∣ (k : Zsqrtd D) * (w * star η) - ((lm : Zsqrtd D) * β) ^ 2 := by
      rw [e1]; exact Dvd.dvd.mul_right hw _
    exact (Zsqrtd.intCast_dvd (M : ℤ) _).mp hd
  unfold tPT
  rw [Bool.or_eq_true, List.any_eq_true, List.any_eq_true]
  by_cases he : (p : ℤ) ∣ e
  · right
    have hu : ¬ (p : ℤ) ∣ u := by
      intro hu
      have hpn : (p : ℤ) ∣ n := by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hu two_ne_zero) d
      exact hP.not_isUnit (hne.isUnit_of_dvd' hpn he)
    set lm := u ^ (R - 1) with hlm
    have h2' : (lm * u) ^ 2 ≡ 1 [ZMOD (M : ℤ)] := by
      have : lm * u = u ^ R := by rw [hlm, ← pow_succ, Nat.sub_add_cancel hR]
      rw [this]; exact pow_sq_of_tableP hM ⟨Q, hQ⟩ htab hu
    obtain ⟨q2, hq2⟩ : (M : ℤ) ∣ (lm * u) ^ 2 - 1 := h2'.symm.dvd
    set v := (lm * e) % (M : ℤ) with hv
    have hv0 : 0 ≤ v := Int.emod_nonneg _ hMz.ne'
    have hv1 : v < M := Int.emod_lt_of_pos _ hMz
    obtain ⟨q1, hq1⟩ : (M : ℤ) ∣ lm * e - v := (Int.mod_modEq (lm * e) M).dvd
    have hve : v = lm * e - M * q1 := by linarith
    have hlu : (lm * u) ^ 2 = 1 + M * q2 := by linarith
    obtain ⟨e₁, he₁⟩ := he
    have hMQ : (M : ℤ) = p * Q := by rw [hQ]; push_cast; ring
    have hv2 : v = p * (lm * e₁ - Q * q1) := by rw [hve, he₁, hMQ]; ring
    set w := lm * e₁ - Q * q1 with hw
    have hp0 : (0 : ℤ) < p := by exact_mod_cast hp.pos
    have hw0 : 0 ≤ w := by
      by_contra hneg
      have : v < 0 := by rw [hv2]; exact mul_neg_of_pos_of_neg hp0 (by linarith)
      linarith
    have hw1 : w < Q := by
      by_contra hge
      have : (M : ℤ) ≤ v := by rw [hv2, hMQ]; exact mul_le_mul_of_nonneg_left (by linarith) hp0.le
      linarith
    have hQM : M / p = Q := by rw [hQ]; exact Nat.mul_div_cancel_left Q hp.pos
    refine ⟨w.toNat, List.mem_range.mpr (by rw [hQM]; omega), ?_⟩
    rw [Int.toNat_of_nonneg hw0, ← hv2]
    apply hsq (lm := lm)
    rw [alpha_scale, Zsqrtd.intCast_dvd]
    simp only [alpha, Zsqrtd.re_sub, Zsqrtd.im_sub]
    rw [hn]
    constructor
    · refine ⟨-2 * d * q2 - a * q1 * (v + lm * e), ?_⟩
      linear_combination (-2 * d) * hlu + (a * (v + lm * e)) * hve
    · refine ⟨f * q1 * (v + lm * e), ?_⟩
      linear_combination (-f * (v + lm * e)) * hve
  · left
    set lm := e ^ (R - 1) with hlm
    have h2' : (lm * e) ^ 2 ≡ 1 [ZMOD (M : ℤ)] := by
      have : lm * e = e ^ R := by rw [hlm, ← pow_succ, Nat.sub_add_cancel hR]
      rw [this]; exact pow_sq_of_tableP hM ⟨Q, hQ⟩ htab he
    obtain ⟨q2, hq2⟩ : (M : ℤ) ∣ (lm * e) ^ 2 - 1 := h2'.symm.dvd
    set v := (lm * u) % (M : ℤ) with hv
    have hv0 : 0 ≤ v := Int.emod_nonneg _ hMz.ne'
    have hv1 : v < M := Int.emod_lt_of_pos _ hMz
    obtain ⟨q1, hq1⟩ : (M : ℤ) ∣ lm * u - v := (Int.mod_modEq (lm * u) M).dvd
    have hvu : v = lm * u - M * q1 := by linarith
    have hle : (lm * e) ^ 2 = 1 + M * q2 := by linarith
    refine ⟨v.toNat, List.mem_range.mpr (by omega), ?_⟩
    rw [Int.toNat_of_nonneg hv0]
    apply hsq (lm := lm)
    rw [alpha_scale, Zsqrtd.intCast_dvd]
    simp only [alpha, Zsqrtd.re_sub, Zsqrtd.im_sub]
    rw [hn]
    constructor
    · refine ⟨-2 * d * q1 * (v + lm * u) - a * q2, ?_⟩
      linear_combination (2 * d * (v + lm * u)) * hvu - a * hle
    · refine ⟨f * q2, ?_⟩
      linear_combination f * hle

end LeanRank.QuadDescent

#print axioms LeanRank.QuadDescent.iq_key
#print axioms LeanRank.QuadDescent.dvd_of_sq_dvd_sq
#print axioms LeanRank.QuadDescent.dvd_z_of_dvd_k
#print axioms LeanRank.QuadDescent.h90
#print axioms LeanRank.QuadDescent.reduce
#print axioms LeanRank.QuadDescent.prime_of_k
#print axioms LeanRank.QuadDescent.mem_classesOf
#print axioms LeanRank.QuadDescent.descentQ
#print axioms LeanRank.QuadDescent.eqT_sound
#print axioms LeanRank.QuadDescent.okk_of
#print axioms LeanRank.QuadDescent.dvd_iq_of_dvd_k
#print axioms LeanRank.QuadDescent.eqK_sound
#print axioms LeanRank.QuadDescent.clT_sound
#print axioms LeanRank.QuadDescent.t4T_sound
#print axioms LeanRank.QuadDescent.reT_sound
#print axioms LeanRank.QuadDescent.sqM_of
#print axioms LeanRank.QuadDescent.pow_sq_of_table
#print axioms LeanRank.QuadDescent.tMT_sound
#print axioms LeanRank.QuadDescent.sqMF_of
#print axioms LeanRank.QuadDescent.pow_sq_of_tableP
#print axioms LeanRank.QuadDescent.tPT_sound
