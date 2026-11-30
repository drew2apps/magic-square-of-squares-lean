import LeanRank.RankZeroRows
import LeanRank.RankZeroTwist2

/-!
# Euler tests at the nodes of `y² = x(x − e₂)(x − e₃)`, for the rows certificates

Written by an AI model (k7, run 17); not read by a person.  Part of the Lean proofs of 125 census closures (`CensusRows.no_mss_rows`; run 17, a tier promotion, no count change).

The residue tables of `RankZeroGen.excludedAt` and `RankZeroIsog.iexcl` cost `|L|³` kernel steps per class, which
is too much at primes beyond about 50.  At a prime `p` where two roots of `x(x − e₂)(x − e₃)` meet (a node of the
reduction), the local conditions on a class can be read with Euler's criterion instead, from the descent
equations of `descent_gen` (`n = d₁a²`, `n − e₂e² = d₂b²`, `d₁d₂(n − e₃e²) = t²`, `n, e` coprime) by a short
case split on the valuations.

* `qrN p z`: `(z mod p)^((p−1)/2) mod p = 1` computed with the kernel's `Nat.pow`; `qrN_of` is
  `EulerCrit.qr_of` for it.
* Tests on the class of `x` (`XTest`, `XCert`, an `ICert` with one more test): `eulN p` — if `p ∣ a² − 4b` and
  `p ∤ ad`, then `d` or `−2ad` is a residue mod `p` (`eulN_sound`: `4d·qv = (2du² + ae²)² − (a² − 4b)e⁴`).
* Tests on a class `(d₁, d₂)` (`RTest`, `RCert`): `nd p` (`p ∣ e₂ − e₃`, `p ∤ e₂`), `nd0 p` (`p ∣ e₂`, `p ∤ e₃`),
  `nd3 p` (`p ∣ e₃`, `p ∤ e₂`), with `ndPass_of_sol`, `nd0Pass_of_sol`, `nd3Pass_of_sol`, and the residue
  tables of `excludedAt`.
* `finrank_eq_zero_of_rows₂`: `RankZeroRows.finrank_eq_zero_of_rows` with `XCert` and `RCert`.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.RankZero (int_sq_of_rat_sq cls cls_eq cls_one)
open LeanRank.RankZeroIsog (ICert ITest qv qv_sq_of)
open LeanRank.EulerCrit (euler_of_sq)

namespace LeanRank.RankZeroGen

/-! ### 1. Euler's test with `Nat.pow` -/

/-- `z` is a nonzero residue mod `p` (for an odd prime `p`), by Euler's criterion with `Nat.pow`. -/
def qrN (p : ℕ) (z : ℤ) : Bool := (z % (p : ℤ)).toNat ^ ((p - 1) / 2) % p == 1

theorem qrN_of {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {z w m : ℤ} (h : (p : ℤ) ∣ m ^ 2 - z * w ^ 2)
    (hm : ¬ (p : ℤ) ∣ m) : qrN p z = true := by
  have h1 := euler_of_sq hp hp2 (Int.modEq_iff_dvd.mpr h) hm
  have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
  have hc : (((z % (p : ℤ)).toNat : ℕ) : ℤ) = z % (p : ℤ) := Int.toNat_of_nonneg (Int.emod_nonneg z hp0)
  have h2 : ((((z % (p : ℤ)).toNat ^ ((p - 1) / 2) % p : ℕ)) : ℤ) =
      (z % (p : ℤ)) ^ ((p - 1) / 2) % (p : ℤ) := by
    push_cast [hc]
    try rfl
  unfold qrN
  rw [beq_iff_eq]
  exact_mod_cast h2.trans h1

theorem not_dvd_two {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) : ¬ (p : ℤ) ∣ 2 := by
  intro h
  have h' : p ∣ 2 := by exact_mod_cast h
  exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h')

theorem not_dvd_of_cop {P n e : ℤ} (hP : Prime P) (hne : IsCoprime n e) (hn : P ∣ n) : ¬ P ∣ e :=
  fun he => hP.not_isUnit (hne.isUnit_of_dvd' hn he)

/-! ### 2. The test `eulN` on the class of `x` -/

theorem eulN_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {a b d u e N : ℤ} (hdb : b = d * (b / d))
    (hcop : IsCoprime u e) (hN : N ^ 2 = qv a (b / d) d u e)
    (hD : (p : ℤ) ∣ a * a - 4 * b) (hd : ¬ (p : ℤ) ∣ d) (ha : ¬ (p : ℤ) ∣ a) :
    qrN p d = true ∨ qrN p (-2 * a * d) = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have h2 := not_dvd_two hp hp2
  have key : 4 * d * N ^ 2 = (2 * d * u ^ 2 + a * e ^ 2) ^ 2 - (a * a - 4 * b) * e ^ 4 := by
    rw [hN]
    unfold qv
    linear_combination (-4 * e ^ 4) * hdb
  by_cases hNp : (p : ℤ) ∣ N
  · right
    have h1 : (p : ℤ) ∣ (2 * d * u ^ 2 + a * e ^ 2) ^ 2 := by
      have e1 : (2 * d * u ^ 2 + a * e ^ 2) ^ 2 = 4 * d * N ^ 2 + (a * a - 4 * b) * e ^ 4 := by
        linear_combination -key
      rw [e1]
      exact dvd_add (Dvd.dvd.mul_left (dvd_pow hNp two_ne_zero) _) (Dvd.dvd.mul_right hD _)
    have h3 : (p : ℤ) ∣ 2 * d * u ^ 2 + a * e ^ 2 := hP.dvd_of_dvd_pow h1
    have hpe : ¬ (p : ℤ) ∣ e := by
      intro he
      have h4 : (p : ℤ) ∣ 2 * d * u ^ 2 := by
        have h5 := dvd_sub h3 (Dvd.dvd.mul_left (dvd_pow he two_ne_zero) a)
        have e2 : 2 * d * u ^ 2 + a * e ^ 2 - a * e ^ 2 = 2 * d * u ^ 2 := by ring
        rwa [e2] at h5
      have hu : (p : ℤ) ∣ u := by
        rcases hP.dvd_or_dvd h4 with h6 | h6
        · rcases hP.dvd_or_dvd h6 with h7 | h7
          · exact absurd h7 h2
          · exact absurd h7 hd
        · exact hP.dvd_of_dvd_pow h6
      exact hP.not_isUnit (hcop.isUnit_of_dvd' hu he)
    apply qrN_of hp hp2 (w := u * e) (m := a * e ^ 2)
    · have e3 : (a * e ^ 2) ^ 2 - (-2 * a * d) * (u * e) ^ 2 = a * e ^ 2 * (2 * d * u ^ 2 + a * e ^ 2) := by
        ring
      rw [e3]
      exact Dvd.dvd.mul_left h3 _
    · intro h6
      rcases hP.dvd_or_dvd h6 with h7 | h7
      · exact ha h7
      · exact hpe (hP.dvd_of_dvd_pow h7)
  · left
    apply qrN_of hp hp2 (w := 2 * N) (m := 2 * d * u ^ 2 + a * e ^ 2)
    · have e4 : (2 * d * u ^ 2 + a * e ^ 2) ^ 2 - d * (2 * N) ^ 2 = (a * a - 4 * b) * e ^ 4 := by
        linear_combination -key
      rw [e4]
      exact Dvd.dvd.mul_right hD _
    · intro hm
      apply hNp
      have h4 : (p : ℤ) ∣ 2 * (2 * (d * N ^ 2)) := by
        have e5 : 2 * (2 * (d * N ^ 2)) = (2 * d * u ^ 2 + a * e ^ 2) ^ 2 - (a * a - 4 * b) * e ^ 4 := by
          linear_combination key
        rw [e5]
        exact dvd_sub (dvd_pow hm two_ne_zero) (Dvd.dvd.mul_right hD _)
      rcases hP.dvd_or_dvd h4 with h5 | h5
      · exact absurd h5 h2
      rcases hP.dvd_or_dvd h5 with h6 | h6
      · exact absurd h6 h2
      rcases hP.dvd_or_dvd h6 with h7 | h7
      · exact absurd h7 hd
      · exact hP.dvd_of_dvd_pow h7

/-- A test on the class `d` of `x` for `y² = x(x² + ax + b)`: a test of `ICert`, or `eulN`. -/
inductive XTest where
  | base (T : ITest)
  | eulN (p : ℕ)

def XTest.excl (a b d : ℤ) : XTest → Bool
  | .base T => T.excl a b d
  | .eulN p => (a * a - 4 * b) % (p : ℤ) == 0 && !(d % (p : ℤ) == 0) && !(a % (p : ℤ) == 0) &&
      !(qrN p d) && !(qrN p (-2 * a * d))

def XTest.OK : XTest → Prop
  | .base T => T.OK
  | .eulN p => p.Prime ∧ p ≠ 2

theorem XTest.excl_eq_false {a b d u e N : ℤ} {T : XTest} (hT : T.OK) (hdb : b = d * (b / d))
    (hcop : IsCoprime u e) (hN : N ^ 2 = qv a (b / d) d u e) : T.excl a b d = false := by
  cases T with
  | base T =>
    dsimp only [XTest.OK] at hT
    exact LeanRank.RankZeroIsog.ITest.excl_eq_false hT hdb hcop hN
  | eulN p =>
    dsimp only [XTest.OK] at hT
    obtain ⟨hp, hp2⟩ := hT
    simp only [XTest.excl, Bool.and_eq_false_iff, Bool.not_eq_false', beq_iff_eq,
      beq_eq_false_iff_ne, ne_eq]
    by_cases h1 : (a * a - 4 * b) % (p : ℤ) = 0
    · by_cases h2 : d % (p : ℤ) = 0
      · exact Or.inl (Or.inl (Or.inl (Or.inr h2)))
      · by_cases h3 : a % (p : ℤ) = 0
        · exact Or.inl (Or.inl (Or.inr h3))
        · rcases eulN_sound hp hp2 hdb hcop hN (Int.dvd_of_emod_eq_zero h1)
            (fun h => h2 (Int.emod_eq_zero_of_dvd h)) (fun h => h3 (Int.emod_eq_zero_of_dvd h)) with h4 | h4
          · exact Or.inl (Or.inr h4)
          · exact Or.inr h4
    · exact Or.inl (Or.inl (Or.inl (Or.inl h1)))

/-- `ICert` with the tests `XTest`. -/
structure XCert where
  a : ℤ
  b : ℤ
  S : List ℕ
  good : List ℤ
  tests : List XTest

def XCert.classOK (c : XCert) (d : ℤ) : Bool :=
  c.b % d == 0 && (decide (d ∈ c.good) || (decide (d < 0) && decide (c.a * c.a < 4 * c.b)) ||
    c.tests.any fun T => T.excl c.a c.b d)

def XCert.check (c : XCert) : Bool := (classesOf c.S).all c.classOK

theorem XCert.good_of_check (c : XCert) (hc : c.check = true) (hT : ∀ T ∈ c.tests, T.OK)
    {d u e M : ℤ} (hd : d ∈ classesOf c.S) (he : e ≠ 0) (hd0 : d ≠ 0) (hcop : IsCoprime u e)
    (hM : M ^ 2 = d * (d ^ 2 * u ^ 4 + c.a * d * u ^ 2 * e ^ 2 + c.b * e ^ 4)) : d ∈ c.good := by
  have hok := List.all_eq_true.mp hc d hd
  simp only [XCert.classOK, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq,
    decide_eq_true_eq] at hok
  obtain ⟨hdiv, hok⟩ := hok
  have hdb : c.b = d * (c.b / d) := eq_mul_ediv_of_emod hdiv
  obtain ⟨N, hN⟩ := qv_sq_of hdb hd0 hM
  rcases hok with (hg | ⟨hneg, hab⟩) | hx
  · exact hg
  · exfalso
    have he4 : 0 < e ^ 4 := by positivity
    have hpos : 0 < d ^ 2 * u ^ 4 + c.a * d * u ^ 2 * e ^ 2 + c.b * e ^ 4 := by
      nlinarith [sq_nonneg (2 * d * u ^ 2 + c.a * e ^ 2), mul_pos (by linarith : (0 : ℤ) <
        4 * c.b - c.a * c.a) he4]
    nlinarith [sq_nonneg M]
  · exfalso
    obtain ⟨T, hTm, hTx⟩ := List.any_eq_true.mp hx
    rw [XTest.excl_eq_false (hT T hTm) hdb hcop hN] at hTx
    exact Bool.false_ne_true hTx

/-! ### 3. Tests on a class `(d₁, d₂)` at the nodes -/

/-- `p ∣ e₂ − e₃`, `p ∤ e₂` (the roots `e₂, e₃` meet). -/
def ndPass (p : ℕ) (e₂ e₃ d₁ d₂ : ℤ) : Bool :=
  if d₁ % (p : ℤ) = 0 then d₁ % ((p : ℤ) * p) == 0
  else if d₂ % (p : ℤ) = 0 then qrN p (d₁ * e₂)
  else (e₂ - e₃) % ((p : ℤ) * p) == 0 || qrN p d₁

/-- `p ∣ e₂`, `p ∤ e₃` (the roots `0, e₂` meet). -/
def nd0Pass (p : ℕ) (e₃ d₁ d₂ : ℤ) : Bool :=
  if d₁ % (p : ℤ) = 0 then
    if d₂ % (p : ℤ) = 0 then
      d₁ % ((p : ℤ) * p) == 0 || d₂ % ((p : ℤ) * p) == 0 || qrN p (-e₃ * (d₁ / p) * (d₂ / p))
    else d₁ % ((p : ℤ) * p) == 0
  else if d₂ % (p : ℤ) = 0 then d₂ % ((p : ℤ) * p) == 0
  else qrN p (d₁ * d₂) || qrN p (-e₃ * d₁ * d₂)

/-- `p ∣ e₃`, `p ∤ e₂` (the roots `0, e₃` meet); only classes with `p ∤ d₂` are tested. -/
def nd3Pass (p : ℕ) (e₂ d₁ d₂ : ℤ) : Bool :=
  if d₂ % (p : ℤ) = 0 then true
  else if d₁ % (p : ℤ) = 0 then d₁ % ((p : ℤ) * p) == 0 || qrN p (-e₂ * d₂)
  else qrN p (d₁ * d₂) || qrN p d₂ || (qrN p (d₁ * e₂) && qrN p (d₁ * d₂ * e₂)) || qrN p (-e₂ * d₂)

section Sound

variable {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {e₂ e₃ d₁ d₂ n e a b t : ℤ}
  (hna : n = d₁ * a ^ 2) (hgb : n - e₂ * e ^ 2 = d₂ * b ^ 2)
  (hgt : d₁ * d₂ * (n - e₃ * e ^ 2) = t ^ 2) (hne : IsCoprime n e)
include hp hp2 hna hgb hgt hne

/-- With `p ∤ d₂`, `p ∤ b` and `d₂b² ≡ d₁a² (mod p)`: `d₁d₂` is a residue. -/
theorem qr_d1d2_of (hd₂ : ¬ (p : ℤ) ∣ d₂) (hb : ¬ (p : ℤ) ∣ b) (h : (p : ℤ) ∣ d₂ * b ^ 2 - d₁ * a ^ 2) :
    qrN p (d₁ * d₂) = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  apply qrN_of hp hp2 (w := a) (m := d₂ * b)
  · have e1 : (d₂ * b) ^ 2 - d₁ * d₂ * a ^ 2 = d₂ * (d₂ * b ^ 2 - d₁ * a ^ 2) := by ring
    rw [e1]
    exact Dvd.dvd.mul_left h _
  · intro h1
    rcases hP.dvd_or_dvd h1 with h2 | h2
    · exact hd₂ h2
    · exact hb h2

theorem ndPass_of_sol (h23 : (p : ℤ) ∣ e₂ - e₃) (h2 : ¬ (p : ℤ) ∣ e₂) : ndPass p e₂ e₃ d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have h3 : ¬ (p : ℤ) ∣ e₃ := by
    intro h
    apply h2
    have := dvd_add h23 h
    rwa [sub_add_cancel] at this
  unfold ndPass
  by_cases h1 : d₁ % (p : ℤ) = 0
  · rw [if_pos h1]
    by_contra hc
    have hc' : ¬ (p : ℤ) * p ∣ d₁ := fun h => hc (by simp [Int.emod_eq_zero_of_dvd h])
    obtain ⟨d', rfl⟩ : (p : ℤ) ∣ d₁ := Int.dvd_of_emod_eq_zero h1
    have hd' : ¬ (p : ℤ) ∣ d' := fun h => hc' (mul_dvd_mul_left _ h)
    have hpn : (p : ℤ) ∣ n := by rw [hna]; exact Dvd.dvd.mul_right (dvd_mul_right _ _) _
    have hpe := not_dvd_of_cop hP hne hpn
    have hY : ¬ (p : ℤ) ∣ d' * d₂ * (n - e₃ * e ^ 2) := by
      intro h
      rcases hP.dvd_or_dvd h with h4 | h4
      · rcases hP.dvd_or_dvd h4 with h5 | h5
        · exact hd' h5
        · have h6 : (p : ℤ) ∣ n - e₂ * e ^ 2 := by rw [hgb]; exact Dvd.dvd.mul_right h5 _
          have h7 : (p : ℤ) ∣ e₂ * e ^ 2 := by
            have := dvd_sub hpn h6
            rwa [sub_sub_cancel] at this
          rcases hP.dvd_or_dvd h7 with h8 | h8
          · exact h2 h8
          · exact hpe (hP.dvd_of_dvd_pow h8)
      · have h7 : (p : ℤ) ∣ e₃ * e ^ 2 := by
          have := dvd_sub hpn h4
          rwa [sub_sub_cancel] at this
        rcases hP.dvd_or_dvd h7 with h8 | h8
        · exact h3 h8
        · exact hpe (hP.dvd_of_dvd_pow h8)
    exact not_sq_p hP hY (by linear_combination (-1 : ℤ) * hgt)
  · rw [if_neg h1]
    by_cases hd2 : d₂ % (p : ℤ) = 0
    · rw [if_pos hd2]
      apply qrN_of hp hp2 (w := e) (m := d₁ * a)
      · have e1 : (d₁ * a) ^ 2 - d₁ * e₂ * e ^ 2 = d₁ * (d₂ * b ^ 2) := by
          rw [← hgb, hna]; ring
        rw [e1]
        exact Dvd.dvd.mul_left (Dvd.dvd.mul_right (Int.dvd_of_emod_eq_zero hd2) _) _
      · intro h
        rcases hP.dvd_or_dvd h with h4 | h4
        · exact h1 (Int.emod_eq_zero_of_dvd h4)
        · have hpn : (p : ℤ) ∣ n := by rw [hna]; exact Dvd.dvd.mul_left (dvd_pow h4 two_ne_zero) _
          have h6 : (p : ℤ) ∣ n - e₂ * e ^ 2 := by
            rw [hgb]; exact Dvd.dvd.mul_right (Int.dvd_of_emod_eq_zero hd2) _
          have h7 : (p : ℤ) ∣ e₂ * e ^ 2 := by
            have := dvd_sub hpn h6
            rwa [sub_sub_cancel] at this
          have hpe := not_dvd_of_cop hP hne hpn
          rcases hP.dvd_or_dvd h7 with h8 | h8
          · exact h2 h8
          · exact hpe (hP.dvd_of_dvd_pow h8)
    · rw [if_neg hd2]
      by_cases hpp : (e₂ - e₃) % ((p : ℤ) * p) = 0
      · simp [hpp]
      · have hd1 : ¬ (p : ℤ) ∣ d₁ := fun h => h1 (Int.emod_eq_zero_of_dvd h)
        have hd2' : ¬ (p : ℤ) ∣ d₂ := fun h => hd2 (Int.emod_eq_zero_of_dvd h)
        have hq : qrN p d₁ = true := by
          apply qrN_of hp hp2 (w := d₂ * b) (m := t)
          · have e1 : t ^ 2 - d₁ * (d₂ * b) ^ 2 = d₁ * d₂ * ((e₂ - e₃) * e ^ 2) := by
              linear_combination (-1 : ℤ) * hgt + (d₁ * d₂) * hgb
            rw [e1]
            exact Dvd.dvd.mul_left (Dvd.dvd.mul_right h23 _) _
          · intro ht
            obtain ⟨ζ, hζ⟩ := h23
            have hζ' : ¬ (p : ℤ) ∣ ζ := by
              intro h
              apply hpp
              apply Int.emod_eq_zero_of_dvd
              rw [hζ]
              exact mul_dvd_mul_left _ h
            have h4 : (p : ℤ) ∣ n - e₃ * e ^ 2 := by
              have : (p : ℤ) ∣ d₁ * d₂ * (n - e₃ * e ^ 2) := by rw [hgt]; exact dvd_pow ht two_ne_zero
              rcases hP.dvd_or_dvd this with h5 | h5
              · rcases hP.dvd_or_dvd h5 with h6 | h6
                · exact absurd h6 hd1
                · exact absurd h6 hd2'
              · exact h5
            have hpe : ¬ (p : ℤ) ∣ e := by
              intro he
              have hpn : (p : ℤ) ∣ n := by
                have := dvd_add h4 (Dvd.dvd.mul_left (dvd_pow he two_ne_zero) e₃)
                rwa [sub_add_cancel] at this
              exact not_dvd_of_cop hP hne hpn he
            have h5 : (p : ℤ) ∣ d₂ * b ^ 2 := by
              rw [← hgb]
              have e2 : n - e₂ * e ^ 2 = (n - e₃ * e ^ 2) - (e₂ - e₃) * e ^ 2 := by ring
              rw [e2, hζ]
              exact dvd_sub h4 (Dvd.dvd.mul_right (dvd_mul_right _ _) _)
            have hb : (p : ℤ) ∣ b := by
              rcases hP.dvd_or_dvd h5 with h6 | h6
              · exact absurd h6 hd2'
              · exact hP.dvd_of_dvd_pow h6
            obtain ⟨t₁, rfl⟩ := ht
            obtain ⟨b₁, rfl⟩ := hb
            -- `d₁d₂ζe²·p = p²(t₁² − d₁d₂²b₁²)`
            have e3 : (p : ℤ) * (d₁ * d₂ * ζ * e ^ 2) = (p : ℤ) * ((p : ℤ) * (t₁ ^ 2 - d₁ * d₂ ^ 2 * b₁ ^ 2)) := by
              linear_combination hgt + (-(d₁ * d₂)) * hgb + (-(d₁ * d₂ * e ^ 2)) * hζ
            have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
            have e4 := mul_left_cancel₀ hp0 e3
            have h6 : (p : ℤ) ∣ d₁ * d₂ * ζ * e ^ 2 := by rw [e4]; exact dvd_mul_right _ _
            rcases hP.dvd_or_dvd h6 with h7 | h7
            · rcases hP.dvd_or_dvd h7 with h8 | h8
              · rcases hP.dvd_or_dvd h8 with h9 | h9
                · exact hd1 h9
                · exact hd2' h9
              · exact hζ' h8
            · exact hpe (hP.dvd_of_dvd_pow h7)
        simp only [hq, Bool.or_true]

theorem nd0Pass_of_sol (h2 : (p : ℤ) ∣ e₂) (h3 : ¬ (p : ℤ) ∣ e₃) : nd0Pass p e₃ d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  -- if `p ∣ n` then `p ∤ e` and `n − e₃e²` is a unit at `p`
  have hU : (p : ℤ) ∣ n → ¬ (p : ℤ) ∣ n - e₃ * e ^ 2 := by
    intro hpn h
    have hpe := not_dvd_of_cop hP hne hpn
    have h7 : (p : ℤ) ∣ e₃ * e ^ 2 := by
      have := dvd_sub hpn h
      rwa [sub_sub_cancel] at this
    rcases hP.dvd_or_dvd h7 with h8 | h8
    · exact h3 h8
    · exact hpe (hP.dvd_of_dvd_pow h8)
  unfold nd0Pass
  by_cases h1 : d₁ % (p : ℤ) = 0
  · rw [if_pos h1]
    have hpn : (p : ℤ) ∣ n := by
      rw [hna]; exact Dvd.dvd.mul_right (Int.dvd_of_emod_eq_zero h1) _
    by_cases hd2 : d₂ % (p : ℤ) = 0
    · rw [if_pos hd2]
      by_cases hq1 : d₁ % ((p : ℤ) * p) = 0
      · simp [hq1]
      by_cases hq2 : d₂ % ((p : ℤ) * p) = 0
      · simp [hq2]
      have hq : qrN p (-e₃ * (d₁ / p) * (d₂ / p)) = true := by
        obtain ⟨d', hd'⟩ : (p : ℤ) ∣ d₁ := Int.dvd_of_emod_eq_zero h1
        obtain ⟨d'', hd''⟩ : (p : ℤ) ∣ d₂ := Int.dvd_of_emod_eq_zero hd2
        have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
        have q1 : d₁ / p = d' := by rw [hd']; exact Int.mul_ediv_cancel_left d' hp0
        have q2 : d₂ / p = d'' := by rw [hd'']; exact Int.mul_ediv_cancel_left d'' hp0
        rw [q1, q2]
        -- `t = p·t₁`, `t₁² = d'd''(n − e₃e²)`
        have hpt : (p : ℤ) ∣ t := by
          apply hP.dvd_of_dvd_pow (n := 2)
          rw [← hgt, hd']
          exact Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_mul_right _ _) _) _
        obtain ⟨t₁, ht₁⟩ := hpt
        have e1 : (p : ℤ) * ((p : ℤ) * (d' * d'' * (n - e₃ * e ^ 2))) = (p : ℤ) * ((p : ℤ) * t₁ ^ 2) := by
          rw [hd', hd'', ht₁] at hgt
          linear_combination hgt
        have e2 := mul_left_cancel₀ hp0 (mul_left_cancel₀ hp0 e1)
        have hpe := not_dvd_of_cop hP hne hpn
        apply qrN_of hp hp2 (w := e) (m := t₁)
        · have e3 : t₁ ^ 2 - -e₃ * d' * d'' * e ^ 2 = d' * d'' * n := by linear_combination -e2
          rw [e3]
          exact Dvd.dvd.mul_left hpn _
        · intro h
          have h4 : (p : ℤ) ∣ d' * d'' * (n - e₃ * e ^ 2) := by rw [e2]; exact dvd_pow h two_ne_zero
          rcases hP.dvd_or_dvd h4 with h5 | h5
          · rcases hP.dvd_or_dvd h5 with h6 | h6
            · exact hq1 (Int.emod_eq_zero_of_dvd (by rw [hd']; exact mul_dvd_mul_left _ h6))
            · exact hq2 (Int.emod_eq_zero_of_dvd (by rw [hd'']; exact mul_dvd_mul_left _ h6))
          · exact hU hpn h5
      simp only [hq, Bool.or_true]
    · rw [if_neg hd2]
      by_contra hc
      have hc' : ¬ (p : ℤ) * p ∣ d₁ := fun h => hc (by simp [Int.emod_eq_zero_of_dvd h])
      obtain ⟨d', rfl⟩ : (p : ℤ) ∣ d₁ := Int.dvd_of_emod_eq_zero h1
      have hd' : ¬ (p : ℤ) ∣ d' := fun h => hc' (mul_dvd_mul_left _ h)
      have hd2' : ¬ (p : ℤ) ∣ d₂ := fun h => hd2 (Int.emod_eq_zero_of_dvd h)
      have hY : ¬ (p : ℤ) ∣ d' * d₂ * (n - e₃ * e ^ 2) := by
        intro h
        rcases hP.dvd_or_dvd h with h4 | h4
        · rcases hP.dvd_or_dvd h4 with h5 | h5
          · exact hd' h5
          · exact hd2' h5
        · exact hU hpn h4
      exact not_sq_p hP hY (by linear_combination (-1 : ℤ) * hgt)
  · rw [if_neg h1]
    have hd1 : ¬ (p : ℤ) ∣ d₁ := fun h => h1 (Int.emod_eq_zero_of_dvd h)
    by_cases hd2 : d₂ % (p : ℤ) = 0
    · rw [if_pos hd2]
      by_contra hc
      have hc' : ¬ (p : ℤ) * p ∣ d₂ := fun h => hc (by simp [Int.emod_eq_zero_of_dvd h])
      obtain ⟨d', rfl⟩ : (p : ℤ) ∣ d₂ := Int.dvd_of_emod_eq_zero hd2
      have hd' : ¬ (p : ℤ) ∣ d' := fun h => hc' (mul_dvd_mul_left _ h)
      have hpn : (p : ℤ) ∣ n := by
        have e1 : n = (p : ℤ) * d' * b ^ 2 + e₂ * e ^ 2 := by linear_combination hgb
        rw [e1]
        exact dvd_add (Dvd.dvd.mul_right (dvd_mul_right _ _) _) (Dvd.dvd.mul_right h2 _)
      have hY : ¬ (p : ℤ) ∣ d₁ * d' * (n - e₃ * e ^ 2) := by
        intro h
        rcases hP.dvd_or_dvd h with h4 | h4
        · rcases hP.dvd_or_dvd h4 with h5 | h5
          · exact hd1 h5
          · exact hd' h5
        · exact hU hpn h4
      exact not_sq_p hP hY (by linear_combination (-1 : ℤ) * hgt)
    · rw [if_neg hd2]
      have hd2' : ¬ (p : ℤ) ∣ d₂ := fun h => hd2 (Int.emod_eq_zero_of_dvd h)
      by_cases hpn : (p : ℤ) ∣ n
      · have hq : qrN p (-e₃ * d₁ * d₂) = true := by
          apply qrN_of hp hp2 (w := e) (m := t)
          · have e1 : t ^ 2 - -e₃ * d₁ * d₂ * e ^ 2 = d₁ * d₂ * n := by linear_combination -hgt
            rw [e1]
            exact Dvd.dvd.mul_left hpn _
          · intro h
            have h4 : (p : ℤ) ∣ d₁ * d₂ * (n - e₃ * e ^ 2) := by rw [hgt]; exact dvd_pow h two_ne_zero
            rcases hP.dvd_or_dvd h4 with h5 | h5
            · rcases hP.dvd_or_dvd h5 with h6 | h6
              · exact hd1 h6
              · exact hd2' h6
            · exact hU hpn h5
        simp only [hq, Bool.or_true]
      · have hb : ¬ (p : ℤ) ∣ b := by
          intro h
          apply hpn
          have e1 : n = d₂ * b ^ 2 + e₂ * e ^ 2 := by linear_combination hgb
          rw [e1]
          exact dvd_add (Dvd.dvd.mul_left (dvd_pow h two_ne_zero) _) (Dvd.dvd.mul_right h2 _)
        have hq := qr_d1d2_of hp hp2 hna hgb hgt hne hd2' hb (by
          have e1 : d₂ * b ^ 2 - d₁ * a ^ 2 = -(e₂ * e ^ 2) := by linear_combination -hgb + hna
          rw [e1]
          exact dvd_neg.mpr (Dvd.dvd.mul_right h2 _))
        simp only [hq, Bool.true_or]

theorem nd3Pass_of_sol (h3 : (p : ℤ) ∣ e₃) (h2 : ¬ (p : ℤ) ∣ e₂) : nd3Pass p e₂ d₁ d₂ = true := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  unfold nd3Pass
  by_cases hd2 : d₂ % (p : ℤ) = 0
  · rw [if_pos hd2]
  rw [if_neg hd2]
  have hd2' : ¬ (p : ℤ) ∣ d₂ := fun h => hd2 (Int.emod_eq_zero_of_dvd h)
  -- if `p ∣ n` then `−e₂d₂` is a residue
  have hA : (p : ℤ) ∣ n → qrN p (-e₂ * d₂) = true := by
    intro hpn
    have hpe := not_dvd_of_cop hP hne hpn
    apply qrN_of hp hp2 (w := e) (m := d₂ * b)
    · have e1 : (d₂ * b) ^ 2 - -e₂ * d₂ * e ^ 2 = d₂ * n := by linear_combination (-d₂) * hgb
      rw [e1]
      exact Dvd.dvd.mul_left hpn _
    · intro h
      have h4 : (p : ℤ) ∣ n - e₂ * e ^ 2 := by
        rw [hgb]
        have e2 : d₂ * b ^ 2 = b * (d₂ * b) := by ring
        rw [e2]
        exact Dvd.dvd.mul_left h _
      have h7 : (p : ℤ) ∣ e₂ * e ^ 2 := by
        have := dvd_sub hpn h4
        rwa [sub_sub_cancel] at this
      rcases hP.dvd_or_dvd h7 with h8 | h8
      · exact h2 h8
      · exact hpe (hP.dvd_of_dvd_pow h8)
  by_cases h1 : d₁ % (p : ℤ) = 0
  · rw [if_pos h1]
    have hpn : (p : ℤ) ∣ n := by
      rw [hna]; exact Dvd.dvd.mul_right (Int.dvd_of_emod_eq_zero h1) _
    simp only [hA hpn, Bool.or_true]
  · rw [if_neg h1]
    have hd1 : ¬ (p : ℤ) ∣ d₁ := fun h => h1 (Int.emod_eq_zero_of_dvd h)
    by_cases hpn : (p : ℤ) ∣ n
    · simp only [hA hpn, Bool.or_true]
    have ha : ¬ (p : ℤ) ∣ a := fun h => hpn (by rw [hna]; exact Dvd.dvd.mul_left (dvd_pow h two_ne_zero) _)
    by_cases hpe : (p : ℤ) ∣ e
    · -- `n − e₂e² ≡ n`: `d₂b² ≡ d₁a²`
      have hb : ¬ (p : ℤ) ∣ b := by
        intro h
        apply hpn
        have e1 : n = d₂ * b ^ 2 + e₂ * e ^ 2 := by linear_combination hgb
        rw [e1]
        exact dvd_add (Dvd.dvd.mul_left (dvd_pow h two_ne_zero) _)
          (Dvd.dvd.mul_left (dvd_pow hpe two_ne_zero) _)
      have hq := qr_d1d2_of hp hp2 hna hgb hgt hne hd2' hb (by
        have e1 : d₂ * b ^ 2 - d₁ * a ^ 2 = -(e₂ * e ^ 2) := by linear_combination -hgb + hna
        rw [e1]
        exact dvd_neg.mpr (Dvd.dvd.mul_left (dvd_pow hpe two_ne_zero) _))
      simp only [hq, Bool.true_or]
    by_cases hpg : (p : ℤ) ∣ n - e₂ * e ^ 2
    · -- near the root `e₂`: `d₁e₂` and `d₁d₂e₂` are residues
      have hq1 : qrN p (d₁ * e₂) = true := by
        apply qrN_of hp hp2 (w := e) (m := d₁ * a)
        · have e1 : (d₁ * a) ^ 2 - d₁ * e₂ * e ^ 2 = d₁ * (n - e₂ * e ^ 2) := by rw [hna]; ring
          rw [e1]
          exact Dvd.dvd.mul_left hpg _
        · intro h
          rcases hP.dvd_or_dvd h with h4 | h4
          · exact hd1 h4
          · exact ha h4
      have hq2 : qrN p (d₁ * d₂ * e₂) = true := by
        apply qrN_of hp hp2 (w := e) (m := t)
        · have e1 : t ^ 2 - d₁ * d₂ * e₂ * e ^ 2 = d₁ * d₂ * (n - e₂ * e ^ 2) - d₁ * d₂ * e₃ * e ^ 2 := by
            linear_combination -hgt
          rw [e1]
          exact dvd_sub (Dvd.dvd.mul_left hpg _)
            (Dvd.dvd.mul_right (Dvd.dvd.mul_left h3 _) _)
        · intro h
          have h4 : (p : ℤ) ∣ d₁ * d₂ * (n - e₃ * e ^ 2) := by rw [hgt]; exact dvd_pow h two_ne_zero
          have h5 : (p : ℤ) ∣ n - e₃ * e ^ 2 := by
            rcases hP.dvd_or_dvd h4 with h5 | h5
            · rcases hP.dvd_or_dvd h5 with h6 | h6
              · exact absurd h6 hd1
              · exact absurd h6 hd2'
            · exact h5
          apply hpn
          have := dvd_add h5 (Dvd.dvd.mul_right h3 (e ^ 2))
          rwa [sub_add_cancel] at this
      simp only [hq1, hq2, Bool.and_self, Bool.or_true, Bool.true_or]
    · -- `x` a unit away from `e₂`: `d₂` is a residue
      have hq : qrN p d₂ = true := by
        apply qrN_of hp hp2 (w := d₁ * a) (m := t)
        · have e1 : t ^ 2 - d₂ * (d₁ * a) ^ 2 = -(d₁ * d₂ * e₃ * e ^ 2) := by
            linear_combination -hgt + (d₁ * d₂) * hna
          rw [e1]
          exact dvd_neg.mpr (Dvd.dvd.mul_right (Dvd.dvd.mul_left h3 _) _)
        · intro h
          have h4 : (p : ℤ) ∣ d₁ * d₂ * (n - e₃ * e ^ 2) := by rw [hgt]; exact dvd_pow h two_ne_zero
          have h5 : (p : ℤ) ∣ n - e₃ * e ^ 2 := by
            rcases hP.dvd_or_dvd h4 with h5 | h5
            · rcases hP.dvd_or_dvd h5 with h6 | h6
              · exact absurd h6 hd1
              · exact absurd h6 hd2'
            · exact h5
          apply hpn
          have := dvd_add h5 (Dvd.dvd.mul_right h3 (e ^ 2))
          rwa [sub_add_cancel] at this
      simp only [hq, Bool.or_true, Bool.true_or]

end Sound

/-- A test on a class `(d₁, d₂)`: a residue table (as in `Cert`), or a node test. -/
inductive RTest where
  | tab (p : ℤ) (M : ℕ) (L : List ℤ)
  | nd (p : ℕ)
  | nd0 (p : ℕ)
  | nd3 (p : ℕ)

def RTest.excl (e₂ e₃ d₁ d₂ : ℤ) : RTest → Bool
  | .tab p M L => excludedAt e₂ e₃ d₁ d₂ p M L
  | .nd p => !(ndPass p e₂ e₃ d₁ d₂)
  | .nd0 p => !(nd0Pass p e₃ d₁ d₂)
  | .nd3 p => !(nd3Pass p e₂ d₁ d₂)

def RTest.OK (e₂ e₃ : ℤ) : RTest → Prop
  | .tab p M L => Prime p ∧ 0 < M ∧ p ∣ (M : ℤ) ∧ ∀ k : ℕ, k < M → ((k : ℤ) * k) % (M : ℤ) ∈ L
  | .nd p => p.Prime ∧ p ≠ 2 ∧ (p : ℤ) ∣ e₂ - e₃ ∧ ¬ (p : ℤ) ∣ e₂
  | .nd0 p => p.Prime ∧ p ≠ 2 ∧ (p : ℤ) ∣ e₂ ∧ ¬ (p : ℤ) ∣ e₃
  | .nd3 p => p.Prime ∧ p ≠ 2 ∧ (p : ℤ) ∣ e₃ ∧ ¬ (p : ℤ) ∣ e₂

theorem RTest.excl_eq_false {e₂ e₃ : ℤ} {T : RTest} (hT : T.OK e₂ e₃) {d₁ d₂ n e a b t : ℤ}
    (hna : n = d₁ * a ^ 2) (hgb : n - e₂ * e ^ 2 = d₂ * b ^ 2)
    (hgt : d₁ * d₂ * (n - e₃ * e ^ 2) = t ^ 2) (hne : IsCoprime n e) :
    T.excl e₂ e₃ d₁ d₂ = false := by
  cases T with
  | tab p M L =>
    dsimp only [RTest.OK] at hT
    obtain ⟨hp, hM, hpM, hL⟩ := hT
    have hprim : ¬ (p ∣ d₁ * a ^ 2 ∧ p ∣ e) := by
      rintro ⟨h1, h2⟩
      rw [← hna] at h1
      exact hp.not_isUnit (hne.isUnit_of_dvd' h1 h2)
    exact excludedAt_eq_false hM hp hpM hL (by rw [← hna]; exact hgb) (by rw [← hna]; exact hgt) hprim
  | nd p =>
    dsimp only [RTest.OK] at hT
    obtain ⟨hp, hp2, h23, h2⟩ := hT
    simp [RTest.excl, ndPass_of_sol hp hp2 hna hgb hgt hne h23 h2]
  | nd0 p =>
    dsimp only [RTest.OK] at hT
    obtain ⟨hp, hp2, h2, h3⟩ := hT
    simp [RTest.excl, nd0Pass_of_sol hp hp2 hna hgb hgt hne h2 h3]
  | nd3 p =>
    dsimp only [RTest.OK] at hT
    obtain ⟨hp, hp2, h3, h2⟩ := hT
    simp [RTest.excl, nd3Pass_of_sol hp hp2 hna hgb hgt hne h3 h2]

/-- `Cert` with the tests `RTest`. -/
structure RCert where
  e₂ : ℤ
  e₃ : ℤ
  S₁ : List ℕ
  S₂ : List ℕ
  good : List (ℤ × ℤ)
  tests : List RTest

def RCert.classOK (c : RCert) (d₁ d₂ : ℤ) : Bool :=
  decide ((d₁, d₂) ∈ c.good) || realExcluded c.e₂ c.e₃ d₁ d₂ ||
    c.tests.any fun T => T.excl c.e₂ c.e₃ d₁ d₂

theorem RCert.good_of_classOK (c : RCert) (hT : ∀ T ∈ c.tests, T.OK c.e₂ c.e₃) {d₁ d₂ n e a b t : ℤ}
    (hok : c.classOK d₁ d₂ = true)
    (he : e ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : t ≠ 0) (hna : n = d₁ * a ^ 2)
    (hgb : n - c.e₂ * e ^ 2 = d₂ * b ^ 2) (hgt : d₁ * d₂ * (n - c.e₃ * e ^ 2) = t ^ 2)
    (hne : IsCoprime n e) : (d₁, d₂) ∈ c.good := by
  simp only [RCert.classOK, Bool.or_eq_true, decide_eq_true_eq] at hok
  rcases hok with (hg | hr) | hx
  · exact hg
  · rw [realExcluded_eq_false he ha hb ht hna hgb hgt] at hr
    exact absurd hr Bool.false_ne_true
  · exfalso
    obtain ⟨T, hTm, hTx⟩ := List.any_eq_true.mp hx
    rw [RTest.excl_eq_false (hT T hTm) hna hgb hgt hne] at hTx
    exact Bool.false_ne_true hTx

/-! ### 4. Rank 0 -/

/-- **`rank E(ℚ) = 0` from an `XCert` on the class of `x` and the rows `d₁ ∈ ci.good` of an `RCert`.** -/
theorem finrank_eq_zero_of_rows₂ (c : RCert) (ci : XCert) (h2 : c.e₂ ≠ 0) (h3 : c.e₃ ≠ 0) (h23 : c.e₂ ≠ c.e₃)
    (hS₁ : ∀ p ∈ c.S₁, p.Prime) (hS₂ : ∀ p ∈ c.S₂, p.Prime)
    (hd₁ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * c.e₃ → p ∈ c.S₁)
    (hd₂ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * (c.e₂ - c.e₃) → p ∈ c.S₂)
    (hciS : ci.S = c.S₁) (hcia : ci.a = -(c.e₂ + c.e₃)) (hcib : ci.b = c.e₂ * c.e₃)
    (hci : ci.check = true) (hciT : ∀ T ∈ ci.tests, T.OK)
    (hrows : ci.good.all (fun d₁ => (classesOf c.S₂).all (c.classOK d₁)) = true)
    (hT : ∀ T ∈ c.tests, T.OK c.e₂ c.e₃) (hlen : c.good.length ≤ 4)
    (h11 : ((1 : ℤ), (1 : ℤ)) ∈ c.good)
    (t0 : RealizesTriple c.good ((c.e₂ : ℚ) * c.e₃) (-(c.e₂ : ℚ)) (-(c.e₃ : ℚ)))
    (t2 : RealizesTriple c.good (c.e₂ : ℚ) ((c.e₂ : ℚ) * (c.e₂ - c.e₃)) ((c.e₂ : ℚ) - c.e₃))
    (t3 : RealizesTriple c.good (c.e₃ : ℚ) ((c.e₃ : ℚ) - c.e₂) ((c.e₃ : ℚ) * (c.e₃ - c.e₂))) :
    Module.finrank ℤ (curve c.e₂ c.e₃).Point = 0 := by
  classical
  haveI := isElliptic h2 h3 h23
  haveI : IsAddFG (curve c.e₂ c.e₃).Point := fg_point_of_numberField
  have a2 : (c.e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a3 : (c.e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  have a23 : (c.e₂ : ℚ) ≠ c.e₃ := by exact_mod_cast h23
  -- every point lands in `Tset c.good`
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
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) t0
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) t2
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) t3
      · rw [μX_of_eval_f_ne_zero hx]
        have hxe : y ^ 2 = x * (x - c.e₂) * (x - c.e₃) := (equation_iff' x y).mp h.1
        rw [eval_f] at hx
        have hx0 : x ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        have hx2 : x - c.e₂ ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        have hx3 : x - c.e₃ ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        obtain ⟨n, e, a, b, t, d₁, d₂, hd₁m, hd₂m, he, ha, hb, ht, hxn, hna, hgb, hgt, hne⟩ :=
          descent_gen c.S₁ c.S₂ hS₁ hS₂ hd₁ hd₂ hxe hx0 hx2 hx3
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
        have hgood : (d₁, d₂) ∈ c.good := by
          have hd1z : d₁ ≠ 0 := by exact_mod_cast hd1
          have hd₁c : d₁ ∈ classesOf ci.S := by rw [hciS]; exact hd₁m
          have hae : IsCoprime a e := by
            have h' := hne
            rw [hna, sq] at h'
            exact h'.of_mul_left_right.of_mul_left_left
          have hM : (b * t) ^ 2 =
              d₁ * (d₁ ^ 2 * a ^ 4 + ci.a * d₁ * a ^ 2 * e ^ 2 + ci.b * e ^ 4) := by
            rw [hcia, hcib]
            linear_combination (-b ^ 2) * hgt + (-(d₁ * (n - c.e₃ * e ^ 2))) * hgb +
              (d₁ * (n + d₁ * a ^ 2 - (c.e₂ + c.e₃) * e ^ 2)) * hna
          have hd₁g : d₁ ∈ ci.good := ci.good_of_check hci hciT hd₁c he hd1z hae hM
          have hrow : (classesOf c.S₂).all (c.classOK d₁) = true :=
            List.all_eq_true.mp hrows d₁ hd₁g
          have hok : c.classOK d₁ d₂ = true := List.all_eq_true.mp hrow d₂ hd₂m
          exact c.good_of_classOK hT hok he ha hb ht hna hgb hgt hne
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
  -- counting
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

#print axioms LeanRank.RankZeroGen.qrN_of
#print axioms LeanRank.RankZeroGen.not_dvd_two
#print axioms LeanRank.RankZeroGen.not_dvd_of_cop
#print axioms LeanRank.RankZeroGen.eulN_sound
#print axioms LeanRank.RankZeroGen.XTest.excl_eq_false
#print axioms LeanRank.RankZeroGen.XCert.good_of_check
#print axioms LeanRank.RankZeroGen.qr_d1d2_of
#print axioms LeanRank.RankZeroGen.ndPass_of_sol
#print axioms LeanRank.RankZeroGen.nd0Pass_of_sol
#print axioms LeanRank.RankZeroGen.nd3Pass_of_sol
#print axioms LeanRank.RankZeroGen.RTest.excl_eq_false
#print axioms LeanRank.RankZeroGen.RCert.good_of_classOK
#print axioms LeanRank.RankZeroGen.finrank_eq_zero_of_rows₂
