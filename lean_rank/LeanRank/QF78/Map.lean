-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Tree
import LeanRank.RankZeroGenCurve

/-!
# 4-descent, part 3: from a point of the 2-covering to the conditions

Written by an AI model (LR78); not read by a person.

For the curve `y² = x(x − e₂)(x − e₃)` and a class `ξ = (d₁, d₂)`, a rational point with `x = d₁u²`,
`x − e₂ = d₂v²`, `x − e₃ = d₁d₂w²` lies on the conic `d₁u² − d₂v² − e₂ = 0`.  From one integer point
`P = (p₀, p₁, p₂)` of the conic (`p₂ ≠ 0`) the projection `R = p₂(U₀, V₀, L₀) − L₀ P` gives coprime integers
`(r, s)` with `u = pU(r, s) / pT(r, s)` (`F(R) = q(R)P − 2B(P, R)R`, identities `J1`, `J2`), unless `u = p₀/p₂`;
then `Y² = d₁d₂(d₁ pU(r, s)² − e₃ pT(r, s)²)` for an integer `Y` (`map_quartic`).

The class step over `ℤ[√D]` (`qf`, `res`, `dvd_res`, `prime_of_k_qf`, `qf_class`) is the one of the pilot
`LeanPilot/QFDescent.lean` of the tier-promotion study (untrusted, read and re-checked here): Hilbert 90 gives
`k·Q(r, s)·η̄ = β²` with `k` square-free and supported on the primes of `2·D·N(η)·Res(Q)`.
`field_step`: a point of the quartic satisfies the condition `qfCond D A B C η k` for some `k ∈ classesOf S`.
-/

open LeanRank.QuadDescent
open LeanRank.RankZeroGen (classesOf prods)
open LeanRank.RankZero (int_sq_of_rat_sq)

namespace LeanRank.QF78

section ClassStep

variable {D : ℤ}

/-- A binary quadratic form over `ℤ[√D]` evaluated at integers. -/
def qf (A B C : Zsqrtd D) (r s : ℤ) : Zsqrtd D :=
  A * ((r : Zsqrtd D) * r) + B * ((r : Zsqrtd D) * s) + C * ((s : Zsqrtd D) * s)

theorem qf_re (A B C : Zsqrtd D) (r s : ℤ) :
    (qf A B C r s).re = A.re * (r * r) + B.re * (r * s) + C.re * (s * s) := by
  simp [qf, Zsqrtd.re_add, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]

theorem qf_im (A B C : Zsqrtd D) (r s : ℤ) :
    (qf A B C r s).im = A.im * (r * r) + B.im * (r * s) + C.im * (s * s) := by
  simp [qf, Zsqrtd.im_add, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_intCast, Zsqrtd.im_intCast]

/-- The resultant of the two integer components `P₁ = a₁r² + b₁rs + c₁s²`, `P₂ = a₂r² + b₂rs + c₂s²`. -/
def res (A B C : Zsqrtd D) : ℤ :=
  (A.re * C.im - A.im * C.re) ^ 2 - (A.re * B.im - A.im * B.re) * (B.re * C.im - B.im * C.re)

/-- Sylvester: `Res·s³` and `Res·r³` are combinations of `P₁`, `P₂` with integer linear forms. -/
theorem res_s3 (a1 b1 c1 a2 b2 c2 r s : ℤ) :
    ((a1 * c2 - a2 * c1) ^ 2 - (a1 * b2 - a2 * b1) * (b1 * c2 - b2 * c1)) * s ^ 3 =
      ((a1 * a2 * b2 - a2 ^ 2 * b1) * r + (-a1 * a2 * c2 + a1 * b2 ^ 2 + a2 ^ 2 * c1 - a2 * b1 * b2) * s) *
          (a1 * (r * r) + b1 * (r * s) + c1 * (s * s)) +
        ((-a1 ^ 2 * b2 + a1 * a2 * b1) * r + (a1 ^ 2 * c2 - a1 * a2 * c1 - a1 * b1 * b2 + a2 * b1 ^ 2) * s) *
          (a2 * (r * r) + b2 * (r * s) + c2 * (s * s)) := by ring

theorem res_r3 (a1 b1 c1 a2 b2 c2 r s : ℤ) :
    ((a1 * c2 - a2 * c1) ^ 2 - (a1 * b2 - a2 * b1) * (b1 * c2 - b2 * c1)) * r ^ 3 =
      ((a1 * c2 ^ 2 - a2 * c1 * c2 - b1 * b2 * c2 + b2 ^ 2 * c1) * r + (-b1 * c2 ^ 2 + b2 * c1 * c2) * s) *
          (a1 * (r * r) + b1 * (r * s) + c1 * (s * s)) +
        ((-a1 * c1 * c2 + a2 * c1 ^ 2 + b1 ^ 2 * c2 - b1 * b2 * c1) * r + (b1 * c1 * c2 - b2 * c1 ^ 2) * s) *
          (a2 * (r * r) + b2 * (r * s) + c2 * (s * s)) := by ring

/-- A prime dividing both components of `Q(r, s)` (`r, s` coprime) divides the resultant. -/
theorem dvd_res {q : ℤ} (hq : Prime q) {A B C : Zsqrtd D} {r s : ℤ} (hrs : IsCoprime r s)
    (h1 : q ∣ (qf A B C r s).re) (h2 : q ∣ (qf A B C r s).im) : q ∣ res A B C := by
  rw [qf_re] at h1; rw [qf_im] at h2
  by_contra hn
  have hs : q ∣ s := by
    have : q ∣ res A B C * s ^ 3 := by
      unfold res; rw [res_s3]; exact dvd_add (Dvd.dvd.mul_left h1 _) (Dvd.dvd.mul_left h2 _)
    exact hq.dvd_of_dvd_pow ((hq.dvd_or_dvd this).resolve_left hn)
  have hr : q ∣ r := by
    have : q ∣ res A B C * r ^ 3 := by
      unfold res; rw [res_r3]; exact dvd_add (Dvd.dvd.mul_left h1 _) (Dvd.dvd.mul_left h2 _)
    exact hq.dvd_of_dvd_pow ((hq.dvd_or_dvd this).resolve_left hn)
  exact hq.not_isUnit (hrs.isUnit_of_dvd' hr hs)

/-- The prime factors of a square-free `k` with `k·Q(r, s)·η̄ = β²` divide `2·D·N(η)·Res`. -/
theorem prime_of_k_qf {A B C η β : Zsqrtd D} {r s k m : ℤ} (hrs : IsCoprime r s) (hη : η.norm = m)
    (h : (k : Zsqrtd D) * (qf A B C r s * star η) = β ^ 2)
    (hsq : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ k)) {q : ℕ} (hq : q.Prime) (hqk : (q : ℤ) ∣ k) :
    (q : ℤ) ∣ 2 * D * m * res A B C := by
  have hP : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
  by_contra hn
  have hq2 : q ≠ 2 := by
    rintro rfl; exact hn (Dvd.dvd.mul_right (Dvd.dvd.mul_right (Dvd.dvd.mul_right (by norm_num) _) _) _)
  have hqD : ¬ (q : ℤ) ∣ D := fun hh =>
    hn (Dvd.dvd.mul_right (Dvd.dvd.mul_right (Dvd.dvd.mul_left hh 2) _) _)
  have hqm : ¬ (q : ℤ) ∣ m := fun hh => hn (Dvd.dvd.mul_right (Dvd.dvd.mul_left hh _) _)
  have hqR : ¬ (q : ℤ) ∣ res A B C := fun hh => hn (Dvd.dvd.mul_left hh _)
  obtain ⟨h1, h2⟩ := dvd_z_of_dvd_k hq hq2 hqD (hsq q hq) hqk h
  obtain ⟨h3, h4⟩ := dvd_mul_norm hη h1 h2
  exact hqR (dvd_res hP hrs ((hP.dvd_or_dvd h3).resolve_right hqm) ((hP.dvd_or_dvd h4).resolve_right hqm))

/-- **The class step**: a primitive solution gives `k·Q(r, s)·η̄ = β²` with `k ∈ classesOf S`. -/
theorem qf_class (hD : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ D)) (hD0 : D ≠ 0)
    {A B C η : Zsqrtd D} {r s m t : ℤ} (hrs : IsCoprime r s) (hη : η.norm = m)
    (hN : (qf A B C r s).norm * m = t * t) (S : List ℕ) (hS : ∀ p ∈ S, p.Prime)
    (hcov : ∀ q : ℕ, q.Prime → (q : ℤ) ∣ 2 * D * m * res A B C → q ∈ S) :
    ∃ k ∈ classesOf S, ∃ β : Zsqrtd D, (k : Zsqrtd D) * (qf A B C r s * star η) = β ^ 2 := by
  set z := qf A B C r s * star η with hz
  by_cases hz0 : z = 0
  · refine ⟨1, ?_, 0, by rw [hz0]; ring⟩
    have h1 : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) ∣ 1) := fun q hq h =>
      hq.one_lt.ne' (Nat.dvd_one.mp (Int.natCast_dvd_natCast.mp (by exact_mod_cast h)))
    exact (mem_classesOf hS one_ne_zero (fun q hq h => h1 q hq (dvd_trans (dvd_mul_right _ _) h))
      (fun q hq h => absurd (Nat.dvd_one.mp (by simpa using h)) hq.one_lt.ne')).1
  have hzn : z.norm = t * t := by
    rw [hz, Zsqrtd.norm_mul, Zsqrtd.norm_conj, hη, hN]
  obtain ⟨k0, hk0, β0, h0⟩ := h90 hD0 hzn hz0
  obtain ⟨k, hk, -, hsq, β, hβ⟩ := reduce hD k0.natAbs k0 β0 le_rfl hk0 h0
  exact ⟨k, (mem_classesOf hS hk hsq (fun q hq hqk =>
    hcov q hq (prime_of_k_qf hrs hη hβ hsq hq (Int.natCast_dvd.mpr hqk)))).1, β, hβ⟩



/-- The condition `k · Q(r, s) · η̄ = β²` in integer forms. -/
def qfCond (D : ℤ) (A B C η : Zsqrtd D) (k : ℤ) : Cond :=
  ⟨D, ⟨k * (A.re * η.re - D * (A.im * η.im)), k * (B.re * η.re - D * (B.im * η.im)),
        k * (C.re * η.re - D * (C.im * η.im))⟩,
      ⟨k * (A.im * η.re - A.re * η.im), k * (B.im * η.re - B.re * η.im), k * (C.im * η.re - C.re * η.im)⟩⟩

theorem qfCond_holds {A B C η β : Zsqrtd D} {k r s : ℤ}
    (h : (k : Zsqrtd D) * (qf A B C r s * star η) = β ^ 2) : (qfCond D A B C η k).Holds r s := by
  have h1 := congrArg Zsqrtd.re h
  have h2 := congrArg Zsqrtd.im h
  simp only [qf, sq, Zsqrtd.re_mul, Zsqrtd.im_mul, Zsqrtd.re_add, Zsqrtd.im_add, Zsqrtd.re_intCast,
    Zsqrtd.im_intCast, Zsqrtd.re_star, Zsqrtd.im_star] at h1 h2
  refine ⟨β.re, β.im, ?_, ?_⟩
  · simp only [qfCond, BQF.ev]; linear_combination h1
  · simp only [qfCond, BQF.ev]; linear_combination h2

end ClassStep

/-! ### The field step -/

/-- The data of one quadratic field: `Q = A r² + B r s + C s²` over `ℤ[√D]`, `η`, the constants of the norm
identity `N(Q)·N(η)·c₁² = c₂²·G`, and the primes `S` of the classes `k`. -/
structure FieldData where
  D : ℤ
  A : ℤ × ℤ
  B : ℤ × ℤ
  C : ℤ × ℤ
  η : ℤ × ℤ
  c₁ : ℤ
  c₂ : ℤ
  S : List ℕ

namespace FieldData

def zA (F : FieldData) : Zsqrtd F.D := ⟨F.A.1, F.A.2⟩
def zB (F : FieldData) : Zsqrtd F.D := ⟨F.B.1, F.B.2⟩
def zC (F : FieldData) : Zsqrtd F.D := ⟨F.C.1, F.C.2⟩
def zη (F : FieldData) : Zsqrtd F.D := ⟨F.η.1, F.η.2⟩

/-- The condition of the class `k`. -/
def cond (F : FieldData) (k : ℤ) : Cond := qfCond F.D F.zA F.zB F.zC F.zη k

/-- `N(η)`. -/
def nη (F : FieldData) : ℤ := F.η.1 * F.η.1 - F.D * (F.η.2 * F.η.2)

/-- The hypotheses on one field, for the quartic `G`. -/
structure Valid (F : FieldData) (G : ℤ → ℤ → ℤ) : Prop where
  hD : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ F.D)
  hD0 : F.D ≠ 0
  hc₁ : F.c₁ ≠ 0
  hN : ∀ r s : ℤ, (qf F.zA F.zB F.zC r s).norm * F.nη * F.c₁ ^ 2 = F.c₂ ^ 2 * G r s
  hS : ∀ p ∈ F.S, p.Prime
  hcov : ∀ q : ℕ, q.Prime → (q : ℤ) ∣ 2 * F.D * F.nη * res F.zA F.zB F.zC → q ∈ F.S

/-- **The field step**: a primitive point of `Y² = G(r, s)` satisfies the condition of some class `k`. -/
theorem step {F : FieldData} {G : ℤ → ℤ → ℤ} (hF : F.Valid G) {r s Y : ℤ} (hrs : IsCoprime r s)
    (hY : Y ^ 2 = G r s) : ∃ k ∈ classesOf F.S, (F.cond k).Holds r s := by
  have hη : F.zη.norm = F.nη := by simp [zη, nη, Zsqrtd.norm_def]; ring
  obtain ⟨t, ht⟩ : ∃ t : ℤ, t ^ 2 = (qf F.zA F.zB F.zC r s).norm * F.nη := by
    apply int_sq_of_rat_sq (r := (F.c₂ * Y : ℚ) / F.c₁)
    have hc : (F.c₁ : ℚ) ≠ 0 := by exact_mod_cast hF.hc₁
    have := hF.hN r s
    rw [div_pow, div_eq_iff (pow_ne_zero 2 hc)]
    have e : ((qf F.zA F.zB F.zC r s).norm * F.nη * F.c₁ ^ 2 : ℤ) = F.c₂ ^ 2 * Y ^ 2 := by rw [this, hY]
    have e' : (((qf F.zA F.zB F.zC r s).norm * F.nη : ℤ) : ℚ) * (F.c₁ : ℚ) ^ 2 = ((F.c₂ : ℚ) * Y) ^ 2 := by
      have := congrArg (fun z : ℤ => (z : ℚ)) e
      push_cast at this ⊢
      linear_combination this
    linear_combination -e'
  obtain ⟨k, hk, β, hβ⟩ := qf_class hF.hD hF.hD0 hrs hη (t := t) (by rw [← sq, ht]) F.S hF.hS hF.hcov
  exact ⟨k, hk, qfCond_holds hβ⟩

end FieldData

/-! ### The conic and the quartic -/

/-- `pU(r, s)`: the `u`-coordinate of the parametrisation (times `pT(r, s)`). -/
def pU (d₁ d₂ p₀ p₁ : ℤ) : BQF := ⟨-(d₁ * p₀), 2 * d₂ * p₁, -(d₂ * p₀)⟩

/-- `pT(r, s)`: the denominator of the parametrisation. -/
def pT (d₁ d₂ p₂ : ℤ) : BQF := ⟨d₁ * p₂, 0, -(d₂ * p₂)⟩

/-- The quartic `G(r, s) = d₁d₂(d₁ pU² − e₃ pT²)`. -/
def quartic (d₁ d₂ e₃ p₀ p₁ p₂ : ℤ) (r s : ℤ) : ℤ :=
  d₁ * d₂ * (d₁ * (pU d₁ d₂ p₀ p₁).ev r s ^ 2 - e₃ * (pT d₁ d₂ p₂).ev r s ^ 2)

/-- `z` is not the square of an integer. -/
def NotSq (z : ℤ) : Prop := ∀ y : ℤ, y ^ 2 ≠ z

theorem notSq_of_neg {z : ℤ} (h : z < 0) : NotSq z := fun y hy => by nlinarith [sq_nonneg y]

theorem notSq_of_qr {z : ℤ} {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp64 : (p - 1) / 2 < 2 ^ 64)
    (hz : z % p ≠ 0) (hq : LeanRank.GaussDescent.qrI p z = false) : NotSq z := by
  intro y hy
  have hpy : ¬ (p : ℤ) ∣ y := by
    intro h; apply hz; rw [← hy]; exact Int.emod_eq_zero_of_dvd (dvd_pow h two_ne_zero)
  have := LeanRank.GaussDescent.qrI_of_dvd hp hp2 hp64 (z := z) (w := 1) (m := y) (by rw [hy]; simp) hpy
  rw [hq] at this; exact Bool.false_ne_true this

theorem notSq_rat {z : ℤ} (h : NotSq z) (q : ℚ) : q ^ 2 ≠ z := by
  intro hq
  obtain ⟨y, hy⟩ := int_sq_of_rat_sq hq
  exact h y hy

/-- **The map from the 2-covering to the quartic.** -/
theorem map_quartic {d₁ d₂ e₂ e₃ p₀ p₁ p₂ : ℤ} (hP : d₁ * p₀ ^ 2 - d₂ * p₁ ^ 2 - e₂ * p₂ ^ 2 = 0)
    (hp₂ : p₂ ≠ 0) (hd₁ : d₁ ≠ 0) (hns : NotSq (d₁ * d₂)) (hG0 : NotSq (d₁ * d₂ * (d₁ * p₀ ^ 2 - e₃ * p₂ ^ 2)))
    {x u v w : ℚ} (hu : x = d₁ * u ^ 2) (hv : x - e₂ = d₂ * v ^ 2) (hw : x - e₃ = d₁ * d₂ * w ^ 2) :
    ∃ r s Y : ℤ, IsCoprime r s ∧ Y ^ 2 = quartic d₁ d₂ e₃ p₀ p₁ p₂ r s := by
  -- common denominator
  obtain ⟨U₀, V₀, L₀, hL₀, hU₀, hV₀⟩ : ∃ U₀ V₀ L₀ : ℤ, L₀ ≠ 0 ∧ u = U₀ / L₀ ∧ v = V₀ / L₀ := by
    refine ⟨u.num * v.den, v.num * u.den, u.den * v.den, by positivity, ?_, ?_⟩
    · push_cast
      rw [mul_div_mul_right _ _ (by positivity : (v.den : ℚ) ≠ 0)]
      exact (Rat.num_div_den u).symm
    · push_cast
      rw [mul_comm (u.den : ℚ) (v.den : ℚ), mul_div_mul_right _ _ (by positivity : (u.den : ℚ) ≠ 0)]
      exact (Rat.num_div_den v).symm
  have hLq : (L₀ : ℚ) ≠ 0 := by exact_mod_cast hL₀
  have hU' : (U₀ : ℚ) = u * L₀ := by rw [hU₀, div_mul_cancel₀ _ hLq]
  have hV' : (V₀ : ℚ) = v * L₀ := by rw [hV₀, div_mul_cancel₀ _ hLq]
  -- the conic for (U₀, V₀, L₀)
  have c1 : d₁ * U₀ ^ 2 - d₂ * V₀ ^ 2 - e₂ * L₀ ^ 2 = 0 := by
    have h0 : (d₁ : ℚ) * u ^ 2 - d₂ * v ^ 2 - e₂ = 0 := by linear_combination hv - hu
    have : ((d₁ * U₀ ^ 2 - d₂ * V₀ ^ 2 - e₂ * L₀ ^ 2 : ℤ) : ℚ) = 0 := by
      push_cast; rw [hU', hV']; linear_combination (L₀ : ℚ) ^ 2 * h0
    exact_mod_cast this
  obtain ⟨X, hX⟩ : ∃ X : ℤ, X = p₂ * U₀ - p₀ * L₀ := ⟨_, rfl⟩
  obtain ⟨Y, hY⟩ : ∃ Y : ℤ, Y = p₂ * V₀ - p₁ * L₀ := ⟨_, rfl⟩
  obtain ⟨Bi, hBi⟩ : ∃ B : ℤ, B = d₁ * p₀ * U₀ - d₂ * p₁ * V₀ - e₂ * p₂ * L₀ := ⟨_, rfl⟩
  have J1 : (pT d₁ d₂ p₂).ev X Y = -2 * p₂ ^ 2 * Bi * L₀ := by
    simp only [pT, BQF.ev]; rw [hX, hY, hBi]
    linear_combination p₂ ^ 3 * c1 + L₀ ^ 2 * p₂ * hP
  have J2 : (pU d₁ d₂ p₀ p₁).ev X Y = -2 * p₂ ^ 2 * Bi * U₀ := by
    simp only [pU, BQF.ev]; rw [hX, hY, hBi]
    linear_combination p₀ * p₂ ^ 2 * c1 + (-L₀ ^ 2 * p₀ + 2 * L₀ * U₀ * p₂) * hP
  have hw' : (d₁ : ℚ) * d₂ * w ^ 2 = d₁ * u ^ 2 - e₃ := by linear_combination hu - hw
  by_cases hB : Bi = 0
  · exfalso
    have hT0 : d₁ * X ^ 2 - d₂ * Y ^ 2 = 0 := by
      have : (pT d₁ d₂ p₂).ev X Y = 0 := by rw [J1, hB]; ring
      simp only [pT, BQF.ev] at this
      have h' : p₂ * (d₁ * X ^ 2 - d₂ * Y ^ 2) = 0 := by linear_combination this
      exact (mul_eq_zero.mp h').resolve_left hp₂
    by_cases hY0 : Y = 0
    · have hX0 : X = 0 := by
        rw [hY0] at hT0
        have : d₁ * X ^ 2 = 0 := by linear_combination hT0
        exact (pow_eq_zero_iff (n := 2) (by norm_num)).mp ((mul_eq_zero.mp this).resolve_left hd₁)
      have hup : u * p₂ = p₀ := by
        have e : (p₂ * U₀ : ℤ) = p₀ * L₀ := by linear_combination hX0 - hX
        have e' : (p₂ : ℚ) * U₀ = p₀ * L₀ := by exact_mod_cast e
        rw [hU'] at e'
        have : ((u * p₂ - p₀) : ℚ) * L₀ = 0 := by linear_combination e'
        exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_right hLq)
      apply notSq_rat hG0 (d₁ * d₂ * w * p₂)
      push_cast
      have : (d₁ : ℚ) * d₂ * (d₁ * d₂ * w ^ 2) * p₂ ^ 2 = d₁ * d₂ * (d₁ * (u * p₂) ^ 2 - e₃ * p₂ ^ 2) := by
        rw [hw']; ring
      rw [hup] at this
      linear_combination this
    · apply notSq_rat hns (d₁ * X / Y)
      have hYq : (Y : ℚ) ≠ 0 := by exact_mod_cast hY0
      rw [div_pow, div_eq_iff (pow_ne_zero 2 hYq)]
      have : ((d₁ * X ^ 2 - d₂ * Y ^ 2 : ℤ) : ℚ) = 0 := by exact_mod_cast hT0
      push_cast at this ⊢
      linear_combination (d₁ : ℚ) * this
  · -- coprime (r, s)
    have hne : ¬ (X = 0 ∧ Y = 0) := by
      rintro ⟨hx, hy⟩
      apply hB
      have : (pT d₁ d₂ p₂).ev X Y = 0 := by rw [hx, hy]; simp [BQF.ev]
      rw [J1] at this
      have h4 : (p₂ ^ 2 * L₀) ≠ 0 := mul_ne_zero (pow_ne_zero 2 hp₂) hL₀
      have : (-2 * (p₂ ^ 2 * L₀)) * Bi = 0 := by linear_combination this
      exact (mul_eq_zero.mp this).resolve_left (mul_ne_zero (by norm_num) h4)
    have hXY : 0 < Int.gcd X Y := by
      rcases Nat.eq_zero_or_pos (Int.gcd X Y) with h | h
      · exfalso; apply hne
        have h1 : ((Int.gcd X Y : ℕ) : ℤ) ∣ X := Int.gcd_dvd_left ..
        have h2 : ((Int.gcd X Y : ℕ) : ℤ) ∣ Y := Int.gcd_dvd_right ..
        rw [h] at h1 h2
        exact ⟨by simpa using h1, by simpa using h2⟩
      · exact h
    obtain ⟨g, r, s, hg, hrs, hXr, hYs⟩ := Int.exists_gcd_one' hXY
    have hg0 : (g : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
    have hT : (pT d₁ d₂ p₂).ev X Y = (g : ℤ) ^ 2 * (pT d₁ d₂ p₂).ev r s := by
      rw [hXr, hYs]; simp only [pT, BQF.ev]; ring
    have hU : (pU d₁ d₂ p₀ p₁).ev X Y = (g : ℤ) ^ 2 * (pU d₁ d₂ p₀ p₁).ev r s := by
      rw [hXr, hYs]; simp only [pU, BQF.ev]; ring
    have key : U₀ * (pT d₁ d₂ p₂).ev r s = L₀ * (pU d₁ d₂ p₀ p₁).ev r s := by
      have e1 : (g : ℤ) ^ 2 * (U₀ * (pT d₁ d₂ p₂).ev r s) =
          (g : ℤ) ^ 2 * (L₀ * (pU d₁ d₂ p₀ p₁).ev r s) := by
        linear_combination (-U₀) * hT + L₀ * hU + U₀ * J1 - L₀ * J2
      exact mul_left_cancel₀ (pow_ne_zero 2 hg0) e1
    have huT : u * ((pT d₁ d₂ p₂).ev r s : ℚ) = (pU d₁ d₂ p₀ p₁).ev r s := by
      have e : (U₀ : ℚ) * (pT d₁ d₂ p₂).ev r s = L₀ * (pU d₁ d₂ p₀ p₁).ev r s := by exact_mod_cast key
      rw [hU'] at e
      have : (u * ((pT d₁ d₂ p₂).ev r s : ℚ) - (pU d₁ d₂ p₀ p₁).ev r s) * L₀ = 0 := by linear_combination e
      exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_right hLq)
    obtain ⟨Yz, hYz⟩ := int_sq_of_rat_sq (r := d₁ * d₂ * w * ((pT d₁ d₂ p₂).ev r s : ℚ))
      (N := quartic d₁ d₂ e₃ p₀ p₁ p₂ r s) (by
        unfold quartic
        push_cast
        linear_combination ((d₁ : ℚ) * d₂ * ((pT d₁ d₂ p₂).ev r s : ℚ) ^ 2) * hw' +
          ((d₁ : ℚ) ^ 2 * d₂ * (u * ((pT d₁ d₂ p₂).ev r s : ℚ) + (pU d₁ d₂ p₀ p₁).ev r s)) * huT)
    exact ⟨r, s, Yz, Int.isCoprime_iff_gcd_eq_one.mpr hrs, hYz⟩

end LeanRank.QF78

#print axioms LeanRank.QF78.qf_class
#print axioms LeanRank.QF78.FieldData.step
#print axioms LeanRank.QF78.map_quartic
