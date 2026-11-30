import LeanRank.RankZeroGenCurve
import LeanRank.EulerCrit

/-!
# A local test at primes of a twist, for the rank-0 certificates of `y² = x(x − e₂)(x − e₃)`

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proofs of
`NoMSS991Final.lean` and `NoMSS719.lean`, on which the census counts (991,263), (627,364), (719,161) and (440,279)
as closed (`docs/DECISIONS.md`).

`RankZeroGen.excludedAt` compares residues modulo a prime power; at a prime `p` dividing `e₂`
and `e₃` exactly once (a curve twisted by `p`), residues modulo `p` cannot see the valuations
that decide the local image.  `twPass p ε₂ ε₃ d₁ d₂ L` (with `e₂ = p·ε₂`, `e₃ = p·ε₃`, `p ∤ ε₂`)
splits by `p ∣ d₁`, `p ∣ d₂` and tests, modulo `p`, the equations obtained after dividing by the
forced powers of `p` (`twPass_of_sol`: a solution of the descent equations passes).  `Cert2` is
`Cert` with a list of tests of both kinds; `Cert2.good_of_check` and `finrank_eq_zero_of₂` are
`Cert.good_of_check` and `finrank_eq_zero_of` for it (the proof of the latter is that of
`RankZeroGenCurve.finrank_eq_zero_of`, with the new check).
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.RankZero (int_sq_of_rat_sq cls cls_eq cls_one)
open LeanRank.EulerCrit (qr qr_of)

namespace LeanRank.RankZeroGen

/-! ### 1. The test at a twist prime -/

/-- The class `(d₁, d₂)` passes the test at `p` (where `e₂ = p·ε₂`, `e₃ = p·ε₃`); `L` is the list
of squares modulo `p`. -/
def twPass (p ε₂ ε₃ d₁ d₂ : ℤ) (L : List ℤ) : Bool :=
  if d₁ % p = 0 then
    if d₂ % p = 0 then
      L.any fun s => L.any fun q => !(q % p == 0) &&
        ((d₁ / p) * (d₂ / p) * ((d₁ / p) * s - ε₃ * q)) % p == 0 &&
        L.any fun r => ((d₁ / p) * s - ε₂ * q - (d₂ / p) * r) % p == 0
    else
      L.any fun s => L.any fun q => !(q % p == 0) && ((d₁ / p) * s - ε₂ * q) % p == 0 &&
        L.any fun r => ((d₁ / p) * d₂ * ((d₁ / p) * s - ε₃ * q) - r) % p == 0
  else
    if d₂ % p = 0 then
      L.any fun q => !(q % p == 0) && (L.any fun r => (-ε₂ * q - (d₂ / p) * r) % p == 0) &&
        L.any fun r => (-(d₁ * (d₂ / p) * ε₃) * q - r) % p == 0
    else
      L.any fun s => !(s % p == 0) && (L.any fun r => (d₁ * s - d₂ * r) % p == 0) &&
        L.any fun r => (d₁ * d₂ * d₁ * s - r) % p == 0

theorem emod_zero_of_modEq {x y p : ℤ} (h : x ≡ y [ZMOD p]) (hy : p ∣ y) : x % p = 0 := by
  have h' : x % p = y % p := h
  rw [h']
  exact Int.emod_eq_zero_of_dvd hy

theorem sq_emod_ne_zero {p z : ℤ} (hp : Prime p) (hz : ¬ p ∣ z) : ¬ (z ^ 2 % p % p = 0) := by
  rw [Int.emod_emod]
  intro h
  exact hz (hp.dvd_of_dvd_pow (Int.dvd_of_emod_eq_zero h))

theorem dvd_of_dvd_sq {p z : ℤ} (hp : Prime p) (h : p ∣ z ^ 2) : p ∣ z := hp.dvd_of_dvd_pow h

theorem eq_mul_ediv_of_emod {d p : ℤ} (h : d % p = 0) : d = p * (d / p) := by
  obtain ⟨c, rfl⟩ := Int.dvd_of_emod_eq_zero h
  rcases eq_or_ne p 0 with rfl | hp
  · simp
  · rw [Int.mul_ediv_cancel_left _ hp]

/-- **Soundness of the twist test**: the residues of a solution of the descent equations pass. -/
theorem twPass_of_sol {p : ℕ} (hp : p.Prime) {ε₂ ε₃ d₁ d₂ : ℤ} {L : List ℤ}
    (hL : ∀ k : ℕ, k < p → ((k : ℤ) * k) % (p : ℤ) ∈ L) (hε₂ : ¬ (p : ℤ) ∣ ε₂)
    {a e b t : ℤ} (h1 : d₁ * a ^ 2 - ((p : ℤ) * ε₂) * e ^ 2 = d₂ * b ^ 2)
    (h2 : d₁ * d₂ * (d₁ * a ^ 2 - ((p : ℤ) * ε₃) * e ^ 2) = t ^ 2)
    (hcop : IsCoprime (d₁ * a ^ 2) e) : twPass p ε₂ ε₃ d₁ d₂ L = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have hM : 0 < p := hp.pos
  have sqm : ∀ z : ℤ, z ^ 2 % (p : ℤ) ∈ L := sq_mem_of_table hM hL
  have md : ∀ z : ℤ, z ^ 2 % (p : ℤ) ≡ z ^ 2 [ZMOD (p : ℤ)] := fun z => Int.mod_modEq _ _
  have hne : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ e := fun h1' h2' =>
    hP.not_isUnit (hcop.isUnit_of_dvd' h1' h2')
  unfold twPass
  by_cases hd₁ : d₁ % (p : ℤ) = 0
  · simp only [hd₁, ↓reduceIte]
    have hδ₁ := eq_mul_ediv_of_emod hd₁
    set δ₁ := d₁ / (p : ℤ) with hδ₁def
    have hpe : ¬ (p : ℤ) ∣ e := hne ⟨δ₁ * a ^ 2, by rw [hδ₁]; ring⟩
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · -- `p ∣ d₁`, `p ∣ d₂`
      simp only [hd₂, ↓reduceIte]
      have hδ₂ := eq_mul_ediv_of_emod hd₂
      set δ₂ := d₂ / (p : ℤ) with hδ₂def
      have e1 : δ₁ * a ^ 2 - ε₂ * e ^ 2 = δ₂ * b ^ 2 := by
        apply mul_left_cancel₀ hp0
        rw [hδ₁, hδ₂] at h1
        linear_combination h1
      -- `p³·X = t²` forces `p ∣ X`
      have hX : (p : ℤ) ∣ δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2) := by
        have h3 : (p : ℤ) ^ 3 * (δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)) = t ^ 2 := by
          rw [← h2, hδ₁, hδ₂]; ring
        obtain ⟨t₁, rfl⟩ : (p : ℤ) ∣ t := dvd_of_dvd_sq hP
          ⟨(p : ℤ) ^ 2 * (δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)), by rw [← h3]; ring⟩
        have h4 : (p : ℤ) * (δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)) = t₁ ^ 2 := by
          apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
          linear_combination h3
        obtain ⟨t₂, rfl⟩ : (p : ℤ) ∣ t₁ := dvd_of_dvd_sq hP ⟨_, h4.symm⟩
        exact ⟨t₂ ^ 2, mul_left_cancel₀ hp0 (by linear_combination h4)⟩
      refine List.any_eq_true.mpr ⟨_, sqm a, List.any_eq_true.mpr ⟨_, sqm e, ?_⟩⟩
      simp only [Bool.and_eq_true, Bool.not_eq_true', beq_eq_false_iff_ne, beq_iff_eq,
        List.any_eq_true]
      refine ⟨⟨sq_emod_ne_zero hP hpe, ?_⟩, b ^ 2 % (p : ℤ), sqm b, ?_⟩
      · exact emod_zero_of_modEq
          ((((md a).mul_left δ₁).sub ((md e).mul_left ε₃)).mul_left (δ₁ * δ₂)) hX
      · refine emod_zero_of_modEq ((((md a).mul_left δ₁).sub ((md e).mul_left ε₂)).sub
          ((md b).mul_left δ₂)) ⟨0, by linear_combination e1⟩
    · -- `p ∣ d₁`, `p ∤ d₂`
      simp only [hd₂, ↓reduceIte]
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      have hb : (p : ℤ) ∣ b := by
        have : (p : ℤ) ∣ d₂ * b ^ 2 := ⟨δ₁ * a ^ 2 - ε₂ * e ^ 2, by rw [← h1, hδ₁]; ring⟩
        rcases hP.dvd_or_dvd this with h | h
        · exact absurd h hpd₂
        · exact dvd_of_dvd_sq hP h
      obtain ⟨b₁, rfl⟩ := hb
      have e1 : δ₁ * a ^ 2 - ε₂ * e ^ 2 = (p : ℤ) * (d₂ * b₁ ^ 2) := by
        apply mul_left_cancel₀ hp0
        rw [hδ₁] at h1
        linear_combination h1
      have h3 : (p : ℤ) ^ 2 * (δ₁ * d₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)) = t ^ 2 := by
        rw [← h2, hδ₁]; ring
      obtain ⟨t₁, rfl⟩ : (p : ℤ) ∣ t := dvd_of_dvd_sq hP
        ⟨(p : ℤ) * (δ₁ * d₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)), by rw [← h3]; ring⟩
      have h4 : δ₁ * d₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2) = t₁ ^ 2 := by
        apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
        linear_combination h3
      refine List.any_eq_true.mpr ⟨_, sqm a, List.any_eq_true.mpr ⟨_, sqm e, ?_⟩⟩
      simp only [Bool.and_eq_true, Bool.not_eq_true', beq_eq_false_iff_ne, beq_iff_eq,
        List.any_eq_true]
      refine ⟨⟨sq_emod_ne_zero hP hpe, ?_⟩, t₁ ^ 2 % (p : ℤ), sqm t₁, ?_⟩
      · exact emod_zero_of_modEq (((md a).mul_left δ₁).sub ((md e).mul_left ε₂))
          ⟨d₂ * b₁ ^ 2, e1⟩
      · exact emod_zero_of_modEq
          (((((md a).mul_left δ₁).sub ((md e).mul_left ε₃)).mul_left (δ₁ * d₂)).sub (md t₁))
          ⟨0, by linear_combination h4⟩
  · simp only [hd₁, ↓reduceIte]
    have hpd₁ : ¬ (p : ℤ) ∣ d₁ := fun h => hd₁ (Int.emod_eq_zero_of_dvd h)
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · -- `p ∤ d₁`, `p ∣ d₂`
      simp only [hd₂, ↓reduceIte]
      have hδ₂ := eq_mul_ediv_of_emod hd₂
      set δ₂ := d₂ / (p : ℤ) with hδ₂def
      have ha : (p : ℤ) ∣ a := by
        have : (p : ℤ) ∣ d₁ * a ^ 2 := ⟨δ₂ * b ^ 2 + ε₂ * e ^ 2, by
          linear_combination h1 + b ^ 2 * hδ₂⟩
        rcases hP.dvd_or_dvd this with h | h
        · exact absurd h hpd₁
        · exact dvd_of_dvd_sq hP h
      have hpe : ¬ (p : ℤ) ∣ e := hne (Dvd.dvd.mul_left (dvd_pow ha two_ne_zero) _)
      obtain ⟨a₁, rfl⟩ := ha
      have e1 : (p : ℤ) * (d₁ * a₁ ^ 2) - ε₂ * e ^ 2 = δ₂ * b ^ 2 := by
        apply mul_left_cancel₀ hp0
        rw [hδ₂] at h1
        linear_combination h1
      have h3 : (p : ℤ) ^ 2 * (d₁ * δ₂ * ((p : ℤ) * (d₁ * a₁ ^ 2) - ε₃ * e ^ 2)) = t ^ 2 := by
        rw [← h2, hδ₂]; ring
      obtain ⟨t₁, rfl⟩ : (p : ℤ) ∣ t := dvd_of_dvd_sq hP
        ⟨(p : ℤ) * (d₁ * δ₂ * ((p : ℤ) * (d₁ * a₁ ^ 2) - ε₃ * e ^ 2)), by rw [← h3]; ring⟩
      have h4 : d₁ * δ₂ * ((p : ℤ) * (d₁ * a₁ ^ 2) - ε₃ * e ^ 2) = t₁ ^ 2 := by
        apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
        linear_combination h3
      refine List.any_eq_true.mpr ⟨_, sqm e, ?_⟩
      simp only [Bool.and_eq_true, Bool.not_eq_true', beq_eq_false_iff_ne, beq_iff_eq,
        List.any_eq_true]
      refine ⟨⟨sq_emod_ne_zero hP hpe, b ^ 2 % (p : ℤ), sqm b, ?_⟩, t₁ ^ 2 % (p : ℤ), sqm t₁, ?_⟩
      · exact emod_zero_of_modEq (((md e).mul_left (-ε₂)).sub ((md b).mul_left δ₂))
          ⟨-(d₁ * a₁ ^ 2), by linear_combination e1⟩
      · exact emod_zero_of_modEq (((md e).mul_left (-(d₁ * δ₂ * ε₃))).sub (md t₁))
          ⟨-(d₁ * δ₂ * d₁ * a₁ ^ 2), by linear_combination h4⟩
    · -- `p ∤ d₁`, `p ∤ d₂`
      simp only [hd₂, ↓reduceIte]
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      have hpa : ¬ (p : ℤ) ∣ a := by
        intro ha
        have hpe : ¬ (p : ℤ) ∣ e := hne (Dvd.dvd.mul_left (dvd_pow ha two_ne_zero) _)
        obtain ⟨a₁, rfl⟩ := ha
        have hb : (p : ℤ) ∣ b := by
          have : (p : ℤ) ∣ d₂ * b ^ 2 := ⟨d₁ * (p : ℤ) * a₁ ^ 2 - ε₂ * e ^ 2, by
            rw [← h1]; ring⟩
          rcases hP.dvd_or_dvd this with h | h
          · exact absurd h hpd₂
          · exact dvd_of_dvd_sq hP h
        obtain ⟨b₁, rfl⟩ := hb
        have h5 : ε₂ * e ^ 2 = (p : ℤ) * (d₁ * a₁ ^ 2 - d₂ * b₁ ^ 2) := by
          apply mul_left_cancel₀ hp0
          linear_combination -h1
        rcases hP.dvd_or_dvd (⟨_, h5⟩ : (p : ℤ) ∣ ε₂ * e ^ 2) with h | h
        · exact hε₂ h
        · exact hpe (dvd_of_dvd_sq hP h)
      refine List.any_eq_true.mpr ⟨_, sqm a, ?_⟩
      simp only [Bool.and_eq_true, Bool.not_eq_true', beq_eq_false_iff_ne, beq_iff_eq,
        List.any_eq_true]
      refine ⟨⟨sq_emod_ne_zero hP hpa, b ^ 2 % (p : ℤ), sqm b, ?_⟩, t ^ 2 % (p : ℤ), sqm t, ?_⟩
      · exact emod_zero_of_modEq (((md a).mul_left d₁).sub ((md b).mul_left d₂))
          ⟨ε₂ * e ^ 2, by linear_combination h1⟩
      · exact emod_zero_of_modEq (((md a).mul_left (d₁ * d₂ * d₁)).sub (md t))
          ⟨d₁ * d₂ * ε₃ * e ^ 2, by linear_combination h2⟩

/-! ### 1b. The same test read with Euler's criterion (cheap in the kernel) -/

/-- The class `(d₁, d₂)` passes the twist test at `p`, read with Euler's criterion: in each of the four
cases the residues of `twPass` force two Legendre symbols to be `1`. -/
def twEPass (p : ℕ) (ε₂ ε₃ d₁ d₂ : ℤ) : Bool :=
  if d₁ % (p : ℤ) = 0 then
    if d₂ % (p : ℤ) = 0 then
      d₁ % ((p : ℤ) * p) == 0 || d₂ % ((p : ℤ) * p) == 0 ||
        (qr p ((d₁ / p) * ε₃) && qr p ((d₂ / p) * (ε₃ - ε₂)))
    else qr p ((d₁ / p) * ε₂) && qr p ((d₁ / p) * d₂ * (ε₂ - ε₃))
  else
    if d₂ % (p : ℤ) = 0 then qr p (-ε₂ * (d₂ / p)) && qr p (-(d₁ * (d₂ / p) * ε₃))
    else qr p d₂ && qr p (d₁ * d₂)

/-- **Soundness of the Euler twist test.** -/
theorem twEPass_of_sol {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {ε₂ ε₃ d₁ d₂ : ℤ}
    (hε₂ : ¬ (p : ℤ) ∣ ε₂) (hε₃ : ¬ (p : ℤ) ∣ ε₃) (hε : ¬ (p : ℤ) ∣ ε₂ - ε₃)
    {a e b t : ℤ} (h1 : d₁ * a ^ 2 - ((p : ℤ) * ε₂) * e ^ 2 = d₂ * b ^ 2)
    (h2 : d₁ * d₂ * (d₁ * a ^ 2 - ((p : ℤ) * ε₃) * e ^ 2) = t ^ 2)
    (hcop : IsCoprime (d₁ * a ^ 2) e) : twEPass p ε₂ ε₃ d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have hne : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ e := fun h1' h2' =>
    hP.not_isUnit (hcop.isUnit_of_dvd' h1' h2')
  -- `p ∤ x·y` from `p ∤ x`, `p ∤ y`
  have nd : ∀ {x y : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ y → ¬ (p : ℤ) ∣ x * y := fun hx hy h =>
    (hP.dvd_or_dvd h).elim hx hy
  have nds : ∀ {x : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ x ^ 2 := fun hx h => hx (hP.dvd_of_dvd_pow h)
  -- `p ∤ m` when `m² ≡ v` with `p ∤ v`
  have ndm : ∀ {m v : ℤ}, (p : ℤ) ∣ m ^ 2 - v → ¬ (p : ℤ) ∣ v → ¬ (p : ℤ) ∣ m := fun hmv hv hm =>
    hv (by have := dvd_sub (dvd_pow hm two_ne_zero) hmv; rwa [sub_sub_cancel] at this)
  unfold twEPass
  by_cases hd₁ : d₁ % (p : ℤ) = 0
  · simp only [hd₁, ↓reduceIte]
    obtain ⟨δ₁, hδ₁⟩ : ∃ δ, d₁ / (p : ℤ) = δ := ⟨_, rfl⟩
    have e₁ : d₁ = p * δ₁ := hδ₁ ▸ eq_mul_ediv_of_emod hd₁
    rw [hδ₁]
    have hpe : ¬ (p : ℤ) ∣ e := hne ⟨δ₁ * a ^ 2, by rw [e₁]; ring⟩
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · -- `p ∣ d₁`, `p ∣ d₂`
      simp only [hd₂, ↓reduceIte]
      obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₂ : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
      rw [hδ₂]
      by_cases hs₁ : d₁ % ((p : ℤ) * p) = 0
      · simp [hs₁]
      by_cases hs₂ : d₂ % ((p : ℤ) * p) = 0
      · simp [hs₂]
      simp only [Bool.or_eq_true, beq_iff_eq, hs₁, hs₂, false_or, Bool.and_eq_true]
      have hδ₁p : ¬ (p : ℤ) ∣ δ₁ := fun ⟨c, hc⟩ =>
        hs₁ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₁, hc]; ring⟩)
      have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun ⟨c, hc⟩ =>
        hs₂ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₂, hc]; ring⟩)
      have f1 : δ₁ * a ^ 2 - ε₂ * e ^ 2 = δ₂ * b ^ 2 := by
        apply mul_left_cancel₀ hp0
        rw [e₁, e₂] at h1
        linear_combination h1
      have hX : (p : ℤ) ∣ δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2) := by
        have h3 : (p : ℤ) ^ 3 * (δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)) = t ^ 2 := by
          rw [← h2, e₁, e₂]; ring
        obtain ⟨t₁, rfl⟩ : (p : ℤ) ∣ t := hP.dvd_of_dvd_pow (n := 2)
          ⟨(p : ℤ) ^ 2 * (δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)), by rw [← h3]; ring⟩
        have h4 : (p : ℤ) * (δ₁ * δ₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)) = t₁ ^ 2 := by
          apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
          linear_combination h3
        obtain ⟨t₂, rfl⟩ : (p : ℤ) ∣ t₁ := hP.dvd_of_dvd_pow (n := 2) ⟨_, h4.symm⟩
        exact ⟨t₂ ^ 2, mul_left_cancel₀ hp0 (by linear_combination h4)⟩
      have hY : (p : ℤ) ∣ δ₁ * a ^ 2 - ε₃ * e ^ 2 := by
        rcases hP.dvd_or_dvd hX with h | h
        · exact absurd h (nd hδ₁p hδ₂p)
        · exact h
      have hb : ¬ (p : ℤ) ∣ δ₂ * b := by
        have : ¬ (p : ℤ) ∣ δ₂ * b ^ 2 := by
          rw [← f1]
          intro h
          apply nd hε (nds hpe)
          have := dvd_sub hY h
          have e5 : δ₁ * a ^ 2 - ε₃ * e ^ 2 - (δ₁ * a ^ 2 - ε₂ * e ^ 2) = (ε₂ - ε₃) * e ^ 2 := by ring
          rwa [e5] at this
        exact fun h => this (by rw [sq, ← mul_assoc]; exact Dvd.dvd.mul_right h b)
      refine ⟨qr_of hp hp2 (w := a) (m := ε₃ * e) ⟨-(ε₃ * ((δ₁ * a ^ 2 - ε₃ * e ^ 2) / p)), ?_⟩
        (nd hε₃ hpe), qr_of hp hp2 (w := e) (m := δ₂ * b) ⟨δ₂ * ((δ₁ * a ^ 2 - ε₃ * e ^ 2) / p), ?_⟩ hb⟩
      · have := eq_mul_ediv_of_emod (Int.emod_eq_zero_of_dvd hY)
        linear_combination (-ε₃) * this
      · have := eq_mul_ediv_of_emod (Int.emod_eq_zero_of_dvd hY)
        linear_combination (-δ₂) * f1 + δ₂ * this
    · -- `p ∣ d₁`, `p ∤ d₂`
      simp only [hd₂, ↓reduceIte, Bool.and_eq_true]
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      have hbp : (p : ℤ) ∣ b := by
        have : (p : ℤ) ∣ d₂ * b ^ 2 := ⟨δ₁ * a ^ 2 - ε₂ * e ^ 2, by rw [← h1, e₁]; ring⟩
        rcases hP.dvd_or_dvd this with h | h
        · exact absurd h hpd₂
        · exact hP.dvd_of_dvd_pow h
      obtain ⟨b₁, rfl⟩ := hbp
      have f1 : δ₁ * a ^ 2 - ε₂ * e ^ 2 = (p : ℤ) * (d₂ * b₁ ^ 2) := by
        apply mul_left_cancel₀ hp0
        rw [e₁] at h1
        linear_combination h1
      have h3 : (p : ℤ) ^ 2 * (δ₁ * d₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)) = t ^ 2 := by
        rw [← h2, e₁]; ring
      obtain ⟨t₁, rfl⟩ : (p : ℤ) ∣ t := hP.dvd_of_dvd_pow (n := 2)
        ⟨(p : ℤ) * (δ₁ * d₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2)), by rw [← h3]; ring⟩
      have h4 : δ₁ * d₂ * (δ₁ * a ^ 2 - ε₃ * e ^ 2) = t₁ ^ 2 := by
        apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
        linear_combination h3
      have hδ₁p : ¬ (p : ℤ) ∣ δ₁ := by
        intro h
        apply nd hε₂ (nds hpe)
        have : (p : ℤ) ∣ δ₁ * a ^ 2 - (δ₁ * a ^ 2 - ε₂ * e ^ 2) :=
          dvd_sub (Dvd.dvd.mul_right h _) ⟨_, f1⟩
        rwa [sub_sub_cancel] at this
      have ht₁ : ¬ (p : ℤ) ∣ t₁ := by
        apply ndm (v := δ₁ * d₂ * (ε₂ - ε₃) * e ^ 2) ⟨δ₁ * d₂ * (d₂ * b₁ ^ 2), by
          linear_combination (-1 : ℤ) * h4 + δ₁ * d₂ * f1⟩
        exact nd (nd (nd hδ₁p hpd₂) hε) (nds hpe)
      refine ⟨qr_of hp hp2 (w := a) (m := ε₂ * e) ⟨-(ε₂ * (d₂ * b₁ ^ 2)), by
          linear_combination (-ε₂) * f1⟩ (nd hε₂ hpe),
        qr_of hp hp2 (w := e) (m := t₁) ⟨δ₁ * d₂ * (d₂ * b₁ ^ 2), by
          linear_combination (-1 : ℤ) * h4 + δ₁ * d₂ * f1⟩ ht₁⟩
  · simp only [hd₁, ↓reduceIte]
    have hpd₁ : ¬ (p : ℤ) ∣ d₁ := fun h => hd₁ (Int.emod_eq_zero_of_dvd h)
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · -- `p ∤ d₁`, `p ∣ d₂`
      simp only [hd₂, ↓reduceIte, Bool.and_eq_true]
      obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₂ : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
      rw [hδ₂]
      have ha : (p : ℤ) ∣ a := by
        have : (p : ℤ) ∣ d₁ * a ^ 2 := ⟨δ₂ * b ^ 2 + ε₂ * e ^ 2, by
          linear_combination h1 + b ^ 2 * e₂⟩
        rcases hP.dvd_or_dvd this with h | h
        · exact absurd h hpd₁
        · exact hP.dvd_of_dvd_pow h
      have hpe : ¬ (p : ℤ) ∣ e := hne (Dvd.dvd.mul_left (dvd_pow ha two_ne_zero) _)
      obtain ⟨a₁, rfl⟩ := ha
      have f1 : (p : ℤ) * (d₁ * a₁ ^ 2) - ε₂ * e ^ 2 = δ₂ * b ^ 2 := by
        apply mul_left_cancel₀ hp0
        rw [e₂] at h1
        linear_combination h1
      have h3 : (p : ℤ) ^ 2 * (d₁ * δ₂ * ((p : ℤ) * (d₁ * a₁ ^ 2) - ε₃ * e ^ 2)) = t ^ 2 := by
        rw [← h2, e₂]; ring
      obtain ⟨t₁, rfl⟩ : (p : ℤ) ∣ t := hP.dvd_of_dvd_pow (n := 2)
        ⟨(p : ℤ) * (d₁ * δ₂ * ((p : ℤ) * (d₁ * a₁ ^ 2) - ε₃ * e ^ 2)), by rw [← h3]; ring⟩
      have h4 : d₁ * δ₂ * ((p : ℤ) * (d₁ * a₁ ^ 2) - ε₃ * e ^ 2) = t₁ ^ 2 := by
        apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
        linear_combination h3
      have hb : ¬ (p : ℤ) ∣ δ₂ * b := by
        intro h
        apply nd hε₂ (nds hpe)
        have h' : (p : ℤ) ∣ δ₂ * b ^ 2 := by rw [sq, ← mul_assoc]; exact Dvd.dvd.mul_right h b
        have : (p : ℤ) ∣ (p : ℤ) * (d₁ * a₁ ^ 2) - δ₂ * b ^ 2 := dvd_sub (dvd_mul_right _ _) h'
        have e5 : (p : ℤ) * (d₁ * a₁ ^ 2) - δ₂ * b ^ 2 = ε₂ * e ^ 2 := by linear_combination f1
        rwa [e5] at this
      have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun h => hb (Dvd.dvd.mul_right h b)
      have ht₁ : ¬ (p : ℤ) ∣ t₁ := by
        apply ndm (v := -(d₁ * δ₂ * ε₃) * e ^ 2) ⟨d₁ * δ₂ * (d₁ * a₁ ^ 2), by
          linear_combination (-1 : ℤ) * h4⟩
        intro h
        rcases hP.dvd_or_dvd h with h' | h'
        · rw [dvd_neg] at h'
          exact nd (nd hpd₁ hδ₂p) hε₃ h'
        · exact nds hpe h'
      refine ⟨qr_of hp hp2 (w := e) (m := δ₂ * b) ⟨δ₂ * (d₁ * a₁ ^ 2), by
          linear_combination (-δ₂) * f1⟩ hb,
        qr_of hp hp2 (w := e) (m := t₁) ⟨d₁ * δ₂ * (d₁ * a₁ ^ 2), by
          linear_combination (-1 : ℤ) * h4⟩ ht₁⟩
    · -- `p ∤ d₁`, `p ∤ d₂`
      simp only [hd₂, ↓reduceIte, Bool.and_eq_true]
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      have hpa : ¬ (p : ℤ) ∣ a := by
        intro ha
        have hpe : ¬ (p : ℤ) ∣ e := hne (Dvd.dvd.mul_left (dvd_pow ha two_ne_zero) _)
        obtain ⟨a₁, rfl⟩ := ha
        have hb : (p : ℤ) ∣ b := by
          have : (p : ℤ) ∣ d₂ * b ^ 2 := ⟨d₁ * (p : ℤ) * a₁ ^ 2 - ε₂ * e ^ 2, by
            rw [← h1]; ring⟩
          rcases hP.dvd_or_dvd this with h | h
          · exact absurd h hpd₂
          · exact hP.dvd_of_dvd_pow h
        obtain ⟨b₁, rfl⟩ := hb
        have h5 : ε₂ * e ^ 2 = (p : ℤ) * (d₁ * a₁ ^ 2 - d₂ * b₁ ^ 2) := by
          apply mul_left_cancel₀ hp0
          linear_combination -h1
        exact nd hε₂ (nds hpe) ⟨_, h5⟩
      have hpb : ¬ (p : ℤ) ∣ b := by
        intro hb
        apply nd hpd₁ (nds hpa)
        have : (p : ℤ) ∣ d₂ * b ^ 2 + (p : ℤ) * ε₂ * e ^ 2 :=
          dvd_add (Dvd.dvd.mul_left (dvd_pow hb two_ne_zero) _) (Dvd.dvd.mul_right (dvd_mul_right _ _) _)
        have e5 : d₂ * b ^ 2 + (p : ℤ) * ε₂ * e ^ 2 = d₁ * a ^ 2 := by linear_combination -h1
        rwa [e5] at this
      have ht : ¬ (p : ℤ) ∣ t := by
        apply ndm (v := d₂ * (d₁ * a) ^ 2) ⟨-(d₁ * d₂ * ε₃ * e ^ 2), by linear_combination -h2⟩
        exact nd hpd₂ (nds (nd hpd₁ hpa))
      refine ⟨qr_of hp hp2 (w := d₁ * a) (m := t) ⟨-(d₁ * d₂ * ε₃ * e ^ 2), by
          linear_combination -h2⟩ ht,
        qr_of hp hp2 (w := a) (m := d₂ * b) ⟨-(d₂ * ε₂ * e ^ 2), by
          linear_combination (-d₂) * h1⟩ (nd hpd₂ hpb)⟩

/-! ### 2. Certificates with both kinds of test -/

/-- A local test: a table of squares modulo a prime power `M` of `p` (as in `Cert`), or the test
at a twist prime `p` with `e₂ = p·ε₂`, `e₃ = p·ε₃` and `L` the squares modulo `p`. -/
inductive LTest where
  | tab (p : ℤ) (M : ℕ) (L : List ℤ)
  | tw (p : ℕ) (ε₂ ε₃ : ℤ) (L : List ℤ)
  | twE (p : ℕ) (ε₂ ε₃ : ℤ)
  | v1 (p : ℕ)

/-- The test excludes the class `(d₁, d₂)`. -/
def LTest.excl (e₂ e₃ d₁ d₂ : ℤ) : LTest → Bool
  | .tab p M L => excludedAt e₂ e₃ d₁ d₂ p M L
  | .tw p ε₂ ε₃ L => !(twPass p ε₂ ε₃ d₁ d₂ L)
  | .twE p ε₂ ε₃ => !(twEPass p ε₂ ε₃ d₁ d₂)
  | .v1 p => d₁ % (p : ℤ) == 0 && !(d₁ % ((p : ℤ) * p) == 0) && !(d₂ % (p : ℤ) == 0) &&
      !(e₃ % (p : ℤ) == 0)

/-- The side conditions of a test (checked by `decide`/`norm_num` for each curve). -/
def LTest.OK (e₂ e₃ : ℤ) : LTest → Prop
  | .tab p M L => Prime p ∧ 0 < M ∧ p ∣ (M : ℤ) ∧
      ∀ k : ℕ, k < M → ((k : ℤ) * k) % (M : ℤ) ∈ L
  | .tw p ε₂ ε₃ L => p.Prime ∧ e₂ = (p : ℤ) * ε₂ ∧ e₃ = (p : ℤ) * ε₃ ∧ ¬ (p : ℤ) ∣ ε₂ ∧
      ∀ k : ℕ, k < p → ((k : ℤ) * k) % (p : ℤ) ∈ L
  | .twE p ε₂ ε₃ => p.Prime ∧ p ≠ 2 ∧ e₂ = (p : ℤ) * ε₂ ∧ e₃ = (p : ℤ) * ε₃ ∧ ¬ (p : ℤ) ∣ ε₂ ∧
      ¬ (p : ℤ) ∣ ε₃ ∧ ¬ (p : ℤ) ∣ ε₂ - ε₃
  | .v1 p => p.Prime

/-- A rank-0 certificate with tests of both kinds. -/
structure Cert2 where
  e₂ : ℤ
  e₃ : ℤ
  S₁ : List ℕ
  S₂ : List ℕ
  good : List (ℤ × ℤ)
  tests : List LTest

def Cert2.classOK (c : Cert2) (d₁ d₂ : ℤ) : Bool :=
  decide ((d₁, d₂) ∈ c.good) || realExcluded c.e₂ c.e₃ d₁ d₂ ||
    c.tests.any fun T => T.excl c.e₂ c.e₃ d₁ d₂

/-- **The certificate check**, evaluated by the kernel for each curve. -/
def Cert2.check (c : Cert2) : Bool :=
  (classesOf c.S₁).all fun d₁ => (classesOf c.S₂).all fun d₂ => c.classOK d₁ d₂

def Cert2.TestsOK (c : Cert2) : Prop := ∀ T ∈ c.tests, T.OK c.e₂ c.e₃

/-- One row of the check (one class `d₁`); a large check is proved row by row, so that each
`decide +kernel` stays small (memory). -/
def Cert2.row (c : Cert2) (d₁ : ℤ) : Bool := (classesOf c.S₂).all fun d₂ => c.classOK d₁ d₂

theorem Cert2.check_of_rows (c : Cert2) (h : ∀ d₁ ∈ classesOf c.S₁, c.row d₁ = true) :
    c.check = true := List.all_eq_true.mpr h

theorem LTest.excl_eq_false {e₂ e₃ : ℤ} {T : LTest} (hT : T.OK e₂ e₃)
    {d₁ d₂ n e a b t : ℤ} (hna : n = d₁ * a ^ 2)
    (hgb : n - e₂ * e ^ 2 = d₂ * b ^ 2) (hgt : d₁ * d₂ * (n - e₃ * e ^ 2) = t ^ 2)
    (hne : IsCoprime n e) : T.excl e₂ e₃ d₁ d₂ = false := by
  cases T with
  | tab p M L =>
    dsimp only [LTest.OK] at hT
    obtain ⟨hp, hM, hpM, hL⟩ := hT
    have hprim : ¬ (p ∣ d₁ * a ^ 2 ∧ p ∣ e) := by
      rintro ⟨h1, h2⟩
      rw [← hna] at h1
      exact hp.not_isUnit (hne.isUnit_of_dvd' h1 h2)
    exact excludedAt_eq_false hM hp hpM hL (by rw [← hna]; exact hgb)
      (by rw [← hna]; exact hgt) hprim
  | tw p ε₂ ε₃ L =>
    dsimp only [LTest.OK] at hT
    obtain ⟨hp, h2, h3, hε, hL⟩ := hT
    have := twPass_of_sol hp hL hε (a := a) (e := e) (b := b) (t := t)
      (by rw [← h2, ← hna]; exact hgb) (by rw [← h3, ← hna]; exact hgt) (by rw [← hna]; exact hne)
    simp [LTest.excl, this]
  | twE p ε₂ ε₃ =>
    dsimp only [LTest.OK] at hT
    obtain ⟨hp, hp2, h2, h3, hε₂, hε₃, hε⟩ := hT
    have := twEPass_of_sol hp hp2 hε₂ hε₃ hε (a := a) (e := e) (b := b) (t := t)
      (by rw [← h2, ← hna]; exact hgb) (by rw [← h3, ← hna]; exact hgt) (by rw [← hna]; exact hne)
    simp [LTest.excl, this]
  | v1 p =>
    dsimp only [LTest.OK] at hT
    have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hT
    simp only [LTest.excl, Bool.and_eq_false_iff, Bool.not_eq_false', beq_iff_eq,
      beq_eq_false_iff_ne, ne_eq]
    by_cases h1 : d₁ % (p : ℤ) = 0
    · by_cases h2 : d₁ % ((p : ℤ) * p) = 0
      · exact Or.inl (Or.inl (Or.inr h2))
      · by_cases h3 : d₂ % (p : ℤ) = 0
        · exact Or.inl (Or.inr h3)
        · by_cases h4 : e₃ % (p : ℤ) = 0
          · exact Or.inr h4
          · exfalso
            -- `v_p(t²) = v_p(d₁) = 1`
            obtain ⟨δ, hδ⟩ := Int.dvd_of_emod_eq_zero h1
            subst hδ
            have hδp : ¬ (p : ℤ) ∣ δ := by
              rintro ⟨c, rfl⟩
              exact h2 (Int.emod_eq_zero_of_dvd ⟨c, by ring⟩)
            have hpn : (p : ℤ) ∣ n := ⟨δ * a ^ 2, by rw [hna]; ring⟩
            have hpe : ¬ (p : ℤ) ∣ e := fun h => hP.not_isUnit (hne.isUnit_of_dvd' hpn h)
            have hX : ¬ (p : ℤ) ∣ d₂ * (n - e₃ * e ^ 2) := by
              intro h
              rcases hP.dvd_or_dvd h with h' | h'
              · exact h3 (Int.emod_eq_zero_of_dvd h')
              · have : (p : ℤ) ∣ e₃ * e ^ 2 := by
                  have := dvd_sub hpn h'
                  rwa [sub_sub_cancel] at this
                rcases hP.dvd_or_dvd this with h'' | h''
                · exact h4 (Int.emod_eq_zero_of_dvd h'')
                · exact hpe (hP.dvd_of_dvd_pow h'')
            have ht : t ^ 2 = (p : ℤ) * (δ * (d₂ * (n - e₃ * e ^ 2))) := by
              rw [← hgt]; ring
            obtain ⟨t₁, rfl⟩ : (p : ℤ) ∣ t := hP.dvd_of_dvd_pow (n := 2) ⟨_, ht⟩
            have h5 : (p : ℤ) * t₁ ^ 2 = δ * (d₂ * (n - e₃ * e ^ 2)) := by
              apply mul_left_cancel₀ hP.ne_zero
              linear_combination ht
            rcases hP.dvd_or_dvd (⟨_, h5.symm⟩ : (p : ℤ) ∣ δ * (d₂ * (n - e₃ * e ^ 2))) with
              h' | h'
            · exact hδp h'
            · exact hX h'
    · exact Or.inl (Or.inl (Or.inl h1))

theorem Cert2.good_of_check (c : Cert2) (hc : c.check = true) (hT : c.TestsOK)
    {d₁ d₂ n e a b t : ℤ} (hd₁ : d₁ ∈ classesOf c.S₁) (hd₂ : d₂ ∈ classesOf c.S₂)
    (he : e ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : t ≠ 0) (hna : n = d₁ * a ^ 2)
    (hgb : n - c.e₂ * e ^ 2 = d₂ * b ^ 2) (hgt : d₁ * d₂ * (n - c.e₃ * e ^ 2) = t ^ 2)
    (hne : IsCoprime n e) : (d₁, d₂) ∈ c.good := by
  have hok := List.all_eq_true.mp (List.all_eq_true.mp hc d₁ hd₁) d₂ hd₂
  simp only [Cert2.classOK, Bool.or_eq_true, decide_eq_true_eq] at hok
  rcases hok with (hg | hr) | hx
  · exact hg
  · rw [realExcluded_eq_false he ha hb ht hna hgb hgt] at hr
    exact absurd hr Bool.false_ne_true
  · exfalso
    obtain ⟨T, hTm, hTx⟩ := List.any_eq_true.mp hx
    rw [LTest.excl_eq_false (hT T hTm) hna hgb hgt hne] at hTx
    exact Bool.false_ne_true hTx

/-! ### 3. Rank 0 from a `Cert2` (the proof of `finrank_eq_zero_of`, with the new check) -/

/-- **`rank E(ℚ) = 0` from a certificate with twist tests.** -/
theorem finrank_eq_zero_of₂ (c : Cert2) (h2 : c.e₂ ≠ 0) (h3 : c.e₃ ≠ 0) (h23 : c.e₂ ≠ c.e₃)
    (hS₁ : ∀ p ∈ c.S₁, p.Prime) (hS₂ : ∀ p ∈ c.S₂, p.Prime)
    (hd₁ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * c.e₃ → p ∈ c.S₁)
    (hd₂ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * (c.e₂ - c.e₃) → p ∈ c.S₂)
    (hc : c.check = true) (hT : c.TestsOK) (hlen : c.good.length ≤ 4)
    (h11 : ((1 : ℤ), (1 : ℤ)) ∈ c.good)
    (t0 : RealizesTriple c.good ((c.e₂ : ℚ) * c.e₃) (-(c.e₂ : ℚ)) (-(c.e₃ : ℚ)))
    (t2 : RealizesTriple c.good (c.e₂ : ℚ) ((c.e₂ : ℚ) * (c.e₂ - c.e₃)) ((c.e₂ : ℚ) - c.e₃))
    (t3 : RealizesTriple c.good (c.e₃ : ℚ) ((c.e₃ : ℚ) - c.e₂) ((c.e₃ : ℚ) * (c.e₃ - c.e₂))) :
    Module.finrank ℤ (curve c.e₂ c.e₃).Point = 0 := by
  classical
  have := isElliptic h2 h3 h23
  have : IsAddFG (curve c.e₂ c.e₃).Point := fg_point_of_numberField
  have a2 : (c.e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a3 : (c.e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  have a23 : (c.e₂ : ℚ) ≠ c.e₃ := by exact_mod_cast h23
  have hmemT : ∀ P : (curve c.e₂ c.e₃).Point, Ψ (μ (Multiplicative.ofAdd P)) ∈ Tset c.good := by
    intro P
    rw [μ_apply]
    rcases P with _ | ⟨x, y, h⟩
    · have : Ψ (μ₀ (W := curve c.e₂ c.e₃) 0) = 1 := by rw [μ₀_zero, map_one]
      rw [show (0 : (curve c.e₂ c.e₃).Point) = .zero from rfl] at this
      rw [this]
      unfold Tset
      rw [List.mem_toFinset]
      refine List.mem_map.mpr ⟨(1, 1), h11, ?_⟩
      simp [cls_one]
    · rw [μ₀_some]
      by_cases hx : (curve c.e₂ c.e₃).f.eval x = 0
      · rw [μX_of_eval_f_eq_zero hx]
        rw [eval_f] at hx
        have hx' : x = 0 ∨ x = c.e₂ ∨ x = c.e₃ := by
          rcases mul_eq_zero.mp hx with h1 | h1
          · rcases mul_eq_zero.mp h1 with h2 | h2
            · exact Or.inl h2
            · exact Or.inr (Or.inl (by linarith))
          · exact Or.inr (Or.inr (by linarith))
        rcases hx' with rfl | rfl | rfl
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve])
            (by rw [ev_mk]; simp [curve]; ring)
            (by rw [ev_mk]; simp [curve]; ring) t0
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; ring)
            (by rw [ev_mk]; simp [curve]; ring)
            (by rw [ev_mk]; simp [curve]; ring) t2
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; ring)
            (by rw [ev_mk]; simp [curve]; ring)
            (by rw [ev_mk]; simp [curve]; ring) t3
      · rw [μX_of_eval_f_ne_zero hx]
        have hxe : y ^ 2 = x * (x - c.e₂) * (x - c.e₃) := (equation_iff' x y).mp h.1
        rw [eval_f] at hx
        have hx0 : x ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        have hx2 : x - c.e₂ ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        have hx3 : x - c.e₃ ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        obtain ⟨n, e, a, b, t, d₁, d₂, hd₁m, hd₂m, he, ha, hb, ht, hxn, hna, hgb, hgt, hne⟩ :=
          descent_gen c.S₁ c.S₂ hS₁ hS₂ hd₁ hd₂ hxe hx0 hx2 hx3
        have hgood := c.good_of_check hc hT hd₁m hd₂m he ha hb ht hna hgb hgt hne
        have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he
        have hd1 : (d₁ : ℚ) ≠ 0 := by
          rintro h0; apply hx0
          have : (n : ℚ) = 0 := by rw [show (n : ℚ) = d₁ * a ^ 2 by exact_mod_cast hna, h0]; ring
          rw [← hxn] at this
          exact (mul_eq_zero.mp this).resolve_right (pow_ne_zero 2 heQ)
        have hd2 : (d₂ : ℚ) ≠ 0 := by
          rintro h0; apply hx2
          have : (n : ℚ) - c.e₂ * e ^ 2 = 0 := by
            rw [show (n : ℚ) - c.e₂ * e ^ 2 = d₂ * b ^ 2 by exact_mod_cast hgb, h0]; ring
          have : (x - c.e₂) * (e : ℚ) ^ 2 = 0 := by linear_combination this + hxn
          exact (mul_eq_zero.mp this).resolve_right (pow_ne_zero 2 heQ)
        have hd12 : ((d₁ * d₂ : ℤ) : ℚ) ≠ 0 := by push_cast; exact mul_ne_zero hd1 hd2
        refine mem_Tset_of _ (v₁ := x) (v₂ := x - c.e₂) (v₃ := x - c.e₃)
          (by rw [ev_mk]; simp)
          (by rw [ev_mk]; simp)
          (by rw [ev_mk]; simp)
          ⟨(d₁, d₂), hgood, a / e, b / e, t / ((d₁ * d₂ : ℤ) * e),
            div_ne_zero (by exact_mod_cast ha) heQ, div_ne_zero (by exact_mod_cast hb) heQ,
            div_ne_zero (by exact_mod_cast ht) (mul_ne_zero hd12 heQ), ?_, ?_, ?_⟩
        · have hnQ : (n : ℚ) = d₁ * a ^ 2 := by exact_mod_cast hna
          field_simp
          linear_combination hxn + hnQ
        · have hgQ : (n : ℚ) - c.e₂ * e ^ 2 = d₂ * b ^ 2 := by exact_mod_cast hgb
          field_simp
          linear_combination hxn + hgQ
        · have htQ : (d₁ : ℚ) * d₂ * (n - c.e₃ * e ^ 2) = t ^ 2 := by exact_mod_cast hgt
          push_cast
          field_simp
          linear_combination (d₁ : ℚ) * d₂ * hxn + htQ
  have hcard : Nat.card (μ (W := curve c.e₂ c.e₃)).range ≤ 4 := by
    have hmem : ∀ m ∈ (μ (W := curve c.e₂ c.e₃)).range,
        Ψ (e₂ := c.e₂) (e₃ := c.e₃) m ∈ Tset c.good := by
      rintro _ ⟨P, rfl⟩
      exact hmemT (Multiplicative.toAdd P)
    have hinj : Function.Injective
        (fun m : (μ (W := curve c.e₂ c.e₃)).range =>
          (⟨Ψ (e₂ := c.e₂) (e₃ := c.e₃) (m : (curve c.e₂ c.e₃).M), hmem m m.2⟩ :
            Tset c.good)) := by
      intro m m' hmm
      exact Subtype.ext (Ψ_injective h2 h3 h23 (congrArg Subtype.val hmm))
    calc Nat.card (μ (W := curve c.e₂ c.e₃)).range ≤ Nat.card (Tset c.good) :=
          Nat.card_le_card_of_injective _ hinj
      _ = (Tset c.good).card := by rw [Nat.card_eq_fintype_card, Fintype.card_coe]
      _ ≤ 4 := (card_Tset _).trans hlen
  have hroots : Nat.card {x : ℚ // (curve c.e₂ c.e₃).f.eval x = 0} = 3 := by
    have : {x : ℚ // (curve c.e₂ c.e₃).f.eval x = 0} ≃
        ({0, (c.e₂ : ℚ), (c.e₃ : ℚ)} : Finset ℚ) := by
      refine Equiv.subtypeEquivRight fun x => ?_
      rw [eval_f]
      simp only [Finset.mem_insert, Finset.mem_singleton]
      constructor
      · intro hx
        rcases mul_eq_zero.mp hx with h1 | h1
        · rcases mul_eq_zero.mp h1 with h2 | h2
          · exact Or.inl h2
          · exact Or.inr (Or.inl (by linarith))
        · exact Or.inr (Or.inr (by linarith))
      · rintro (rfl | rfl | rfl) <;> ring
    rw [Nat.card_congr this, Nat.card_eq_fintype_card, Fintype.card_coe]
    rw [Finset.card_insert_of_notMem, Finset.card_pair a23]
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
    exact ⟨Ne.symm a2, Ne.symm a3⟩
  have h := card_range_μ (W := curve c.e₂ c.e₃)
  rw [card_ker_nsmul_two, hroots] at h
  rw [h] at hcard
  by_contra hr
  have := Nat.le_self_pow hr 2
  omega

end LeanRank.RankZeroGen

#print axioms LeanRank.RankZeroGen.twPass_of_sol
#print axioms LeanRank.RankZeroGen.twEPass_of_sol
#print axioms LeanRank.RankZeroGen.LTest.excl_eq_false
#print axioms LeanRank.RankZeroGen.Cert2.good_of_check
#print axioms LeanRank.RankZeroGen.Cert2.check_of_rows
#print axioms LeanRank.RankZeroGen.finrank_eq_zero_of₂
