import LeanRank.RankZeroCert3

/-!
# More local tests for the certificates of `y² = x(x − e₂)(x − e₃)`: three cluster types

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proof of
`NoMSS991Final.lean`, on which the census counts (991,263) and (627,364) as closed (`docs/DECISIONS.md`).

Each test is a necessary condition on the class `(d₁, d₂)` of a rational point, derived by a valuation
case split and read with Euler's criterion (`EulerCrit.qr`), for an odd prime `p` of one of three types:
* `m1E p α`: `e₂ = p·α`, `p ∤ α`, `p ∤ e₃` (two roots meet once at `0, e₂`);
* `m0E p γ`: `e₃ = p²·γ`, `p ∤ γ`, `p ∤ e₂` (the roots `0, e₃` meet to order 2);
* `x2 p α β`: `e₂ = p²·α`, `e₃ = p·β`, `p ∤ α`, `p ∤ β` (all three roots meet).
`LTest2` adds them to `LTest`; `Cert3` is `Cert2` with `LTest2` (both defined in `RankZeroCert3`); here: the
soundness of each test and `finrank_eq_zero_of₃`, the proof of `RankZeroGenCurve.finrank_eq_zero_of` once more,
with this check.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.RankZero (int_sq_of_rat_sq cls cls_eq cls_one)
open LeanRank.EulerCrit (qr qr_of)

namespace LeanRank.RankZeroGen

/-! ### 1. Small valuation facts -/

theorem not_sq_p {p : ℤ} (hP : Prime p) {t Y : ℤ} (hY : ¬ p ∣ Y) (h : t ^ 2 = p * Y) : False := by
  obtain ⟨t₁, rfl⟩ : p ∣ t := hP.dvd_of_dvd_pow (n := 2) ⟨_, h⟩
  have h' : p * t₁ ^ 2 = Y := mul_left_cancel₀ hP.ne_zero (by linear_combination h)
  exact hY ⟨t₁ ^ 2, h'.symm⟩

theorem sq_of_p2 {p : ℤ} (hP : Prime p) {t X : ℤ} (h : p ^ 2 * X = t ^ 2) :
    ∃ t₁, t = p * t₁ ∧ X = t₁ ^ 2 := by
  obtain ⟨t₁, rfl⟩ : p ∣ t := hP.dvd_of_dvd_pow (n := 2) ⟨p * X, by rw [← h]; ring⟩
  exact ⟨t₁, rfl, mul_left_cancel₀ (pow_ne_zero 2 hP.ne_zero) (by linear_combination h)⟩

theorem dvd_of_p3 {p : ℤ} (hP : Prime p) {t X : ℤ} (h : p ^ 3 * X = t ^ 2) : p ∣ X := by
  obtain ⟨t₁, rfl, h1⟩ := sq_of_p2 hP (t := t) (X := p * X) (by rw [← h]; ring)
  obtain ⟨t₂, rfl⟩ : p ∣ t₁ := hP.dvd_of_dvd_pow (n := 2) ⟨X, h1.symm⟩
  exact ⟨t₂ ^ 2, mul_left_cancel₀ hP.ne_zero (by linear_combination h1)⟩

/-! ### 2. Soundness of the tests of `RankZeroCert3` -/

section Sound

variable {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
include hp hp2

/-- **Soundness of `m1E`.** -/
theorem m1EPass_of_sol {α e₃ d₁ d₂ : ℤ} (hα : ¬ (p : ℤ) ∣ α) (he₃ : ¬ (p : ℤ) ∣ e₃)
    {a e b t : ℤ} (h1 : d₁ * a ^ 2 - ((p : ℤ) * α) * e ^ 2 = d₂ * b ^ 2)
    (h2 : d₁ * d₂ * (d₁ * a ^ 2 - e₃ * e ^ 2) = t ^ 2)
    (hcop : IsCoprime (d₁ * a ^ 2) e) : m1EPass p e₃ d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have hne : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ e := fun h1' h2' =>
    hP.not_isUnit (hcop.isUnit_of_dvd' h1' h2')
  have nd : ∀ {x y : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ y → ¬ (p : ℤ) ∣ x * y := fun hx hy h =>
    (hP.dvd_or_dvd h).elim hx hy
  have nds : ∀ {x : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ x ^ 2 := fun hx h => hx (hP.dvd_of_dvd_pow h)
  have ndm : ∀ {m v : ℤ}, (p : ℤ) ∣ m ^ 2 - v → ¬ (p : ℤ) ∣ v → ¬ (p : ℤ) ∣ m := fun hmv hv hm =>
    hv (by have := dvd_sub (dvd_pow hm two_ne_zero) hmv; rwa [sub_sub_cancel] at this)
  -- `p ∣ n ⇒ p ∤ n − e₃e²`
  have hX3 : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ d₁ * a ^ 2 - e₃ * e ^ 2 := fun hn h =>
    nd he₃ (nds (hne hn)) (by have := dvd_sub hn h; rwa [sub_sub_cancel] at this)
  unfold m1EPass
  by_cases hd₁ : d₁ % (p : ℤ) = 0
  · simp only [hd₁, ↓reduceIte]
    obtain ⟨δ₁, hδ₁⟩ : ∃ δ, d₁ / (p : ℤ) = δ := ⟨_, rfl⟩
    have e₁ : d₁ = p * δ₁ := hδ₁ ▸ eq_mul_ediv_of_emod hd₁
    rw [hδ₁]
    have hpn : (p : ℤ) ∣ d₁ * a ^ 2 := ⟨δ₁ * a ^ 2, by rw [e₁]; ring⟩
    have hpe : ¬ (p : ℤ) ∣ e := hne hpn
    by_cases hs₁ : d₁ % ((p : ℤ) * p) = 0
    · by_cases hd₂ : d₂ % (p : ℤ) = 0 <;> simp [hd₂, hs₁]
    have hδ₁p : ¬ (p : ℤ) ∣ δ₁ := fun ⟨c, hc⟩ =>
      hs₁ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₁, hc]; ring⟩)
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · simp only [hd₂, ↓reduceIte]
      obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₂ : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
      rw [hδ₂]
      by_cases hs₂ : d₂ % ((p : ℤ) * p) = 0
      · simp [hs₂]
      simp only [Bool.or_eq_true, beq_iff_eq, hs₁, hs₂, false_or]
      have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun ⟨c, hc⟩ =>
        hs₂ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₂, hc]; ring⟩)
      obtain ⟨t₁, -, h4⟩ := sq_of_p2 hP (t := t) (X := δ₁ * δ₂ * (d₁ * a ^ 2 - e₃ * e ^ 2))
        (by rw [← h2, e₁, e₂]; ring)
      have hv : ¬ (p : ℤ) ∣ -e₃ * δ₁ * δ₂ * e ^ 2 := by
        rw [show -e₃ * δ₁ * δ₂ * e ^ 2 = -(e₃ * (δ₁ * δ₂ * e ^ 2)) by ring, dvd_neg]
        exact nd he₃ (nd (nd hδ₁p hδ₂p) (nds hpe))
      have hdiv : (p : ℤ) ∣ t₁ ^ 2 - -e₃ * δ₁ * δ₂ * e ^ 2 :=
        ⟨δ₁ * δ₂ * (δ₁ * a ^ 2), by rw [← h4, e₁]; ring⟩
      exact qr_of hp hp2 (w := e) (m := t₁) hdiv (ndm hdiv hv)
    · simp only [hd₂, ↓reduceIte, beq_iff_eq]
      exfalso
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      exact not_sq_p hP (t := t) (nd hδ₁p (nd hpd₂ (hX3 hpn))) (by rw [← h2, e₁]; ring)
  · simp only [hd₁, ↓reduceIte]
    have hpd₁ : ¬ (p : ℤ) ∣ d₁ := fun h => hd₁ (Int.emod_eq_zero_of_dvd h)
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · simp only [hd₂, ↓reduceIte, beq_iff_eq]
      by_contra hs₂
      obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₂ : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
      have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun ⟨c, hc⟩ =>
        hs₂ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₂, hc]; ring⟩)
      have hpn : (p : ℤ) ∣ d₁ * a ^ 2 :=
        ⟨δ₂ * b ^ 2 + α * e ^ 2, by linear_combination h1 + b ^ 2 * e₂⟩
      exact not_sq_p hP (t := t) (nd hδ₂p (nd hpd₁ (hX3 hpn))) (by rw [← h2, e₂]; ring)
    · simp only [hd₂, ↓reduceIte]
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      have hpa : ¬ (p : ℤ) ∣ a := by
        intro ha
        have hpe : ¬ (p : ℤ) ∣ e := hne (Dvd.dvd.mul_left (dvd_pow ha two_ne_zero) _)
        obtain ⟨a₁, rfl⟩ := ha
        have hb : (p : ℤ) ∣ b := by
          have : (p : ℤ) ∣ d₂ * b ^ 2 := ⟨d₁ * (p : ℤ) * a₁ ^ 2 - α * e ^ 2, by
            rw [← h1]; ring⟩
          rcases hP.dvd_or_dvd this with h | h
          · exact absurd h hpd₂
          · exact hP.dvd_of_dvd_pow h
        obtain ⟨b₁, rfl⟩ := hb
        have h5 : α * e ^ 2 = (p : ℤ) * (d₁ * a₁ ^ 2 - d₂ * b₁ ^ 2) := by
          apply mul_left_cancel₀ hp0
          linear_combination -h1
        exact nd hα (nds hpe) ⟨_, h5⟩
      have hpb : ¬ (p : ℤ) ∣ b := by
        intro hb
        apply nd hpd₁ (nds hpa)
        have : (p : ℤ) ∣ d₂ * b ^ 2 + (p : ℤ) * α * e ^ 2 :=
          dvd_add (Dvd.dvd.mul_left (dvd_pow hb two_ne_zero) _)
            (Dvd.dvd.mul_right (dvd_mul_right _ _) _)
        have e5 : d₂ * b ^ 2 + (p : ℤ) * α * e ^ 2 = d₁ * a ^ 2 := by linear_combination -h1
        rwa [e5] at this
      exact qr_of hp hp2 (w := a) (m := d₂ * b) ⟨-(d₂ * α * e ^ 2), by
        linear_combination (-d₂) * h1⟩ (nd hpd₂ hpb)

/-- **Soundness of `m0E`.** -/
theorem m0EPass_of_sol {γ e₂ d₁ d₂ : ℤ} (hγ : ¬ (p : ℤ) ∣ γ) (he₂ : ¬ (p : ℤ) ∣ e₂)
    {a e b t : ℤ} (h1 : d₁ * a ^ 2 - e₂ * e ^ 2 = d₂ * b ^ 2)
    (h2 : d₁ * d₂ * (d₁ * a ^ 2 - ((p : ℤ) * p * γ) * e ^ 2) = t ^ 2)
    (hcop : IsCoprime (d₁ * a ^ 2) e) : m0EPass p e₂ d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have hne : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ e := fun h1' h2' =>
    hP.not_isUnit (hcop.isUnit_of_dvd' h1' h2')
  have nd : ∀ {x y : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ y → ¬ (p : ℤ) ∣ x * y := fun hx hy h =>
    (hP.dvd_or_dvd h).elim hx hy
  have nds : ∀ {x : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ x ^ 2 := fun hx h => hx (hP.dvd_of_dvd_pow h)
  have ndm : ∀ {m v : ℤ}, (p : ℤ) ∣ m ^ 2 - v → ¬ (p : ℤ) ∣ v → ¬ (p : ℤ) ∣ m := fun hmv hv hm =>
    hv (by have := dvd_sub (dvd_pow hm two_ne_zero) hmv; rwa [sub_sub_cancel] at this)
  -- when `p ∣ n`: `p ∤ e`, `p ∤ b`, and `−e₂d₂` is a residue
  have hcase : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ d₂ → qr p (-e₂ * d₂) = true := by
    intro hn hpd₂
    have hpe := hne hn
    have hpb : ¬ (p : ℤ) ∣ b := by
      intro hb
      apply nd he₂ (nds hpe)
      have := dvd_sub hn (Dvd.dvd.mul_left (dvd_pow hb two_ne_zero) d₂)
      rwa [show d₁ * a ^ 2 - d₂ * b ^ 2 = e₂ * e ^ 2 by linear_combination h1] at this
    obtain ⟨c, hc⟩ := hn
    exact qr_of hp hp2 (w := e) (m := d₂ * b) ⟨d₂ * c, by linear_combination (-d₂) * h1 + d₂ * hc⟩
      (nd hpd₂ hpb)
  unfold m0EPass
  by_cases hd₂ : d₂ % (p : ℤ) = 0
  · simp only [hd₂, ↓reduceIte, beq_iff_eq]
    by_contra hs₂
    obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
    have e₂' : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
    have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun ⟨c, hc⟩ =>
      hs₂ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₂', hc]; ring⟩)
    -- `p ∤ n`: otherwise `p ∣ e₂e²`
    have hpn : ¬ (p : ℤ) ∣ d₁ * a ^ 2 := by
      intro hn
      apply nd he₂ (nds (hne hn))
      have := dvd_sub hn (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) δ₂) (b ^ 2))
      rwa [show d₁ * a ^ 2 - (p : ℤ) * δ₂ * b ^ 2 = e₂ * e ^ 2 by rw [← e₂']; linear_combination h1]
        at this
    have hpd₁ : ¬ (p : ℤ) ∣ d₁ := fun h => hpn (Dvd.dvd.mul_right h _)
    have hX : ¬ (p : ℤ) ∣ d₁ * (d₁ * a ^ 2 - (p : ℤ) * p * γ * e ^ 2) := by
      refine nd hpd₁ (fun h => hpn ?_)
      have := dvd_add h (Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) p) γ) (e ^ 2))
      rwa [sub_add_cancel] at this
    exact not_sq_p hP (t := t) (nd hδ₂p hX) (by rw [← h2, e₂']; ring)
  · simp only [hd₂, ↓reduceIte]
    have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
    by_cases hd₁ : d₁ % (p : ℤ) = 0
    · simp only [hd₁, ↓reduceIte]
      by_cases hs₁ : d₁ % ((p : ℤ) * p) = 0
      · simp [hs₁]
      simp only [Bool.or_eq_true, beq_iff_eq, hs₁, false_or, Bool.and_eq_true]
      obtain ⟨δ₁, hδ₁⟩ : ∃ δ, d₁ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₁ : d₁ = p * δ₁ := hδ₁ ▸ eq_mul_ediv_of_emod hd₁
      have hδ₁p : ¬ (p : ℤ) ∣ δ₁ := fun ⟨c, hc⟩ =>
        hs₁ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₁, hc]; ring⟩)
      have hpn : (p : ℤ) ∣ d₁ * a ^ 2 := ⟨δ₁ * a ^ 2, by rw [e₁]; ring⟩
      have hpe := hne hpn
      refine ⟨hcase hpn hpd₂, ?_⟩
      have hpa : ¬ (p : ℤ) ∣ a := by
        rintro ⟨a₁, rfl⟩
        have h3 := dvd_of_p3 hP (t := t) (X := δ₁ * d₂ * ((p : ℤ) * δ₁ * a₁ ^ 2 - γ * e ^ 2))
          (by rw [← h2, e₁]; ring)
        apply nd hγ (nds hpe)
        rcases hP.dvd_or_dvd h3 with h | h
        · exact absurd h (nd hδ₁p hpd₂)
        · have := dvd_sub (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) δ₁) (a₁ ^ 2)) h
          rwa [sub_sub_cancel] at this
      obtain ⟨t₁, -, h4⟩ := sq_of_p2 hP (t := t) (X := δ₁ * d₂ * (δ₁ * a ^ 2 - (p : ℤ) * γ * e ^ 2))
        (by rw [← h2, e₁]; ring)
      have hdiv : (p : ℤ) ∣ t₁ ^ 2 - d₂ * (δ₁ * a) ^ 2 :=
        ⟨-(δ₁ * d₂ * γ * e ^ 2), by rw [← h4]; ring⟩
      exact qr_of hp hp2 hdiv (ndm hdiv (nd hpd₂ (nds (nd hδ₁p hpa))))
    · simp only [hd₁, ↓reduceIte, Bool.or_eq_true]
      have hpd₁ : ¬ (p : ℤ) ∣ d₁ := fun h => hd₁ (Int.emod_eq_zero_of_dvd h)
      by_cases hpa : (p : ℤ) ∣ a
      · exact Or.inr (hcase (Dvd.dvd.mul_left (dvd_pow hpa two_ne_zero) _) hpd₂)
      · left
        have hdiv : (p : ℤ) ∣ t ^ 2 - d₂ * (d₁ * a) ^ 2 :=
          ⟨-(d₁ * d₂ * (p : ℤ) * γ * e ^ 2), by rw [← h2]; ring⟩
        exact qr_of hp hp2 hdiv (ndm hdiv (nd hpd₂ (nds (nd hpd₁ hpa))))

/-- **Soundness of `x2`.** -/
theorem x2Pass_of_sol {α β d₁ d₂ : ℤ} (hα : ¬ (p : ℤ) ∣ α) (hβ : ¬ (p : ℤ) ∣ β)
    {a e b t : ℤ} (h1 : d₁ * a ^ 2 - ((p : ℤ) * p * α) * e ^ 2 = d₂ * b ^ 2)
    (h2 : d₁ * d₂ * (d₁ * a ^ 2 - ((p : ℤ) * β) * e ^ 2) = t ^ 2)
    (hcop : IsCoprime (d₁ * a ^ 2) e) : x2Pass p α β d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have hne : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ e := fun h1' h2' =>
    hP.not_isUnit (hcop.isUnit_of_dvd' h1' h2')
  have nd : ∀ {x y : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ y → ¬ (p : ℤ) ∣ x * y := fun hx hy h =>
    (hP.dvd_or_dvd h).elim hx hy
  have nds : ∀ {x : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ x ^ 2 := fun hx h => hx (hP.dvd_of_dvd_pow h)
  have ndm : ∀ {m v : ℤ}, (p : ℤ) ∣ m ^ 2 - v → ¬ (p : ℤ) ∣ v → ¬ (p : ℤ) ∣ m := fun hmv hv hm =>
    hv (by have := dvd_sub (dvd_pow hm two_ne_zero) hmv; rwa [sub_sub_cancel] at this)
  have ndb : ∀ {b : ℤ}, (p : ℤ) ∣ b → (p : ℤ) * p ∣ b ^ 2 := fun ⟨c, hc⟩ =>
    ⟨c ^ 2, by rw [hc]; ring⟩
  unfold x2Pass
  by_cases hd₁ : d₁ % (p : ℤ) = 0
  · simp only [hd₁, ↓reduceIte]
    obtain ⟨δ₁, hδ₁⟩ : ∃ δ, d₁ / (p : ℤ) = δ := ⟨_, rfl⟩
    have e₁ : d₁ = p * δ₁ := hδ₁ ▸ eq_mul_ediv_of_emod hd₁
    rw [hδ₁]
    have hpn : (p : ℤ) ∣ d₁ * a ^ 2 := ⟨δ₁ * a ^ 2, by rw [e₁]; ring⟩
    have hpe : ¬ (p : ℤ) ∣ e := hne hpn
    by_cases hs₁ : d₁ % ((p : ℤ) * p) = 0
    · by_cases hd₂ : d₂ % (p : ℤ) = 0 <;> simp [hd₂, hs₁]
    have hδ₁p : ¬ (p : ℤ) ∣ δ₁ := fun ⟨c, hc⟩ =>
      hs₁ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₁, hc]; ring⟩)
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · -- `(1, 1)`
      simp only [hd₂, ↓reduceIte]
      obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₂ : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
      rw [hδ₂]
      by_cases hs₂ : d₂ % ((p : ℤ) * p) = 0
      · simp [hs₂]
      simp only [Bool.or_eq_true, beq_iff_eq, hs₁, hs₂, false_or, Bool.and_eq_true]
      have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun ⟨c, hc⟩ =>
        hs₂ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₂, hc]; ring⟩)
      have f1 : δ₁ * a ^ 2 - (p : ℤ) * α * e ^ 2 = δ₂ * b ^ 2 := by
        apply mul_left_cancel₀ hp0
        rw [e₁, e₂] at h1
        linear_combination h1
      have hpa : ¬ (p : ℤ) ∣ a := by
        rintro ⟨a₁, rfl⟩
        have hb : (p : ℤ) ∣ b := by
          have : (p : ℤ) ∣ δ₂ * b ^ 2 := ⟨(p : ℤ) * δ₁ * a₁ ^ 2 - α * e ^ 2, by
            rw [← f1]; ring⟩
          rcases hP.dvd_or_dvd this with h | h
          · exact absurd h hδ₂p
          · exact hP.dvd_of_dvd_pow h
        obtain ⟨b₁, rfl⟩ := hb
        apply nd hα (nds hpe)
        exact ⟨δ₁ * a₁ ^ 2 - δ₂ * b₁ ^ 2, mul_left_cancel₀ hp0 (by linear_combination -f1)⟩
      have hY : (p : ℤ) ∣ δ₁ * a ^ 2 - β * e ^ 2 := by
        have h3 := dvd_of_p3 hP (t := t) (X := δ₁ * δ₂ * (δ₁ * a ^ 2 - β * e ^ 2))
          (by rw [← h2, e₁, e₂]; ring)
        rcases hP.dvd_or_dvd h3 with h | h
        · exact absurd h (nd hδ₁p hδ₂p)
        · exact h
      have hb : ¬ (p : ℤ) ∣ δ₂ * b := by
        intro h
        apply nd hδ₁p (nds hpa)
        have h' : (p : ℤ) ∣ δ₂ * b ^ 2 := by rw [sq, ← mul_assoc]; exact Dvd.dvd.mul_right h b
        have := dvd_add h' (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) α) (e ^ 2))
        rwa [show δ₂ * b ^ 2 + (p : ℤ) * α * e ^ 2 = δ₁ * a ^ 2 by linear_combination -f1] at this
      have hYe := eq_mul_ediv_of_emod (Int.emod_eq_zero_of_dvd hY)
      refine ⟨qr_of hp hp2 (w := a) (m := δ₂ * b) ⟨-(δ₂ * α * e ^ 2), by
          linear_combination (-δ₂) * f1⟩ hb,
        qr_of hp hp2 (w := a) (m := β * e) ⟨-(β * ((δ₁ * a ^ 2 - β * e ^ 2) / p)), by
          linear_combination (-β) * hYe⟩ (nd hβ hpe)⟩
    · -- `(1, 0)`
      simp only [hd₂, ↓reduceIte]
      simp only [Bool.or_eq_true, beq_iff_eq, hs₁, false_or, Bool.and_eq_true]
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      have hpa : (p : ℤ) ∣ a := by
        by_contra hpa
        have hb : (p : ℤ) ∣ b := by
          have : (p : ℤ) ∣ d₂ * b ^ 2 := ⟨δ₁ * a ^ 2 - (p : ℤ) * α * e ^ 2, by rw [← h1, e₁]; ring⟩
          rcases hP.dvd_or_dvd this with h | h
          · exact absurd h hpd₂
          · exact hP.dvd_of_dvd_pow h
        apply nd hδ₁p (nds hpa)
        obtain ⟨c, hc⟩ := Dvd.dvd.mul_left (ndb hb) d₂
        exact ⟨c + α * e ^ 2, mul_left_cancel₀ hp0 (by rw [e₁] at h1; linear_combination h1 + hc)⟩
      obtain ⟨a₁, rfl⟩ := hpa
      have hb : (p : ℤ) ∣ b := by
        have : (p : ℤ) ∣ d₂ * b ^ 2 := ⟨(p : ℤ) * (p * δ₁ * a₁ ^ 2 - α * e ^ 2), by
          rw [← h1, e₁]; ring⟩
        rcases hP.dvd_or_dvd this with h | h
        · exact absurd h hpd₂
        · exact hP.dvd_of_dvd_pow h
      obtain ⟨b₁, rfl⟩ := hb
      have f1 : d₂ * b₁ ^ 2 = (p : ℤ) * δ₁ * a₁ ^ 2 - α * e ^ 2 := by
        apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
        rw [e₁] at h1
        linear_combination -h1
      obtain ⟨t₁, -, h4⟩ := sq_of_p2 hP (t := t)
        (X := δ₁ * d₂ * ((p : ℤ) * p * δ₁ * a₁ ^ 2 - β * e ^ 2)) (by rw [← h2, e₁]; ring)
      have hpb : ¬ (p : ℤ) ∣ d₂ * b₁ := by
        intro h
        apply nd hα (nds hpe)
        have h' : (p : ℤ) ∣ d₂ * b₁ ^ 2 := by rw [sq, ← mul_assoc]; exact Dvd.dvd.mul_right h b₁
        have := dvd_sub (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) δ₁) (a₁ ^ 2)) h'
        rwa [show (p : ℤ) * δ₁ * a₁ ^ 2 - d₂ * b₁ ^ 2 = α * e ^ 2 by linear_combination -f1]
          at this
      have hdiv : (p : ℤ) ∣ t₁ ^ 2 - -β * δ₁ * d₂ * e ^ 2 :=
        ⟨(p : ℤ) * δ₁ * δ₁ * d₂ * a₁ ^ 2, by rw [← h4]; ring⟩
      have hv : ¬ (p : ℤ) ∣ -β * δ₁ * d₂ * e ^ 2 := by
        rw [show -β * δ₁ * d₂ * e ^ 2 = -(β * (δ₁ * (d₂ * e ^ 2))) by ring, dvd_neg]
        exact nd hβ (nd hδ₁p (nd hpd₂ (nds hpe)))
      exact ⟨qr_of hp hp2 (w := e) (m := d₂ * b₁) ⟨d₂ * δ₁ * a₁ ^ 2, by
          linear_combination d₂ * f1⟩ hpb, qr_of hp hp2 hdiv (ndm hdiv hv)⟩
  · simp only [hd₁, ↓reduceIte]
    have hpd₁ : ¬ (p : ℤ) ∣ d₁ := fun h => hd₁ (Int.emod_eq_zero_of_dvd h)
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · -- `(0, 1)`
      simp only [hd₂, ↓reduceIte]
      obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₂ : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
      rw [hδ₂]
      by_cases hs₂ : d₂ % ((p : ℤ) * p) = 0
      · simp [hs₂]
      simp only [Bool.or_eq_true, beq_iff_eq, hs₂, false_or, Bool.and_eq_true]
      have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun ⟨c, hc⟩ =>
        hs₂ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₂, hc]; ring⟩)
      have hpa : (p : ℤ) ∣ a := by
        have : (p : ℤ) ∣ d₁ * a ^ 2 := ⟨δ₂ * b ^ 2 + (p : ℤ) * α * e ^ 2, by
          linear_combination h1 + b ^ 2 * e₂⟩
        rcases hP.dvd_or_dvd this with h | h
        · exact absurd h hpd₁
        · exact hP.dvd_of_dvd_pow h
      have hpe : ¬ (p : ℤ) ∣ e := hne (Dvd.dvd.mul_left (dvd_pow hpa two_ne_zero) _)
      obtain ⟨a₁, rfl⟩ := hpa
      have hb : (p : ℤ) ∣ b := by
        have : (p : ℤ) ∣ δ₂ * b ^ 2 := ⟨d₁ * a₁ ^ 2 - α * e ^ 2, by
          apply mul_left_cancel₀ hp0; rw [e₂] at h1; linear_combination -h1⟩
        rcases hP.dvd_or_dvd this with h | h
        · exact absurd h hδ₂p
        · exact hP.dvd_of_dvd_pow h
      obtain ⟨b₁, rfl⟩ := hb
      have f1 : d₁ * a₁ ^ 2 - α * e ^ 2 = (p : ℤ) * (δ₂ * b₁ ^ 2) := by
        apply mul_left_cancel₀ (pow_ne_zero 2 hp0)
        rw [e₂] at h1
        linear_combination h1
      obtain ⟨t₁, -, h4⟩ := sq_of_p2 hP (t := t)
        (X := d₁ * δ₂ * ((p : ℤ) * d₁ * a₁ ^ 2 - β * e ^ 2)) (by rw [← h2, e₂]; ring)
      have hdiv : (p : ℤ) ∣ t₁ ^ 2 - -β * d₁ * δ₂ * e ^ 2 :=
        ⟨d₁ * δ₂ * d₁ * a₁ ^ 2, by rw [← h4]; ring⟩
      have hv : ¬ (p : ℤ) ∣ -β * d₁ * δ₂ * e ^ 2 := by
        rw [show -β * d₁ * δ₂ * e ^ 2 = -(β * (d₁ * (δ₂ * e ^ 2))) by ring, dvd_neg]
        exact nd hβ (nd hpd₁ (nd hδ₂p (nds hpe)))
      exact ⟨qr_of hp hp2 (w := a₁) (m := α * e) ⟨-(α * (δ₂ * b₁ ^ 2)), by
          linear_combination (-α) * f1⟩ (nd hα hpe), qr_of hp hp2 hdiv (ndm hdiv hv)⟩
    · -- `(0, 0)`
      simp only [hd₂, ↓reduceIte, Bool.and_eq_true]
      have hpd₂ : ¬ (p : ℤ) ∣ d₂ := fun h => hd₂ (Int.emod_eq_zero_of_dvd h)
      have hpa : ¬ (p : ℤ) ∣ a := by
        rintro ⟨a₁, rfl⟩
        have hpe : ¬ (p : ℤ) ∣ e := hne ⟨d₁ * p * a₁ ^ 2, by ring⟩
        refine not_sq_p hP (t := t) (Y := d₁ * d₂ * ((p : ℤ) * d₁ * a₁ ^ 2 - β * e ^ 2)) ?_
          (by rw [← h2]; ring)
        refine nd (nd hpd₁ hpd₂) (fun h => nd hβ (nds hpe) ?_)
        have := dvd_sub (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) d₁) (a₁ ^ 2)) h
        rwa [show (p : ℤ) * d₁ * a₁ ^ 2 - ((p : ℤ) * d₁ * a₁ ^ 2 - β * e ^ 2) = β * e ^ 2 by ring]
          at this
      have hpb : ¬ (p : ℤ) ∣ b := by
        intro hb
        apply nd hpd₁ (nds hpa)
        have : (p : ℤ) ∣ d₂ * b ^ 2 + (p : ℤ) * p * α * e ^ 2 :=
          dvd_add (Dvd.dvd.mul_left (dvd_pow hb two_ne_zero) _)
            (Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_mul_right _ _) _) _)
        rwa [show d₂ * b ^ 2 + (p : ℤ) * p * α * e ^ 2 = d₁ * a ^ 2 by linear_combination -h1]
          at this
      have hdiv : (p : ℤ) ∣ t ^ 2 - d₂ * (d₁ * a) ^ 2 :=
        ⟨-(d₁ * d₂ * β * e ^ 2), by rw [← h2]; ring⟩
      exact ⟨qr_of hp hp2 hdiv (ndm hdiv (nd hpd₂ (nds (nd hpd₁ hpa)))),
        qr_of hp hp2 (w := a) (m := d₂ * b) ⟨-(d₂ * (p : ℤ) * α * e ^ 2), by
          linear_combination (-d₂) * h1⟩ (nd hpd₂ hpb)⟩


/-- **Soundness of `m2E`.** -/
theorem m2EPass_of_sol {ζ e₂ e₃ d₁ d₂ : ℤ} (hz : e₂ - e₃ = (p : ℤ) * p * ζ) (hζ : ¬ (p : ℤ) ∣ ζ)
    (he₂ : ¬ (p : ℤ) ∣ e₂) (he₃ : ¬ (p : ℤ) ∣ e₃)
    {a e b t : ℤ} (h1 : d₁ * a ^ 2 - e₂ * e ^ 2 = d₂ * b ^ 2)
    (h2 : d₁ * d₂ * (d₁ * a ^ 2 - e₃ * e ^ 2) = t ^ 2)
    (hcop : IsCoprime (d₁ * a ^ 2) e) : m2EPass p e₂ d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  have hne : (p : ℤ) ∣ d₁ * a ^ 2 → ¬ (p : ℤ) ∣ e := fun h1' h2' =>
    hP.not_isUnit (hcop.isUnit_of_dvd' h1' h2')
  have nd : ∀ {x y : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ y → ¬ (p : ℤ) ∣ x * y := fun hx hy h =>
    (hP.dvd_or_dvd h).elim hx hy
  have nds : ∀ {x : ℤ}, ¬ (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ x ^ 2 := fun hx h => hx (hP.dvd_of_dvd_pow h)
  have ndm : ∀ {m v : ℤ}, (p : ℤ) ∣ m ^ 2 - v → ¬ (p : ℤ) ∣ v → ¬ (p : ℤ) ∣ m := fun hmv hv hm =>
    hv (by have := dvd_sub (dvd_pow hm two_ne_zero) hmv; rwa [sub_sub_cancel] at this)
  have h3 : d₁ * a ^ 2 - e₃ * e ^ 2 = d₂ * b ^ 2 + (p : ℤ) * p * ζ * e ^ 2 := by
    linear_combination h1 + e ^ 2 * hz
  unfold m2EPass
  by_cases hd₁ : d₁ % (p : ℤ) = 0
  · simp only [hd₁, ↓reduceIte, beq_iff_eq]
    by_contra hs₁
    obtain ⟨δ₁, hδ₁⟩ : ∃ δ, d₁ / (p : ℤ) = δ := ⟨_, rfl⟩
    have e₁ : d₁ = p * δ₁ := hδ₁ ▸ eq_mul_ediv_of_emod hd₁
    have hδ₁p : ¬ (p : ℤ) ∣ δ₁ := fun ⟨c, hc⟩ =>
      hs₁ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₁, hc]; ring⟩)
    have hpn : (p : ℤ) ∣ d₁ * a ^ 2 := ⟨δ₁ * a ^ 2, by rw [e₁]; ring⟩
    have hpe := hne hpn
    have hpd₂ : ¬ (p : ℤ) ∣ d₂ := by
      intro h
      apply nd he₂ (nds hpe)
      have := dvd_sub hpn (Dvd.dvd.mul_right h (b ^ 2))
      rwa [show d₁ * a ^ 2 - d₂ * b ^ 2 = e₂ * e ^ 2 by linear_combination h1] at this
    have hX : ¬ (p : ℤ) ∣ d₁ * a ^ 2 - e₃ * e ^ 2 := fun h =>
      nd he₃ (nds hpe) (by have := dvd_sub hpn h; rwa [sub_sub_cancel] at this)
    exact not_sq_p hP (t := t) (nd hδ₁p (nd hpd₂ hX)) (by rw [← h2, e₁]; ring)
  · simp only [hd₁, ↓reduceIte]
    have hpd₁ : ¬ (p : ℤ) ∣ d₁ := fun h => hd₁ (Int.emod_eq_zero_of_dvd h)
    by_cases hd₂ : d₂ % (p : ℤ) = 0
    · simp only [hd₂, ↓reduceIte]
      by_cases hs₂ : d₂ % ((p : ℤ) * p) = 0
      · simp [hs₂]
      simp only [Bool.or_eq_true, beq_iff_eq, hs₂, false_or, Bool.and_eq_true]
      obtain ⟨δ₂, hδ₂⟩ : ∃ δ, d₂ / (p : ℤ) = δ := ⟨_, rfl⟩
      have e₂' : d₂ = p * δ₂ := hδ₂ ▸ eq_mul_ediv_of_emod hd₂
      have hδ₂p : ¬ (p : ℤ) ∣ δ₂ := fun ⟨c, hc⟩ =>
        hs₂ (Int.emod_eq_zero_of_dvd ⟨c, by rw [e₂', hc]; ring⟩)
      have hpe : ¬ (p : ℤ) ∣ e := by
        intro h
        apply hne _ h
        have := dvd_add (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) δ₂) (b ^ 2))
          (Dvd.dvd.mul_left (dvd_pow h two_ne_zero) e₂)
        rwa [show (p : ℤ) * δ₂ * b ^ 2 + e₂ * e ^ 2 = d₁ * a ^ 2 by rw [← e₂']; linear_combination -h1]
          at this
      have hpa : ¬ (p : ℤ) ∣ a := by
        intro h
        apply nd he₂ (nds hpe)
        have := dvd_sub (Dvd.dvd.mul_left (dvd_pow h two_ne_zero) d₁)
          (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) δ₂) (b ^ 2))
        rwa [show d₁ * a ^ 2 - (p : ℤ) * δ₂ * b ^ 2 = e₂ * e ^ 2 by rw [← e₂']; linear_combination h1]
          at this
      have hpb : ¬ (p : ℤ) ∣ b := by
        rintro ⟨b₁, rfl⟩
        have h4 := dvd_of_p3 hP (t := t) (X := d₁ * δ₂ * ((p : ℤ) * δ₂ * b₁ ^ 2 + ζ * e ^ 2))
          (by rw [← h2, h3, e₂']; ring)
        apply nd hζ (nds hpe)
        rcases hP.dvd_or_dvd h4 with h | h
        · exact absurd h (nd hpd₁ hδ₂p)
        · have := dvd_sub h (Dvd.dvd.mul_right (dvd_mul_right (p : ℤ) δ₂) (b₁ ^ 2))
          rwa [add_sub_cancel_left] at this
      obtain ⟨t₁, -, h5⟩ := sq_of_p2 hP (t := t) (X := d₁ * δ₂ * (δ₂ * b ^ 2 + (p : ℤ) * ζ * e ^ 2))
        (by rw [← h2, h3, e₂']; ring)
      have hdiv : (p : ℤ) ∣ t₁ ^ 2 - d₁ * (δ₂ * b) ^ 2 := ⟨d₁ * δ₂ * ζ * e ^ 2, by rw [← h5]; ring⟩
      refine ⟨qr_of hp hp2 (w := a) (m := e₂ * e) ⟨-(e₂ * δ₂ * b ^ 2), by
          linear_combination (-e₂) * h1 - e₂ * b ^ 2 * e₂'⟩ (nd he₂ hpe),
        qr_of hp hp2 hdiv (ndm hdiv (nd hpd₁ (nds (nd hδ₂p hpb))))⟩
    · simp only [hd₂, ↓reduceIte]

end Sound

/-! ### 3. Certificates with the new tests -/

theorem LTest2.excl_eq_false {e₂ e₃ : ℤ} {T : LTest2} (hT : T.OK e₂ e₃)
    {d₁ d₂ n e a b t : ℤ} (hna : n = d₁ * a ^ 2)
    (hgb : n - e₂ * e ^ 2 = d₂ * b ^ 2) (hgt : d₁ * d₂ * (n - e₃ * e ^ 2) = t ^ 2)
    (hne : IsCoprime n e) : T.excl e₂ e₃ d₁ d₂ = false := by
  subst hna
  cases T with
  | base T => exact LTest.excl_eq_false hT rfl hgb hgt hne
  | m1E p α =>
    dsimp only [LTest2.OK] at hT
    obtain ⟨hp, hp2, h2, hα, he₃⟩ := hT
    subst h2
    simp [LTest2.excl, m1EPass_of_sol hp hp2 hα he₃ hgb hgt hne]
  | m0E p γ =>
    dsimp only [LTest2.OK] at hT
    obtain ⟨hp, hp2, h3, hγ, he₂⟩ := hT
    subst h3
    simp [LTest2.excl, m0EPass_of_sol hp hp2 hγ he₂ hgb hgt hne]
  | x2 p α β =>
    dsimp only [LTest2.OK] at hT
    obtain ⟨hp, hp2, h2, h3, hα, hβ⟩ := hT
    subst h2 h3
    simp [LTest2.excl, x2Pass_of_sol hp hp2 hα hβ hgb hgt hne]
  | m2E p ζ =>
    dsimp only [LTest2.OK] at hT
    obtain ⟨hp, hp2, hz, hζ, he₂, he₃⟩ := hT
    simp [LTest2.excl, m2EPass_of_sol hp hp2 hz hζ he₂ he₃ hgb hgt hne]

theorem Cert3.good_of_check (c : Cert3) (hc : c.check = true) (hT : c.TestsOK)
    {d₁ d₂ n e a b t : ℤ} (hd₁ : d₁ ∈ classesOf c.S₁) (hd₂ : d₂ ∈ classesOf c.S₂)
    (he : e ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : t ≠ 0) (hna : n = d₁ * a ^ 2)
    (hgb : n - c.e₂ * e ^ 2 = d₂ * b ^ 2) (hgt : d₁ * d₂ * (n - c.e₃ * e ^ 2) = t ^ 2)
    (hne : IsCoprime n e) : (d₁, d₂) ∈ c.good := by
  have hok := List.all_eq_true.mp (List.all_eq_true.mp hc d₁ hd₁) d₂ hd₂
  simp only [Cert3.classOK, Bool.or_eq_true, decide_eq_true_eq] at hok
  rcases hok with (hg | hr) | hx
  · exact hg
  · rw [realExcluded_eq_false he ha hb ht hna hgb hgt] at hr
    exact absurd hr Bool.false_ne_true
  · exfalso
    obtain ⟨T, hTm, hTx⟩ := List.any_eq_true.mp hx
    rw [LTest2.excl_eq_false (hT T hTm) hna hgb hgt hne] at hTx
    exact Bool.false_ne_true hTx

/-- **`rank E(ℚ) = 0` from a `Cert3`** (the proof of `finrank_eq_zero_of₂`). -/
theorem finrank_eq_zero_of₃ (c : Cert3) (h2 : c.e₂ ≠ 0) (h3 : c.e₃ ≠ 0) (h23 : c.e₂ ≠ c.e₃)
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

#print axioms LeanRank.RankZeroGen.m1EPass_of_sol
#print axioms LeanRank.RankZeroGen.m0EPass_of_sol
#print axioms LeanRank.RankZeroGen.x2Pass_of_sol
#print axioms LeanRank.RankZeroGen.m2EPass_of_sol
#print axioms LeanRank.RankZeroGen.LTest2.excl_eq_false
#print axioms LeanRank.RankZeroGen.Cert3.good_of_check
#print axioms LeanRank.RankZeroGen.finrank_eq_zero_of₃
