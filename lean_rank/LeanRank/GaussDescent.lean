import LeanRank.RankZeroIsog
import LeanRank.RankZeroMaps
import Mathlib.NumberTheory.PythagoreanTriples
import Mathlib.NumberTheory.Zsqrtd.Basic

/-!
# Gaussian-integer pieces of a full 2-descent over `ℚ × ℚ(i)`

Written by an AI model (k8, run 17); not read by a person.  Reviewed by a separate AI agent (r17n, run 17: holds).
Used by `Descent861.lean` and, through `Sqrt2Descent.lean`, by `Descent809.lean`, on which the census counts
`(861,620)`, `(609,200)`, `(809,409)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3).
Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5
(Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).

For `E : y² = x(x² + Ax + B)` with `A = 2A'`, `B = A'² + c'²` (so `x² + Ax + B` splits over `ℚ(i)`,
with root `θ = −A' + c'i ∈ ℤ[i]`), a rational point with `x = n/e²` gives the Gaussian integer
`α = n − θe² = (n + A'e²) − c'e²·i` of norm `n² + Ane² + Be⁴`.  Here, with `ℤ[i] = ℤ√(−1)` (Mathlib's
`Zsqrtd (-1)`, used only as a commutative ring with explicit components, no unique factorisation):
* `iota r z = re z + r·im z` and `iota_mul`: a ring map modulo `p` when `p ∣ r² + 1`;
* `pmA`, `qrI`: Euler's criterion evaluated by repeated squaring (`qrI_of`, from `EulerCrit.euler_of_sq`);
* `pyth`: a Gaussian integer whose norm is a square is `k·β²` or `k·i·β²` with `k ∈ ℤ` dividing both
  components (Mathlib's classification of Pythagorean triples);
* `descent2`: `α·η̄ = δ·β²` with `δ ∈ {r, r·i}` and `r` a product of a sublist of an explicit list of odd
  primes, when `N(η) = d` and `N(α) = dN²`;
* the local tests `cluster` (`p ∥ c'`, `p ∤ A'd`), `typeI` (`p` split, `π ∣ θ`, `ρ ∤ θ`),
  `typeIV` (`p ∥ A'`, `p² ∣ c'`), each with a conclusion read by `qrI`;
* the two tests on the quartic of the `x`-map, `eulC_sound` and `eulZ_sound`, and `descent_isog'`
  (`RankZeroIsog.descent_isog` keeping `IsCoprime n e`).
-/

open LeanRank.RankZeroGen (prods classesOf strip)
open LeanRank.RankZeroIsog (qv)
open LeanRank.RankZero (int_sq_of_rat_sq)
open LeanRank.EulerCrit (euler_of_sq intCop)

namespace LeanRank.GaussDescent

/-- `ℤ[i]`. -/
abbrev GI := Zsqrtd (-1)

/-! ### 1. Residues -/

/-- `ι_r(z) = re z + r · im z` (a ring map `ℤ[i] → ℤ/p` when `r² ≡ −1`). -/
def iota (r : ℤ) (z : GI) : ℤ := z.re + z.im * r

theorem iota_mul {p r : ℤ} (hr : p ∣ r * r + 1) (z w : GI) :
    iota r (z * w) ≡ iota r z * iota r w [ZMOD p] := by
  apply Int.modEq_iff_dvd.mpr
  have : iota r z * iota r w - iota r (z * w) = z.im * w.im * (r * r + 1) := by
    simp only [iota, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
  rw [this]
  exact Dvd.dvd.mul_left hr _

theorem iota_sq {p r : ℤ} (hr : p ∣ r * r + 1) (z : GI) :
    iota r (z ^ 2) ≡ iota r z ^ 2 [ZMOD p] := by
  rw [sq, sq]; exact iota_mul hr z z

/-- From `a·η̄ = δ·β²`: `ι(δ)·ι(β)² ≡ ι(a)·ι(η̄)`. -/
theorem iota_key {p r : ℤ} (hr : p ∣ r * r + 1) {a c δ β : GI} (h : a * c = δ * β ^ 2) :
    iota r δ * iota r β ^ 2 ≡ iota r a * iota r c [ZMOD p] := by
  have h1 := iota_mul hr a c
  have h2 := iota_mul hr δ (β ^ 2)
  have h3 := (iota_sq hr β).mul_left (iota r δ)
  rw [h] at h1
  exact h3.symm.trans (h2.symm.trans h1)

/-! ### 2. Euler's criterion by repeated squaring -/

/-- `pmA m fuel b k acc ≡ acc · b^k (mod m)` (`pmA_modEq`), with at most `fuel` squarings. -/
def pmA (m : ℤ) : ℕ → ℤ → ℕ → ℤ → ℤ
  | 0, _, _, acc => acc
  | fuel + 1, b, k, acc =>
      if k = 0 then acc else
        pmA m fuel (b * b % m) (k / 2) (if k % 2 = 1 then acc * b % m else acc)

theorem pmA_modEq (m : ℤ) : ∀ (fuel : ℕ) (b : ℤ) (k : ℕ) (acc : ℤ), k < 2 ^ fuel →
    pmA m fuel b k acc ≡ acc * b ^ k [ZMOD m]
  | 0, b, k, acc, hk => by
      have : k = 0 := by simpa using hk
      subst this
      show acc % m = acc * b ^ 0 % m
      simp
  | fuel + 1, b, k, acc, hk => by
      by_cases hk0 : k = 0
      · subst hk0
        show pmA m (fuel + 1) b 0 acc % m = acc * b ^ 0 % m
        simp [pmA]
      have hk2 : k / 2 < 2 ^ fuel := by rw [pow_succ] at hk; omega
      have ih := pmA_modEq m fuel (b * b % m) (k / 2)
        (if k % 2 = 1 then acc * b % m else acc) hk2
      simp only [pmA, ite_eq_right hk0]
      refine ih.trans ?_
      have hb : b * b % m ≡ b ^ 2 [ZMOD m] := by rw [sq]; exact Int.mod_modEq _ _
      rcases Nat.mod_two_eq_zero_or_one k with h0 | h1
      · rw [ite_eq_right (show ¬ (k % 2 = 1) by omega)]
        calc acc * (b * b % m) ^ (k / 2) ≡ acc * (b ^ 2) ^ (k / 2) [ZMOD m] :=
              (hb.pow _).mul_left _
          _ = acc * b ^ k := by rw [← pow_mul]; congr 2; omega
      · rw [ite_eq_left h1]
        calc acc * b % m * (b * b % m) ^ (k / 2) ≡ acc * b * (b ^ 2) ^ (k / 2) [ZMOD m] :=
              (Int.mod_modEq _ _).mul (hb.pow _)
          _ = acc * b ^ k := by
              rw [← pow_mul, mul_assoc, ← pow_succ']; congr 2; omega

/-- The Boolean residue test `z^((p−1)/2) ≡ 1 (mod p)`, by repeated squaring. -/
def qrI (p : ℕ) (z : ℤ) : Bool := pmA (p : ℤ) 64 (z % p) ((p - 1) / 2) 1 % p == 1

/-- **`qrI` passes on a residue**: `z·w² ≡ m²` modulo an odd prime `p ∤ m`. -/
theorem qrI_of {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {z w m : ℤ}
    (h : z * w ^ 2 ≡ m ^ 2 [ZMOD p]) (hm : ¬ (p : ℤ) ∣ m) : qrI p z = true := by
  have he := euler_of_sq hp hp2 h hm
  have hc := pmA_modEq (p : ℤ) 64 (z % p) ((p - 1) / 2) 1 hp64
  rw [one_mul] at hc
  unfold Int.ModEq at hc
  unfold qrI
  rw [beq_iff_eq, hc, he]

/-- `qrI` with the congruence given as a divisibility. -/
theorem qrI_of_dvd {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {z w m : ℤ}
    (h : (p : ℤ) ∣ m ^ 2 - z * w ^ 2) (hm : ¬ (p : ℤ) ∣ m) : qrI p z = true :=
  qrI_of hp hp2 hp64 (Int.modEq_iff_dvd.mpr h) hm

/-! ### 3. Gaussian integers: the classes `r` and `r·i` -/

/-- `dl 0 r = r`, `dl (t+1) r = r·i`. -/
def dl (t : ℕ) (r : ℤ) : GI := if t = 0 then ⟨r, 0⟩ else ⟨0, r⟩

theorem dl0 (r : ℤ) : dl 0 r = ⟨r, 0⟩ := rfl

theorem dl1 (r : ℤ) : dl 1 r = ⟨0, r⟩ := rfl

theorem norm_dl (t : ℕ) (r : ℤ) : (dl t r).norm = r * r := by
  unfold dl; split_ifs <;> simp [Zsqrtd.norm_def]

theorem dl_mul_int (t : ℕ) (r s : ℤ) : dl t (s * r) = (s : GI) * dl t r := by
  unfold dl; split_ifs <;> ext <;> simp

theorem dl_zero (t : ℕ) : dl t 0 = 0 := by
  unfold dl; split_ifs <;> ext <;> simp

/-- `dl t (k w²) β² = dl t k (wβ)²`. -/
theorem dl_sq (t : ℕ) (k w : ℤ) (β : GI) : dl t (k * w ^ 2) * β ^ 2 = dl t k * ((w : GI) * β) ^ 2 := by
  rw [mul_comm k, dl_mul_int]; push_cast; ring

/-- `−1 = i²`. -/
theorem dl_neg (t : ℕ) (k : ℤ) (β : GI) : dl t (-k) * β ^ 2 = dl t k * (Zsqrtd.sqrtd * β) ^ 2 := by
  have hi : (Zsqrtd.sqrtd : GI) ^ 2 = -1 := by ext <;> simp [sq]
  have : dl t (-k) = ((-1 : ℤ) : GI) * dl t k := by rw [← dl_mul_int]; ring_nf
  rw [this, mul_pow, hi]; push_cast; ring

/-- `2 = −i(1 + i)²`: `2k = (ki)·(i(1 + i))²`. -/
theorem dl_two0 (k : ℤ) (β : GI) :
    dl 0 (2 * k) * β ^ 2 = dl 1 k * (Zsqrtd.sqrtd * (1 + Zsqrtd.sqrtd) * β) ^ 2 := by
  have : dl 1 k * (Zsqrtd.sqrtd * (1 + Zsqrtd.sqrtd)) ^ 2 = dl 0 (2 * k) := by
    ext <;> simp [dl1, dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
  rw [mul_pow, ← mul_assoc, this]

/-- `2ki = k·(1 + i)²`. -/
theorem dl_two1 (k : ℤ) (β : GI) :
    dl 1 (2 * k) * β ^ 2 = dl 0 k * ((1 + Zsqrtd.sqrtd) * β) ^ 2 := by
  have : dl 0 k * (1 + Zsqrtd.sqrtd) ^ 2 = dl 1 (2 * k) := by
    ext <;> simp [dl1, dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
  rw [mul_pow, ← mul_assoc, this]

theorem sq_re (β : GI) : (β ^ 2).re = β.re * β.re - β.im * β.im := by
  rw [sq, Zsqrtd.re_mul]; ring

theorem sq_im (β : GI) : (β ^ 2).im = 2 * (β.re * β.im) := by
  rw [sq, Zsqrtd.im_mul]; ring

/-- An odd prime dividing both components of `β²` divides both components of `β`. -/
theorem dvd_of_dvd_sq {p : ℤ} (hp : Prime p) (hp2 : ¬ p ∣ 2) {β : GI}
    (h1 : p ∣ (β ^ 2).re) (h2 : p ∣ (β ^ 2).im) : p ∣ β.re ∧ p ∣ β.im := by
  rw [sq_re] at h1
  rw [sq_im] at h2
  rcases hp.dvd_or_dvd h2 with h | h
  · exact absurd h hp2
  rcases hp.dvd_or_dvd h with h | h
  · refine ⟨h, ?_⟩
    have : p ∣ β.im * β.im := by
      have := dvd_sub (Dvd.dvd.mul_right h β.re) h1; convert this using 1; ring
    exact (hp.dvd_or_dvd this).elim id id
  · refine ⟨?_, h⟩
    have : p ∣ β.re * β.re := by
      have := dvd_add h1 (Dvd.dvd.mul_right h β.im); convert this using 1; ring
    exact (hp.dvd_or_dvd this).elim id id

/-- `(p : ℤ[i]) ∣ δ·β²` with `δ = dl t r`, `p ∤ r` (odd prime) gives `β = p·β₁`. -/
theorem split_beta {p : ℤ} (hp : Prime p) (hp2 : ¬ p ∣ 2) {t : ℕ} {r : ℤ} (hr : ¬ p ∣ r) {β : GI}
    (h : (p : GI) ∣ dl t r * β ^ 2) : ∃ β₁ : GI, β = (p : GI) * β₁ := by
  have h' : (p : GI) ∣ ((r * r : ℤ) : GI) * β ^ 2 := by
    have e : ((r * r : ℤ) : GI) * β ^ 2 = star (dl t r) * (dl t r * β ^ 2) := by
      rw [← mul_assoc]
      have : star (dl t r) * dl t r = ((r * r : ℤ) : GI) := by
        rw [mul_comm (star (dl t r)), ← Zsqrtd.norm_eq_mul_conj, norm_dl]
      rw [this]
    rw [e]; exact Dvd.dvd.mul_left h _
  rw [Zsqrtd.intCast_dvd] at h'
  obtain ⟨h1, h2⟩ := h'
  simp only [Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast, mul_zero, zero_mul,
    add_zero] at h1 h2
  have hrr : ¬ p ∣ r * r := fun hh => (hp.dvd_or_dvd hh).elim hr hr
  have h1' : p ∣ (β ^ 2).re := by
    rcases hp.dvd_or_dvd h1 with hh | hh
    · exact absurd hh hrr
    · exact hh
  have h2' : p ∣ (β ^ 2).im := by
    rcases hp.dvd_or_dvd h2 with hh | hh
    · exact absurd hh hrr
    · exact hh
  obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := dvd_of_dvd_sq hp hp2 h1' h2'
  exact ⟨⟨a, b⟩, by ext <;> simp [ha, hb]⟩

/-! ### 4. Pythagorean descent and the classes -/

/-- A Gaussian integer whose norm is a square: `z = k·β²` or `z = k·i·β²`, `k ∣ re z, im z`. -/
theorem pyth {z : GI} {c : ℤ} (h : z.re * z.re + z.im * z.im = c * c) :
    ∃ k : ℤ, ∃ t : ℕ, t < 2 ∧ ∃ β : GI, z = dl t k * β ^ 2 ∧ k ∣ z.re ∧ k ∣ z.im := by
  have hpt : PythagoreanTriple z.re z.im c := h
  obtain ⟨k, m, n, hc, -⟩ := hpt.classified
  rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · refine ⟨k, 0, by norm_num, ⟨m, n⟩, ?_, ⟨_, h1⟩, ⟨_, h2⟩⟩
    ext
    · rw [h1]; simp only [dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
    · rw [h2]; simp only [dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
  · refine ⟨k, 1, by norm_num, ⟨m, -n⟩, ?_, ⟨_, h1⟩, ⟨_, h2⟩⟩
    ext
    · rw [h1]; simp only [dl1, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
    · rw [h2]; simp only [dl1, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring

/-- Every prime factor in `S` (no other prime factor): `N = u·w²`, `u ∈ prods S`. -/
theorem strip_all (S : List ℕ) (hS : ∀ p ∈ S, p.Prime) (N : ℕ) (hN : N ≠ 0)
    (hall : ∀ q : ℕ, q.Prime → q ∣ N → q ∈ S) : ∃ u ∈ prods S, ∃ w : ℕ, N = u * w ^ 2 := by
  obtain ⟨u, hu, w, N', hNe, hS', -⟩ := strip S hS N hN
  have hN' : N' = 1 := by
    by_contra h1
    obtain ⟨q, hq, hqN⟩ := Nat.exists_prime_and_dvd h1
    exact hS' q (hall q hq (by rw [hNe]; exact Dvd.dvd.mul_left hqN _)) hqN
  exact ⟨u, hu, w, by rw [hNe, hN', mul_one]⟩

/-- `α = (n + A'e²) − c'e²·i`. -/
def alpha (Ap cp n e : ℤ) : GI := ⟨n + Ap * e ^ 2, -(cp * e ^ 2)⟩

theorem norm_alpha (Ap cp n e : ℤ) :
    (alpha Ap cp n e).norm = (n + Ap * e ^ 2) ^ 2 + cp ^ 2 * e ^ 4 := by
  simp only [alpha, Zsqrtd.norm_def]; ring

theorem iota_alpha (Ap cp n e r : ℤ) : iota r (alpha Ap cp n e) = n - (-Ap + cp * r) * e ^ 2 := by
  simp only [iota, alpha]; ring

/-- **The Gaussian descent**: `α·η̄ = dl t r · β²`, `t < 2`, `r` a product of a sublist of `S`
(odd primes), when `N(η) = d`, `N(α) = d N²`, the primes of `c'` and of `d` are `2` or in `S`. -/
theorem descent2 {Ap cp n e d N : ℤ} {η : GI} (S : List ℕ) (hS : ∀ p ∈ S, p.Prime)
    (hcpS : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ cp → p ∈ 2 :: S)
    (hdS : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ d → p ∈ 2 :: S)
    (hcp : cp ≠ 0) (he : e ≠ 0) (hd : d ≠ 0) (hne : IsCoprime n e) (hη : η * star η = (d : GI))
    (hG : (n + Ap * e ^ 2) ^ 2 + cp ^ 2 * e ^ 4 = d * N ^ 2) :
    ∃ t : ℕ, t < 2 ∧ ∃ r ∈ prods S, ∃ β : GI, alpha Ap cp n e * star η = dl t r * β ^ 2 := by
  set z := alpha Ap cp n e * star η with hz
  have hηn : η.norm = d := by
    have := Zsqrtd.norm_eq_mul_conj η
    rw [hη] at this
    exact_mod_cast this
  have hzn : z.norm = (d * N) * (d * N) := by
    rw [hz, Zsqrtd.norm_mul, Zsqrtd.norm_conj, hηn, norm_alpha, hG]; ring
  have hzc : z.re * z.re + z.im * z.im = (d * N) * (d * N) := by
    rw [← hzn, Zsqrtd.norm_def]; ring
  obtain ⟨k, t, ht, β, hzk, hkre, hkim⟩ := pyth hzc
  have hz0 : z ≠ 0 := by
    intro h0
    have h1 : z.norm = 0 := by rw [h0, Zsqrtd.norm_zero]
    rw [hz, Zsqrtd.norm_mul, Zsqrtd.norm_conj, hηn, norm_alpha] at h1
    have h2 : 0 < cp ^ 2 * e ^ 4 := by
      have he4 : e ^ 4 = (e ^ 2) ^ 2 := by ring
      rw [he4]
      exact mul_pos (LeanRank.RankZeroGen.sq_pos' hcp)
        (LeanRank.RankZeroGen.sq_pos' (pow_ne_zero 2 he))
    have h3 : 0 ≤ (n + Ap * e ^ 2) ^ 2 := sq_nonneg _
    rcases mul_eq_zero.mp h1 with h4 | h4
    · linarith
    · exact hd h4
  have hk0 : k ≠ 0 := by
    rintro rfl
    apply hz0; rw [hzk, dl_zero, zero_mul]
  -- the prime factors of `k`
  have hall : ∀ q : ℕ, q.Prime → q ∣ k.natAbs → q ∈ 2 :: S := by
    intro q hq hqk
    have hqk' : (q : ℤ) ∣ k := Int.natCast_dvd.mpr hqk
    have hqz : ((q : ℤ) : GI) ∣ z :=
      (Zsqrtd.intCast_dvd (q : ℤ) z).mpr ⟨hqk'.trans hkre, hqk'.trans hkim⟩
    have hqad' : ((q : ℤ) : GI) ∣ alpha Ap cp n e * (d : GI) := by
      have : alpha Ap cp n e * (d : GI) = z * η := by
        rw [hz, mul_assoc, mul_comm (star η), hη]
      rw [this]; exact Dvd.dvd.mul_right hqz _
    rw [Zsqrtd.intCast_dvd] at hqad'
    obtain ⟨h1, h2⟩ := hqad'
    simp only [alpha, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast, mul_zero,
      add_zero, zero_add] at h1 h2
    have hqP : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
    by_cases hqd : (q : ℤ) ∣ d
    · exact hdS q hq hqd
    · have h1' : (q : ℤ) ∣ n + Ap * e ^ 2 := by
        rcases hqP.dvd_or_dvd h1 with hh | hh
        · exact hh
        · exact absurd hh hqd
      have h2' : (q : ℤ) ∣ cp * e ^ 2 := by
        have h2'' : (q : ℤ) ∣ d * (cp * e ^ 2) := by
          have := dvd_neg.mpr h2; convert this using 1; ring
        rcases hqP.dvd_or_dvd h2'' with hh | hh
        · exact absurd hh hqd
        · exact hh
      rcases hqP.dvd_or_dvd h2' with hh | hh
      · exact hcpS q hq hh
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
  -- `k = ± u w²`
  have hz1 : ∃ t' : ℕ, t' < 2 ∧ ∃ β' : GI, z = dl t' (u : ℤ) * β' ^ 2 := by
    rcases Int.natAbs_eq k with hk | hk
    · refine ⟨t, ht, (w : GI) * β, ?_⟩
      rw [hzk, hk, hkw]; push_cast
      have := dl_sq t (u : ℤ) (w : ℤ) β
      push_cast at this; exact this
    · refine ⟨t, ht, Zsqrtd.sqrtd * ((w : GI) * β), ?_⟩
      rw [hzk, hk, hkw]; push_cast
      rw [dl_neg]
      have := dl_sq t (u : ℤ) (w : ℤ) (Zsqrtd.sqrtd * β)
      push_cast at this
      rw [this]; ring
  obtain ⟨t', ht', β', hz2⟩ := hz1
  -- fold the factor `2`
  have hu' : u ∈ prods S ∨ ∃ u' ∈ prods S, u = 2 * u' := by
    simp only [prods, List.mem_append, List.mem_map] at hu
    rcases hu with hu | ⟨u', hu', rfl⟩
    · exact Or.inl hu
    · exact Or.inr ⟨u', hu', rfl⟩
  rcases hu' with hu' | ⟨u', hu', rfl⟩
  · exact ⟨t', ht', u, hu', β', hz2⟩
  · interval_cases t'
    · refine ⟨1, by norm_num, u', hu', Zsqrtd.sqrtd * (1 + Zsqrtd.sqrtd) * β', ?_⟩
      rw [← dl_two0]; push_cast at hz2; exact hz2
    · refine ⟨0, by norm_num, u', hu', (1 + Zsqrtd.sqrtd) * β', ?_⟩
      rw [← dl_two1]; push_cast at hz2; exact hz2

/-! ### 5. Local tests -/

theorem not_dvd_of_emod {p x : ℤ} (h : x % p ≠ 0) : ¬ p ∣ x := fun hh => h (Int.emod_eq_zero_of_dvd hh)

/-- Cancel an integer factor `p ≠ 0`. -/
theorem cancel_int {p : ℤ} (hp : p ≠ 0) {a b : GI} (h : (p : GI) * a = (p : GI) * b) : a = b :=
  Zsqrtd.eq_of_smul_eq_smul_left hp h

/-- If `p ∣ α₁·η̄` (Gaussian) and `η·η̄ = d`, then `p` divides both components of `α₁·d`. -/
theorem dvd_mul_d {p d : ℤ} {a η : GI} (hη : η * star η = (d : GI)) (h : (p : GI) ∣ a * star η) :
    p ∣ a.re * d ∧ p ∣ a.im * d := by
  have h' : (p : GI) ∣ a * (d : GI) := by
    have : a * (d : GI) = a * star η * η := by rw [mul_assoc, mul_comm (star η), hη]
    rw [this]; exact Dvd.dvd.mul_right h _
  rw [Zsqrtd.intCast_dvd] at h'
  obtain ⟨h1, h2⟩ := h'
  simp only [Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast, mul_zero,
    add_zero, zero_add] at h1 h2
  exact ⟨h1, h2⟩

/-- **The cluster test** (`p ∥ c'`, `p ∤ A'd`, `p` odd): `p ∤ r` and `d` a residue, or `p ∣ r` and
`−A'd` a residue. -/
theorem cluster {Ap cp n e d u r : ℤ} {t : ℕ} {η β : GI} {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64)
    {c1 : ℤ} (hcp : cp = p * c1) (hcp2 : ¬ (p : ℤ) ∣ c1) (hA : ¬ (p : ℤ) ∣ Ap) (hdp : ¬ (p : ℤ) ∣ d)
    (hne : IsCoprime n e) (hn : n = d * u ^ 2) (hη : η * star η = (d : GI))
    (h : alpha Ap cp n e * star η = dl t r * β ^ 2) :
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
  have hnorm : ((n + Ap * e ^ 2) ^ 2 + cp ^ 2 * e ^ 4) * d = (r * β.norm) ^ 2 := by
    have := congrArg Zsqrtd.norm h
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_conj, hηn, norm_alpha, Zsqrtd.norm_mul, norm_dl,
      sq β, Zsqrtd.norm_mul] at this
    rw [this]; ring
  by_cases hw : (p : ℤ) ∣ n + Ap * e ^ 2
  · -- `p ∣ n + A'e²`
    right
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
      set α₁ : GI := ⟨W, -(c1 * e ^ 2)⟩ with hα₁
      have hαp : alpha Ap cp n e = ((p : ℤ) : GI) * α₁ := by
        ext
        · simp only [alpha, hα₁, Zsqrtd.re_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
          rw [hW]; ring
        · simp only [alpha, hα₁, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
          rw [hcp]; ring
      have hdiv' : ((p : ℤ) : GI) ∣ dl t r * β ^ 2 := by
        rw [← h, hαp, mul_assoc]; exact Dvd.intro _ rfl
      obtain ⟨β₁, hβ₁⟩ := split_beta hP hp2' hr hdiv'
      have h2 : alpha Ap cp n e * star η =
          ((p : ℤ) : GI) * (((p : ℤ) : GI) * (dl t r * β₁ ^ 2)) := by
        rw [h, hβ₁]; ring
      rw [hαp, mul_assoc] at h2
      have h3 := cancel_int (Int.natCast_ne_zero.mpr hp.ne_zero) h2
      have h4 : ((p : ℤ) : GI) ∣ α₁ * star η := ⟨_, h3⟩
      obtain ⟨-, h5⟩ := dvd_mul_d hη h4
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
  · -- `p ∤ n + A'e²`
    left
    have key : (p : ℤ) ∣ (r * β.norm) ^ 2 - d * (n + Ap * e ^ 2) ^ 2 := by
      rw [← hnorm]
      have : ((n + Ap * e ^ 2) ^ 2 + cp ^ 2 * e ^ 4) * d - d * (n + Ap * e ^ 2) ^ 2 =
          (p : ℤ) * (c1 * cp * e ^ 4 * d) := by rw [hcp]; ring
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

/-- **The test at a split prime `p = πρ` with `π ∣ θ`, `ρ ∤ θ`** (`ι_π`, `ι_ρ` the two residue
maps). -/
theorem typeI {Ap cp n e d u r : ℤ} {t : ℕ} {η β : GI} {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {rρ rπ : ℤ} (hρ : (p : ℤ) ∣ rρ * rρ + 1)
    (hπ : (p : ℤ) ∣ rπ * rπ + 1) (hθπ : (p : ℤ) ∣ -Ap + cp * rπ) (hθρ : ¬ (p : ℤ) ∣ -Ap + cp * rρ)
    (hηρ : ¬ (p : ℤ) ∣ iota rρ (star η)) (hηπ : ¬ (p : ℤ) ∣ d → ¬ (p : ℤ) ∣ iota rπ (star η))
    (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : alpha Ap cp n e * star η = dl t r * β ^ 2) :
    qrI p (iota rρ (dl t r) * iota rρ (star η) * (Ap - cp * rρ)) = true ∨
      qrI p (iota rπ (dl t r) * iota rπ (star η) * d) = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  by_cases hpn : (p : ℤ) ∣ n
  · left
    have hpe : ¬ (p : ℤ) ∣ e := fun hpe => hP.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
    have key := iota_key (p := (p : ℤ)) hρ h
    rw [iota_alpha] at key
    set θ := -Ap + cp * rρ with hθdef
    set c := iota rρ (star η)
    refine qrI_of_dvd hp hp2 hp64 (w := iota rρ β) (m := θ * e * c) ?_ ?_
    · have e1 : (θ * e * c) ^ 2 - iota rρ (dl t r) * c * (Ap - cp * rρ) * iota rρ β ^ 2 =
          θ * c ^ 2 * n + θ * c * (iota rρ (dl t r) * iota rρ β ^ 2 - (n - θ * e ^ 2) * c) := by
        have : Ap - cp * rρ = -θ := by rw [hθdef]; ring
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
    have hpu : ¬ (p : ℤ) ∣ u := fun hh => hpn (by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hh two_ne_zero) d)
    have key := iota_key (p := (p : ℤ)) hπ h
    rw [iota_alpha] at key
    set θ := -Ap + cp * rπ
    set c := iota rπ (star η)
    refine qrI_of_dvd hp hp2 hp64 (w := iota rπ β) (m := c * d * u) ?_ ?_
    · have e1 : (c * d * u) ^ 2 - iota rπ (dl t r) * c * d * iota rπ β ^ 2 =
          c * d * ((n - θ * e ^ 2) * c - iota rπ (dl t r) * iota rπ β ^ 2) + c * d * (θ * e ^ 2 * c) := by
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

/-- **The test at `p ∥ A'`, `p² ∣ c'`** (one residue map `ι_ρ`). -/
theorem typeIV {Ap cp n e d u r : ℤ} {t : ℕ} {η β : GI} {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {ρ A1 c2 : ℤ} (hρ : (p : ℤ) ∣ ρ * ρ + 1) (hA : Ap = p * A1)
    (hA1 : ¬ (p : ℤ) ∣ A1) (hc : cp = p * (p * c2)) (hdp : ¬ (p : ℤ) ∣ d)
    (hηρ : ¬ (p : ℤ) ∣ iota ρ (star η)) (hη : η * star η = (d : GI))
    (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (h : alpha Ap cp n e * star η = dl t r * β ^ 2) :
    qrI p (iota ρ (dl t r) * iota ρ (star η) * d) = true ∨
      ((p : ℤ) ∣ r ∧ qrI p (iota ρ (dl t (r / p)) * iota ρ (star η) * A1) = true) := by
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
    -- `α = p·α₁`
    set α₁ : GI := ⟨(p : ℤ) * d * u₁ ^ 2 + A1 * e ^ 2, -((p : ℤ) * c2 * e ^ 2)⟩ with hα₁
    have hαp : alpha Ap cp n e = ((p : ℤ) : GI) * α₁ := by
      ext
      · simp only [alpha, hα₁, Zsqrtd.re_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hn, hu₁, hA]; ring
      · simp only [alpha, hα₁, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]
        rw [hc]; ring
    have hpr : (p : ℤ) ∣ r := by
      by_contra hr
      have hdiv : ((p : ℤ) : GI) ∣ dl t r * β ^ 2 := by
        rw [← h, hαp, mul_assoc]; exact Dvd.intro _ rfl
      obtain ⟨β₁, hβ₁⟩ := split_beta hP hp2' hr hdiv
      have h2 : alpha Ap cp n e * star η =
          ((p : ℤ) : GI) * (((p : ℤ) : GI) * (dl t r * β₁ ^ 2)) := by
        rw [h, hβ₁]; ring
      rw [hαp, mul_assoc] at h2
      have h3 := cancel_int hp0 h2
      have h4 : ((p : ℤ) : GI) ∣ α₁ * star η := ⟨_, h3⟩
      obtain ⟨h5, -⟩ := dvd_mul_d hη h4
      simp only [hα₁] at h5
      have h7 : (p : ℤ) ∣ (p : ℤ) * d * u₁ ^ 2 * d := ⟨d * u₁ ^ 2 * d, by ring⟩
      have h6 : (p : ℤ) ∣ A1 * e ^ 2 * d := by
        have := dvd_sub h5 h7
        convert this using 1; ring
      rcases hP.dvd_or_dvd h6 with hh | hh
      · rcases hP.dvd_or_dvd hh with hh' | hh'
        · exact hA1 hh'
        · exact hpe (hP.dvd_of_dvd_pow hh')
      · exact hdp hh
    refine ⟨hpr, ?_⟩
    obtain ⟨r₁, hr₁⟩ := hpr
    have hrp : r / p = r₁ := by rw [hr₁]; exact Int.mul_ediv_cancel_left _ hp0
    rw [hrp]
    have h2 : ((p : ℤ) : GI) * (α₁ * star η) = ((p : ℤ) : GI) * (dl t r₁ * β ^ 2) := by
      rw [← mul_assoc, ← hαp, h, hr₁, dl_mul_int]; ring
    have h3 := cancel_int hp0 h2
    have key := iota_key (p := (p : ℤ)) hρ h3
    have hi : iota ρ α₁ = (p : ℤ) * (d * u₁ ^ 2 - c2 * e ^ 2 * ρ) + A1 * e ^ 2 := by
      simp only [iota, hα₁]; ring
    rw [hi] at key
    refine qrI_of_dvd hp hp2 hp64 (w := iota ρ β) (m := iota ρ (star η) * A1 * e) ?_ ?_
    · have e1 : (iota ρ (star η) * A1 * e) ^ 2 -
          iota ρ (dl t r₁) * iota ρ (star η) * A1 * iota ρ β ^ 2 =
          iota ρ (star η) * A1 * (((p : ℤ) * (d * u₁ ^ 2 - c2 * e ^ 2 * ρ) + A1 * e ^ 2) *
            iota ρ (star η) - iota ρ (dl t r₁) * iota ρ β ^ 2) -
          iota ρ (star η) * A1 * ((p : ℤ) * ((d * u₁ ^ 2 - c2 * e ^ 2 * ρ) * iota ρ (star η))) := by
        ring
      rw [e1]
      exact dvd_sub (Dvd.dvd.mul_left (Int.ModEq.dvd key) _)
        (Dvd.dvd.mul_left (dvd_mul_right _ _) _)
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · rcases hP.dvd_or_dvd hh' with h3 | h3
        · exact hηρ h3
        · exact hA1 h3
      · exact hpe hh'
  · left
    have hpu : ¬ (p : ℤ) ∣ u := fun hh =>
      hpn (by rw [hn]; exact Dvd.dvd.mul_left (dvd_pow hh two_ne_zero) d)
    have key := iota_key (p := (p : ℤ)) hρ h
    rw [iota_alpha] at key
    refine qrI_of_dvd hp hp2 hp64 (w := iota ρ β) (m := iota ρ (star η) * d * u) ?_ ?_
    · have e1 : (iota ρ (star η) * d * u) ^ 2 - iota ρ (dl t r) * iota ρ (star η) * d * iota ρ β ^ 2 =
          iota ρ (star η) * d * ((n - (-Ap + cp * ρ) * e ^ 2) * iota ρ (star η) -
            iota ρ (dl t r) * iota ρ β ^ 2) +
            iota ρ (star η) * d * ((-Ap + cp * ρ) * e ^ 2 * iota ρ (star η)) := by
        rw [hn]; ring
      rw [e1]
      have hθ : (p : ℤ) ∣ -Ap + cp * ρ := by
        rw [hA, hc]; exact ⟨-A1 + p * c2 * ρ, by ring⟩
      exact dvd_add (Dvd.dvd.mul_left (Int.ModEq.dvd key) _)
        (Dvd.dvd.mul_left (Dvd.dvd.mul_right (Dvd.dvd.mul_right hθ _) _) _)
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · rcases hP.dvd_or_dvd hh' with h3 | h3
        · exact hηρ h3
        · exact hdp h3
      · exact hpu hh'

/-! ### 6. The `x`-map: descent and two tests on the quartic -/

/-- `RankZeroIsog.descent_isog`, keeping `n = d u²` and `IsCoprime n e`. -/
theorem descent_isog' {a b : ℤ} (S : List ℕ) (hS : ∀ p ∈ S, p.Prime)
    (hd : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ b → p ∈ S) {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + a * x + b)) (hx0 : x ≠ 0) :
    ∃ n e u d : ℤ, d ∈ classesOf S ∧ e ≠ 0 ∧ u ≠ 0 ∧ d ≠ 0 ∧ x * (e : ℚ) ^ 2 = n ∧ n = d * u ^ 2 ∧
      IsCoprime n e ∧ IsCoprime u e ∧
      ∃ M : ℤ, M ^ 2 = d * (d ^ 2 * u ^ 4 + a * d * u ^ 2 * e ^ 2 + b * e ^ 4) := by
  obtain ⟨n, q, hq0, hxq, hcop⟩ : ∃ n q : ℤ, 0 < q ∧ x * q = n ∧ IsCoprime n q :=
    ⟨x.num, x.den, by exact_mod_cast x.den_pos, by exact_mod_cast Rat.mul_den_eq_num x,
      Int.isCoprime_iff_gcd_eq_one.mpr x.reduced⟩
  obtain ⟨Y, hY⟩ : ∃ Y : ℤ, Y ^ 2 = q * (n * (n ^ 2 + a * n * q + b * q ^ 2)) := by
    apply int_sq_of_rat_sq (r := y * q ^ 2)
    push_cast
    linear_combination (q : ℚ) ^ 4 * h + (q : ℚ) * ((x * q) ^ 2 + x * q * n + n ^ 2 +
      a * q * (x * q + n) + b * q ^ 2) * hxq
  obtain ⟨u₀, v₀, huv⟩ := hcop
  have hcop2 : IsCoprime q (n * (n ^ 2 + a * n * q + b * q ^ 2)) := by
    have c1 : IsCoprime q n := ⟨v₀, u₀, by linear_combination huv⟩
    have c2 : IsCoprime q (n ^ 2 + a * n * q + b * q ^ 2) :=
      ⟨2 * v₀ - v₀ ^ 2 * q - u₀ ^ 2 * (a * n + b * q), u₀ ^ 2, by
        linear_combination (u₀ * n - v₀ * q + 1) * huv⟩
    exact c1.mul_right c2
  obtain ⟨e, he⟩ := Int.sq_of_gcd_eq_one (Int.isCoprime_iff_gcd_eq_one.mp hcop2) hY.symm
  have hqe : q = e ^ 2 := by
    rcases he with he | he
    · exact he
    · nlinarith [sq_nonneg e]
  have he0 : e ≠ 0 := by rintro rfl; rw [hqe] at hq0; norm_num at hq0
  have hne : IsCoprime n e := ⟨u₀, v₀ * e, by rw [hqe] at huv; linear_combination huv⟩
  have hxe : x * (e : ℚ) ^ 2 = n := by rw [← hxq, hqe]; push_cast; ring
  obtain ⟨Z, hZ⟩ : ∃ Z : ℤ, Z ^ 2 = n * (n ^ 2 + a * n * e ^ 2 + b * e ^ 4) := by
    apply int_sq_of_rat_sq (r := y * e ^ 3)
    push_cast
    linear_combination (e : ℚ) ^ 6 * h + ((x * e ^ 2) ^ 2 + x * e ^ 2 * n + n ^ 2 +
      a * e ^ 2 * (x * e ^ 2 + n) + b * (e : ℚ) ^ 4) * hxe
  have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he0
  have hn0 : n ≠ 0 := by
    intro h0
    have : x * (e : ℚ) ^ 2 = 0 := by rw [hxe, h0]; simp
    rcases mul_eq_zero.mp this with h1 | h1
    · exact hx0 h1
    · exact heQ (pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h1)
  have hpe : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ n → ¬ (p : ℤ) ∣ e := by
    intro p hp hpn hpe'
    have h1 : (p : ℤ) ∣ 1 := (hne.isUnit_of_dvd' hpn hpe').dvd
    have h1' : p ∣ 1 := by exact_mod_cast h1
    exact hp.one_lt.ne' (Nat.dvd_one.mp h1')
  obtain ⟨d, u, hdm, hnu⟩ := LeanRank.RankZeroGen.split_gen S hS
    (G := n ^ 2 + a * n * e ^ 2 + b * e ^ 4) hn0 hZ.symm (by
      intro p hp hpn hpG
      have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
      apply hd p hp
      have h4 : (p : ℤ) ∣ b * e ^ 4 := by
        have := dvd_sub hpG (Dvd.dvd.mul_right hpn (n + a * e ^ 2))
        convert this using 1; ring
      rcases hpZ.dvd_or_dvd h4 with h5 | h5
      · exact h5
      · exact absurd (hpZ.dvd_of_dvd_pow h5) (hpe p hp hpn))
  have hu0 : u ≠ 0 := by rintro rfl; apply hn0; rw [hnu]; ring
  have hd0 : d ≠ 0 := by rintro rfl; apply hn0; rw [hnu]; ring
  have hue : IsCoprime u e := by
    have := hne
    rw [hnu, sq] at this
    exact this.of_mul_left_right.of_mul_left_left
  obtain ⟨M, hM⟩ : ∃ M : ℤ, M ^ 2 = d * (d ^ 2 * u ^ 4 + a * d * u ^ 2 * e ^ 2 + b * e ^ 4) := by
    apply int_sq_of_rat_sq (r := (Z : ℚ) / u)
    have hint : Z ^ 2 = d * (d ^ 2 * u ^ 4 + a * d * u ^ 2 * e ^ 2 + b * e ^ 4) * u ^ 2 := by
      rw [hZ, hnu]; ring
    have huQ : (u : ℚ) ≠ 0 := by exact_mod_cast hu0
    rw [div_pow, div_eq_iff (pow_ne_zero 2 huQ)]
    exact_mod_cast hint
  exact ⟨n, e, u, d, hdm, he0, hu0, hd0, hxe, hnu, hne, hue, M, hM⟩

/-- **`eulC`** (`p ∣ a² − 4b`, `p ∤ 2ad`): `d` or `−2ad` is a residue modulo `p`. -/
theorem eulC_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64)
    {a b d u e N : ℤ} (hdb : b = d * (b / d)) (hcop : IsCoprime u e) (hN : N ^ 2 = qv a (b / d) d u e)
    (h1 : (p : ℤ) ∣ a * a - 4 * b) (h3 : ¬ (p : ℤ) ∣ 2 * a * d) :
    qrI p d = true ∨ qrI p (-2 * a * d) = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  set W := 2 * d * u ^ 2 + a * e ^ 2 with hW
  have hid : 4 * d * N ^ 2 = W ^ 2 - (a * a - 4 * b) * e ^ 4 := by
    rw [hN, hW]; unfold qv; linear_combination (-4 * e ^ 4) * hdb
  have h2d : ¬ (p : ℤ) ∣ 2 * d := fun hh => h3 (by
    have := Dvd.dvd.mul_left hh a; convert this using 1; ring)
  have hpa : ¬ (p : ℤ) ∣ a := fun hh => h3 (by
    have := Dvd.dvd.mul_left hh (2 * d); convert this using 1; ring)
  by_cases hpW : (p : ℤ) ∣ W
  · right
    have hpu : ¬ (p : ℤ) ∣ u := by
      intro hpu
      have h4 : (p : ℤ) ∣ a * e ^ 2 := by
        have := dvd_sub hpW (Dvd.dvd.mul_left (dvd_pow hpu two_ne_zero) (2 * d))
        convert this using 1; rw [hW]; ring
      rcases hP.dvd_or_dvd h4 with hh | hh
      · exact hpa hh
      · exact hP.not_isUnit (hcop.isUnit_of_dvd' hpu (hP.dvd_of_dvd_pow hh))
    refine qrI_of_dvd hp hp2 hp64 (w := e) (m := 2 * d * u) ?_ ?_
    · have : (2 * d * u) ^ 2 - -2 * a * d * e ^ 2 = 2 * d * W := by rw [hW]; ring
      rw [this]; exact Dvd.dvd.mul_left hpW _
    · intro hh
      rcases hP.dvd_or_dvd hh with hh' | hh'
      · exact h2d hh'
      · exact hpu hh'
  · left
    refine qrI_of_dvd hp hp2 hp64 (w := 2 * N) (m := W) ?_ hpW
    have : W ^ 2 - d * (2 * N) ^ 2 = (a * a - 4 * b) * e ^ 4 := by linear_combination -hid
    rw [this]; exact Dvd.dvd.mul_right h1 _

/-- **`eulZ`** (`d = pd'`, `a = pa'`, `B = pB'`, `p ∤ 2a'd'`, `p ∣ a'² − 4d'B'`): `−2a'd'` is a residue
modulo `p`, for the quartic `d u⁴ + a u²e² + B e⁴`. -/
theorem eulZ_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64)
    {a B d u e N a' B' d' : ℤ} (hcop : IsCoprime u e) (hN : N ^ 2 = qv a B d u e)
    (hd : d = p * d') (ha : a = p * a') (hB : B = p * B')
    (h3 : ¬ (p : ℤ) ∣ 2 * a' * d') (h4 : (p : ℤ) ∣ a' ^ 2 - 4 * d' * B') :
    qrI p (-2 * a' * d') = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hp.ne_zero
  have hN2 : N ^ 2 = (p : ℤ) * (d' * (u ^ 2 * u ^ 2) + a' * (u ^ 2 * e ^ 2) + B' * (e ^ 2 * e ^ 2)) := by
    rw [hN]; unfold qv; rw [hd, ha, hB]; ring
  have hpN : (p : ℤ) ∣ N := hP.dvd_of_dvd_pow ⟨_, hN2⟩
  obtain ⟨N', rfl⟩ := hpN
  have hQ : (p : ℤ) * N' ^ 2 = d' * (u ^ 2 * u ^ 2) + a' * (u ^ 2 * e ^ 2) + B' * (e ^ 2 * e ^ 2) := by
    have : (p : ℤ) * ((p : ℤ) * N' ^ 2) = (p : ℤ) * (d' * (u ^ 2 * u ^ 2) + a' * (u ^ 2 * e ^ 2) +
        B' * (e ^ 2 * e ^ 2)) := by rw [← hN2]; ring
    exact mul_left_cancel₀ hp0 this
  have hid : (2 * d' * u ^ 2 + a' * e ^ 2) ^ 2 =
      4 * d' * ((p : ℤ) * N' ^ 2) + (a' ^ 2 - 4 * d' * B') * e ^ 4 := by
    rw [hQ]; ring
  have hpW : (p : ℤ) ∣ 2 * d' * u ^ 2 + a' * e ^ 2 := by
    apply hP.dvd_of_dvd_pow (n := 2)
    rw [hid]
    exact dvd_add (Dvd.dvd.mul_left (dvd_mul_right _ _) _) (Dvd.dvd.mul_right h4 _)
  have h2d : ¬ (p : ℤ) ∣ 2 * d' := fun hh => h3 (by
    have := Dvd.dvd.mul_left hh a'; convert this using 1; ring)
  have hpa : ¬ (p : ℤ) ∣ a' := fun hh => h3 (by
    have := Dvd.dvd.mul_left hh (2 * d'); convert this using 1; ring)
  have hpu : ¬ (p : ℤ) ∣ u := by
    intro hpu
    have h5 : (p : ℤ) ∣ a' * e ^ 2 := by
      have := dvd_sub hpW (Dvd.dvd.mul_left (dvd_pow hpu two_ne_zero) (2 * d'))
      convert this using 1; ring
    rcases hP.dvd_or_dvd h5 with hh | hh
    · exact hpa hh
    · exact hP.not_isUnit (hcop.isUnit_of_dvd' hpu (hP.dvd_of_dvd_pow hh))
  refine qrI_of_dvd hp hp2 hp64 (w := e) (m := 2 * d' * u) ?_ ?_
  · have : (2 * d' * u) ^ 2 - -2 * a' * d' * e ^ 2 = 2 * d' * (2 * d' * u ^ 2 + a' * e ^ 2) := by ring
    rw [this]; exact Dvd.dvd.mul_left hpW _
  · intro hh
    rcases hP.dvd_or_dvd hh with hh' | hh'
    · exact h2d hh'
    · exact hpu hh'

end LeanRank.GaussDescent

#print axioms LeanRank.GaussDescent.iota_mul
#print axioms LeanRank.GaussDescent.pmA_modEq
#print axioms LeanRank.GaussDescent.qrI_of
#print axioms LeanRank.GaussDescent.split_beta
#print axioms LeanRank.GaussDescent.pyth
#print axioms LeanRank.GaussDescent.strip_all
#print axioms LeanRank.GaussDescent.descent2
#print axioms LeanRank.GaussDescent.cluster
#print axioms LeanRank.GaussDescent.typeI
#print axioms LeanRank.GaussDescent.typeIV
#print axioms LeanRank.GaussDescent.descent_isog'
#print axioms LeanRank.GaussDescent.eulC_sound
#print axioms LeanRank.GaussDescent.eulZ_sound
