-- Written by an AI model (LR78), not read by a person.
import LeanRank.QuadDescent

/-!
# 4-descent, part 1: the local contradictions ("leaves") in integers

Written by an AI model (LR78); not read by a person.

A condition of the 4-descent says that `z₁ + z₂√D` is the square of an element `b₁ + b₂√D` of `ℤ[√D]`
(`SqD D z₁ z₂`: `z₁ = b₁² + D b₂²`, `z₂ = 2 b₁ b₂`).  At an odd prime `p` such a condition is refuted on a
residue disc by one of the following arguments, each stated here in integers only:

* `leaf_core`: if `X ≡ x²` modulo `p^N`, and `X ≡ p^v · u · s²` modulo `p^(v+1)` with `v < N`, `p ∤ u s`, then
  `v` is even and `u` is a quadratic residue (`qrI p u = true`, Euler's criterion of `GaussDescent`);
* `sq_split`: for `ρ² ≡ D` modulo `p^N`, `z₁ + ρ z₂ ≡ (b₁ + ρ b₂)²` (an embedding at a split prime);
* `sq_norm`: `z₁² − D z₂² = (b₁² − D b₂²)²` (the norm);
* `pow_dvd_both`: for `p ∤ 2D`, `p^(2w+1) ∣ z₁, z₂` forces `p^(w+1) ∣ b₁, b₂`;
* `ram_even`: for `D = p D'`, `p ∤ D'`, `p^(w+1) ∣ b₁² + D b₂² − p^w a s²` with `p ∤ a s` forces
  `a · D'^(w mod 2)` to be a residue.
-/

open LeanRank.GaussDescent (qrI qrI_of_dvd)

namespace LeanRank.QF78

/-- `z₁ + z₂√D` is a square in `ℤ[√D]`. -/
def SqD (D z₁ z₂ : ℤ) : Prop := ∃ b₁ b₂ : ℤ, z₁ = b₁ * b₁ + D * (b₂ * b₂) ∧ z₂ = 2 * (b₁ * b₂)

theorem dvd_of_eq_add {a X Y Z : ℤ} (h : a ∣ Y) (e : X = Y + a * Z) : a ∣ X := by
  rw [e]; exact dvd_add h (Dvd.intro Z rfl)

section Leaf

variable {p : ℕ}

theorem prime_int (hp : p.Prime) : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp

theorem not_dvd_two_int (hp : p.Prime) (hp2 : p ≠ 2) : ¬ (p : ℤ) ∣ 2 := by
  intro h
  have h' : p ∣ 2 := by exact_mod_cast h
  rcases (Nat.dvd_prime Nat.prime_two).mp h' with h1 | h1
  · exact hp.one_lt.ne' h1
  · exact hp2 h1

/-- `p^(2w+1) ∣ x²` gives `p^(w+1) ∣ x`. -/
theorem pow_dvd_of_sq_odd (hp : p.Prime) : ∀ (w : ℕ) (x : ℤ), (p : ℤ) ^ (2 * w + 1) ∣ x ^ 2 →
    (p : ℤ) ^ (w + 1) ∣ x := by
  have hP := prime_int hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  intro w
  induction w with
  | zero =>
    intro x h
    simpa using hP.dvd_of_dvd_pow (by simpa using h)
  | succ w ih =>
    intro x h
    have h1 : (p : ℤ) ∣ x ^ 2 := Dvd.dvd.trans (dvd_pow_self _ (by omega)) h
    obtain ⟨y, rfl⟩ := hP.dvd_of_dvd_pow h1
    have h2 : (p : ℤ) ^ 2 * (p : ℤ) ^ (2 * w + 1) ∣ (p : ℤ) ^ 2 * y ^ 2 := by
      have e1 : (p : ℤ) ^ 2 * (p : ℤ) ^ (2 * w + 1) = (p : ℤ) ^ (2 * (w + 1) + 1) := by ring
      have e2 : (p : ℤ) ^ 2 * y ^ 2 = ((p : ℤ) * y) ^ 2 := by ring
      rw [e1, e2]; exact h
    have h3 := (mul_dvd_mul_iff_left (pow_ne_zero 2 hp0)).mp h2
    obtain ⟨c, hc⟩ := ih y h3
    exact ⟨c, by rw [hc]; ring⟩

/-- `p^(2w) ∣ x²` gives `p^w ∣ x`. -/
theorem pow_dvd_of_sq_even (hp : p.Prime) (w : ℕ) (x : ℤ) (h : (p : ℤ) ^ (2 * w) ∣ x ^ 2) :
    (p : ℤ) ^ w ∣ x := by
  cases w with
  | zero => simp
  | succ w =>
    apply pow_dvd_of_sq_odd hp w x
    exact Dvd.dvd.trans (pow_dvd_pow _ (by omega)) h

/-- **The core local contradiction.** -/
theorem leaf_core (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {v N : ℕ} (hvN : v < N)
    {X x u s : ℤ} (hX : (p : ℤ) ^ N ∣ X - x ^ 2) (hXu : (p : ℤ) ^ (v + 1) ∣ X - (p : ℤ) ^ v * u * s ^ 2)
    (hu : ¬ (p : ℤ) ∣ u) (hs : ¬ (p : ℤ) ∣ s) (hc : v % 2 = 1 ∨ qrI p u = false) : False := by
  have hP := prime_int hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have hv1 : (p : ℤ) ^ (v + 1) ∣ X - x ^ 2 := Dvd.dvd.trans (pow_dvd_pow _ (by omega)) hX
  have hA : (p : ℤ) ^ (v + 1) ∣ x ^ 2 - (p : ℤ) ^ v * u * s ^ 2 := by
    have := dvd_sub hXu hv1
    convert this using 1; ring
  have hxv : (p : ℤ) ^ v ∣ x ^ 2 := by
    have h1 : (p : ℤ) ^ v ∣ x ^ 2 - (p : ℤ) ^ v * u * s ^ 2 :=
      Dvd.dvd.trans (pow_dvd_pow _ (by omega)) hA
    exact dvd_of_eq_add h1 (Z := u * s ^ 2) (by ring)
  have hus : ¬ (p : ℤ) ∣ u * s ^ 2 := by
    intro h
    rcases hP.dvd_or_dvd h with h | h
    · exact hu h
    · exact hs (hP.dvd_of_dvd_pow h)
  rcases Nat.even_or_odd v with ⟨w, hw⟩ | ⟨w, hw⟩
  · have hc' : qrI p u = false := by
      rcases hc with h | h
      · omega
      · exact h
    have hxw : (p : ℤ) ^ w ∣ x := pow_dvd_of_sq_even hp w x (by rw [show 2 * w = v by omega]; exact hxv)
    obtain ⟨y, rfl⟩ := hxw
    have h3 : (p : ℤ) ^ v * p ∣ (p : ℤ) ^ v * (y ^ 2 - u * s ^ 2) := by
      have e1 : (p : ℤ) ^ v * p = (p : ℤ) ^ (v + 1) := by ring
      have e2 : (p : ℤ) ^ v * (y ^ 2 - u * s ^ 2) = ((p : ℤ) ^ w * y) ^ 2 - (p : ℤ) ^ v * u * s ^ 2 := by
        rw [show v = w + w by omega]; ring
      rw [e1, e2]; exact hA
    have h4 := (mul_dvd_mul_iff_left (pow_ne_zero v hp0)).mp h3
    have hy : ¬ (p : ℤ) ∣ y := by
      intro hy
      apply hus
      have h5 : (p : ℤ) ∣ y ^ 2 := dvd_pow hy two_ne_zero
      have := dvd_sub h5 h4
      convert this using 1; ring
    have := qrI_of_dvd hp hp2 hp64 (z := u) (w := s) (m := y) h4 hy
    rw [hc'] at this
    exact Bool.false_ne_true this
  · have hxw := pow_dvd_of_sq_odd hp w x (by rw [show 2 * w + 1 = v by omega]; exact hxv)
    have hx2 : (p : ℤ) ^ (v + 1) ∣ x ^ 2 := by
      obtain ⟨c, hc⟩ := hxw
      exact ⟨c ^ 2, by rw [hc, show v + 1 = 2 * (w + 1) by omega]; ring⟩
    have h5 : (p : ℤ) ^ v * p ∣ (p : ℤ) ^ v * (u * s ^ 2) := by
      have := dvd_sub hx2 hA
      rw [show (p : ℤ) ^ v * p = (p : ℤ) ^ (v + 1) by ring]
      convert this using 1; ring
    exact hus ((mul_dvd_mul_iff_left (pow_ne_zero v hp0)).mp h5)

/-- An embedding at a split prime: `z₁ + ρ z₂ ≡ (b₁ + ρ b₂)²` modulo `p^N`. -/
theorem sq_split {N : ℕ} {D ρ z₁ z₂ : ℤ} (hρ : (p : ℤ) ^ N ∣ ρ * ρ - D) (h : SqD D z₁ z₂) :
    ∃ x : ℤ, (p : ℤ) ^ N ∣ (z₁ + ρ * z₂) - x ^ 2 := by
  obtain ⟨b₁, b₂, h1, h2⟩ := h
  refine ⟨b₁ + ρ * b₂, ?_⟩
  obtain ⟨c, hc⟩ := hρ
  exact ⟨-(c * (b₂ * b₂)), by rw [h1, h2]; linear_combination (-(b₂ * b₂)) * hc⟩

/-- The norm: `z₁² − D z₂²` is a square. -/
theorem sq_norm {D z₁ z₂ : ℤ} (h : SqD D z₁ z₂) : ∃ x : ℤ, z₁ * z₁ - D * (z₂ * z₂) = x ^ 2 := by
  obtain ⟨b₁, b₂, h1, h2⟩ := h
  exact ⟨b₁ * b₁ - D * (b₂ * b₂), by rw [h1, h2]; ring⟩

/-- For `p ∤ 2D`: `p^(2w+1)` dividing both components of `β²` forces `p^(w+1) ∣ β`. -/
theorem pow_dvd_both (hp : p.Prime) (hp2 : p ≠ 2) {D : ℤ} (hD : ¬ (p : ℤ) ∣ D) :
    ∀ (w : ℕ) (b₁ b₂ : ℤ), (p : ℤ) ^ (2 * w + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) →
      (p : ℤ) ^ (2 * w + 1) ∣ 2 * (b₁ * b₂) → (p : ℤ) ^ (w + 1) ∣ b₁ ∧ (p : ℤ) ^ (w + 1) ∣ b₂ := by
  have hP := prime_int hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have h2 := not_dvd_two_int hp hp2
  have base : ∀ b₁ b₂ : ℤ, (p : ℤ) ∣ b₁ * b₁ + D * (b₂ * b₂) → (p : ℤ) ∣ 2 * (b₁ * b₂) →
      (p : ℤ) ∣ b₁ ∧ (p : ℤ) ∣ b₂ := by
    intro b₁ b₂ h1 h2'
    rcases hP.dvd_or_dvd h2' with h | h
    · exact absurd h h2
    rcases hP.dvd_or_dvd h with h | h
    · refine ⟨h, ?_⟩
      have : (p : ℤ) ∣ D * (b₂ * b₂) := by
        have := dvd_sub h1 (Dvd.dvd.mul_right h b₁)
        convert this using 1; ring
      rcases hP.dvd_or_dvd this with h' | h'
      · exact absurd h' hD
      · rcases hP.dvd_or_dvd h' with h'' | h'' <;> exact h''
    · refine ⟨?_, h⟩
      have : (p : ℤ) ∣ b₁ * b₁ := by
        have := dvd_sub h1 (Dvd.dvd.mul_left (Dvd.dvd.mul_right h b₂) D)
        convert this using 1; ring
      rcases hP.dvd_or_dvd this with h' | h' <;> exact h'
  intro w
  induction w with
  | zero =>
    intro b₁ b₂ h1 h2'
    simpa using base b₁ b₂ (by simpa using h1) (by simpa using h2')
  | succ w ih =>
    intro b₁ b₂ h1 h2'
    obtain ⟨hb₁, hb₂⟩ := base b₁ b₂ (Dvd.dvd.trans (dvd_pow_self _ (by omega)) h1)
      (Dvd.dvd.trans (dvd_pow_self _ (by omega)) h2')
    obtain ⟨c₁, rfl⟩ := hb₁
    obtain ⟨c₂, rfl⟩ := hb₂
    have e : (p : ℤ) ^ (2 * (w + 1) + 1) = (p : ℤ) ^ 2 * (p : ℤ) ^ (2 * w + 1) := by ring
    rw [e] at h1 h2'
    have k1 : (p : ℤ) ^ 2 * (p : ℤ) ^ (2 * w + 1) ∣ (p : ℤ) ^ 2 * (c₁ * c₁ + D * (c₂ * c₂)) := by
      convert h1 using 1; ring
    have k2 : (p : ℤ) ^ 2 * (p : ℤ) ^ (2 * w + 1) ∣ (p : ℤ) ^ 2 * (2 * (c₁ * c₂)) := by
      convert h2' using 1; ring
    obtain ⟨d₁, d₂⟩ := ih c₁ c₂ ((mul_dvd_mul_iff_left (pow_ne_zero 2 hp0)).mp k1)
      ((mul_dvd_mul_iff_left (pow_ne_zero 2 hp0)).mp k2)
    obtain ⟨f₁, hf₁⟩ := d₁
    obtain ⟨f₂, hf₂⟩ := d₂
    exact ⟨⟨f₁, by rw [hf₁]; ring⟩, ⟨f₂, by rw [hf₂]; ring⟩⟩

/-- The ramified even case. -/
theorem ram_even (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {D D' : ℤ}
    (hD : D = p * D') (hD' : ¬ (p : ℤ) ∣ D') (a s : ℤ) (ha : ¬ (p : ℤ) ∣ a) (hs : ¬ (p : ℤ) ∣ s) :
    ∀ (w : ℕ) (b₁ b₂ : ℤ), (p : ℤ) ^ (w + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) - (p : ℤ) ^ w * a * s ^ 2 →
      qrI p (a * D' ^ (w % 2)) = true := by
  have hP := prime_int hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have has : ¬ (p : ℤ) ∣ a * s ^ 2 := by
    intro h
    rcases hP.dvd_or_dvd h with h | h
    · exact ha h
    · exact hs (hP.dvd_of_dvd_pow h)
  -- p ∣ b₁² + D b₂² − p^w a s² with w ≥ 1 gives p ∣ b₁
  have pb1 : ∀ (w : ℕ) (b₁ b₂ : ℤ), 1 ≤ w →
      (p : ℤ) ∣ b₁ * b₁ + D * (b₂ * b₂) - (p : ℤ) ^ w * a * s ^ 2 → (p : ℤ) ∣ b₁ := by
    intro w b₁ b₂ hw h
    have : (p : ℤ) ∣ b₁ * b₁ := by
      obtain ⟨w', rfl⟩ : ∃ w', w = w' + 1 := ⟨w - 1, by omega⟩
      refine dvd_of_eq_add h (Z := -(D' * (b₂ * b₂)) + (p : ℤ) ^ w' * a * s ^ 2) ?_
      rw [hD]; ring
    rcases hP.dvd_or_dvd this with h' | h' <;> exact h'
  have P0 : ∀ b₁ b₂ : ℤ, (p : ℤ) ^ (0 + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) - (p : ℤ) ^ 0 * a * s ^ 2 →
      qrI p (a * D' ^ (0 % 2)) = true := by
    intro b₁ b₂ h
    have h0 : (p : ℤ) ∣ b₁ * b₁ + D * (b₂ * b₂) - a * s ^ 2 := by
      rw [pow_zero, one_mul, zero_add, pow_one] at h; exact h
    have h' : (p : ℤ) ∣ b₁ ^ 2 - a * s ^ 2 := by
      refine dvd_of_eq_add h0 (Z := -(D' * (b₂ * b₂))) ?_
      rw [hD]; ring
    have hb : ¬ (p : ℤ) ∣ b₁ := by
      intro hb; apply has
      have := dvd_sub (dvd_pow hb two_ne_zero) h'
      convert this using 1; ring
    simpa using qrI_of_dvd hp hp2 hp64 (z := a) (w := s) (m := b₁) h' hb
  have P1 : ∀ b₁ b₂ : ℤ, (p : ℤ) ^ (1 + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) - (p : ℤ) ^ 1 * a * s ^ 2 →
      qrI p (a * D' ^ (1 % 2)) = true := by
    intro b₁ b₂ h
    obtain ⟨c, rfl⟩ := pb1 1 b₁ b₂ le_rfl (Dvd.dvd.trans (dvd_pow_self _ (by omega)) h)
    have k : (p : ℤ) * p ∣ (p : ℤ) * (p * (c * c) + D' * (b₂ * b₂) - a * s ^ 2) := by
      convert h using 1
      · ring
      · rw [hD]; ring
    have k' := (mul_dvd_mul_iff_left hp0).mp k
    have k2 : (p : ℤ) ∣ (D' * b₂) ^ 2 - a * D' * s ^ 2 := by
      have := Dvd.dvd.mul_left k' D'
      refine dvd_of_eq_add this (Z := -(D' * (c * c))) ?_
      ring
    have hb : ¬ (p : ℤ) ∣ D' * b₂ := by
      intro hb
      rcases hP.dvd_or_dvd hb with hb | hb
      · exact hD' hb
      · apply has
        have := dvd_sub (Dvd.dvd.mul_left (Dvd.dvd.mul_right hb b₂) D') k'
        refine dvd_of_eq_add this (Z := c * c) ?_
        ring
    simpa using qrI_of_dvd hp hp2 hp64 (z := a * D') (w := s) (m := D' * b₂) k2 hb
  have step : ∀ w : ℕ, (∀ b₁ b₂ : ℤ, (p : ℤ) ^ (w + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) - (p : ℤ) ^ w * a * s ^ 2 →
      qrI p (a * D' ^ (w % 2)) = true) →
      ∀ b₁ b₂ : ℤ, (p : ℤ) ^ (w + 2 + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) - (p : ℤ) ^ (w + 2) * a * s ^ 2 →
      qrI p (a * D' ^ ((w + 2) % 2)) = true := by
    intro w ih b₁ b₂ h
    obtain ⟨c₁, rfl⟩ := pb1 (w + 2) b₁ b₂ (by omega) (Dvd.dvd.trans (dvd_pow_self _ (by omega)) h)
    have k : (p : ℤ) * p ^ (w + 2) ∣ (p : ℤ) * (p * (c₁ * c₁) + D' * (b₂ * b₂) - p ^ (w + 1) * a * s ^ 2) := by
      convert h using 1
      · ring
      · rw [hD]; ring
    have k' := (mul_dvd_mul_iff_left hp0).mp k
    have hb2 : (p : ℤ) ∣ b₂ := by
      have : (p : ℤ) ∣ D' * (b₂ * b₂) := by
        refine dvd_of_eq_add (Dvd.dvd.trans (dvd_pow_self _ (by omega)) k')
          (Z := -(c₁ * c₁) + (p : ℤ) ^ w * a * s ^ 2) ?_
        ring
      rcases hP.dvd_or_dvd this with h' | h'
      · exact absurd h' hD'
      · rcases hP.dvd_or_dvd h' with h'' | h'' <;> exact h''
    obtain ⟨c₂, rfl⟩ := hb2
    have k2 : (p : ℤ) * p ^ (w + 1) ∣ (p : ℤ) * (c₁ * c₁ + D * (c₂ * c₂) - p ^ w * a * s ^ 2) := by
      convert k' using 1
      · ring
      · rw [hD]; ring
    have := ih c₁ c₂ ((mul_dvd_mul_iff_left hp0).mp k2)
    rwa [show (w + 2) % 2 = w % 2 by omega]
  have both : ∀ w : ℕ, (∀ b₁ b₂ : ℤ, (p : ℤ) ^ (w + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) - (p : ℤ) ^ w * a * s ^ 2 →
      qrI p (a * D' ^ (w % 2)) = true) ∧ (∀ b₁ b₂ : ℤ, (p : ℤ) ^ (w + 1 + 1) ∣ b₁ * b₁ + D * (b₂ * b₂) -
        (p : ℤ) ^ (w + 1) * a * s ^ 2 → qrI p (a * D' ^ ((w + 1) % 2)) = true) := by
    intro w
    induction w with
    | zero => exact ⟨P0, P1⟩
    | succ w ih => exact ⟨ih.2, step w ih.1⟩
  intro w
  exact (both w).1

end Leaf

end LeanRank.QF78

#print axioms LeanRank.QF78.leaf_core
#print axioms LeanRank.QF78.sq_split
#print axioms LeanRank.QF78.sq_norm
#print axioms LeanRank.QF78.pow_dvd_both
#print axioms LeanRank.QF78.ram_even
