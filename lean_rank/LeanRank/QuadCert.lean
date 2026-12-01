import LeanRank.QuadDescent

/-!
# A certificate-driven full 2-descent over `ℚ × ℚ(√D)`: `finrank_eq_zero_of_cert`

Written by an AI model (k12, run 18); not read by a person.  One checker, driven by a certificate (`QCert`), for
`E : y² = x(x² + ax + b)` with `a² − 4b = f²·D`, `D` without square factors and not `1` (so `E(ℚ)[2]` has two
elements); it generalises K8's `Descent861.lean` (`D = −1`) and `Descent809.lean` (`D = 2`).
Trusted base: the Lean kernel, Mathlib and M. Stoll's `EllipticCurves` (Mordell–Weil `fg_point_of_numberField`,
`card_range_μ`, `card_ker_nsmul_two`), as for K8.

* Stage 1 (the class `d` of `x` in `ℚˣ/(ℚˣ)²`, `descent_isog'`): every signed product `d` of the primes of `b`
  divides `b` and is in the list `D1` or is excluded by a test of `T1` (`eulC`, `eulZ`, a residue table, the
  real place when `a² − 4b < 0`, and two norm tests: `d` must be a norm from `ℚ(√D)` at an inert `p ∣ d` and at a
  ramified `p ∥ D`).
* Stage 2 (the class in `Kˣ/(Kˣ)²`, `K = ℚ(√D)`): with `η_d ∈ ℤ[√D]` of norm `d·c²` (listed in the
  certificate), `QuadDescent.descentQ` gives `k·α·η̄ = β²` with `k ∈ cands S2 q₀`; every pair `(d, k)` is one of at
  most one listed survivor (`surv`), or a trivial class (`d = 1`, `2k` a square or `D` times a square, `η₁ = 1`), or
  is excluded by a test of `T2` (`eq`, `eq0`, `cl`, `t4`, `re`, `tM`, `tP`; see `QuadDescent`).
* Then `x − θ = 2kd·ι(η_d)·(square)` in `K`, the image of Stoll's `μ` under the injective
  `Ψ : Aˣ/(Aˣ)² → ℚˣ/(ℚˣ)² × Kˣ/(Kˣ)²` has at most `2 + #surv ≤ 3` elements, and `2^rank·#E(ℚ)[2] = 2^rank·2 ≤ 3`
  gives `rank E(ℚ) = 0` (**`finrank_eq_zero_of_cert`**).

The checker `QCert.check` is a `Bool` evaluated by the kernel (`decide +kernel`); the only hypothesis left to the
user is that the numbers in `primes` are prime.  What a class number `> 1` would need: nothing here (no units, no
ideals: `η_d` is any element of norm `d·c²`, and the primes of `c` join `S2`); the demonstrations
`QuadCertDm119`, `QuadCertDm527`, `QuadCertDm32039` (class numbers 10, 18, 208) use it.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.QuadDescent
open LeanRank.GaussDescent (qrI qrI_of_dvd descent_isog' eulC_sound eulZ_sound not_dvd_of_emod)
open LeanRank.RankZeroGen (prods classesOf cover_of_factor eq_mul_ediv_of_emod)
open LeanRank.RankZeroIsog (qv qv_sq_of iexcl iexcl_eq_false)
open LeanRank.RankZero (cls cls_eq cls_one)
open MagicSquareOfSquares.E1Rank (Wc Good Wc_eq)

namespace LeanRank.QuadCert

/-! ### 1. The certificate -/

/-- Stage-1 tests on the class `d` of `x`. -/
inductive T1 where
  /-- `p ∣ a² − 4b`, `p ∤ 2ad`: `d` or `−2ad` is a residue (`eulC_sound`). -/
  | eulC (p : ℕ)
  /-- `a = p·a'`, `p ∣ d`, `p ∣ b/d`: `−2a'(d/p)` is a residue (`eulZ_sound`). -/
  | eulZ (p : ℕ) (a' : ℤ)
  /-- Residues modulo `M`, a power of `p`; `L` the squares modulo `M` (`iexcl_eq_false`). -/
  | tab (p M : ℕ) (L : List ℤ)
  /-- The real place when `a² − 4b < 0`: `d > 0`. -/
  | neg
  /-- `d` is not a norm at an odd prime `p ∣ d` inert in `ℚ(√D)` (`p ∤ Df`, `D` a non-residue). -/
  | nInert (p : ℕ)
  /-- `d` is not a norm at an odd prime `p ∥ D` (`p ∤ df`, `d` a non-residue). -/
  | nRam (p : ℕ)

/-- Stage-2 tests on `(d, k)`. -/
inductive T2 where
  /-- Euler's criterion at `p ∤ D` for the residue maps `s ∈ ss`, with the valuation of `k` (`eqK_sound`). -/
  | eq (p : ℕ) (ss : List ℤ)
  /-- Euler's criterion at any odd `p` for the residue maps `s ∈ ss` (`eqT_sound`; used for `p ∣ D`). -/
  | eq0 (p : ℕ) (ss : List ℤ)
  /-- `f = p·f₁`, `p ∤ f₁` (`clT_sound`). -/
  | cl (p : ℕ) (f₁ : ℤ)
  /-- `a = p·a₁`, `f = p·f₁`, one residue map `s` with `a₁ − f₁s` prime to `p` (`t4T_sound`). -/
  | t4 (p : ℕ) (s a₁ f₁ : ℤ)
  /-- The real place, `D > 0` (`reT_sound`). -/
  | re
  /-- Residues modulo `2·H2` (`tMT_sound`). -/
  | tM
  /-- Residues modulo a prime power, with the `i`-th table of `tabs` (`tPT_sound`). -/
  | tP (i : ℕ)

/-- `η_d = h₁ + h₂√D` of norm `d·c²`; `fac`: the primes of `|d·c|` with multiplicity. -/
structure Eta where
  d : ℤ
  h1 : ℤ
  h2 : ℤ
  c : ℤ
  fac : List ℕ

/-- **The certificate.** -/
structure QCert where
  a : ℤ
  b : ℤ
  f : ℤ
  D : ℤ
  q0 : ℕ
  primes : List ℕ
  facb : List ℕ
  facD : List ℕ
  facf : List ℕ
  S1 : List ℕ
  T1s : List T1
  D1 : List ℤ
  eta : List Eta
  S2 : List ℕ
  H2 : ℕ
  R2 : ℕ
  mask : ℕ
  T2s : List T2
  surv : List (ℤ × ℤ)
  triv : List (ℤ × ℤ × Bool)
  tabs : List (ℕ × ℕ × ℕ × ℕ)

/-- `p` odd and small enough for `qrI`. -/
def p64 (p : ℕ) : Bool := p != 2 && decide ((p - 1) / 2 < 2 ^ 64)

theorem of_p64 {p : ℕ} (h : p64 p = true) : p ≠ 2 ∧ (p - 1) / 2 < 2 ^ 64 := by
  unfold p64 at h
  simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, decide_eq_true_eq] at h
  exact h

/-- The stage-1 test `t` excludes `d`. -/
def T1.excl (a b D f : ℤ) (P : List ℕ) (d : ℤ) : T1 → Bool
  | .eulC p => decide (p ∈ P) && p64 p && (a * a - 4 * b) % (p : ℤ) == 0 && (2 * a * d) % (p : ℤ) != 0 &&
      !qrI p d && !qrI p (-2 * a * d)
  | .eulZ p a' => decide (p ∈ P) && p64 p && a == (p : ℤ) * a' && d % (p : ℤ) == 0 && (b / d) % (p : ℤ) == 0 &&
      (2 * a' * (d / (p : ℤ))) % (p : ℤ) != 0 &&
      (a' ^ 2 - 4 * (d / (p : ℤ)) * ((b / d) / (p : ℤ))) % (p : ℤ) == 0 &&
      !qrI p (-2 * a' * (d / (p : ℤ)))
  | .tab p M L => decide (p ∈ P) && decide (0 < M) && (M : ℤ) % (p : ℤ) == 0 &&
      (List.range M).all (fun k => decide (((k : ℤ) * k) % (M : ℤ) ∈ L)) && iexcl a (b / d) d p M L
  | .neg => decide (a * a - 4 * b < 0) && decide (d < 0)
  | .nInert p => decide (p ∈ P) && p64 p && d % (p : ℤ) == 0 && D % (p : ℤ) != 0 && f % (p : ℤ) != 0 &&
      !qrI p D
  | .nRam p => decide (p ∈ P) && p64 p && D % (p : ℤ) == 0 && (D / (p : ℤ)) % (p : ℤ) != 0 &&
      d % (p : ℤ) != 0 && f % (p : ℤ) != 0 && !qrI p d

/-- The entry of `η_d` (default `1`). -/
def QCert.etaE (c : QCert) (d : ℤ) : Eta :=
  match c.eta.find? (fun x => x.d == d) with
  | some x => x
  | none => ⟨d, 1, 0, 1, []⟩

/-- `η_d` in `ℤ[√D]`. -/
def QCert.η (c : QCert) (d : ℤ) : Zsqrtd c.D := ⟨(c.etaE d).h1, (c.etaE d).h2⟩

/-- The `i`-th table `(p, M, R, mask)` (a default if out of range). -/
def QCert.tab (c : QCert) (i : ℕ) : ℕ × ℕ × ℕ × ℕ := (c.tabs[i]?).getD (2, 2, 1, 0)

/-- The stage-2 test `t` excludes `(d, k)`. -/
def T2.excl (c : QCert) (d k : ℤ) : T2 → Bool
  | .eq p ss => decide (p ∈ c.primes) && p64 p && c.D % (p : ℤ) != 0 &&
      ss.all (fun s => (s * s - c.D) % (p : ℤ) == 0) && !eqK p ss c.a c.f d k (c.η d)
  | .eq0 p ss => decide (p ∈ c.primes) && p64 p && ss.all (fun s => (s * s - c.D) % (p : ℤ) == 0) &&
      !eqT p ss c.a c.f d k (c.η d)
  | .cl p f₁ => decide (p ∈ c.primes) && p64 p && c.f == (p : ℤ) * f₁ && f₁ % (p : ℤ) != 0 &&
      c.D % (p : ℤ) != 0 && c.a % (p : ℤ) != 0 && d % (p : ℤ) != 0 && (c.etaE d).c % (p : ℤ) != 0 &&
      !clT p c.a d k
  | .t4 p s a₁ f₁ => decide (p ∈ c.primes) && p64 p && c.a == (p : ℤ) * a₁ && c.f == (p : ℤ) * f₁ &&
      (a₁ - f₁ * s) % (p : ℤ) != 0 && d % (p : ℤ) != 0 && (c.etaE d).c % (p : ℤ) != 0 &&
      c.D % (p : ℤ) != 0 && (s * s - c.D) % (p : ℤ) == 0 && !t4T p a₁ f₁ s d k (iq s (star (c.η d)))
  | .re => decide (0 < c.D) && !reT (D := c.D) c.a c.f d k (c.η d).re (c.η d).im
  | .tM => !tMT c.H2 c.mask c.a c.f d k (c.η d)
  | .tP i => decide (i < c.tabs.length) &&
      !tPT (c.tab i).1 (c.tab i).2.1 (c.tab i).2.2.2 c.a c.f d k (c.η d)

/-- The basic identities. -/
def QCert.checkBasic (c : QCert) : Bool :=
  c.b != 0 && c.f != 0 && c.D != 0 && c.D != 1 && c.a * c.a - 4 * c.b == c.f * c.f * c.D &&
    c.facb.all (fun p => decide (p ∈ c.primes) && decide (p ∈ c.S1)) && c.facb.prod == c.b.natAbs &&
    c.facD.all (fun p => decide (p ∈ c.primes) && decide (p ∈ c.S2) && (c.D / (p : ℤ)) % (p : ℤ) != 0) &&
    c.facD.prod == c.D.natAbs &&
    c.facf.all (fun p => decide (p ∈ c.primes) && decide (p ∈ c.S2)) && c.facf.prod == c.f.natAbs &&
    c.S1.all (fun p => decide (p ∈ c.primes)) && c.S2.all (fun p => decide (p ∈ c.primes)) &&
    decide (2 ∈ c.S2) && ((c.q0 == 0 && c.D == -1) || decide (c.q0 ∈ c.facD))

/-- Stage 1. -/
def QCert.check1 (c : QCert) : Bool :=
  (classesOf c.S1).all fun d => c.b % d == 0 && (decide (d ∈ c.D1) || c.T1s.any (T1.excl c.a c.b c.D c.f c.primes d))

/-- The table of `η`. -/
def QCert.checkEta (c : QCert) : Bool :=
  c.D1.all fun d => (c.etaE d).c != 0 &&
    (c.etaE d).h1 * (c.etaE d).h1 - c.D * (c.etaE d).h2 * (c.etaE d).h2 == d * (c.etaE d).c * (c.etaE d).c &&
    (c.etaE d).fac.all (fun p => decide (p ∈ c.primes) && decide (p ∈ c.S2)) &&
    (c.etaE d).fac.prod == (d * (c.etaE d).c).natAbs

/-- The mask holds every square of `ℤ[√D]` modulo `M = 2·H2`; `t^R2` squared is `1` modulo `M` for odd `t`. -/
def QCert.checkMask (c : QCert) : Bool :=
  decide (0 < c.H2) && c.H2 % 2 == 0 && decide (0 < c.R2) &&
  ((List.range c.H2).all fun x => (List.range c.H2).all fun y =>
    c.mask.testBit (keyM (2 * c.H2) ((x : ℤ) * x + c.D * ((y : ℤ) * y)) (2 * ((x : ℤ) * y)))) &&
  (List.range (2 * c.H2)).all fun t => t % 2 == 0 ||
    ((t : ℤ) ^ c.R2 * (t : ℤ) ^ c.R2) % ((2 * c.H2 : ℕ) : ℤ) == 1

/-- `(d, k)` is a listed class. -/
def QCert.listed (c : QCert) (d k : ℤ) : Bool :=
  c.surv.any (fun x => x.1 == d && x.2 == k) || (d == 1 && c.triv.any (fun x => x.1 == k))

/-- Stage 2. -/
def QCert.check2 (c : QCert) : Bool :=
  c.D1.all fun d => (cands c.S2 c.q0).all fun k => c.listed d k || c.T2s.any (T2.excl c d k)

/-- The trivial classes and the survivors. -/
def QCert.checkSurv (c : QCert) : Bool :=
  decide (c.surv.length ≤ 1) && (c.etaE 1).h1 == 1 && (c.etaE 1).h2 == 0 &&
    c.triv.all (fun x => x.2.1 != 0 && (if x.2.2 then 2 * x.1 == c.D * x.2.1 * x.2.1 else 2 * x.1 == x.2.1 * x.2.1))

/-- The prime-power tables: `p ∈ primes`, `p ∣ M`, the full square mask modulo `M`, and `t^R` squared `≡ 1` for `t`
prime to `p`. -/
def QCert.checkTabs (c : QCert) : Bool :=
  c.tabs.all fun t => decide (t.1 ∈ c.primes) && decide (0 < t.2.1) && t.2.1 % t.1 == 0 && decide (0 < t.2.2.1) &&
    ((List.range t.2.1).all fun x => (List.range t.2.1).all fun y =>
      t.2.2.2.testBit (keyM t.2.1 ((x : ℤ) * x + c.D * ((y : ℤ) * y)) (2 * ((x : ℤ) * y)))) &&
    (List.range t.2.1).all fun s => s % t.1 == 0 || ((s : ℤ) ^ t.2.2.1 * (s : ℤ) ^ t.2.2.1) % (t.2.1 : ℤ) == 1

/-- **The checker** (all but the primality of `primes`). -/
def QCert.check (c : QCert) : Bool :=
  c.checkBasic && c.check1 && c.checkEta && c.checkMask && c.check2 && c.checkSurv && c.checkTabs

/-! ### 2. Consequences of the checks -/

section Basic

variable {c : QCert} (hc : c.check = true) (hP : ∀ p ∈ c.primes, p.Prime)
include hc

theorem basic_of : c.checkBasic = true := by
  unfold QCert.check at hc; simp only [Bool.and_eq_true] at hc; exact hc.1.1.1.1.1.1

theorem check1_of : c.check1 = true := by
  unfold QCert.check at hc; simp only [Bool.and_eq_true] at hc; exact hc.1.1.1.1.1.2

theorem eta_of : c.checkEta = true := by
  unfold QCert.check at hc; simp only [Bool.and_eq_true] at hc; exact hc.1.1.1.1.2

theorem mask_of : c.checkMask = true := by
  unfold QCert.check at hc; simp only [Bool.and_eq_true] at hc; exact hc.1.1.1.2

theorem check2_of : c.check2 = true := by
  unfold QCert.check at hc; simp only [Bool.and_eq_true] at hc; exact hc.1.1.2

theorem surv_of : c.checkSurv = true := by
  unfold QCert.check at hc; simp only [Bool.and_eq_true] at hc; exact hc.1.2

theorem tabs_of : c.checkTabs = true := by
  unfold QCert.check at hc; simp only [Bool.and_eq_true] at hc; exact hc.2

theorem facts :
    c.b ≠ 0 ∧ c.f ≠ 0 ∧ c.D ≠ 0 ∧ c.D ≠ 1 ∧ c.a * c.a - 4 * c.b = c.f * c.f * c.D ∧
      (∀ p ∈ c.facb, p ∈ c.primes ∧ p ∈ c.S1) ∧ c.facb.prod = c.b.natAbs ∧
      (∀ p ∈ c.facD, p ∈ c.primes ∧ p ∈ c.S2 ∧ (c.D / (p : ℤ)) % (p : ℤ) ≠ 0) ∧
      c.facD.prod = c.D.natAbs ∧ (∀ p ∈ c.facf, p ∈ c.primes ∧ p ∈ c.S2) ∧ c.facf.prod = c.f.natAbs ∧
      (∀ p ∈ c.S1, p ∈ c.primes) ∧ (∀ p ∈ c.S2, p ∈ c.primes) ∧ 2 ∈ c.S2 ∧
      ((c.q0 = 0 ∧ c.D = -1) ∨ c.q0 ∈ c.facD) := by
  have h := basic_of hc
  unfold QCert.checkBasic at h
  simp only [Bool.and_eq_true, and_assoc, Bool.or_eq_true, bne_iff_ne, ne_eq, beq_iff_eq, decide_eq_true_eq,
    List.all_eq_true] at h
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15⟩ := h
  exact ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15⟩

end Basic

/-- No prime square divides `D`. -/
theorem sqfree_of {D : ℤ} {F : List ℕ} (hF : ∀ p ∈ F, p.Prime) (hprod : F.prod = D.natAbs)
    (hdiv : ∀ p ∈ F, (D / (p : ℤ)) % (p : ℤ) ≠ 0) : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ D) := by
  intro q hq hqq
  have hq0 : (q : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hq.ne_zero
  have hqD : (q : ℤ) ∣ D := (dvd_mul_right _ _).trans hqq
  have hqF : q ∈ F := cover_of_factor (N := D) (S := F) hF (fun q hq => hq) hprod.symm q hq hqD
  apply hdiv q hqF
  obtain ⟨t, ht⟩ := hqq
  rw [ht, mul_assoc, Int.mul_ediv_cancel_left _ hq0]
  exact Int.emod_eq_zero_of_dvd (dvd_mul_right _ _)

/-- A square-free `D ≠ 1` is not a square: `X² = D·Y²` forces `Y = 0`. -/
theorem nonsq_of {D : ℤ} (hD1 : D ≠ 1) (hsf : ∀ q : ℕ, q.Prime → ¬ ((q : ℤ) * q ∣ D)) :
    ∀ (N : ℕ) (X Y : ℤ), Y.natAbs ≤ N → Y ≠ 0 → X ^ 2 ≠ D * Y ^ 2 := by
  intro N
  induction N with
  | zero => intro X Y hY hY0; exact absurd (Int.natAbs_eq_zero.mp (Nat.le_zero.mp hY)) hY0
  | succ N ih =>
    intro X Y hY hY0 h
    rcases lt_trichotomy D 0 with hneg | h0 | hpos
    · have : 0 < Y ^ 2 := by positivity
      nlinarith [sq_nonneg X]
    · exact hsf 2 Nat.prime_two (by rw [h0]; exact dvd_zero _)
    · have hD2 : D ≠ 1 := hD1
      have hDn : D.natAbs ≠ 1 := by omega
      obtain ⟨q, hq, hqD⟩ := Nat.exists_prime_and_dvd hDn
      have hP : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
      have hq0 : (q : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr hq.ne_zero
      have hqD' : (q : ℤ) ∣ D := Int.natCast_dvd.mpr hqD
      have hqX : (q : ℤ) ∣ X := by
        apply hP.dvd_of_dvd_pow (n := 2)
        rw [h]; exact Dvd.dvd.mul_right hqD' _
      obtain ⟨X₁, rfl⟩ := hqX
      obtain ⟨D₁, hD₁⟩ := hqD'
      have h2 : (q : ℤ) * X₁ ^ 2 = D₁ * Y ^ 2 := by
        have : (q : ℤ) * ((q : ℤ) * X₁ ^ 2) = (q : ℤ) * (D₁ * Y ^ 2) := by
          rw [hD₁] at h; linear_combination h
        exact mul_left_cancel₀ hq0 this
      have hqD₁ : ¬ (q : ℤ) ∣ D₁ := fun hh => hsf q hq (by rw [hD₁]; exact mul_dvd_mul_left _ hh)
      have hqY : (q : ℤ) ∣ Y := by
        have : (q : ℤ) ∣ D₁ * Y ^ 2 := ⟨X₁ ^ 2, h2.symm⟩
        exact hP.dvd_of_dvd_pow ((hP.dvd_or_dvd this).resolve_left hqD₁)
      obtain ⟨Y₁, rfl⟩ := hqY
      have hY₁ : Y₁ ≠ 0 := by rintro rfl; exact hY0 (by ring)
      have hlt : Y₁.natAbs ≤ N := by
        have : (q * Y₁ : ℤ).natAbs = q * Y₁.natAbs := by
          rw [Int.natAbs_mul, Int.natAbs_natCast]
        have h3 := hq.two_le
        have h4 : 0 < Y₁.natAbs := Int.natAbs_pos.mpr hY₁
        have h5 : 2 * Y₁.natAbs ≤ q * Y₁.natAbs := Nat.mul_le_mul_right _ h3
        omega
      apply ih X₁ Y₁ hlt hY₁
      have : (q : ℤ) * ((q : ℤ) * X₁ ^ 2) = (q : ℤ) * ((q : ℤ) * (D * Y₁ ^ 2)) := by
        linear_combination h
      exact mul_left_cancel₀ hq0 (mul_left_cancel₀ hq0 this)

/-! ### 3. Stage 1 -/

theorem stage1 {c : QCert} (hc : c.check = true) (hP : ∀ p ∈ c.primes, p.Prime) {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + (c.a : ℚ) * x + c.b)) (hx : x ≠ 0) :
    ∃ n e u d N : ℤ, d ∈ c.D1 ∧ e ≠ 0 ∧ u ≠ 0 ∧ d ≠ 0 ∧ x * (e : ℚ) ^ 2 = n ∧ n = d * u ^ 2 ∧
      IsCoprime n e ∧ (alpha (D := c.D) c.a c.f n e).norm = d * (2 * N) ^ 2 ∧
      N ^ 2 = qv c.a (c.b / d) d u e := by
  obtain ⟨hb0, hf0, hD0, hD1, hab, hfb, hpb, -, -, -, -, hS1, -, -, -⟩ := facts hc
  have hcovB : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.b → p ∈ c.S1 :=
    cover_of_factor (fun q hq => hP q (hfb q hq).1) (fun q hq => (hfb q hq).2) hpb.symm
  have hS1P : ∀ p ∈ c.S1, p.Prime := fun p hp => hP p (hS1 p hp)
  obtain ⟨n, e, u, d, hdm, he0, hu0, hd0, hxe, hnu, hne, hue, M, hM⟩ :=
    descent_isog' c.S1 hS1P hcovB h hx
  have hok := List.all_eq_true.mp (check1_of hc) d hdm
  simp only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hok
  obtain ⟨hmod, hok⟩ := hok
  have hdb : c.b = d * (c.b / d) := eq_mul_ediv_of_emod hmod
  obtain ⟨N, hN⟩ := qv_sq_of hdb hd0 hM
  have hnorm : (alpha (D := c.D) c.a c.f n e).norm = d * (2 * N) ^ 2 := by
    rw [norm_alpha, hnu]
    unfold qv at hN
    linear_combination e ^ 4 * hab + 4 * e ^ 4 * hdb - 4 * d * hN
  rcases hok with hD | hx1
  · exact ⟨n, e, u, d, N, hD, he0, hu0, hd0, hxe, hnu, hne, hnorm, hN⟩
  · exfalso
    obtain ⟨t, -, ht⟩ := List.any_eq_true.mp hx1
    cases t with
    | eulC p =>
      simp only [T1.excl, Bool.and_eq_true, and_assoc, bne_iff_ne, ne_eq, beq_iff_eq, decide_eq_true_eq,
        Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, h1, h3, hq1, hq2⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      rcases eulC_sound (hP p hp) hp2 hp64 hdb hue hN (Int.dvd_of_emod_eq_zero h1)
        (not_dvd_of_emod h3) with hh | hh
      · rw [hq1] at hh; exact Bool.false_ne_true hh
      · rw [hq2] at hh; exact Bool.false_ne_true hh
    | eulZ p a' =>
      simp only [T1.excl, Bool.and_eq_true, and_assoc, bne_iff_ne, ne_eq, beq_iff_eq, decide_eq_true_eq,
        Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, ha, hz1, hz2, hz3, hz4, hz5⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      have hh := eulZ_sound (hP p hp) hp2 hp64 (a' := a') (d' := d / (p : ℤ))
        (B' := (c.b / d) / (p : ℤ)) hue hN (eq_mul_ediv_of_emod hz1) ha (eq_mul_ediv_of_emod hz2)
        (not_dvd_of_emod hz3) (Int.dvd_of_emod_eq_zero hz4)
      rw [hz5] at hh; exact Bool.false_ne_true hh
    | tab p Mo L =>
      simp only [T1.excl, Bool.and_eq_true, and_assoc, beq_iff_eq, decide_eq_true_eq, List.all_eq_true,
        List.mem_range] at ht
      obtain ⟨hp, hM0, hpM, hL, hI⟩ := ht
      have hh := iexcl_eq_false (M := Mo) hM0 (Nat.prime_iff_prime_int.mp (hP p hp))
        (Int.dvd_of_emod_eq_zero hpM) hL hue hN
      rw [hh] at hI; exact Bool.false_ne_true hI
    | neg =>
      simp only [T1.excl, Bool.and_eq_true, decide_eq_true_eq] at ht
      obtain ⟨hdisc, hneg⟩ := ht
      have he4 : 0 < e ^ 4 := by
        rw [show e ^ 4 = (e ^ 2) ^ 2 by ring]
        exact LeanRank.RankZeroGen.sq_pos' (pow_ne_zero 2 he0)
      have hpos : 0 < d ^ 2 * u ^ 4 + c.a * d * u ^ 2 * e ^ 2 + c.b * e ^ 4 := by
        nlinarith [sq_nonneg (2 * d * u ^ 2 + c.a * e ^ 2)]
      have : M ^ 2 < 0 := by rw [hM]; exact mul_neg_of_neg_of_pos hneg hpos
      exact absurd this (not_lt.mpr (sq_nonneg M))
    | nInert p =>
      simp only [T1.excl, Bool.and_eq_true, and_assoc, bne_iff_ne, ne_eq, beq_iff_eq, decide_eq_true_eq,
        Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, hpd, hpD, hpf, hq⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      have hPp : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp (hP p hp)
      have hn2 := hnorm
      rw [norm_alpha] at hn2
      have hdiv : (p : ℤ) ∣ (2 * n + c.a * e ^ 2) ^ 2 - c.D * (c.f * e ^ 2) ^ 2 := by
        rw [hn2]; exact Dvd.dvd.mul_right (Int.dvd_of_emod_eq_zero hpd) _
      by_cases hw : (p : ℤ) ∣ c.f * e ^ 2
      · have hpe : (p : ℤ) ∣ e := by
          rcases hPp.dvd_or_dvd hw with hh | hh
          · exact absurd hh (not_dvd_of_emod hpf)
          · exact hPp.dvd_of_dvd_pow hh
        have hm2 : (p : ℤ) ∣ (2 * n + c.a * e ^ 2) ^ 2 := by
          have := dvd_add hdiv (Dvd.dvd.mul_left (dvd_pow hw two_ne_zero) c.D); convert this using 1; ring
        have hm := hPp.dvd_of_dvd_pow hm2
        have h2n : (p : ℤ) ∣ 2 * n := by
          have := dvd_sub hm (Dvd.dvd.mul_left (dvd_pow hpe two_ne_zero) c.a); convert this using 1; ring
        have hpn := (hPp.dvd_or_dvd h2n).resolve_left (LeanRank.QuadDescent.not_dvd_two (hP p hp) hp2)
        exact hPp.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
      · have hm : ¬ (p : ℤ) ∣ 2 * n + c.a * e ^ 2 := by
          intro hm
          have : (p : ℤ) ∣ c.D * (c.f * e ^ 2) ^ 2 := by
            have := dvd_sub (dvd_pow hm two_ne_zero) hdiv; convert this using 1; ring
          rcases hPp.dvd_or_dvd this with hh | hh
          · exact (not_dvd_of_emod hpD) hh
          · exact hw (hPp.dvd_of_dvd_pow hh)
        have := qrI_of_dvd (hP p hp) hp2 hp64 (z := c.D) (w := c.f * e ^ 2) (m := 2 * n + c.a * e ^ 2) hdiv hm
        rw [hq] at this; exact Bool.false_ne_true this
    | nRam p =>
      simp only [T1.excl, Bool.and_eq_true, and_assoc, bne_iff_ne, ne_eq, beq_iff_eq, decide_eq_true_eq,
        Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, hpD, hpD2, hpd, hpf, hq⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      have hPp : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp (hP p hp)
      have hp0 : (p : ℤ) ≠ 0 := Int.natCast_ne_zero.mpr (hP p hp).ne_zero
      have hn2 := hnorm
      rw [norm_alpha] at hn2
      have hid : (2 * n + c.a * e ^ 2) ^ 2 - d * (2 * N) ^ 2 = c.D * (c.f * e ^ 2) ^ 2 := by
        linear_combination hn2
      obtain ⟨D', hD'⟩ := Int.dvd_of_emod_eq_zero hpD
      have hdiv : (p : ℤ) ∣ (2 * n + c.a * e ^ 2) ^ 2 - d * (2 * N) ^ 2 := by
        rw [hid, hD', mul_assoc]; exact dvd_mul_right _ _
      by_cases hm : (p : ℤ) ∣ 2 * n + c.a * e ^ 2
      · have h2N : (p : ℤ) ∣ 2 * N := by
          have : (p : ℤ) ∣ d * (2 * N) ^ 2 := by
            have := dvd_sub (dvd_pow hm two_ne_zero) hdiv; convert this using 1; ring
          rcases hPp.dvd_or_dvd this with hh | hh
          · exact absurd hh (not_dvd_of_emod hpd)
          · exact hPp.dvd_of_dvd_pow hh
        have h3 : (p : ℤ) * p ∣ (p : ℤ) * (D' * (c.f * e ^ 2) ^ 2) := by
          have e1 : (p : ℤ) * (D' * (c.f * e ^ 2) ^ 2) = (2 * n + c.a * e ^ 2) ^ 2 - d * (2 * N) ^ 2 := by
            rw [hid, hD']; ring
          rw [e1]
          exact dvd_sub (by rw [sq]; exact mul_dvd_mul hm hm)
            (Dvd.dvd.mul_left (by rw [sq]; exact mul_dvd_mul h2N h2N) d)
        have h4 : (p : ℤ) ∣ D' * (c.f * e ^ 2) ^ 2 := (mul_dvd_mul_iff_left hp0).mp h3
        have hD'p : ¬ (p : ℤ) ∣ D' := by
          intro hh
          apply hpD2
          rw [hD', Int.mul_ediv_cancel_left _ hp0]
          exact Int.emod_eq_zero_of_dvd hh
        have hw : (p : ℤ) ∣ c.f * e ^ 2 := hPp.dvd_of_dvd_pow ((hPp.dvd_or_dvd h4).resolve_left hD'p)
        have hpe : (p : ℤ) ∣ e := by
          rcases hPp.dvd_or_dvd hw with hh | hh
          · exact absurd hh (not_dvd_of_emod hpf)
          · exact hPp.dvd_of_dvd_pow hh
        have h2n : (p : ℤ) ∣ 2 * n := by
          have := dvd_sub hm (Dvd.dvd.mul_left (dvd_pow hpe two_ne_zero) c.a); convert this using 1; ring
        have hpn := (hPp.dvd_or_dvd h2n).resolve_left (LeanRank.QuadDescent.not_dvd_two (hP p hp) hp2)
        exact hPp.not_isUnit (hne.isUnit_of_dvd' hpn hpe)
      · have := qrI_of_dvd (hP p hp) hp2 hp64 (z := d) (w := 2 * N) (m := 2 * n + c.a * e ^ 2) hdiv hm
        rw [hq] at this; exact Bool.false_ne_true this

/-! ### 4. Stage 2 -/

/-- **Stage 2**: `(d, k)` is a listed class, with `k·α·η̄_d = β²`. -/
theorem stage2 {c : QCert} (hc : c.check = true) (hP : ∀ p ∈ c.primes, p.Prime) {n e u d N : ℤ}
    (hd : d ∈ c.D1) (_he : e ≠ 0) (hd0 : d ≠ 0) (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (hM : (alpha (D := c.D) c.a c.f n e).norm = d * (2 * N) ^ 2) (hN0 : N ≠ 0) :
    ∃ k : ℤ, c.listed d k = true ∧ k ≠ 0 ∧ ∃ β : Zsqrtd c.D,
      (k : Zsqrtd c.D) * (alpha c.a c.f n e * star (c.η d)) = β ^ 2 := by
  obtain ⟨hb0, hf0, hD0, hD1, hab, -, -, hfD, hpD, hff, hpf, -, hS2, h2S, hq0⟩ := facts hc
  have hE := List.all_eq_true.mp (eta_of hc) d hd
  simp only [Bool.and_eq_true, and_assoc, bne_iff_ne, ne_eq, beq_iff_eq, decide_eq_true_eq, List.all_eq_true] at hE
  obtain ⟨hc0, hnorm, hfac, hfprod⟩ := hE
  set E := c.etaE d with hEdef
  have hη : (c.η d).norm = d * E.c ^ 2 := by
    rw [Zsqrtd.norm_def]; simp only [QCert.η]; rw [← hEdef]; linear_combination hnorm
  have hS2P : ∀ p ∈ c.S2, p.Prime := fun p hp => hP p (hS2 p hp)
  have hcov : ∀ q : ℕ, q.Prime → (q : ℤ) ∣ 2 * c.D * d * E.c * c.f → q ∈ c.S2 := by
    intro q hq hqd
    have hPq : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
    have e1 : 2 * c.D * d * E.c * c.f = 2 * c.D * (d * E.c) * c.f := by ring
    rw [e1] at hqd
    rcases hPq.dvd_or_dvd hqd with h1 | h1
    · rcases hPq.dvd_or_dvd h1 with h2 | h2
      · rcases hPq.dvd_or_dvd h2 with h3 | h3
        · have : q ∣ 2 := by exact_mod_cast h3
          rw [(Nat.prime_dvd_prime_iff_eq hq Nat.prime_two).mp this]; exact h2S
        · exact (hfD q (cover_of_factor (fun p hp => hP p (hfD p hp).1) (fun p hp => hp) hpD.symm q hq h3)).2.1
      · exact ((hfac q (cover_of_factor (fun p hp => hP p (hfac p hp).1) (fun p hp => hp) hfprod.symm q hq h2))).2
    · exact (hff q (cover_of_factor (fun p hp => hP p (hff p hp).1) (fun p hp => hp) hpf.symm q hq h1)).2
  have hsf := sqfree_of (fun p hp => hP p (hfD p hp).1) hpD (fun p hp => (hfD p hp).2.2)
  have hnorm' : NormP c.D c.q0 := by
    rcases hq0 with h | h
    · exact Or.inl h
    · exact Or.inr ⟨hP _ (hfD _ h).1, Int.natCast_dvd.mpr (hpD ▸ List.dvd_prod h)⟩
  have hdcM : d * E.c * (2 * N) ≠ 0 := mul_ne_zero (mul_ne_zero hd0 hc0) (mul_ne_zero two_ne_zero hN0)
  obtain ⟨k, hk, hk0, hsq, β, h⟩ := descentQ c.S2 hS2P hcov hsf hD0 hnorm' hne hη hdcM hM
  refine ⟨k, ?_, hk0, β, h⟩
  have hok := List.all_eq_true.mp (List.all_eq_true.mp (check2_of hc) d hd) k hk
  simp only [Bool.or_eq_true] at hok
  rcases hok with hl | hx
  · exact hl
  · exfalso
    obtain ⟨t, -, ht⟩ := List.any_eq_true.mp hx
    cases t with
    | eq p ss =>
      simp only [T2.excl, Bool.and_eq_true, and_assoc, decide_eq_true_eq, List.all_eq_true, beq_iff_eq, bne_iff_ne,
        ne_eq, Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, hpD', hss, hE2⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      have := eqK_sound (hP p hp) hp2 hp64 (not_dvd_of_emod hpD') (ss := ss)
        (fun s hs => Int.dvd_of_emod_eq_zero (hss s hs)) hne hn (hsq p (hP p hp)) h
      rw [hE2] at this; exact Bool.false_ne_true this
    | eq0 p ss =>
      simp only [T2.excl, Bool.and_eq_true, and_assoc, decide_eq_true_eq, List.all_eq_true, beq_iff_eq,
        Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, hss, hE2⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      have := eqT_sound (hP p hp) hp2 hp64 (ss := ss) (fun s hs => Int.dvd_of_emod_eq_zero (hss s hs))
        hne hn h
      rw [hE2] at this; exact Bool.false_ne_true this
    | cl p f₁ =>
      simp only [T2.excl, Bool.and_eq_true, and_assoc, decide_eq_true_eq, bne_iff_ne, ne_eq, beq_iff_eq,
        Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, hf, hf₁, hpD', hpa, hpd, hpc, hE2⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      have := clT_sound (hP p hp) hp2 hp64 (not_dvd_of_emod hpD') hf (not_dvd_of_emod hf₁)
        (not_dvd_of_emod hpa) (not_dvd_of_emod hpd) (not_dvd_of_emod hpc) hne hn hη hM (hsq p (hP p hp)) h
      rw [hE2] at this; exact Bool.false_ne_true this
    | t4 p s a₁ f₁ =>
      simp only [T2.excl, Bool.and_eq_true, and_assoc, decide_eq_true_eq, bne_iff_ne, ne_eq, beq_iff_eq,
        Bool.not_eq_true'] at ht
      obtain ⟨hp, h64, ha, hf, hθ, hpd, hpc, hpD', hs, hE2⟩ := ht
      obtain ⟨hp2, hp64⟩ := of_p64 h64
      have := t4T_sound (hP p hp) hp2 hp64 (Int.dvd_of_emod_eq_zero hs) (not_dvd_of_emod hpD') ha hf
        (not_dvd_of_emod hθ) (not_dvd_of_emod hpd) (not_dvd_of_emod hpc) hne hn hη (hsq p (hP p hp)) h
      rw [hE2] at this; exact Bool.false_ne_true this
    | re =>
      simp only [T2.excl, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true'] at ht
      obtain ⟨hDpos, hE2⟩ := ht
      have hz : (k : Zsqrtd c.D) * (alpha c.a c.f n e * star (c.η d)) ≠ 0 := by
        intro h0
        have h1 := congrArg Zsqrtd.norm h0
        rw [Zsqrtd.norm_zero, Zsqrtd.norm_mul, Zsqrtd.norm_mul, Zsqrtd.norm_conj, hM, hη,
          Zsqrtd.norm_intCast] at h1
        have : k * k * (d * (2 * N) ^ 2 * (d * E.c ^ 2)) ≠ 0 := by
          apply mul_ne_zero (mul_ne_zero hk0 hk0)
          apply mul_ne_zero (mul_ne_zero hd0 (pow_ne_zero 2 (mul_ne_zero two_ne_zero hN0)))
          exact mul_ne_zero hd0 (pow_ne_zero 2 hc0)
        exact this h1
      have := reT_sound hDpos hn hz h
      rw [hE2] at this; exact Bool.false_ne_true this
    | tM =>
      simp only [T2.excl, Bool.not_eq_true'] at ht
      have hmask := mask_of hc
      unfold QCert.checkMask at hmask
      simp only [Bool.and_eq_true, and_assoc, decide_eq_true_eq, beq_iff_eq, List.all_eq_true, List.mem_range,
        Bool.or_eq_true] at hmask
      obtain ⟨hH, hH2, hR, hmk, htab⟩ := hmask
      have htab' : ∀ t : ℕ, t < 2 * c.H2 → t % 2 = 1 →
          ((t : ℤ) ^ c.R2 * (t : ℤ) ^ c.R2) % ((2 * c.H2 : ℕ) : ℤ) = 1 := by
        intro t ht1 ht2
        rcases htab t ht1 with h0 | h0
        · omega
        · exact h0
      have := tMT_sound (R := c.R2) hH (Nat.dvd_of_mod_eq_zero hH2) hR (fun x hx y hy => hmk x hx y hy)
        htab' hne hn h
      rw [ht] at this; exact Bool.false_ne_true this
    | tP i =>
      simp only [T2.excl, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true'] at ht
      obtain ⟨hi, hE2⟩ := ht
      have htabs := tabs_of hc
      unfold QCert.checkTabs at htabs
      have hmem : c.tab i ∈ c.tabs := by
        unfold QCert.tab
        rw [List.getElem?_eq_getElem hi, Option.getD_some]
        exact List.getElem_mem hi
      have htt := List.all_eq_true.mp htabs _ hmem
      simp only [Bool.and_eq_true, and_assoc, decide_eq_true_eq, beq_iff_eq, List.all_eq_true, List.mem_range,
        Bool.or_eq_true] at htt
      obtain ⟨hp, hM0, hpM, hR, hmk, htab⟩ := htt
      have htab' : ∀ t : ℕ, t < (c.tab i).2.1 → t % (c.tab i).1 ≠ 0 →
          ((t : ℤ) ^ (c.tab i).2.2.1 * (t : ℤ) ^ (c.tab i).2.2.1) % ((c.tab i).2.1 : ℤ) = 1 := by
        intro t ht1 ht2
        rcases htab t ht1 with h0 | h0
        · exact absurd h0 ht2
        · exact h0
      have := tPT_sound (hP _ hp) hM0 (Nat.dvd_of_mod_eq_zero hpM) hR (fun x hx y hy => hmk x hx y hy) htab'
        hne hn h
      rw [hE2] at this; exact Bool.false_ne_true this

/-! ### 5. The curve, `K = ℚ[X]/(x² + ax + b)` and `Ψ` -/

instance (a b : ℚ) : (Wc a b).IsCharNeTwoNF := ⟨rfl, rfl⟩

/-- `g = X² + aX + b`. -/
noncomputable def gq (a b : ℤ) : ℚ[X] := X ^ 2 + C (a : ℚ) * X + C (b : ℚ)

theorem f_eq (a b : ℤ) : (Wc (a : ℚ) (b : ℚ)).f = X * gq a b := by
  simp only [Affine.f, gq, MagicSquareOfSquares.E1Rank.Wc_a₂, MagicSquareOfSquares.E1Rank.Wc_a₄,
    MagicSquareOfSquares.E1Rank.Wc_a₆, map_zero]
  ring

theorem eval_gq (a b : ℤ) (x : ℚ) : (gq a b).eval x = x ^ 2 + a * x + b := by
  simp only [gq, eval_add, eval_mul, eval_pow, eval_X, eval_C]

/-- `g` has no rational root when `a² − 4b = f²D`, `f ≠ 0`, `D` not a square. -/
theorem eval_gq_ne {a b f D : ℤ} (hab : a * a - 4 * b = f * f * D) (hf : f ≠ 0)
    (hns : ∀ X Y : ℤ, Y ≠ 0 → X ^ 2 ≠ D * Y ^ 2) (x : ℚ) : (gq a b).eval x ≠ 0 := by
  rw [eval_gq]
  intro h0
  set r : ℚ := 2 * x + a with hr
  have hr2 : r ^ 2 = (f : ℚ) ^ 2 * D := by
    have : (a : ℚ) * a - 4 * b = f * f * D := by exact_mod_cast hab
    rw [hr]; linear_combination 4 * h0 + this
  have hden : (r.den : ℚ) ≠ 0 := by exact_mod_cast r.den_ne_zero
  have hrr : (r.num : ℚ) = r * r.den := by rw [Rat.mul_den_eq_num]
  apply hns r.num (f * r.den) (mul_ne_zero hf (by exact_mod_cast r.den_ne_zero))
  have : ((r.num : ℤ) : ℚ) ^ 2 = ((D * (f * r.den) ^ 2 : ℤ) : ℚ) := by
    push_cast; rw [hrr]; linear_combination (r.den : ℚ) ^ 2 * hr2
  exact_mod_cast this

theorem gq_irr {a b f D : ℤ} (hab : a * a - 4 * b = f * f * D) (hf : f ≠ 0)
    (hns : ∀ X Y : ℤ, Y ≠ 0 → X ^ 2 ≠ D * Y ^ 2) : Irreducible (gq a b) := by
  have hdeg : (gq a b).natDegree = 2 := by unfold gq; compute_degree!
  exact Polynomial.irreducible_of_degree_le_three_of_not_isRoot
    (by rw [hdeg]; exact Finset.mem_Icc.mpr ⟨by norm_num, by norm_num⟩)
    (fun x hx => eval_gq_ne hab hf hns x hx)

section Field

variable {a b f D : ℤ} [Fact (Irreducible (gq a b))]

theorem hroot : AdjoinRoot.root (gq a b) ^ 2 + (a : AdjoinRoot (gq a b)) * AdjoinRoot.root (gq a b) +
    (b : AdjoinRoot (gq a b)) = 0 := by
  have h : AdjoinRoot.mk (gq a b) (X ^ 2 + C (a : ℚ) * X + C (b : ℚ)) = 0 := AdjoinRoot.mk_self
  simp only [map_add, map_mul, map_pow, AdjoinRoot.mk_X, AdjoinRoot.mk_C] at h
  rw [← map_intCast (AdjoinRoot.of (gq a b)) a, ← map_intCast (AdjoinRoot.of (gq a b)) b]
  exact h

/-- `ω = (2θ + a)/f`, a square root of `D` in `K`. -/
noncomputable def ωK (a b f : ℤ) : AdjoinRoot (gq a b) :=
  (2 * AdjoinRoot.root (gq a b) + a) * AdjoinRoot.of (gq a b) ((f : ℚ)⁻¹)

theorem f_ωK (hf : f ≠ 0) : (f : AdjoinRoot (gq a b)) * ωK a b f = 2 * AdjoinRoot.root (gq a b) + a := by
  unfold ωK
  have h1 : (f : AdjoinRoot (gq a b)) * AdjoinRoot.of (gq a b) ((f : ℚ)⁻¹) = 1 := by
    rw [← map_intCast (AdjoinRoot.of (gq a b)) f, ← map_mul, mul_inv_cancel₀ (by exact_mod_cast hf),
      map_one]
  linear_combination (2 * AdjoinRoot.root (gq a b) + a) * h1

theorem ωK_sq (hab : a * a - 4 * b = f * f * D) (hf : f ≠ 0) :
    ωK a b f * ωK a b f = (D : AdjoinRoot (gq a b)) := by
  have h1 := f_ωK (a := a) (b := b) hf
  have h2 : (f : AdjoinRoot (gq a b)) * f * (ωK a b f * ωK a b f) = (f : AdjoinRoot (gq a b)) * f * D := by
    have e : (f : AdjoinRoot (gq a b)) * f * (ωK a b f * ωK a b f) =
        ((f : AdjoinRoot (gq a b)) * ωK a b f) * ((f : AdjoinRoot (gq a b)) * ωK a b f) := by ring
    rw [e, h1]
    have hab' : (a : AdjoinRoot (gq a b)) * a - 4 * b = f * f * D := by exact_mod_cast hab
    linear_combination 4 * hroot (a := a) (b := b) + hab'
  have hf0 : (f : AdjoinRoot (gq a b)) * f ≠ 0 := by
    have : (f : AdjoinRoot (gq a b)) ≠ 0 := by
      rw [← map_intCast (AdjoinRoot.of (gq a b)) f]
      exact (map_ne_zero (AdjoinRoot.of (gq a b))).mpr (by exact_mod_cast hf)
    exact mul_ne_zero this this
  exact mul_left_cancel₀ hf0 h2

/-- `ℤ[√D] → K`, `√D ↦ ω`. -/
noncomputable def ιK (hab : a * a - 4 * b = f * f * D) (hf : f ≠ 0) : Zsqrtd D →+* AdjoinRoot (gq a b) :=
  Zsqrtd.lift ⟨ωK a b f, ωK_sq hab hf⟩

theorem ιK_apply (hab : a * a - 4 * b = f * f * D) (hf : f ≠ 0) (z : Zsqrtd D) :
    ιK hab hf z = (z.re : AdjoinRoot (gq a b)) + (z.im : AdjoinRoot (gq a b)) * ωK a b f :=
  Zsqrtd.lift_apply_apply _ _

/-- `ι(α) = 2e²(x − θ)`. -/
theorem ιK_alpha (hab : a * a - 4 * b = f * f * D) (hf : f ≠ 0) {x : ℚ} {n e : ℤ}
    (hxe : x * (e : ℚ) ^ 2 = n) :
    ιK hab hf (alpha a f n e) =
      2 * (e : AdjoinRoot (gq a b)) ^ 2 * (AdjoinRoot.of (gq a b) x - AdjoinRoot.root (gq a b)) := by
  have hn : (n : AdjoinRoot (gq a b)) = AdjoinRoot.of (gq a b) x * (e : AdjoinRoot (gq a b)) ^ 2 := by
    have := congrArg (AdjoinRoot.of (gq a b)) hxe
    rw [map_mul, map_pow, map_intCast, map_intCast] at this
    exact this.symm
  rw [ιK_apply]
  simp only [alpha]
  push_cast
  linear_combination (-(e : AdjoinRoot (gq a b)) ^ 2) * f_ωK (a := a) (b := b) hf + 2 * hn

noncomputable def ev0 (a b : ℤ) : (Wc (a : ℚ) (b : ℚ)).A →+* ℚ :=
  AdjoinRoot.lift (RingHom.id ℚ) 0 (by
    show (Wc (a : ℚ) (b : ℚ)).f.eval 0 = 0
    rw [f_eq]; simp)

noncomputable def evK (a b : ℤ) : (Wc (a : ℚ) (b : ℚ)).A →+* AdjoinRoot (gq a b) :=
  AdjoinRoot.lift (AdjoinRoot.of (gq a b)) (AdjoinRoot.root (gq a b)) (by
    rw [f_eq, eval₂_mul, AdjoinRoot.eval₂_root, mul_zero])

omit [Fact (Irreducible (gq a b))] in
theorem ev0_mk (P : ℚ[X]) : ev0 a b (AdjoinRoot.mk (Wc (a : ℚ) (b : ℚ)).f P) = P.eval 0 :=
  AdjoinRoot.lift_mk _ P

omit [Fact (Irreducible (gq a b))] in
theorem evK_mk (P : ℚ[X]) : evK a b (AdjoinRoot.mk (Wc (a : ℚ) (b : ℚ)).f P) = AdjoinRoot.mk (gq a b) P := by
  rw [evK, AdjoinRoot.lift_mk, ← AdjoinRoot.aeval_eq, Polynomial.aeval_def, AdjoinRoot.algebraMap_eq]

/-- `Ψ : Aˣ/(Aˣ)² → ℚˣ/(ℚˣ)² × Kˣ/(Kˣ)²`. -/
noncomputable def Ψ (a b : ℤ) : (Wc (a : ℚ) (b : ℚ)).M →* Units.modPow ℚ 2 × Units.modPow (AdjoinRoot (gq a b)) 2 :=
  (Units.modPow.map (ev0 a b).toMonoidHom 2).prod (Units.modPow.map (evK a b).toMonoidHom 2)

omit [Fact (Irreducible (gq a b))] in
theorem coprime_X_g (hb : b ≠ 0) : IsCoprime (X : ℚ[X]) (gq a b) := by
  have hbQ : (b : ℚ) ≠ 0 := by exact_mod_cast hb
  refine ⟨-C (1 / (b : ℚ)) * (X + C (a : ℚ)), C (1 / (b : ℚ)), ?_⟩
  have e : -C (1 / (b : ℚ)) * (X + C (a : ℚ)) * X + C (1 / (b : ℚ)) * gq a b =
      C (1 / (b : ℚ)) * C (b : ℚ) := by
    unfold gq; ring
  rw [e, ← C_mul, one_div_mul_cancel hbQ, C_1]

/-- **`Ψ` is injective** (interpolation: `X` and `g` are coprime). -/
theorem Ψ_injective (hb : b ≠ 0) : Function.Injective (Ψ a b) := by
  refine (injective_iff_map_eq_one (Ψ a b)).mpr fun m hm => ?_
  induction m using QuotientGroup.induction_on with
  | H u =>
    simp only [Ψ, MonoidHom.prod_apply, Units.modPow.map_mk, Prod.mk_eq_one] at hm
    obtain ⟨h0, h1⟩ := hm
    rw [Units.modPow.mk_eq_one_iff_isSquare] at h0 h1 ⊢
    simp only [Units.coe_map, RingHom.toMonoidHom_eq_coe, MonoidHom.coe_ofClass] at h0 h1
    obtain ⟨P, hP⟩ := AdjoinRoot.mk_surjective (u : (Wc (a : ℚ) (b : ℚ)).A)
    rw [← hP] at h0 h1 ⊢
    rw [ev0_mk] at h0
    rw [evK_mk] at h1
    obtain ⟨s₀, hs₀⟩ := h0
    obtain ⟨s₁, hs₁⟩ := h1
    obtain ⟨Q, hQ⟩ := AdjoinRoot.mk_surjective s₁
    have hB : (b : ℚ) ≠ 0 := by exact_mod_cast hb
    set L : ℚ[X] := C (s₀ / (b : ℚ)) * gq a b + Q * (1 - C (1 / (b : ℚ)) * gq a b) with hL
    refine ⟨AdjoinRoot.mk (Wc (a : ℚ) (b : ℚ)).f L, ?_⟩
    rw [← map_mul, AdjoinRoot.mk_eq_mk, f_eq]
    apply IsCoprime.mul_dvd (coprime_X_g hb)
    · have hg0 : (gq a b).eval 0 = b := by simp [gq]
      have hL0 : L.eval 0 = s₀ := by
        rw [hL]
        simp only [eval_add, eval_mul, eval_C, eval_sub, eval_one, hg0]
        rw [div_mul_cancel₀ _ hB, one_div_mul_cancel hB, sub_self, mul_zero, add_zero]
      have hr : (P - L * L).IsRoot 0 := by
        rw [Polynomial.IsRoot.def]
        simp only [eval_sub, eval_mul, hL0, hs₀, sub_self]
      have := (Polynomial.dvd_iff_isRoot (p := P - L * L) (a := 0)).mpr hr
      simpa using this
    · rw [← AdjoinRoot.mk_eq_zero, map_sub, map_mul]
      have hLg : AdjoinRoot.mk (gq a b) L = s₁ := by
        rw [hL]
        simp only [map_add, map_mul, map_sub, map_one, AdjoinRoot.mk_self, mul_zero, zero_add,
          sub_zero, mul_one, hQ]
      rw [hs₁, hLg, sub_self]

/-- The class of `z` in `Kˣ/(Kˣ)²` (and `1` for `z = 0`). -/
noncomputable def clsK (z : AdjoinRoot (gq a b)) : Units.modPow (AdjoinRoot (gq a b)) 2 :=
  if hz : z = 0 then 1 else QuotientGroup.mk (Units.mk0 z hz)

theorem clsK_eq {u : (AdjoinRoot (gq a b))ˣ} {d w : AdjoinRoot (gq a b)} (hd : d ≠ 0) (hw : w ≠ 0)
    (h : (u : AdjoinRoot (gq a b)) = d * w ^ 2) :
    (QuotientGroup.mk u : Units.modPow (AdjoinRoot (gq a b)) 2) = clsK d := by
  rw [clsK, dite_eq_right hd, Units.modPow.mk_eq_mk_iff]
  refine ⟨(Units.mk0 w hw)⁻¹, Units.ext ?_⟩
  simp only [Units.val_mk0, Units.val_mul, Units.val_pow_eq_pow_val, Units.val_inv_eq_inv_val, h]
  field_simp

theorem clsK_one : clsK (a := a) (b := b) 1 = 1 := by
  rw [clsK, dite_eq_right one_ne_zero]
  exact (Units.modPow.mk_eq_one_iff_isSquare).mpr ⟨1, by simp⟩

theorem clsK_sq {w : AdjoinRoot (gq a b)} (hw : w ≠ 0) : clsK (a := a) (b := b) (w ^ 2) = 1 := by
  have h := clsK_eq (a := a) (b := b) (u := Units.mk0 (w ^ 2) (pow_ne_zero 2 hw)) (d := 1) one_ne_zero hw
    (by simp)
  rw [clsK_one] at h
  rw [clsK, dite_eq_right (pow_ne_zero 2 hw)]
  exact h

theorem Ψ_unit {z : (Wc (a : ℚ) (b : ℚ)).A} (hz : IsUnit z) :
    Ψ a b (hz.unit : (Wc (a : ℚ) (b : ℚ)).M) = (QuotientGroup.mk (Units.map (ev0 a b).toMonoidHom hz.unit),
      QuotientGroup.mk (Units.map (evK a b).toMonoidHom hz.unit)) := rfl

/-- `Ψ` of the class of `x − T`, from the descent data. -/
theorem Ψ_mk {x : ℚ} (hfx : (Wc (a : ℚ) (b : ℚ)).f.eval x ≠ 0) {d₀ w : ℚ} {δ v : AdjoinRoot (gq a b)}
    (hd₀ : d₀ ≠ 0) (hw : w ≠ 0) (hxw : x = d₀ * w ^ 2) (hδ : δ ≠ 0) (hv : v ≠ 0)
    (hxv : AdjoinRoot.of (gq a b) x - AdjoinRoot.root (gq a b) = δ * v ^ 2) :
    Ψ a b ((isUnit_mk_sub_X_of_eval_f_ne_zero hfx).unit : (Wc (a : ℚ) (b : ℚ)).M) = (cls d₀, clsK δ) := by
  have hev0 : ev0 a b (AdjoinRoot.mk (Wc (a : ℚ) (b : ℚ)).f (C x - X)) = d₀ * w ^ 2 := by
    rw [ev0_mk]; simp only [eval_sub, eval_C, eval_X, sub_zero]; exact hxw
  have hevK : evK a b (AdjoinRoot.mk (Wc (a : ℚ) (b : ℚ)).f (C x - X)) = δ * v ^ 2 := by
    rw [evK_mk, map_sub, AdjoinRoot.mk_C, AdjoinRoot.mk_X]; exact hxv
  have h1 : (QuotientGroup.mk (Units.map (ev0 a b).toMonoidHom (isUnit_mk_sub_X_of_eval_f_ne_zero hfx).unit) :
      Units.modPow ℚ 2) = cls d₀ :=
    cls_eq hd₀ hw (by rw [Units.coe_map, IsUnit.unit_spec]; exact hev0)
  have h2 : (QuotientGroup.mk (Units.map (evK a b).toMonoidHom (isUnit_mk_sub_X_of_eval_f_ne_zero hfx).unit) :
      Units.modPow (AdjoinRoot (gq a b)) 2) = clsK δ :=
    clsK_eq hδ hv (by rw [Units.coe_map, IsUnit.unit_spec]; exact hevK)
  rw [Ψ_unit, h1, h2]

end Field

/-! ### 6. Rank `0` -/

section Main

variable {c : QCert} (hc : c.check = true) (hP : ∀ p ∈ c.primes, p.Prime)
include hc hP

omit hP in
theorem hab_of : c.a * c.a - 4 * c.b = c.f * c.f * c.D := (facts hc).2.2.2.2.1

theorem hns_of : ∀ X Y : ℤ, Y ≠ 0 → X ^ 2 ≠ c.D * Y ^ 2 := by
  obtain ⟨-, -, -, hD1, -, -, -, hfD, hpD, -, -, -, -, -, -⟩ := facts hc
  have hsf := sqfree_of (fun p hp => hP p (hfD p hp).1) hpD (fun p hp => (hfD p hp).2.2)
  exact fun X Y hY => nonsq_of hD1 hsf Y.natAbs X Y le_rfl hY

theorem irr_of : Irreducible (gq c.a c.b) := gq_irr (hab_of hc) (facts hc).2.1 (hns_of hc hP)

end Main

/-- The image of `(d, k)` in `ℚˣ/(ℚˣ)² × Kˣ/(Kˣ)²`: `(d, 2kd·ι(η_d))`. -/
noncomputable def img (c : QCert) [Fact (Irreducible (gq c.a c.b))] (hab : c.a * c.a - 4 * c.b = c.f * c.f * c.D)
    (hf : c.f ≠ 0) (x : ℤ × ℤ) : Units.modPow ℚ 2 × Units.modPow (AdjoinRoot (gq c.a c.b)) 2 :=
  (cls x.1, clsK (2 * x.2 * x.1 * ιK hab hf (c.η x.1)))

open Classical in
/-- The image of `Ψ ∘ μ` lies in these classes. -/
noncomputable def Tset (c : QCert) [Fact (Irreducible (gq c.a c.b))] [(Wc (c.a : ℚ) (c.b : ℚ)).IsElliptic]
    (hab : c.a * c.a - 4 * c.b = c.f * c.f * c.D) (hf : c.f ≠ 0) :
    Finset (Units.modPow ℚ 2 × Units.modPow (AdjoinRoot (gq c.a c.b)) 2) :=
  insert (cls 1, clsK 1) (insert (Ψ c.a c.b ((Wc (c.a : ℚ) (c.b : ℚ)).μX 0)) (c.surv.map (img c hab hf)).toFinset)

open Classical in
theorem card_Tset (c : QCert) [Fact (Irreducible (gq c.a c.b))] [(Wc (c.a : ℚ) (c.b : ℚ)).IsElliptic] (hab : c.a * c.a - 4 * c.b = c.f * c.f * c.D)
    (hf : c.f ≠ 0) : (Tset c hab hf).card ≤ 2 + c.surv.length := by
  unfold Tset
  calc _ ≤ (insert (Ψ c.a c.b ((Wc (c.a : ℚ) (c.b : ℚ)).μX 0)) (c.surv.map (img c hab hf)).toFinset).card + 1 :=
        Finset.card_insert_le _ _
    _ ≤ ((c.surv.map (img c hab hf)).toFinset.card + 1) + 1 := by
        have := Finset.card_insert_le (Ψ c.a c.b ((Wc (c.a : ℚ) (c.b : ℚ)).μX 0))
          (c.surv.map (img c hab hf)).toFinset
        omega
    _ ≤ (c.surv.map (img c hab hf)).length + 2 := by
        have := List.toFinset_card_le (c.surv.map (img c hab hf)); omega
    _ = 2 + c.surv.length := by rw [List.length_map]; ring

theorem of_ne_zero {a b : ℤ} [Fact (Irreducible (gq a b))] {q : ℚ} (hq : q ≠ 0) :
    AdjoinRoot.of (gq a b) q ≠ 0 := (map_ne_zero (AdjoinRoot.of (gq a b))).mpr hq

theorem intK_ne_zero {a b : ℤ} [Fact (Irreducible (gq a b))] {z : ℤ} (hz : z ≠ 0) :
    (z : AdjoinRoot (gq a b)) ≠ 0 := by
  rw [← map_intCast (AdjoinRoot.of (gq a b))]
  exact of_ne_zero (by exact_mod_cast hz)

/-- No rational `x` is the root `θ`. -/
theorem of_sub_root_ne {a b f D : ℤ} [Fact (Irreducible (gq a b))] (hab : a * a - 4 * b = f * f * D)
    (hf : f ≠ 0) (hns : ∀ X Y : ℤ, Y ≠ 0 → X ^ 2 ≠ D * Y ^ 2) (x : ℚ) :
    AdjoinRoot.of (gq a b) x - AdjoinRoot.root (gq a b) ≠ 0 := by
  intro h0
  have h1 : AdjoinRoot.root (gq a b) = AdjoinRoot.of (gq a b) x := by linear_combination -h0
  have h2 := hroot (a := a) (b := b)
  rw [h1, ← map_intCast (AdjoinRoot.of (gq a b)) a, ← map_intCast (AdjoinRoot.of (gq a b)) b,
    ← map_pow, ← map_mul, ← map_add, ← map_add] at h2
  have h3 : x ^ 2 + (a : ℚ) * x + b = 0 := by
    by_contra hne
    exact of_ne_zero (a := a) (b := b) hne h2
  exact eval_gq_ne hab hf hns x (by rw [eval_gq]; exact h3)

open Classical in
/-- **The image of every point lies in `Tset`.** -/
theorem mem_Tset {c : QCert} (hc : c.check = true) (hP : ∀ p ∈ c.primes, p.Prime)
    [Fact (Irreducible (gq c.a c.b))] [(Wc (c.a : ℚ) (c.b : ℚ)).IsElliptic] (P : (Wc (c.a : ℚ) (c.b : ℚ)).Point) :
    Ψ c.a c.b (μ (Multiplicative.ofAdd P)) ∈ Tset c (hab_of hc) (facts hc).2.1 := by
  have hab := hab_of hc
  have hf := (facts hc).2.1
  have hns := hns_of hc hP
  rw [μ_apply]
  rcases P with _ | ⟨x, y, h⟩
  · have : Ψ c.a c.b (μ₀ (W := Wc (c.a : ℚ) (c.b : ℚ)) 0) = (cls 1, clsK 1) := by
      rw [μ₀_zero, map_one, cls_one, clsK_one]; rfl
    rw [show (0 : (Wc (c.a : ℚ) (c.b : ℚ)).Point) = .zero from rfl] at this
    rw [this]
    unfold Tset
    exact Finset.mem_insert_self _ _
  · rw [μ₀_some]
    by_cases hx0 : x = 0
    · subst hx0
      unfold Tset
      exact Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)
    · have hfx : (Wc (c.a : ℚ) (c.b : ℚ)).f.eval x ≠ 0 := by
        rw [f_eq, eval_mul, eval_X]
        exact mul_ne_zero hx0 (eval_gq_ne hab hf hns x)
      have hxy : y ^ 2 = x * (x ^ 2 + (c.a : ℚ) * x + c.b) := Wc_eq.mp h.1
      obtain ⟨n, e, u, d, N, hd, he, hu, hd0, hxe, hn, hne, hnorm, hN⟩ := stage1 hc hP hxy hx0
      have hN0 : N ≠ 0 := by
        rintro rfl
        rw [norm_alpha] at hnorm
        apply hns (2 * n + c.a * e ^ 2) (c.f * e ^ 2) (mul_ne_zero hf (pow_ne_zero 2 he))
        linear_combination hnorm
      obtain ⟨k, hl, hk0, β, hβ⟩ := stage2 hc hP hd he hd0 hne hn hnorm hN0
      have hE := List.all_eq_true.mp (eta_of hc) d hd
      simp only [Bool.and_eq_true, and_assoc, bne_iff_ne, ne_eq, beq_iff_eq] at hE
      obtain ⟨hc0, hnormη, -, -⟩ := hE
      set E := c.etaE d with hEdef
      have hη : (c.η d) * star (c.η d) = ((d * E.c ^ 2 : ℤ) : Zsqrtd c.D) := by
        rw [← Zsqrtd.norm_eq_mul_conj]; congr 1
        rw [Zsqrtd.norm_def]; simp only [QCert.η]; rw [← hEdef]; linear_combination hnormη
      set ι := ιK hab hf with hιdef
      set Ke := AdjoinRoot (gq c.a c.b)
      have hK : 2 * (e : Ke) ^ 2 * (k : Ke) * (AdjoinRoot.of (gq c.a c.b) x - AdjoinRoot.root (gq c.a c.b)) *
          ι (star (c.η d)) = ι β ^ 2 := by
        have := congrArg ι hβ
        rw [map_mul, map_mul, map_pow, ιK_alpha hab hf hxe, map_intCast] at this
        linear_combination this
      have hιη : ι (star (c.η d)) * ι (c.η d) = ((d * E.c ^ 2 : ℤ) : Ke) := by
        rw [← map_mul, mul_comm, hη, map_intCast]
      have hxv0 := of_sub_root_ne hab hf hns x
      have he' : (e : Ke) ≠ 0 := intK_ne_zero he
      have hk' : (k : Ke) ≠ 0 := intK_ne_zero hk0
      have hd' : (d : Ke) ≠ 0 := intK_ne_zero hd0
      have hc' : (E.c : Ke) ≠ 0 := intK_ne_zero hc0
      have h2' : (2 : Ke) ≠ 0 := by exact_mod_cast intK_ne_zero (a := c.a) (b := c.b) (two_ne_zero (α := ℤ))
      set δ : Ke := 2 * k * d * ι (c.η d) with hδdef
      set v : Ke := ι β / (2 * k * d * e * E.c) with hvdef
      have hxv : AdjoinRoot.of (gq c.a c.b) x - AdjoinRoot.root (gq c.a c.b) = δ * v ^ 2 := by
        rw [hδdef, hvdef]
        have h3 : 2 * (e : Ke) ^ 2 * (k : Ke) * (AdjoinRoot.of (gq c.a c.b) x - AdjoinRoot.root (gq c.a c.b)) *
            ((d : Ke) * (E.c : Ke) ^ 2) = ι β ^ 2 * ι (c.η d) := by
          have e2 : ((d * E.c ^ 2 : ℤ) : Ke) = (d : Ke) * (E.c : Ke) ^ 2 := by push_cast; ring
          rw [← e2, ← hιη, ← hK]; ring
        field_simp
        linear_combination h3
      have hδ : δ ≠ 0 := by
        intro h0; apply hxv0; rw [hxv, h0, zero_mul]
      have hv : v ≠ 0 := by
        intro h0; apply hxv0; rw [hxv, h0]; ring
      have hw : (u : ℚ) / e ≠ 0 := div_ne_zero (by exact_mod_cast hu) (by exact_mod_cast he)
      have hxw : x = (d : ℚ) * ((u : ℚ) / e) ^ 2 := by
        have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he
        have : x * (e : ℚ) ^ 2 = (d : ℚ) * (u : ℚ) ^ 2 := by rw [hxe, hn]; push_cast; ring
        field_simp
        linear_combination this
      rw [μX_of_eval_f_ne_zero hfx, Ψ_mk hfx (by exact_mod_cast hd0) hw hxw hδ hv hxv]
      -- the listed classes
      unfold QCert.listed at hl
      simp only [Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true, beq_iff_eq] at hl
      rcases hl with ⟨y, hy, hy1, hy2⟩ | ⟨hd1, t, ht, htk⟩
      · have : (cls (d : ℚ), clsK (a := c.a) (b := c.b) δ) = img c hab hf y := by
          simp only [img, hy1, hy2, hδdef, hιdef]
        rw [this]
        unfold Tset
        apply Finset.mem_insert_of_mem
        apply Finset.mem_insert_of_mem
        rw [List.mem_toFinset]
        exact List.mem_map.mpr ⟨y, hy, rfl⟩
      · -- a trivial class: `d = 1`, `η₁ = 1`, `2k` a square or `D` times a square
        have hs := surv_of hc
        unfold QCert.checkSurv at hs
        simp only [Bool.and_eq_true, and_assoc, beq_iff_eq, decide_eq_true_eq, List.all_eq_true, bne_iff_ne,
          ne_eq] at hs
        obtain ⟨-, h1, h2, htr⟩ := hs
        have hη1 : ι (c.η 1) = 1 := by
          rw [hιdef, ιK_apply]; simp only [QCert.η, h1, h2]; push_cast; ring
        obtain ⟨hr0, hrt⟩ := htr t ht
        have hδ1 : δ = 2 * (t.1 : Ke) := by
          rw [hδdef, hd1, hη1, ← htk]; push_cast; ring
        have hcl : clsK (a := c.a) (b := c.b) δ = 1 := by
          rw [hδ1]
          by_cases hb : t.2.2 = true
          · rw [ite_eq_left hb] at hrt
            have hω0 : ωK c.a c.b c.f ≠ 0 := by
              intro h0
              have := ωK_sq (a := c.a) (b := c.b) hab hf
              rw [h0, zero_mul] at this
              exact intK_ne_zero (a := c.a) (b := c.b) (facts hc).2.2.1 this.symm
            have : 2 * (t.1 : Ke) = (ωK c.a c.b c.f * (t.2.1 : Ke)) ^ 2 := by
              have e1 : ((2 * t.1 : ℤ) : Ke) = ((c.D * t.2.1 * t.2.1 : ℤ) : Ke) := by rw [beq_iff_eq.mp hrt]
              push_cast at e1
              rw [mul_pow, sq (ωK c.a c.b c.f), ωK_sq hab hf]
              linear_combination e1
            rw [this, clsK_sq (mul_ne_zero hω0 (intK_ne_zero hr0))]
          · rw [ite_eq_right hb] at hrt
            have : 2 * (t.1 : Ke) = ((t.2.1 : Ke)) ^ 2 := by
              have e1 : ((2 * t.1 : ℤ) : Ke) = ((t.2.1 * t.2.1 : ℤ) : Ke) := by rw [beq_iff_eq.mp hrt]
              push_cast at e1
              linear_combination e1
            rw [this, clsK_sq (intK_ne_zero hr0)]
        have he1 : (cls ((d : ℤ) : ℚ), clsK (a := c.a) (b := c.b) δ) = (cls 1, clsK 1) := by
          rw [hcl, clsK_one, hd1, Int.cast_one]
        rw [he1]
        unfold Tset
        exact Finset.mem_insert_self _ _

/-- `E(ℚ)[2]` has two elements. -/
theorem card_two_torsion {a b f D : ℤ} (hab : a * a - 4 * b = f * f * D) (hf : f ≠ 0)
    (hns : ∀ X Y : ℤ, Y ≠ 0 → X ^ 2 ≠ D * Y ^ 2) [(Wc (a : ℚ) (b : ℚ)).IsElliptic] :
    Nat.card (nsmulAddMonoidHom (α := (Wc (a : ℚ) (b : ℚ)).Point) 2).ker = 2 := by
  have hroots : Nat.card {x : ℚ // (Wc (a : ℚ) (b : ℚ)).f.eval x = 0} = 1 := by
    have : {x : ℚ // (Wc (a : ℚ) (b : ℚ)).f.eval x = 0} ≃ ({0} : Finset ℚ) := by
      refine Equiv.subtypeEquivRight fun x => ?_
      rw [f_eq, eval_mul, eval_X, Finset.mem_singleton]
      constructor
      · intro hx
        rcases mul_eq_zero.mp hx with h | h
        · exact h
        · exact absurd h (eval_gq_ne hab hf hns x)
      · rintro rfl; simp
    rw [Nat.card_congr this, Nat.card_eq_fintype_card, Fintype.card_coe]
    simp
  rw [card_ker_nsmul_two, hroots]

/-- **Rank `0` from a certificate**: if `c.check = true` and the numbers of `c.primes` are prime, then
`E : y² = x(x² + c.a·x + c.b)` has `rank E(ℚ) = 0`. -/
theorem finrank_eq_zero_of_cert (c : QCert) (hc : c.check = true) (hP : ∀ p ∈ c.primes, p.Prime) :
    Module.finrank ℤ (Wc (c.a : ℚ) (c.b : ℚ)).Point = 0 := by
  have : Fact (Irreducible (gq c.a c.b)) := ⟨irr_of hc hP⟩
  have hab := hab_of hc
  have hf := (facts hc).2.1
  have hD0 := (facts hc).2.2.1
  have hns := hns_of hc hP
  have good : Good (c.a : ℚ) (c.b : ℚ) := by
    refine ⟨by exact_mod_cast (facts hc).1, ?_⟩
    have : ((c.a : ℚ)) ^ 2 - 4 * c.b = ((c.f * c.f * c.D : ℤ) : ℚ) := by
      rw [← hab]; push_cast; ring
    rw [this]
    exact_mod_cast mul_ne_zero (mul_ne_zero hf hf) hD0
  have : (Wc (c.a : ℚ) (c.b : ℚ)).IsElliptic := LeanRank.RankZeroMaps.Wc_isElliptic good
  have : IsAddFG (Wc (c.a : ℚ) (c.b : ℚ)).Point := fg_point_of_numberField
  have hlen : c.surv.length ≤ 1 := by
    have hs := surv_of hc
    unfold QCert.checkSurv at hs
    simp only [Bool.and_eq_true, and_assoc, decide_eq_true_eq] at hs
    exact hs.1
  have hcard : Nat.card (μ (W := Wc (c.a : ℚ) (c.b : ℚ))).range ≤ 3 := by
    classical
    have hmem : ∀ m ∈ (μ (W := Wc (c.a : ℚ) (c.b : ℚ))).range, Ψ c.a c.b m ∈ Tset c hab hf := by
      rintro _ ⟨P, rfl⟩
      exact mem_Tset hc hP (Multiplicative.toAdd P)
    have hinj : Function.Injective
        (fun m : (μ (W := Wc (c.a : ℚ) (c.b : ℚ))).range => (⟨Ψ c.a c.b m, hmem m m.2⟩ : Tset c hab hf)) := by
      intro m m' hmm
      exact Subtype.ext (Ψ_injective (facts hc).1 (congrArg Subtype.val hmm))
    calc Nat.card (μ (W := Wc (c.a : ℚ) (c.b : ℚ))).range ≤ Nat.card (Tset c hab hf) :=
          Nat.card_le_card_of_injective _ hinj
      _ = (Tset c hab hf).card := by rw [Nat.card_eq_fintype_card, Fintype.card_coe]
      _ ≤ 2 + c.surv.length := card_Tset c hab hf
      _ ≤ 3 := by omega
  have h := card_range_μ (W := Wc (c.a : ℚ) (c.b : ℚ))
  rw [card_two_torsion hab hf hns] at h
  rw [h] at hcard
  by_contra hr
  have := Nat.le_self_pow hr 2
  omega

/-- **`E(ℚ)` is finite.** -/
theorem finite_of_cert (c : QCert) (hc : c.check = true) (hP : ∀ p ∈ c.primes, p.Prime) :
    Finite (Wc (c.a : ℚ) (c.b : ℚ)).Point := by
  have good : Good (c.a : ℚ) (c.b : ℚ) := by
    refine ⟨by exact_mod_cast (facts hc).1, ?_⟩
    have : ((c.a : ℚ)) ^ 2 - 4 * c.b = ((c.f * c.f * c.D : ℤ) : ℚ) := by
      rw [← hab_of hc]; push_cast; ring
    rw [this]
    exact_mod_cast mul_ne_zero (mul_ne_zero (facts hc).2.1 (facts hc).2.1) (facts hc).2.2.1
  have : (Wc (c.a : ℚ) (c.b : ℚ)).IsElliptic := LeanRank.RankZeroMaps.Wc_isElliptic good
  have : IsAddFG (Wc (c.a : ℚ) (c.b : ℚ)).Point := fg_point_of_numberField
  have ht : Module.IsTorsion ℤ (Wc (c.a : ℚ) (c.b : ℚ)).Point :=
    Module.finrank_eq_zero_iff_isTorsion.mp (finrank_eq_zero_of_cert c hc hP)
  apply AddCommGroup.finite_of_fg_isAddTorsion
  intro P
  obtain ⟨a, ha⟩ := @ht P
  exact isOfFinAddOrder_iff_zsmul_eq_zero.mpr
    ⟨a, nonZeroDivisors.coe_ne_zero a, by rwa [Submonoid.smul_def] at ha⟩

end LeanRank.QuadCert

#print axioms LeanRank.QuadCert.sqfree_of
#print axioms LeanRank.QuadCert.nonsq_of
#print axioms LeanRank.QuadCert.stage1
#print axioms LeanRank.QuadCert.stage2
#print axioms LeanRank.QuadCert.gq_irr
#print axioms LeanRank.QuadCert.ωK_sq
#print axioms LeanRank.QuadCert.ιK_alpha
#print axioms LeanRank.QuadCert.Ψ_injective
#print axioms LeanRank.QuadCert.mem_Tset
#print axioms LeanRank.QuadCert.card_two_torsion
#print axioms LeanRank.QuadCert.finrank_eq_zero_of_cert
#print axioms LeanRank.QuadCert.finite_of_cert
