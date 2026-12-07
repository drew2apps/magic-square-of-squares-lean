-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Leaf

/-!
# 4-descent, part 2: local tests on systems of conditions, with soundness

Written by an AI model (LR78); not read by a person.

A *condition* `C = (D, z₁, z₂)` (`z₁, z₂` integer binary quadratic forms) holds at `(r, s)` when
`z₁(r, s) + z₂(r, s)√D` is a square in `ℤ[√D]` (`SqD`).  A *test* (`Spec`) refutes a list of conditions at
every pair of coprime integers:
* `tab p M` (`tabTest`): all residues `(r, s)` modulo `M` (`p ∣ M`) not both divisible by `p`, against verified
  square masks of `ℤ[√D]/M` (`maskOK`);
* `tree p fuel` (`treeTop`, odd `p`): the residue discs of `ℙ¹(ℤ_p)`, refined `fuel` times, each closed by a
  leaf of one condition: `splKill` (an embedding `√D ↦ ±ρ`, `ρ² ≡ D` modulo `p^N`), `nrmKill` (`p ∤ D`: the
  valuation of `z` or its norm), `ramKill` (`p ∥ D`).
`Spec.run_sound`: a passing test leaves no coprime `(r, s)` where all the conditions hold.
-/

open LeanRank.GaussDescent (qrI)

namespace LeanRank.QF78

/-- An integer binary quadratic form `a r² + b r s + c s²`. -/
structure BQF where
  a : ℤ
  b : ℤ
  c : ℤ

namespace BQF

def ev (F : BQF) (r s : ℤ) : ℤ := F.a * (r * r) + F.b * (r * s) + F.c * (s * s)

def swap (F : BQF) : BQF := ⟨F.c, F.b, F.a⟩

theorem ev_swap (F : BQF) (r s : ℤ) : F.swap.ev s r = F.ev r s := by
  simp only [ev, swap]; ring

/-- `F(x₀ s + q t, s) = e0 s² + e1 s t + e2 t²`. -/
def e0 (F : BQF) (x₀ : ℤ) : ℤ := F.a * (x₀ * x₀) + F.b * x₀ + F.c
def e1 (F : BQF) (x₀ q : ℤ) : ℤ := q * (2 * F.a * x₀ + F.b)
def e2 (F : BQF) (q : ℤ) : ℤ := q * q * F.a

theorem ev_disc (F : BQF) (x₀ q s t : ℤ) :
    F.ev (x₀ * s + q * t) s = F.e0 x₀ * (s * s) + F.e1 x₀ q * (s * t) + F.e2 q * (t * t) := by
  simp only [ev, e0, e1, e2]; ring

end BQF

/-- A condition: `z₁ + z₂√D` is a square in `ℤ[√D]`. -/
structure Cond where
  D : ℤ
  z₁ : BQF
  z₂ : BQF

def Cond.Holds (C : Cond) (r s : ℤ) : Prop := SqD C.D (C.z₁.ev r s) (C.z₂.ev r s)

def Cond.swap (C : Cond) : Cond := ⟨C.D, C.z₁.swap, C.z₂.swap⟩

theorem Cond.holds_swap (C : Cond) (r s : ℤ) : C.swap.Holds s r ↔ C.Holds r s := by
  simp only [Cond.Holds, Cond.swap, BQF.ev_swap]

/-! ### Kernel arithmetic -/

/-- The `p`-adic valuation of `x`, capped by `fuel` (`fuel` for `x = 0`); only used through explicit checks. -/
def vp (p : ℕ) : ℕ → ℤ → ℕ
  | 0, _ => 0
  | f + 1, x => if x % (p : ℤ) == 0 then vp p f (x / p) + 1 else 0

/-- `p^v ∣ x` and `p ∤ x / p^v`. -/
def isVal (p v : ℕ) (x : ℤ) : Bool := x % (p : ℤ) ^ v == 0 && (x / (p : ℤ) ^ v) % p != 0

theorem isVal_spec {p v : ℕ} {x : ℤ} (h : isVal p v x = true) :
    x = (p : ℤ) ^ v * (x / (p : ℤ) ^ v) ∧ ¬ (p : ℤ) ∣ x / (p : ℤ) ^ v := by
  simp only [isVal, Bool.and_eq_true, beq_iff_eq, bne_iff_ne, ne_eq] at h
  refine ⟨(Int.mul_ediv_cancel' (Int.dvd_of_emod_eq_zero h.1)).symm, fun hd => h.2 ?_⟩
  exact Int.emod_eq_zero_of_dvd hd

theorem dvd_of_emod {M x : ℤ} (h : (x % M == 0) = true) : M ∣ x := by
  simp only [beq_iff_eq] at h; exact Int.dvd_of_emod_eq_zero h

/-! ### The context: verified primes, square roots and square masks -/

def keyM (M : ℕ) (x y : ℤ) : ℕ := ((M : ℤ) * (x % M) + y % M).toNat

/-- Every square of `ℤ[√D]/M` has its bit in `mask`. -/
def maskOK (D : ℤ) (M mask : ℕ) : Bool :=
  (List.range M).all fun x => (List.range M).all fun y =>
    mask.testBit (keyM M ((x : ℤ) * x + D * ((y : ℤ) * y)) (2 * ((x : ℤ) * y)))

structure Ctx where
  N : ℕ
  primes : List ℕ
  rhos : List (ℤ × ℕ × ℤ)
  masks : List (ℤ × ℕ × ℕ)

def Ctx.Valid (c : Ctx) : Prop :=
  (∀ p ∈ c.primes, p.Prime) ∧ (∀ t ∈ c.rhos, ((t.2.1 : ℤ)) ^ c.N ∣ t.2.2 * t.2.2 - t.1) ∧
    (∀ t ∈ c.masks, maskOK t.1 t.2.1 t.2.2 = true)

def rhoOf (D : ℤ) (p : ℕ) : List (ℤ × ℕ × ℤ) → Option ℤ
  | [] => none
  | t :: l => if t.1 == D && t.2.1 == p then some t.2.2 else rhoOf D p l

theorem rhoOf_mem {D : ℤ} {p : ℕ} {ρ : ℤ} : ∀ {l : List (ℤ × ℕ × ℤ)}, rhoOf D p l = some ρ → (D, p, ρ) ∈ l
  | [], h => by simp [rhoOf] at h
  | t :: l, h => by
    simp only [rhoOf] at h
    split at h
    · rename_i ht
      simp only [Bool.and_eq_true, beq_iff_eq] at ht
      simp only [Option.some.injEq] at h
      obtain ⟨a, b, c⟩ := t
      simp only at ht h
      rw [ht.1, ht.2, h]; exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (rhoOf_mem h)

def maskOf (D : ℤ) (M : ℕ) : List (ℤ × ℕ × ℕ) → Option ℕ
  | [] => none
  | t :: l => if t.1 == D && t.2.1 == M then some t.2.2 else maskOf D M l

theorem maskOf_mem {D : ℤ} {M mask : ℕ} : ∀ {l : List (ℤ × ℕ × ℕ)}, maskOf D M l = some mask →
    (D, M, mask) ∈ l
  | [], h => by simp [maskOf] at h
  | t :: l, h => by
    simp only [maskOf] at h
    split at h
    · rename_i ht
      simp only [Bool.and_eq_true, beq_iff_eq] at ht
      simp only [Option.some.injEq] at h
      obtain ⟨a, b, c⟩ := t
      simp only at ht h
      rw [ht.1, ht.2, h]; exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (maskOf_mem h)

/-! ### Leaves -/

section Leaves

variable {p : ℕ}

/-- A leaf of an embedding form `E` (coefficients modulo `p^N`) on the disc `r = x₀ s + q t`. -/
def splKill (p N : ℕ) (E : BQF) (x₀ q : ℤ) : Bool :=
  let e := E.e0 x₀
  let v := vp p N e
  decide (v < N) && isVal p v e && E.e1 x₀ q % (p : ℤ) ^ (v + 1) == 0 && E.e2 q % (p : ℤ) ^ (v + 1) == 0 &&
    (v % 2 == 1 || !qrI p (e / (p : ℤ) ^ v))

theorem splKill_sound (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {N : ℕ} {E : BQF}
    {x₀ q s t : ℤ} (hs : ¬ (p : ℤ) ∣ s) (hE : ∃ x : ℤ, (p : ℤ) ^ N ∣ E.ev (x₀ * s + q * t) s - x ^ 2)
    (hk : splKill p N E x₀ q = true) : False := by
  obtain ⟨x, hx⟩ := hE
  simp only [splKill, Bool.and_eq_true, decide_eq_true_eq, Bool.or_eq_true, beq_iff_eq,
    Bool.not_eq_true'] at hk
  obtain ⟨⟨⟨⟨hv, hval⟩, h1⟩, h2⟩, hc⟩ := hk
  set v := vp p N (E.e0 x₀)
  obtain ⟨he, hu⟩ := isVal_spec hval
  obtain ⟨c₁, hc₁⟩ := Int.dvd_of_emod_eq_zero h1
  obtain ⟨c₂, hc₂⟩ := Int.dvd_of_emod_eq_zero h2
  refine leaf_core hp hp2 hp64 hv hx (u := E.e0 x₀ / (p : ℤ) ^ v) (s := s) ?_ hu hs ?_
  · refine ⟨c₁ * (s * t) + c₂ * (t * t), ?_⟩
    rw [BQF.ev_disc, hc₁, hc₂]
    have : E.e0 x₀ * (s * s) = (p : ℤ) ^ v * (E.e0 x₀ / (p : ℤ) ^ v) * s ^ 2 := by
      rw [← he]; ring
    linear_combination this
  · exact hc

/-- A leaf for `p ∤ D` from the valuation of `(z₁, z₂)` (odd: `pow_dvd_both`) or of the norm (even). -/
def nrmKill (p : ℕ) (fuel : ℕ) (C : Cond) (x₀ q : ℤ) : Bool :=
  let a0 := C.z₁.e0 x₀
  let b0 := C.z₂.e0 x₀
  let v := min (vp p fuel a0) (vp p fuel b0)
  let a := a0 / (p : ℤ) ^ v
  let b := b0 / (p : ℤ) ^ v
  let P := (p : ℤ) ^ (v + 1)
  C.D % p != 0 && a0 % (p : ℤ) ^ v == 0 && b0 % (p : ℤ) ^ v == 0 && (a % p != 0 || b % p != 0) &&
    C.z₁.e1 x₀ q % P == 0 && C.z₁.e2 q % P == 0 && C.z₂.e1 x₀ q % P == 0 && C.z₂.e2 q % P == 0 &&
    (v % 2 == 1 || ((a * a - C.D * (b * b)) % p != 0 && !qrI p (a * a - C.D * (b * b))))

theorem nrmKill_sound (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {fuel : ℕ} {C : Cond}
    {x₀ q s t : ℤ} (hs : ¬ (p : ℤ) ∣ s) (hC : C.Holds (x₀ * s + q * t) s)
    (hk : nrmKill p fuel C x₀ q = true) : False := by
  have hP := prime_int hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  simp only [nrmKill, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne, ne_eq,
    Bool.not_eq_true'] at hk
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨hD, ha0⟩, hb0⟩, hab⟩, h11⟩, h12⟩, h21⟩, h22⟩, hc⟩ := hk
  set v := min (vp p fuel (C.z₁.e0 x₀)) (vp p fuel (C.z₂.e0 x₀))
  set a := C.z₁.e0 x₀ / (p : ℤ) ^ v
  set b := C.z₂.e0 x₀ / (p : ℤ) ^ v
  have hpD : ¬ (p : ℤ) ∣ C.D := fun h => hD (Int.emod_eq_zero_of_dvd h)
  have ea : C.z₁.e0 x₀ = (p : ℤ) ^ v * a := (Int.mul_ediv_cancel' (Int.dvd_of_emod_eq_zero ha0)).symm
  have eb : C.z₂.e0 x₀ = (p : ℤ) ^ v * b := (Int.mul_ediv_cancel' (Int.dvd_of_emod_eq_zero hb0)).symm
  obtain ⟨c₁₁, hc₁₁⟩ := Int.dvd_of_emod_eq_zero h11
  obtain ⟨c₁₂, hc₁₂⟩ := Int.dvd_of_emod_eq_zero h12
  obtain ⟨c₂₁, hc₂₁⟩ := Int.dvd_of_emod_eq_zero h21
  obtain ⟨c₂₂, hc₂₂⟩ := Int.dvd_of_emod_eq_zero h22
  obtain ⟨b₁, b₂, hz₁, hz₂⟩ := hC
  rw [BQF.ev_disc] at hz₁ hz₂
  obtain ⟨R₁, hR₁⟩ : ∃ R : ℤ, R = c₁₁ * (s * t) + c₁₂ * (t * t) := ⟨_, rfl⟩
  obtain ⟨R₂, hR₂⟩ : ∃ R : ℤ, R = c₂₁ * (s * t) + c₂₂ * (t * t) := ⟨_, rfl⟩
  have Z₁ : b₁ * b₁ + C.D * (b₂ * b₂) = (p : ℤ) ^ v * a * s ^ 2 + (p : ℤ) ^ (v + 1) * R₁ := by
    rw [← hz₁, ea, hc₁₁, hc₁₂, hR₁]; ring
  have Z₂ : 2 * (b₁ * b₂) = (p : ℤ) ^ v * b * s ^ 2 + (p : ℤ) ^ (v + 1) * R₂ := by
    rw [← hz₂, eb, hc₂₁, hc₂₂, hR₂]; ring
  rcases hc with hodd | ⟨hu, hq⟩
  · -- odd valuation
    obtain ⟨w, hw⟩ : ∃ w, v = 2 * w + 1 := ⟨v / 2, by omega⟩
    have d1 : (p : ℤ) ^ (2 * w + 1) ∣ b₁ * b₁ + C.D * (b₂ * b₂) := by
      rw [Z₁, ← hw]; exact ⟨a * s ^ 2 + p * R₁, by ring⟩
    have d2 : (p : ℤ) ^ (2 * w + 1) ∣ 2 * (b₁ * b₂) := by
      rw [Z₂, ← hw]; exact ⟨b * s ^ 2 + p * R₂, by ring⟩
    obtain ⟨⟨f₁, hf₁⟩, ⟨f₂, hf₂⟩⟩ := pow_dvd_both hp hp2 hpD w b₁ b₂ d1 d2
    have hs2 : ¬ (p : ℤ) ∣ s ^ 2 := fun h => hs (hP.dvd_of_dvd_pow h)
    -- p^(v+1) divides both components, so p ∣ a and p ∣ b
    have ka : (p : ℤ) ^ v * p ∣ (p : ℤ) ^ v * (a * s ^ 2) := by
      refine ⟨f₁ * f₁ + C.D * (f₂ * f₂) - R₁, ?_⟩
      have := Z₁; rw [hf₁, hf₂, hw] at this; rw [hw]
      linear_combination -this
    have kb : (p : ℤ) ^ v * p ∣ (p : ℤ) ^ v * (b * s ^ 2) := by
      refine ⟨2 * (f₁ * f₂) - R₂, ?_⟩
      have := Z₂; rw [hf₁, hf₂, hw] at this; rw [hw]
      linear_combination -this
    have ka' := (mul_dvd_mul_iff_left (pow_ne_zero v hp0)).mp ka
    have kb' := (mul_dvd_mul_iff_left (pow_ne_zero v hp0)).mp kb
    have pa : (p : ℤ) ∣ a := (hP.dvd_or_dvd ka').resolve_right hs2
    have pb : (p : ℤ) ∣ b := (hP.dvd_or_dvd kb').resolve_right hs2
    rcases hab with h | h
    · exact h (Int.emod_eq_zero_of_dvd pa)
    · exact h (Int.emod_eq_zero_of_dvd pb)
  · -- even valuation: the norm
    obtain ⟨x, hx⟩ := sq_norm ⟨b₁, b₂, rfl, rfl⟩ (D := C.D)
    have hu' : ¬ (p : ℤ) ∣ a * a - C.D * (b * b) := fun h => hu (Int.emod_eq_zero_of_dvd h)
    refine leaf_core hp hp2 hp64 (v := 2 * v) (N := 2 * v + 1) (by omega)
      (X := (b₁ * b₁ + C.D * (b₂ * b₂)) * (b₁ * b₁ + C.D * (b₂ * b₂)) - C.D * ((2 * (b₁ * b₂)) * (2 * (b₁ * b₂))))
      (x := x) (u := a * a - C.D * (b * b)) (s := s ^ 2) ?_ ?_ hu'
      (fun h => hs (hP.dvd_of_dvd_pow h)) (Or.inr hq)
    · rw [hx]; simp
    · rw [Z₁, Z₂]
      exact ⟨R₁ * (2 * a * s ^ 2 + p * R₁) - C.D * (R₂ * (2 * b * s ^ 2 + p * R₂)), by ring⟩

/-- A leaf for `p ∥ D` (`D' = D / p`): odd `π`-valuation (the norm) or even (`ram_even`). -/
def ramKill (p : ℕ) (fuel : ℕ) (C : Cond) (x₀ q : ℤ) : Bool :=
  let D' := C.D / p
  let a0 := C.z₁.e0 x₀
  let b0 := C.z₂.e0 x₀
  let w := vp p fuel a0
  let j := vp p fuel b0
  let Pw := (p : ℤ) ^ (w + 1)
  let Pj := (p : ℤ) ^ (j + 1)
  C.D % p == 0 && D' % p != 0 &&
    ((isVal p w a0 && C.z₁.e1 x₀ q % Pw == 0 && C.z₁.e2 q % Pw == 0 &&
        !qrI p (a0 / (p : ℤ) ^ w * D' ^ (w % 2))) ||
      (isVal p j b0 && a0 % Pj == 0 && C.z₁.e1 x₀ q % Pj == 0 && C.z₁.e2 q % Pj == 0 &&
        C.z₂.e1 x₀ q % Pj == 0 && C.z₂.e2 q % Pj == 0))

theorem ramKill_sound (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64) {fuel : ℕ} {C : Cond}
    {x₀ q s t : ℤ} (hs : ¬ (p : ℤ) ∣ s) (hC : C.Holds (x₀ * s + q * t) s)
    (hk : ramKill p fuel C x₀ q = true) : False := by
  have hP := prime_int hp
  have hp0 : (p : ℤ) ≠ 0 := hP.ne_zero
  simp only [ramKill, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne, ne_eq,
    Bool.not_eq_true'] at hk
  obtain ⟨⟨hpD, hD'⟩, hk⟩ := hk
  set D' := C.D / p
  have eD : C.D = p * D' := (Int.mul_ediv_cancel' (Int.dvd_of_emod_eq_zero hpD)).symm
  have hD'' : ¬ (p : ℤ) ∣ D' := fun h => hD' (Int.emod_eq_zero_of_dvd h)
  obtain ⟨b₁, b₂, hz₁, hz₂⟩ := hC
  rw [BQF.ev_disc] at hz₁ hz₂
  rcases hk with ⟨⟨⟨hval, h1⟩, h2⟩, hq⟩ | ⟨⟨⟨⟨⟨hval, h0⟩, h1⟩, h2⟩, h3⟩, h4⟩
  · set w := vp p fuel (C.z₁.e0 x₀)
    obtain ⟨ea, ha⟩ := isVal_spec hval
    obtain ⟨c₁, hc₁⟩ := Int.dvd_of_emod_eq_zero h1
    obtain ⟨c₂, hc₂⟩ := Int.dvd_of_emod_eq_zero h2
    have := ram_even hp hp2 hp64 eD hD'' _ s ha hs w b₁ b₂ ⟨c₁ * (s * t) + c₂ * (t * t), by
      rw [← hz₁, hc₁, hc₂]
      linear_combination (s * s) * ea⟩
    rw [hq] at this
    exact Bool.false_ne_true this
  · set j := vp p fuel (C.z₂.e0 x₀)
    obtain ⟨eb, hb⟩ := isVal_spec hval
    set b := C.z₂.e0 x₀ / (p : ℤ) ^ j
    obtain ⟨c₀, hc₀⟩ := Int.dvd_of_emod_eq_zero h0
    obtain ⟨c₁, hc₁⟩ := Int.dvd_of_emod_eq_zero h1
    obtain ⟨c₂, hc₂⟩ := Int.dvd_of_emod_eq_zero h2
    obtain ⟨d₁, hd₁⟩ := Int.dvd_of_emod_eq_zero h3
    obtain ⟨d₂, hd₂⟩ := Int.dvd_of_emod_eq_zero h4
    obtain ⟨x, hx⟩ := sq_norm ⟨b₁, b₂, rfl, rfl⟩ (D := C.D)
    obtain ⟨R₁, hR₁⟩ : ∃ R : ℤ, R = c₀ * (s * s) + c₁ * (s * t) + c₂ * (t * t) := ⟨_, rfl⟩
    obtain ⟨R₂, hR₂⟩ : ∃ R : ℤ, R = d₁ * (s * t) + d₂ * (t * t) := ⟨_, rfl⟩
    have Z₁ : b₁ * b₁ + C.D * (b₂ * b₂) = (p : ℤ) ^ (j + 1) * R₁ := by
      rw [← hz₁, hc₀, hc₁, hc₂, hR₁]; ring
    have Z₂ : 2 * (b₁ * b₂) = (p : ℤ) ^ j * b * s ^ 2 + (p : ℤ) ^ (j + 1) * R₂ := by
      rw [← hz₂, eb, hd₁, hd₂, hR₂]; ring
    have hu : ¬ (p : ℤ) ∣ -(D' * (b * b)) := by
      intro h
      rcases hP.dvd_or_dvd (dvd_neg.mp h) with h | h
      · exact hD'' h
      · exact hb ((hP.dvd_or_dvd h).elim id id)
    refine leaf_core hp hp2 hp64 (v := 2 * j + 1) (N := 2 * j + 2) (by omega)
      (X := (b₁ * b₁ + C.D * (b₂ * b₂)) * (b₁ * b₁ + C.D * (b₂ * b₂)) - C.D * ((2 * (b₁ * b₂)) * (2 * (b₁ * b₂))))
      (x := x) (u := -(D' * (b * b))) (s := s ^ 2) ?_ ?_ hu
      (fun h => hs (hP.dvd_of_dvd_pow h)) (Or.inl (by omega))
    · rw [hx]; simp
    · rw [Z₁, Z₂, eD]
      exact ⟨R₁ * R₁ - D' * (2 * b * s ^ 2 * R₂ + p * R₂ * R₂), by ring⟩

end Leaves

/-! ### Embeddings, the condition leaf, the disc tree -/

/-- The embedding form `z₁ + ρ z₂` with coefficients reduced modulo `p^N`. -/
def emb (C : Cond) (ρ : ℤ) (P : ℤ) : BQF :=
  ⟨(C.z₁.a + ρ * C.z₂.a) % P, (C.z₁.b + ρ * C.z₂.b) % P, (C.z₁.c + ρ * C.z₂.c) % P⟩

theorem emb_ev (C : Cond) (ρ P r s : ℤ) : P ∣ (emb C ρ P).ev r s - (C.z₁.ev r s + ρ * C.z₂.ev r s) := by
  refine ⟨-((C.z₁.a + ρ * C.z₂.a) / P) * (r * r) - ((C.z₁.b + ρ * C.z₂.b) / P) * (r * s) -
    ((C.z₁.c + ρ * C.z₂.c) / P) * (s * s), ?_⟩
  simp only [emb, BQF.ev, Int.emod_def]; ring

def condKill (ctx : Ctx) (p : ℕ) (C : Cond) (x₀ q : ℤ) : Bool :=
  ramKill p (2 * ctx.N) C x₀ q || nrmKill p ctx.N C x₀ q ||
    match rhoOf C.D p ctx.rhos with
    | some ρ => splKill p ctx.N (emb C ρ ((p : ℤ) ^ ctx.N)) x₀ q ||
        splKill p ctx.N (emb C (-ρ) ((p : ℤ) ^ ctx.N)) x₀ q
    | none => false

theorem condKill_sound {ctx : Ctx} (hctx : ctx.Valid) {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {C : Cond} {x₀ q s t : ℤ} (hs : ¬ (p : ℤ) ∣ s)
    (hC : C.Holds (x₀ * s + q * t) s) (hk : condKill ctx p C x₀ q = true) : False := by
  simp only [condKill, Bool.or_eq_true] at hk
  rcases hk with (h | h) | h
  · exact ramKill_sound hp hp2 hp64 hs hC h
  · exact nrmKill_sound hp hp2 hp64 hs hC h
  · split at h
    · rename_i ρ hρ
      have hmem := rhoOf_mem hρ
      have hρN : (p : ℤ) ^ ctx.N ∣ ρ * ρ - C.D := hctx.2.1 _ hmem
      have key : ∀ σ : ℤ, (p : ℤ) ^ ctx.N ∣ σ * σ - C.D →
          ∃ x : ℤ, (p : ℤ) ^ ctx.N ∣ (emb C σ ((p : ℤ) ^ ctx.N)).ev (x₀ * s + q * t) s - x ^ 2 := by
        intro σ hσ
        obtain ⟨x, hx⟩ := sq_split hσ hC
        exact ⟨x, by
          have := dvd_add (emb_ev C σ ((p : ℤ) ^ ctx.N) (x₀ * s + q * t) s) hx
          convert this using 1; ring⟩
      simp only [Bool.or_eq_true] at h
      rcases h with h | h
      · exact splKill_sound hp hp2 hp64 hs (key ρ hρN) h
      · exact splKill_sound hp hp2 hp64 hs (key (-ρ) (by convert hρN using 1; ring)) h
    · exact Bool.false_ne_true h

def killAt (ctx : Ctx) (p : ℕ) (cs : List Cond) (x₀ q : ℤ) : Bool :=
  cs.any fun C => condKill ctx p C x₀ q

/-- The disc tree below the disc `r ≡ x₀ s` modulo `p^k` (`p ∤ s`). -/
def treeA (ctx : Ctx) (p : ℕ) (cs : List Cond) : ℕ → ℤ → ℕ → Bool
  | 0, x₀, k => killAt ctx p cs x₀ ((p : ℤ) ^ k)
  | f + 1, x₀, k => killAt ctx p cs x₀ ((p : ℤ) ^ k) ||
      (List.range p).all fun t => treeA ctx p cs f (x₀ + (p : ℤ) ^ k * t) (k + 1)

theorem inv_mod {p : ℕ} (hp : p.Prime) {s : ℤ} (hs : ¬ (p : ℤ) ∣ s) : ∃ u v : ℤ, u * p + v * s = 1 := by
  have h : IsCoprime (p : ℤ) s := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    have : Nat.Coprime p s.natAbs := (Nat.Prime.coprime_iff_not_dvd hp).mpr
      (fun h => hs (Int.natCast_dvd.mpr h))
    simpa [Int.gcd] using this
  exact h

/-- Every `(r, s)` with `p ∤ s` in the disc `r ≡ x₀ s (p^k)` is in one of the `p` subdiscs. -/
theorem sub_disc {p : ℕ} (hp : p.Prime) {s r x₀ : ℤ} {k : ℕ} (hs : ¬ (p : ℤ) ∣ s)
    (h : (p : ℤ) ^ k ∣ r - x₀ * s) :
    ∃ t : ℕ, t < p ∧ (p : ℤ) ^ (k + 1) ∣ r - (x₀ + (p : ℤ) ^ k * t) * s := by
  obtain ⟨u, v, huv⟩ := inv_mod hp hs
  obtain ⟨m, hm⟩ := h
  have hp0 : (0 : ℤ) < p := by exact_mod_cast hp.pos
  set t₀ := (m * v) % p
  have ht0 : 0 ≤ t₀ := Int.emod_nonneg _ hp0.ne'
  have ht1 : t₀ < p := Int.emod_lt_of_pos _ hp0
  have hcast := Int.toNat_of_nonneg ht0
  refine ⟨t₀.toNat, by omega, ?_⟩
  rw [Int.toNat_of_nonneg ht0]
  -- m − t₀ s ≡ m − m v s = m u p
  have e : m * v = p * (m * v / p) + t₀ := by have := Int.emod_add_mul_ediv (m * v) p; linarith
  refine ⟨m * u + (m * v / p) * s, ?_⟩
  have : r - (x₀ + (p : ℤ) ^ k * t₀) * s = (p : ℤ) ^ k * (m - t₀ * s) := by linear_combination hm
  rw [this]
  have e2 : m - t₀ * s = m * (u * p + v * s) - t₀ * s := by rw [huv]; ring
  rw [e2]
  linear_combination ((p : ℤ) ^ k * s) * e

theorem killAt_sound {ctx : Ctx} (hctx : ctx.Valid) {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {cs : List Cond} {x₀ r s : ℤ} {k : ℕ} (hs : ¬ (p : ℤ) ∣ s)
    (hd : (p : ℤ) ^ k ∣ r - x₀ * s) (hC : ∀ C ∈ cs, C.Holds r s)
    (hk : killAt ctx p cs x₀ ((p : ℤ) ^ k) = true) : False := by
  obtain ⟨t, ht⟩ := hd
  have hr : r = x₀ * s + (p : ℤ) ^ k * t := by linarith
  obtain ⟨C, hCm, hCk⟩ := List.any_eq_true.mp hk
  have := hC C hCm
  rw [hr] at this
  exact condKill_sound hctx hp hp2 hp64 hs this hCk

theorem treeA_sound {ctx : Ctx} (hctx : ctx.Valid) {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {cs : List Cond} :
    ∀ (f : ℕ) (x₀ : ℤ) (k : ℕ), treeA ctx p cs f x₀ k = true → ∀ r s : ℤ, ¬ (p : ℤ) ∣ s →
      (p : ℤ) ^ k ∣ r - x₀ * s → (∀ C ∈ cs, C.Holds r s) → False := by
  intro f
  induction f with
  | zero =>
    intro x₀ k h r s hs hd hC
    exact killAt_sound hctx hp hp2 hp64 hs hd hC h
  | succ f ih =>
    intro x₀ k h r s hs hd hC
    simp only [treeA, Bool.or_eq_true, List.all_eq_true, List.mem_range] at h
    rcases h with h | h
    · exact killAt_sound hctx hp hp2 hp64 hs hd hC h
    · obtain ⟨t, ht, ht'⟩ := sub_disc hp hs hd
      exact ih _ _ (h t ht) r s hs ht' hC

/-- All coprime `(r, s)`: the `p` discs `r ≡ x s` and the disc `s ≡ 0` (conditions swapped). -/
def treeTop (ctx : Ctx) (p fuel : ℕ) (cs : List Cond) : Bool :=
  (List.range p).all (fun x => treeA ctx p cs fuel x 1) && treeA ctx p (cs.map Cond.swap) fuel 0 1

theorem treeTop_sound {ctx : Ctx} (hctx : ctx.Valid) {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hp64 : (p - 1) / 2 < 2 ^ 64) {cs : List Cond} {fuel : ℕ} (h : treeTop ctx p fuel cs = true)
    {r s : ℤ} (hrs : IsCoprime r s) (hC : ∀ C ∈ cs, C.Holds r s) : False := by
  have hP := prime_int hp
  simp only [treeTop, Bool.and_eq_true, List.all_eq_true, List.mem_range] at h
  obtain ⟨hA, hB⟩ := h
  by_cases hs : (p : ℤ) ∣ s
  · have hr : ¬ (p : ℤ) ∣ r := fun hr => hP.not_isUnit (hrs.isUnit_of_dvd' hr hs)
    refine treeA_sound hctx hp hp2 hp64 fuel 0 1 hB s r hr (by simpa using hs) ?_
    intro C' hC'
    obtain ⟨C, hCm, rfl⟩ := List.mem_map.mp hC'
    exact (Cond.holds_swap C r s).mpr (hC C hCm)
  · obtain ⟨u, v, huv⟩ := inv_mod hp hs
    have hp0 : (0 : ℤ) < p := by exact_mod_cast hp.pos
    set x := (r * v) % p
    have hx0 : 0 ≤ x := Int.emod_nonneg _ hp0.ne'
    have hx1 : x < p := Int.emod_lt_of_pos _ hp0
    have hcast := Int.toNat_of_nonneg hx0
    refine treeA_sound hctx hp hp2 hp64 fuel x.toNat 1 (hA x.toNat (by omega)) r s hs ?_ hC
    rw [Int.toNat_of_nonneg hx0, pow_one]
    have e : r * v = p * (r * v / p) + x := by have := Int.emod_add_mul_ediv (r * v) p; linarith
    refine ⟨r * u + (r * v / p) * s, ?_⟩
    have e2 : r - x * s = r * (u * p + v * s) - x * s := by rw [huv]; ring
    rw [e2]
    linear_combination s * e

/-! ### The table test -/

def tabTest (ctx : Ctx) (p M : ℕ) (cs : List Cond) : Bool :=
  (List.range M).all fun r => (List.range M).all fun s =>
    (r % p == 0 && s % p == 0) || cs.any fun C =>
      match maskOf C.D M ctx.masks with
      | some mask => !mask.testBit (keyM M (C.z₁.ev r s) (C.z₂.ev r s))
      | none => false

theorem keyM_congr {M : ℕ} {x y x' y' : ℤ} (hx : x ≡ x' [ZMOD M]) (hy : y ≡ y' [ZMOD M]) :
    keyM M x y = keyM M x' y' := by
  unfold keyM
  rw [show x % (M : ℤ) = x' % M from hx, show y % (M : ℤ) = y' % M from hy]

theorem ev_congr (F : BQF) {M : ℤ} {r s r' s' : ℤ} (hr : r ≡ r' [ZMOD M]) (hs : s ≡ s' [ZMOD M]) :
    F.ev r s ≡ F.ev r' s' [ZMOD M] := by
  unfold BQF.ev
  exact ((((hr.mul hr).mul_left _).add ((hr.mul hs).mul_left _)).add ((hs.mul hs).mul_left _))

theorem mask_of_sq {D : ℤ} {M mask : ℕ} (hM : 0 < M) (hm : maskOK D M mask = true) {z₁ z₂ : ℤ}
    (h : SqD D z₁ z₂) : mask.testBit (keyM M z₁ z₂) = true := by
  obtain ⟨b₁, b₂, h1, h2⟩ := h
  have hM' : (0 : ℤ) < M := by exact_mod_cast hM
  set x := b₁ % M
  set y := b₂ % M
  have hx0 : 0 ≤ x := Int.emod_nonneg _ hM'.ne'
  have hy0 : 0 ≤ y := Int.emod_nonneg _ hM'.ne'
  have hx1 : x < M := Int.emod_lt_of_pos _ hM'
  have hy1 : y < M := Int.emod_lt_of_pos _ hM'
  have cx : b₁ ≡ x [ZMOD M] := (Int.mod_modEq _ _).symm
  have cy : b₂ ≡ y [ZMOD M] := (Int.mod_modEq _ _).symm
  simp only [maskOK, List.all_eq_true, List.mem_range] at hm
  have cx0 := Int.toNat_of_nonneg hx0
  have cy0 := Int.toNat_of_nonneg hy0
  have := hm x.toNat (by omega) y.toNat (by omega)
  rw [Int.toNat_of_nonneg hx0, Int.toNat_of_nonneg hy0] at this
  rw [h1, h2, keyM_congr (((cx.mul cx)).add ((cy.mul cy).mul_left D)) (((cx.mul cy)).mul_left 2)]
  exact this

theorem tabTest_sound {ctx : Ctx} (hctx : ctx.Valid) {p M : ℕ} (hp : p.Prime) (hM : 0 < M)
    (hpM : p ∣ M) {cs : List Cond} (h : tabTest ctx p M cs = true) {r s : ℤ} (hrs : IsCoprime r s)
    (hC : ∀ C ∈ cs, C.Holds r s) : False := by
  have hP := prime_int hp
  have hM' : (0 : ℤ) < M := by exact_mod_cast hM
  set r₀ := r % M
  set s₀ := s % M
  have hr0 : 0 ≤ r₀ := Int.emod_nonneg _ hM'.ne'
  have hs0 : 0 ≤ s₀ := Int.emod_nonneg _ hM'.ne'
  have hr1 : r₀ < M := Int.emod_lt_of_pos _ hM'
  have hs1 : s₀ < M := Int.emod_lt_of_pos _ hM'
  have cr : r ≡ r₀ [ZMOD M] := (Int.mod_modEq _ _).symm
  have cs' : s ≡ s₀ [ZMOD M] := (Int.mod_modEq _ _).symm
  simp only [tabTest, List.all_eq_true, List.mem_range] at h
  have cr0 := Int.toNat_of_nonneg hr0
  have cs0 := Int.toNat_of_nonneg hs0
  have h1 := h r₀.toNat (by omega) s₀.toNat (by omega)
  rw [Int.toNat_of_nonneg hr0, Int.toNat_of_nonneg hs0] at h1
  simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq, List.any_eq_true] at h1
  have hpMz : (p : ℤ) ∣ M := by exact_mod_cast hpM
  rcases h1 with ⟨h1, h2⟩ | ⟨C, hCm, hk⟩
  · -- the residue (r₀, s₀) is divisible by p: impossible
    have d1 : (p : ℤ) ∣ r := by
      have : (p : ℤ) ∣ (r₀.toNat : ℤ) := by exact_mod_cast Nat.dvd_of_mod_eq_zero h1
      rw [Int.toNat_of_nonneg hr0] at this
      have e : (p : ℤ) ∣ r₀ - r := Dvd.dvd.trans hpMz cr.dvd
      have := dvd_sub this e
      rwa [sub_sub_cancel] at this
    have d2 : (p : ℤ) ∣ s := by
      have : (p : ℤ) ∣ (s₀.toNat : ℤ) := by exact_mod_cast Nat.dvd_of_mod_eq_zero h2
      rw [Int.toNat_of_nonneg hs0] at this
      have e : (p : ℤ) ∣ s₀ - s := Dvd.dvd.trans hpMz cs'.dvd
      have := dvd_sub this e
      rwa [sub_sub_cancel] at this
    exact hP.not_isUnit (hrs.isUnit_of_dvd' d1 d2)
  · split at hk
    · rename_i mask hmask
      have hmOK := hctx.2.2 _ (maskOf_mem hmask)
      have hb := mask_of_sq hM hmOK (hC C hCm)
      rw [keyM_congr (ev_congr C.z₁ cr cs') (ev_congr C.z₂ cr cs')] at hb
      simp [hb] at hk
    · exact Bool.false_ne_true hk

/-! ### The projective table test -/

/-- The mask bit of a condition at the residue `(r, s)` is unset (no square there), for a known mask. -/
def maskKill (ctx : Ctx) (M : ℕ) (C : Cond) (r s : ℤ) : Bool :=
  match maskOf C.D M ctx.masks with
  | some mask => !mask.testBit (keyM M (C.z₁.ev r s) (C.z₂.ev r s))
  | none => false

/-- The residues `(r, 1)`, `r < M`, and `(1, s)`, `s < M`, `p ∣ s`: every primitive `(r, s)` modulo `M = p^j`
is a unit multiple of one of them. -/
def tabPTest (ctx : Ctx) (p M : ℕ) (cs : List Cond) : Bool :=
  (List.range M).all (fun r => cs.any fun C => maskKill ctx M C r 1) &&
    (List.range M).all (fun s => s % p != 0 || cs.any fun C => maskKill ctx M C 1 s)

theorem ev_smul (F : BQF) (a r s : ℤ) : F.ev (a * r) (a * s) = a ^ 2 * F.ev r s := by
  simp only [BQF.ev]; ring

/-- If `C` holds at `(r, s) ≡ a·(r₀, s₀)` modulo `M`, `a` a unit modulo `M`, the mask bit at `(r₀, s₀)` is set. -/
theorem mask_scaled {D : ℤ} {M mask : ℕ} (hM : 0 < M) (hm : maskOK D M mask = true) {z₁ z₂ : BQF}
    {r s r₀ s₀ a u : ℤ} (hr : r ≡ a * r₀ [ZMOD M]) (hs : s ≡ a * s₀ [ZMOD M]) (hu : u * a ≡ 1 [ZMOD M])
    (h : SqD D (z₁.ev r s) (z₂.ev r s)) : mask.testBit (keyM M (z₁.ev r₀ s₀) (z₂.ev r₀ s₀)) = true := by
  obtain ⟨b₁, b₂, h1, h2⟩ := h
  have k1 : z₁.ev r₀ s₀ ≡ (u * b₁) * (u * b₁) + D * ((u * b₂) * (u * b₂)) [ZMOD M] := by
    have e1 : z₁.ev r s ≡ a ^ 2 * z₁.ev r₀ s₀ [ZMOD M] := by rw [← ev_smul]; exact ev_congr z₁ hr hs
    have e2 : (u * b₁) * (u * b₁) + D * ((u * b₂) * (u * b₂)) = u ^ 2 * z₁.ev r s := by rw [h1]; ring
    rw [e2]
    have hu2 : (u * a) ^ 2 ≡ 1 [ZMOD M] := by simpa using hu.pow 2
    calc z₁.ev r₀ s₀ = 1 * z₁.ev r₀ s₀ := by ring
      _ ≡ (u * a) ^ 2 * z₁.ev r₀ s₀ [ZMOD M] := (hu2.symm.mul_right _)
      _ = u ^ 2 * (a ^ 2 * z₁.ev r₀ s₀) := by ring
      _ ≡ u ^ 2 * z₁.ev r s [ZMOD M] := (e1.symm.mul_left _)
  have k2 : z₂.ev r₀ s₀ ≡ 2 * ((u * b₁) * (u * b₂)) [ZMOD M] := by
    have e1 : z₂.ev r s ≡ a ^ 2 * z₂.ev r₀ s₀ [ZMOD M] := by rw [← ev_smul]; exact ev_congr z₂ hr hs
    have e2 : 2 * ((u * b₁) * (u * b₂)) = u ^ 2 * z₂.ev r s := by rw [h2]; ring
    rw [e2]
    have hu2 : (u * a) ^ 2 ≡ 1 [ZMOD M] := by simpa using hu.pow 2
    calc z₂.ev r₀ s₀ = 1 * z₂.ev r₀ s₀ := by ring
      _ ≡ (u * a) ^ 2 * z₂.ev r₀ s₀ [ZMOD M] := (hu2.symm.mul_right _)
      _ = u ^ 2 * (a ^ 2 * z₂.ev r₀ s₀) := by ring
      _ ≡ u ^ 2 * z₂.ev r s [ZMOD M] := (e1.symm.mul_left _)
  rw [keyM_congr k1 k2]
  exact mask_of_sq hM hm ⟨u * b₁, u * b₂, rfl, rfl⟩

theorem inv_mod_pow {p : ℕ} (hp : p.Prime) (j : ℕ) {s : ℤ} (hs : ¬ (p : ℤ) ∣ s) :
    ∃ u : ℤ, u * s ≡ 1 [ZMOD ((p ^ j : ℕ) : ℤ)] := by
  have h : IsCoprime (p : ℤ) s := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    have : Nat.Coprime p s.natAbs := (Nat.Prime.coprime_iff_not_dvd hp).mpr
      (fun h => hs (Int.natCast_dvd.mpr h))
    simpa [Int.gcd] using this
  obtain ⟨a, b, hab⟩ := (h.pow_left (m := j))
  refine ⟨b, ?_⟩
  apply Int.ModEq.symm
  apply Int.modEq_iff_dvd.mpr
  exact ⟨-a, by push_cast; linear_combination hab⟩

theorem tabPTest_sound {ctx : Ctx} (hctx : ctx.Valid) {p j : ℕ} (hp : p.Prime) (hj : 0 < j) {cs : List Cond}
    (h : tabPTest ctx p (p ^ j) cs = true) {r s : ℤ} (hrs : IsCoprime r s)
    (hC : ∀ C ∈ cs, C.Holds r s) : False := by
  have hP := prime_int hp
  have hM : 0 < p ^ j := pow_pos hp.pos j
  have hM' : (0 : ℤ) < ((p ^ j : ℕ) : ℤ) := by exact_mod_cast hM
  have hpM : (p : ℤ) ∣ ((p ^ j : ℕ) : ℤ) := by
    push_cast; exact dvd_pow_self _ (by omega)
  simp only [tabPTest, Bool.and_eq_true, List.all_eq_true, List.mem_range, Bool.or_eq_true,
    bne_iff_ne, ne_eq, List.any_eq_true] at h
  obtain ⟨hA, hB⟩ := h
  have kill : ∀ C ∈ cs, ∀ r₀ s₀ a u : ℤ, r ≡ a * r₀ [ZMOD ((p ^ j : ℕ) : ℤ)] →
      s ≡ a * s₀ [ZMOD ((p ^ j : ℕ) : ℤ)] → u * a ≡ 1 [ZMOD ((p ^ j : ℕ) : ℤ)] →
      maskKill ctx (p ^ j) C r₀ s₀ = true → False := by
    intro C hCm r₀ s₀ a u hr hs hu hk
    unfold maskKill at hk
    split at hk
    · rename_i mask hmask
      have hb := mask_scaled hM (hctx.2.2 _ (maskOf_mem hmask)) hr hs hu (hC C hCm)
      simp [hb] at hk
    · exact Bool.false_ne_true hk
  by_cases hs : (p : ℤ) ∣ s
  · have hr : ¬ (p : ℤ) ∣ r := fun hr => hP.not_isUnit (hrs.isUnit_of_dvd' hr hs)
    obtain ⟨u, hu⟩ := inv_mod_pow hp j hr
    obtain ⟨s₀, hs₀⟩ : ∃ s₀ : ℤ, s₀ = (s * u) % ((p ^ j : ℕ) : ℤ) := ⟨_, rfl⟩
    have h0 : 0 ≤ s₀ := by rw [hs₀]; exact Int.emod_nonneg _ hM'.ne'
    have h1 : s₀ < ((p ^ j : ℕ) : ℤ) := by rw [hs₀]; exact Int.emod_lt_of_pos _ hM'
    have hcast := Int.toNat_of_nonneg h0
    have hm : s₀ ≡ s * u [ZMOD ((p ^ j : ℕ) : ℤ)] := by rw [hs₀]; exact Int.mod_modEq _ _
    have hps0 : (p : ℤ) ∣ s₀ := by
      have e' : (p : ℤ) ∣ s * u - s₀ := hpM.trans hm.dvd
      have := dvd_sub (Dvd.dvd.mul_right hs u) e'
      rwa [sub_sub_cancel] at this
    have hps : s₀.toNat % p = 0 := by
      have : (p : ℤ) ∣ (s₀.toNat : ℤ) := by rw [hcast]; exact hps0
      exact Nat.mod_eq_zero_of_dvd (Int.natCast_dvd_natCast.mp this)
    rcases hB s₀.toNat (by omega) with h' | ⟨C, hCm, hk⟩
    · exact h' hps
    · rw [hcast] at hk
      refine kill C hCm 1 s₀ r u (by rw [mul_one]) ?_ hu hk
      apply Int.ModEq.symm
      calc r * s₀ ≡ r * (s * u) [ZMOD ((p ^ j : ℕ) : ℤ)] := hm.mul_left _
        _ = s * (u * r) := by ring
        _ ≡ s * 1 [ZMOD ((p ^ j : ℕ) : ℤ)] := hu.mul_left _
        _ = s := mul_one s
  · obtain ⟨u, hu⟩ := inv_mod_pow hp j hs
    obtain ⟨r₀, hr₀⟩ : ∃ r₀ : ℤ, r₀ = (r * u) % ((p ^ j : ℕ) : ℤ) := ⟨_, rfl⟩
    have h0 : 0 ≤ r₀ := by rw [hr₀]; exact Int.emod_nonneg _ hM'.ne'
    have h1 : r₀ < ((p ^ j : ℕ) : ℤ) := by rw [hr₀]; exact Int.emod_lt_of_pos _ hM'
    have hcast := Int.toNat_of_nonneg h0
    have hm : r₀ ≡ r * u [ZMOD ((p ^ j : ℕ) : ℤ)] := by rw [hr₀]; exact Int.mod_modEq _ _
    obtain ⟨C, hCm, hk⟩ := hA r₀.toNat (by omega)
    rw [hcast] at hk
    refine kill C hCm r₀ 1 s u ?_ (by rw [mul_one]) hu hk
    apply Int.ModEq.symm
    calc s * r₀ ≡ s * (r * u) [ZMOD ((p ^ j : ℕ) : ℤ)] := hm.mul_left _
      _ = r * (u * s) := by ring
      _ ≡ r * 1 [ZMOD ((p ^ j : ℕ) : ℤ)] := hu.mul_left _
      _ = r := mul_one r

/-! ### Tests -/

inductive Spec where
  | none
  | tab (p M : ℕ)
  | tree (p fuel : ℕ)
  | tabP (p j : ℕ)

def Spec.run (ctx : Ctx) (cs : List Cond) : Spec → Bool
  | .none => false
  | .tab p M => decide (p ∈ ctx.primes) && decide (0 < M) && M % p == 0 && tabTest ctx p M cs
  | .tree p fuel => decide (p ∈ ctx.primes) && p != 2 && decide ((p - 1) / 2 < 2 ^ 64) &&
      treeTop ctx p fuel cs
  | .tabP p j => decide (p ∈ ctx.primes) && decide (0 < j) && tabPTest ctx p (p ^ j) cs

theorem Spec.run_sound {ctx : Ctx} (hctx : ctx.Valid) {cs : List Cond} {T : Spec}
    (h : T.run ctx cs = true) {r s : ℤ} (hrs : IsCoprime r s) (hC : ∀ C ∈ cs, C.Holds r s) : False := by
  cases T with
  | none => exact Bool.false_ne_true h
  | tab p M =>
    simp only [Spec.run, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at h
    obtain ⟨⟨⟨hp, hM⟩, hpM⟩, h⟩ := h
    exact tabTest_sound hctx (hctx.1 p hp) hM (Nat.dvd_of_mod_eq_zero hpM) h hrs hC
  | tree p fuel =>
    simp only [Spec.run, Bool.and_eq_true, decide_eq_true_eq, bne_iff_ne, ne_eq] at h
    obtain ⟨⟨⟨hp, hp2⟩, hp64⟩, h⟩ := h
    exact treeTop_sound hctx (hctx.1 p hp) hp2 hp64 h hrs hC
  | tabP p j =>
    simp only [Spec.run, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨hp, hj⟩, h⟩ := h
    exact tabPTest_sound hctx (hctx.1 p hp) hj h hrs hC

end LeanRank.QF78

#print axioms LeanRank.QF78.splKill_sound
#print axioms LeanRank.QF78.nrmKill_sound
#print axioms LeanRank.QF78.ramKill_sound
#print axioms LeanRank.QF78.treeTop_sound
#print axioms LeanRank.QF78.tabTest_sound
#print axioms LeanRank.QF78.tabPTest_sound
#print axioms LeanRank.QF78.Spec.run_sound
