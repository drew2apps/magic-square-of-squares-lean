-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Tree

/-!
# 4-descent, part 7: the local tests on natural-number residues

Written by an AI model (LR78); not read by a person.

The kernel computes `Nat` arithmetic with GMP, but every `Int` operation costs it many reduction steps. The tests
of `Tree.lean` only look at the forms modulo `p^R` (`R = 2N + 1`), so here they are recomputed on the residues of
the coefficients (`RCond.of`, natural numbers below `p^R`): `splKillR`, `nrmKillR`, `ramKillR`, `treeAR`,
`treeTopR`, `maskKillR`, `tabPTestR`. Each is proved to imply its `Int` original (`…_imp`), so soundness
(`Spec.runR_sound`) comes from the soundness of `Tree.lean`; nothing about the leaves is proved again.
-/

open LeanRank.GaussDescent (qrI pmA pmA_modEq)

namespace LeanRank.QF78

/-! ### Residues -/

/-- `z mod P` as a natural number. -/
def rz (P : ℕ) (z : ℤ) : ℕ := (z % (P : ℤ)).toNat

theorem rz_modEq {P : ℕ} (hP : 0 < P) (z : ℤ) : ((rz P z : ℕ) : ℤ) ≡ z [ZMOD P] := by
  unfold rz
  rw [Int.toNat_of_nonneg (Int.emod_nonneg _ (by exact_mod_cast hP.ne'))]
  exact Int.mod_modEq z P

theorem natCast_emod_eq_zero_iff {n M : ℕ} : (n : ℤ) % (M : ℤ) = 0 ↔ n % M = 0 := by
  rw [← Int.natCast_mod]; exact Int.natCast_eq_zero

/-- Divisibility by `M ∣ P` is read off a residue modulo `P`. -/
theorem emod_zero_iff_of_modEq {M P : ℕ} (hMP : M ∣ P) {x : ℤ} {n : ℕ} (h : (n : ℤ) ≡ x [ZMOD P]) :
    x % (M : ℤ) = 0 ↔ n % M = 0 := by
  have h2 := h.of_dvd (Int.natCast_dvd_natCast.mpr hMP)
  unfold Int.ModEq at h2
  rw [← h2]; exact natCast_emod_eq_zero_iff

/-- Euler's test on a natural number. -/
def qrNat (p U : ℕ) : Bool := (U % p) ^ ((p - 1) / 2) % p == 1

theorem qrI_eq_qrNat {p : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) {u : ℤ} {U : ℕ}
    (h : (U : ℤ) ≡ u [ZMOD p]) : qrI p u = qrNat p U := by
  have hc := pmA_modEq (p : ℤ) 64 (u % p) ((p - 1) / 2) 1 hp64
  rw [one_mul] at hc
  unfold Int.ModEq at hc h
  have key : (((U % p) ^ ((p - 1) / 2) % p : ℕ) : ℤ) = (u % p) ^ ((p - 1) / 2) % p := by
    rw [← h]; push_cast; rfl
  unfold qrI qrNat
  rw [hc, ← key, Bool.eq_iff_iff, beq_iff_eq, beq_iff_eq]
  constructor <;> intro h' <;> exact_mod_cast h'

/-! ### Valuations -/

def vpN (p : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | f + 1, n => if n % p == 0 then vpN p f (n / p) + 1 else 0

def isValN (p v n : ℕ) : Bool := n % p ^ v == 0 && n / p ^ v % p != 0

theorem div_modEq {p : ℕ} (hp : 0 < p) {R : ℕ} {x : ℤ} {n : ℕ} (h : (n : ℤ) ≡ x [ZMOD (p : ℤ) ^ (R + 1)])
    (hx : (p : ℤ) ∣ x) (hn : p ∣ n) : ((n / p : ℕ) : ℤ) ≡ x / p [ZMOD (p : ℤ) ^ R] := by
  have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne'
  obtain ⟨a, rfl⟩ := hx
  obtain ⟨b, rfl⟩ := hn
  rw [Nat.mul_div_cancel_left _ hp, Int.mul_ediv_cancel_left _ hp0]
  rw [Int.modEq_iff_dvd] at h ⊢
  push_cast at h
  rw [show (p : ℤ) * a - p * b = p * (a - b) by ring, pow_succ'] at h
  exact (mul_dvd_mul_iff_left hp0).mp h

theorem vp_eq_vpN {p : ℕ} (hp : 0 < p) :
    ∀ (f R : ℕ) (x : ℤ) (n : ℕ), f ≤ R → (n : ℤ) ≡ x [ZMOD (p : ℤ) ^ R] → vp p f x = vpN p f n := by
  intro f
  induction f with
  | zero => intro R x n _ _; rfl
  | succ f ih =>
    intro R x n hf h
    obtain ⟨R', rfl⟩ : ∃ R', R = R' + 1 := ⟨R - 1, by omega⟩
    have h1 : (n : ℤ) ≡ x [ZMOD (p : ℤ)] := h.of_dvd (dvd_pow_self _ (by omega))
    have key : x % (p : ℤ) = 0 ↔ n % p = 0 := emod_zero_iff_of_modEq (dvd_refl p) h1
    simp only [vp, vpN]
    by_cases hn : n % p = 0
    · have hx : x % (p : ℤ) = 0 := key.mpr hn
      rw [if_pos (by simpa using hx), if_pos (by simpa using hn)]
      congr 1
      exact ih R' _ _ (by omega) (div_modEq hp h (Int.dvd_of_emod_eq_zero hx) (Nat.dvd_of_mod_eq_zero hn))
    · have hx : ¬ x % (p : ℤ) = 0 := fun h' => hn (key.mp h')
      rw [if_neg (by simpa using hx), if_neg (by simpa using hn)]

/-- `p^(v+1) ∣ x` is read off `x / p^v` (when `p^v ∣ x`). -/
theorem ediv_emod_zero_iff {p : ℕ} (hp : 0 < p) {v : ℕ} {x : ℤ} (hx : (p : ℤ) ^ v ∣ x) :
    x / (p : ℤ) ^ v % p = 0 ↔ (p : ℤ) ^ (v + 1) ∣ x := by
  have hp0 : (p : ℤ) ^ v ≠ 0 := pow_ne_zero _ (by exact_mod_cast hp.ne')
  obtain ⟨y, rfl⟩ := hx
  rw [Int.mul_ediv_cancel_left _ hp0, pow_succ, mul_dvd_mul_iff_left hp0]
  exact ⟨Int.dvd_of_emod_eq_zero, Int.emod_eq_zero_of_dvd⟩

theorem nat_div_mod_zero_iff {p : ℕ} (hp : 0 < p) {v n : ℕ} (hn : p ^ v ∣ n) :
    n / p ^ v % p = 0 ↔ p ^ (v + 1) ∣ n := by
  obtain ⟨y, rfl⟩ := hn
  rw [Nat.mul_div_cancel_left _ (pow_pos hp v), pow_succ, Nat.mul_dvd_mul_iff_left (pow_pos hp v)]
  exact ⟨Nat.dvd_of_mod_eq_zero, Nat.mod_eq_zero_of_dvd⟩

/-- The `p`-part above `p^v` of `x` and of a residue `n ≡ x (mod p^R)`, `v < R`, agree modulo `p`. -/
theorem ediv_modEq {p : ℕ} (hp : 0 < p) {v R : ℕ} (hvR : v < R) {x : ℤ} {n : ℕ}
    (h : (n : ℤ) ≡ x [ZMOD (p : ℤ) ^ R]) (hx : (p : ℤ) ^ v ∣ x) (hn : p ^ v ∣ n) :
    ((n / p ^ v : ℕ) : ℤ) ≡ x / (p : ℤ) ^ v [ZMOD p] := by
  have hp0 : (p : ℤ) ^ v ≠ 0 := pow_ne_zero _ (by exact_mod_cast hp.ne')
  obtain ⟨a, rfl⟩ := hx
  obtain ⟨b, rfl⟩ := hn
  rw [Nat.mul_div_cancel_left _ (pow_pos hp v), Int.mul_ediv_cancel_left _ hp0]
  rw [Int.modEq_iff_dvd] at h ⊢
  push_cast at h
  have h' : (p : ℤ) ^ (v + 1) ∣ (p : ℤ) ^ v * (a - b) := by
    rw [show (p : ℤ) ^ v * (a - b) = (p : ℤ) ^ v * a - (p : ℤ) ^ v * b by ring]
    exact (pow_dvd_pow _ (by omega)).trans h
  rw [pow_succ] at h'
  exact (mul_dvd_mul_iff_left hp0).mp h'

/-! ### Residue conditions -/

/-- A condition with its data reduced modulo `P`: `D`, `−D mod P`, `(D / p) mod P`, the six coefficients. -/
structure RCond where
  D : ℤ
  nD : ℕ
  Dq : ℕ
  a₁ : ℕ
  b₁ : ℕ
  c₁ : ℕ
  a₂ : ℕ
  b₂ : ℕ
  c₂ : ℕ

def RCond.of (p P : ℕ) (C : Cond) : RCond :=
  ⟨C.D, rz P (-C.D), rz P (C.D / p), rz P C.z₁.a, rz P C.z₁.b, rz P C.z₁.c, rz P C.z₂.a, rz P C.z₂.b,
    rz P C.z₂.c⟩

def e0N (a b c x : ℕ) : ℕ := a * (x * x) + b * x + c
def e1N (a b x q : ℕ) : ℕ := q * (2 * a * x + b)
def e2N (a q : ℕ) : ℕ := q * q * a

theorem e0N_modEq {P : ℕ} {F : BQF} {a b c : ℕ} (ha : (a : ℤ) ≡ F.a [ZMOD P]) (hb : (b : ℤ) ≡ F.b [ZMOD P])
    (hc : (c : ℤ) ≡ F.c [ZMOD P]) (x : ℕ) : ((e0N a b c x : ℕ) : ℤ) ≡ F.e0 x [ZMOD P] := by
  unfold e0N BQF.e0; push_cast
  exact ((ha.mul_right _).add (hb.mul_right _)).add hc

theorem e1N_modEq {P : ℕ} {F : BQF} {a b : ℕ} (ha : (a : ℤ) ≡ F.a [ZMOD P]) (hb : (b : ℤ) ≡ F.b [ZMOD P])
    (x q : ℕ) : ((e1N a b x q : ℕ) : ℤ) ≡ F.e1 x q [ZMOD P] := by
  unfold e1N BQF.e1; push_cast
  exact (((ha.mul_left _).mul_right _).add hb).mul_left _

theorem e2N_modEq {P : ℕ} {F : BQF} {a : ℕ} (ha : (a : ℤ) ≡ F.a [ZMOD P]) (q : ℕ) :
    ((e2N a q : ℕ) : ℤ) ≡ F.e2 q [ZMOD P] := by
  unfold e2N BQF.e2; push_cast
  exact ha.mul_left _

/-! ### The leaves on residues -/

def splKillR (p N a b c x q : ℕ) : Bool :=
  let e := e0N a b c x
  let v := vpN p N e
  decide (v < N) && isValN p v e && e1N a b x q % p ^ (v + 1) == 0 && e2N a q % p ^ (v + 1) == 0 &&
    (v % 2 == 1 || !qrNat p (e / p ^ v))

theorem vpN_le (p : ℕ) : ∀ (f n : ℕ), vpN p f n ≤ f := by
  intro f
  induction f with
  | zero => intro n; simp [vpN]
  | succ f ih =>
    intro n
    simp only [vpN]
    split
    · have := ih (n / p); omega
    · omega

/-- Divisibility by `p^j`, `j ≤ R`, of a value and of its residue. -/
theorem emod_pow_iff {p R j : ℕ} (hjR : j ≤ R) {x : ℤ} {n : ℕ} (h : (n : ℤ) ≡ x [ZMOD (p : ℤ) ^ R]) :
    x % (p : ℤ) ^ j = 0 ↔ n % p ^ j = 0 := by
  have hP : ((p ^ R : ℕ) : ℤ) = (p : ℤ) ^ R := by push_cast; rfl
  have h' : (n : ℤ) ≡ x [ZMOD ((p ^ R : ℕ) : ℤ)] := by rw [hP]; exact h
  have := emod_zero_iff_of_modEq (x := x) (n := n) (pow_dvd_pow p hjR) h'
  push_cast at this; exact this

/-- `isVal` on a residue modulo `p^R`, `v < R`. -/
theorem isVal_of_isValN {p R v : ℕ} (hp : 0 < p) (hvR : v < R) {x : ℤ} {n : ℕ}
    (h : (n : ℤ) ≡ x [ZMOD (p : ℤ) ^ R]) (hv : isValN p v n = true) : isVal p v x = true ∧ (p : ℤ) ^ v ∣ x := by
  simp only [isValN, Bool.and_eq_true, beq_iff_eq, bne_iff_ne, ne_eq] at hv
  have hxv : (p : ℤ) ^ v ∣ x := Int.dvd_of_emod_eq_zero ((emod_pow_iff (show v ≤ R by omega) h).mpr hv.1)
  refine ⟨?_, hxv⟩
  simp only [isVal, Bool.and_eq_true, beq_iff_eq, bne_iff_ne, ne_eq]
  refine ⟨Int.emod_eq_zero_of_dvd hxv, fun h0 => ?_⟩
  have := (ediv_emod_zero_iff hp hxv).mp h0
  have h3 := (emod_pow_iff (show v + 1 ≤ R by omega) h).mp (Int.emod_eq_zero_of_dvd this)
  exact hv.2 ((nat_div_mod_zero_iff hp (Nat.dvd_of_mod_eq_zero hv.1)).mpr (Nat.dvd_of_mod_eq_zero h3))

theorem splKillR_imp {p N : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) {E : BQF} {a b c x q : ℕ}
    (ha : (a : ℤ) ≡ E.a [ZMOD (p : ℤ) ^ N]) (hb : (b : ℤ) ≡ E.b [ZMOD (p : ℤ) ^ N])
    (hc : (c : ℤ) ≡ E.c [ZMOD (p : ℤ) ^ N]) (h : splKillR p N a b c x q = true) :
    splKill p N E x q = true := by
  have hP : ((p ^ N : ℕ) : ℤ) = (p : ℤ) ^ N := by push_cast; rfl
  rw [← hP] at ha hb hc
  have he := e0N_modEq ha hb hc x
  have h1 := e1N_modEq ha hb x q
  have h2 := e2N_modEq ha q
  rw [hP] at he h1 h2
  simp only [splKillR, Bool.and_eq_true, decide_eq_true_eq, Bool.or_eq_true, beq_iff_eq,
    Bool.not_eq_true'] at h
  obtain ⟨⟨⟨⟨hv, hval⟩, h11⟩, h22⟩, hq⟩ := h
  have hvp : vp p N (E.e0 x) = vpN p N (e0N a b c x) := vp_eq_vpN hp N N _ _ le_rfl he
  obtain ⟨hvalI, hxv⟩ := isVal_of_isValN hp hv he hval
  have hval' := hval
  simp only [isValN, Bool.and_eq_true, beq_iff_eq] at hval'
  simp only [splKill, Bool.and_eq_true, decide_eq_true_eq, Bool.or_eq_true, beq_iff_eq,
    Bool.not_eq_true', hvp]
  refine ⟨⟨⟨⟨hv, hvalI⟩, (emod_pow_iff hv h1).mpr h11⟩, (emod_pow_iff hv h2).mpr h22⟩, ?_⟩
  rcases hq with hq | hq
  · exact Or.inl hq
  · right
    rw [qrI_eq_qrNat hp hp64 (ediv_modEq hp hv he hxv (Nat.dvd_of_mod_eq_zero hval'.1))]
    exact hq

def nrmKillR (p : ℕ) (fuel : ℕ) (r : RCond) (x q : ℕ) : Bool :=
  let a0 := e0N r.a₁ r.b₁ r.c₁ x
  let b0 := e0N r.a₂ r.b₂ r.c₂ x
  let v := min (vpN p fuel a0) (vpN p fuel b0)
  let a := a0 / p ^ v
  let b := b0 / p ^ v
  let P := p ^ (v + 1)
  r.D % p != 0 && a0 % p ^ v == 0 && b0 % p ^ v == 0 && (a % p != 0 || b % p != 0) &&
    e1N r.a₁ r.b₁ x q % P == 0 && e2N r.a₁ q % P == 0 && e1N r.a₂ r.b₂ x q % P == 0 && e2N r.a₂ q % P == 0 &&
    (v % 2 == 1 || ((a * a + r.nD * (b * b)) % p != 0 && !qrNat p (a * a + r.nD * (b * b))))

/-- The residue data of `RCond.of` are congruent to the data of the condition. -/
structure RData (p R : ℕ) (C : Cond) (x q : ℕ) : Prop where
  e₁ : ((e0N (rz (p ^ R) C.z₁.a) (rz (p ^ R) C.z₁.b) (rz (p ^ R) C.z₁.c) x : ℕ) : ℤ) ≡ C.z₁.e0 x [ZMOD (p : ℤ) ^ R]
  e₂ : ((e0N (rz (p ^ R) C.z₂.a) (rz (p ^ R) C.z₂.b) (rz (p ^ R) C.z₂.c) x : ℕ) : ℤ) ≡ C.z₂.e0 x [ZMOD (p : ℤ) ^ R]
  f₁ : ((e1N (rz (p ^ R) C.z₁.a) (rz (p ^ R) C.z₁.b) x q : ℕ) : ℤ) ≡ C.z₁.e1 x q [ZMOD (p : ℤ) ^ R]
  f₂ : ((e1N (rz (p ^ R) C.z₂.a) (rz (p ^ R) C.z₂.b) x q : ℕ) : ℤ) ≡ C.z₂.e1 x q [ZMOD (p : ℤ) ^ R]
  g₁ : ((e2N (rz (p ^ R) C.z₁.a) q : ℕ) : ℤ) ≡ C.z₁.e2 q [ZMOD (p : ℤ) ^ R]
  g₂ : ((e2N (rz (p ^ R) C.z₂.a) q : ℕ) : ℤ) ≡ C.z₂.e2 q [ZMOD (p : ℤ) ^ R]
  nD : ((rz (p ^ R) (-C.D) : ℕ) : ℤ) ≡ -C.D [ZMOD (p : ℤ) ^ R]
  Dq : ((rz (p ^ R) (C.D / p) : ℕ) : ℤ) ≡ C.D / p [ZMOD (p : ℤ) ^ R]

theorem rdata {p : ℕ} (hp : 0 < p) (R : ℕ) (C : Cond) (x q : ℕ) : RData p R C x q := by
  have hPR : 0 < p ^ R := pow_pos hp R
  have hP : ((p ^ R : ℕ) : ℤ) = (p : ℤ) ^ R := by push_cast; rfl
  have m := fun z => rz_modEq hPR z
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> rw [← hP]
  · exact e0N_modEq (m _) (m _) (m _) x
  · exact e0N_modEq (m _) (m _) (m _) x
  · exact e1N_modEq (m _) (m _) x q
  · exact e1N_modEq (m _) (m _) x q
  · exact e2N_modEq (m _) q
  · exact e2N_modEq (m _) q
  · exact m _
  · exact m _

theorem nrmKillR_imp {p R fuel : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) (hfR : fuel < R) {C : Cond}
    {x q : ℕ} (h : nrmKillR p fuel (RCond.of p (p ^ R) C) x q = true) : nrmKill p fuel C x q = true := by
  obtain ⟨de₁, de₂, df₁, df₂, dg₁, dg₂, dnD, _⟩ := rdata hp R C x q
  have hv₁ := vp_eq_vpN hp fuel R _ _ hfR.le de₁
  have hv₂ := vp_eq_vpN hp fuel R _ _ hfR.le de₂
  simp only [nrmKillR, RCond.of, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne, ne_eq,
    Bool.not_eq_true'] at h
  simp only [nrmKill, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne, ne_eq, Bool.not_eq_true', hv₁, hv₂]
  set A0 := e0N (rz (p ^ R) C.z₁.a) (rz (p ^ R) C.z₁.b) (rz (p ^ R) C.z₁.c) x with hA0
  set B0 := e0N (rz (p ^ R) C.z₂.a) (rz (p ^ R) C.z₂.b) (rz (p ^ R) C.z₂.c) x with hB0
  have hvle : min (vpN p fuel A0) (vpN p fuel B0) ≤ fuel := (min_le_left _ _).trans (vpN_le p fuel _)
  set v := min (vpN p fuel A0) (vpN p fuel B0) with hv
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨hD, ha0⟩, hb0⟩, hab⟩, k11⟩, k12⟩, k21⟩, k22⟩, hc⟩ := h
  have hvR : v < R := by omega
  have hvd : v + 1 ≤ R := hvR
  have hxa : (p : ℤ) ^ v ∣ C.z₁.e0 x := Int.dvd_of_emod_eq_zero ((emod_pow_iff hvR.le de₁).mpr ha0)
  have hxb : (p : ℤ) ^ v ∣ C.z₂.e0 x := Int.dvd_of_emod_eq_zero ((emod_pow_iff hvR.le de₂).mpr hb0)
  have ea := ediv_modEq hp hvR de₁ hxa (Nat.dvd_of_mod_eq_zero ha0)
  have eb := ediv_modEq hp hvR de₂ hxb (Nat.dvd_of_mod_eq_zero hb0)
  have hD' : ((rz (p ^ R) (-C.D) : ℕ) : ℤ) ≡ -C.D [ZMOD p] := dnD.of_dvd (dvd_pow_self _ (by omega))
  have eu : (((A0 / p ^ v) * (A0 / p ^ v) + rz (p ^ R) (-C.D) * ((B0 / p ^ v) * (B0 / p ^ v)) : ℕ) : ℤ) ≡
      C.z₁.e0 x / (p : ℤ) ^ v * (C.z₁.e0 x / (p : ℤ) ^ v) - C.D * (C.z₂.e0 x / (p : ℤ) ^ v * (C.z₂.e0 x / (p : ℤ) ^ v))
      [ZMOD p] := by
    simp only [Nat.cast_add, Nat.cast_mul]
    have := (ea.mul ea).add (hD'.mul (eb.mul eb))
    rw [show C.z₁.e0 x / (p : ℤ) ^ v * (C.z₁.e0 x / (p : ℤ) ^ v) - C.D * (C.z₂.e0 x / (p : ℤ) ^ v * (C.z₂.e0 x / (p : ℤ) ^ v))
      = C.z₁.e0 x / (p : ℤ) ^ v * (C.z₁.e0 x / (p : ℤ) ^ v) + -C.D * (C.z₂.e0 x / (p : ℤ) ^ v * (C.z₂.e0 x / (p : ℤ) ^ v))
      by ring]
    exact this
  refine ⟨⟨⟨⟨⟨⟨⟨⟨hD, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩
  · exact Int.emod_eq_zero_of_dvd hxa
  · exact Int.emod_eq_zero_of_dvd hxb
  · rcases hab with h | h
    · left; intro h0; exact h ((emod_zero_iff_of_modEq (dvd_refl p) ea).mp h0)
    · right; intro h0; exact h ((emod_zero_iff_of_modEq (dvd_refl p) eb).mp h0)
  · exact (emod_pow_iff hvd df₁).mpr k11
  · exact (emod_pow_iff hvd dg₁).mpr k12
  · exact (emod_pow_iff hvd df₂).mpr k21
  · exact (emod_pow_iff hvd dg₂).mpr k22
  · rcases hc with hc | ⟨hu, hq⟩
    · exact Or.inl hc
    · right
      refine ⟨fun h0 => hu ((emod_zero_iff_of_modEq (dvd_refl p) eu).mp h0), ?_⟩
      rw [qrI_eq_qrNat hp hp64 eu]; exact hq

def ramKillR (p : ℕ) (fuel : ℕ) (r : RCond) (x q : ℕ) : Bool :=
  let a0 := e0N r.a₁ r.b₁ r.c₁ x
  let b0 := e0N r.a₂ r.b₂ r.c₂ x
  let w := vpN p fuel a0
  let j := vpN p fuel b0
  let Pw := p ^ (w + 1)
  let Pj := p ^ (j + 1)
  r.D % p == 0 && r.Dq % p != 0 &&
    ((isValN p w a0 && e1N r.a₁ r.b₁ x q % Pw == 0 && e2N r.a₁ q % Pw == 0 &&
        !qrNat p (a0 / p ^ w * r.Dq ^ (w % 2))) ||
      (isValN p j b0 && a0 % Pj == 0 && e1N r.a₁ r.b₁ x q % Pj == 0 && e2N r.a₁ q % Pj == 0 &&
        e1N r.a₂ r.b₂ x q % Pj == 0 && e2N r.a₂ q % Pj == 0))

theorem ramKillR_imp {p R fuel : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) (hfR : fuel < R) {C : Cond}
    {x q : ℕ} (h : ramKillR p fuel (RCond.of p (p ^ R) C) x q = true) : ramKill p fuel C x q = true := by
  obtain ⟨de₁, de₂, df₁, df₂, dg₁, dg₂, _, dDq⟩ := rdata hp R C x q
  have hw := vp_eq_vpN hp fuel R _ _ hfR.le de₁
  have hj := vp_eq_vpN hp fuel R _ _ hfR.le de₂
  simp only [ramKillR, RCond.of, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne, ne_eq,
    Bool.not_eq_true'] at h
  simp only [ramKill, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne, ne_eq, Bool.not_eq_true', hw, hj]
  set A0 := e0N (rz (p ^ R) C.z₁.a) (rz (p ^ R) C.z₁.b) (rz (p ^ R) C.z₁.c) x with hA0
  set B0 := e0N (rz (p ^ R) C.z₂.a) (rz (p ^ R) C.z₂.b) (rz (p ^ R) C.z₂.c) x with hB0
  have hwle := vpN_le p fuel A0
  have hjle := vpN_le p fuel B0
  set w := vpN p fuel A0 with hwd
  set j := vpN p fuel B0 with hjd
  obtain ⟨⟨hD, hDq⟩, h⟩ := h
  have hDq' : ((rz (p ^ R) (C.D / p) : ℕ) : ℤ) ≡ C.D / p [ZMOD p] := dDq.of_dvd (dvd_pow_self _ (by omega))
  refine ⟨⟨hD, fun h0 => hDq ((emod_zero_iff_of_modEq (dvd_refl p) hDq').mp h0)⟩, ?_⟩
  rcases h with ⟨⟨⟨hv, k1⟩, k2⟩, hq⟩ | ⟨⟨⟨⟨⟨hv, k0⟩, k1⟩, k2⟩, k3⟩, k4⟩
  · left
    obtain ⟨hval, hxw⟩ := isVal_of_isValN hp (by omega) de₁ hv
    have hv' := hv
    simp only [isValN, Bool.and_eq_true, beq_iff_eq] at hv'
    have ea := ediv_modEq hp (by omega) de₁ hxw (Nat.dvd_of_mod_eq_zero hv'.1)
    have eu : ((A0 / p ^ w * rz (p ^ R) (C.D / p) ^ (w % 2) : ℕ) : ℤ) ≡
        C.z₁.e0 x / (p : ℤ) ^ w * (C.D / p) ^ (w % 2) [ZMOD p] := by
      simp only [Nat.cast_mul, Nat.cast_pow]; exact ea.mul (hDq'.pow _)
    refine ⟨⟨⟨hval, ?_⟩, ?_⟩, ?_⟩
    · exact (emod_pow_iff (by omega) df₁).mpr k1
    · exact (emod_pow_iff (by omega) dg₁).mpr k2
    · rw [qrI_eq_qrNat hp hp64 eu]; exact hq
  · right
    obtain ⟨hval, _⟩ := isVal_of_isValN hp (by omega) de₂ hv
    refine ⟨⟨⟨⟨⟨hval, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩
    · exact (emod_pow_iff (by omega) de₁).mpr k0
    · exact (emod_pow_iff (by omega) df₁).mpr k1
    · exact (emod_pow_iff (by omega) dg₁).mpr k2
    · exact (emod_pow_iff (by omega) df₂).mpr k3
    · exact (emod_pow_iff (by omega) dg₂).mpr k4

/-- The split leaf on residues: the embedding `z₁ + ρ z₂` modulo `p^N`. -/
def condKillR (ctx : Ctx) (p : ℕ) (r : RCond) (x q : ℕ) : Bool :=
  ramKillR p (2 * ctx.N) r x q || nrmKillR p ctx.N r x q ||
    match rhoOf r.D p ctx.rhos with
    | some ρ =>
        splKillR p ctx.N ((r.a₁ + rz (p ^ ctx.N) ρ * r.a₂) % p ^ ctx.N) ((r.b₁ + rz (p ^ ctx.N) ρ * r.b₂) % p ^ ctx.N)
          ((r.c₁ + rz (p ^ ctx.N) ρ * r.c₂) % p ^ ctx.N) x q ||
        splKillR p ctx.N ((r.a₁ + rz (p ^ ctx.N) (-ρ) * r.a₂) % p ^ ctx.N)
          ((r.b₁ + rz (p ^ ctx.N) (-ρ) * r.b₂) % p ^ ctx.N) ((r.c₁ + rz (p ^ ctx.N) (-ρ) * r.c₂) % p ^ ctx.N) x q
    | none => false

theorem emb_coef_modEq {p N R : ℕ} (hp : 0 < p) (hNR : N ≤ R) (u v : ℤ) (ρ : ℤ) :
    (((rz (p ^ R) u + rz (p ^ N) ρ * rz (p ^ R) v) % p ^ N : ℕ) : ℤ) ≡ (u + ρ * v) % (p : ℤ) ^ N
      [ZMOD (p : ℤ) ^ N] := by
  have hPN : 0 < p ^ N := pow_pos hp N
  have hPR : 0 < p ^ R := pow_pos hp R
  have hd : ((p ^ N : ℕ) : ℤ) ∣ ((p ^ R : ℕ) : ℤ) := Int.natCast_dvd_natCast.mpr (pow_dvd_pow p hNR)
  have hu := (rz_modEq hPR u).of_dvd hd
  have hv := (rz_modEq hPR v).of_dvd hd
  have hρ := rz_modEq hPN ρ
  have hP : ((p ^ N : ℕ) : ℤ) = (p : ℤ) ^ N := by push_cast; rfl
  rw [← hP]
  push_cast
  exact ((Int.mod_modEq _ _).trans (hu.add (hρ.mul hv))).trans (Int.mod_modEq _ _).symm

theorem condKillR_imp {p : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) {ctx : Ctx} {C : Cond} {x q : ℕ}
    (h : condKillR ctx p (RCond.of p (p ^ (2 * ctx.N + 1)) C) x q = true) : condKill ctx p C x q = true := by
  unfold condKillR at h
  unfold condKill
  simp only [Bool.or_eq_true] at h ⊢
  rcases h with (h | h) | h
  · exact Or.inl (Or.inl (ramKillR_imp hp hp64 (by omega) h))
  · exact Or.inl (Or.inr (nrmKillR_imp hp hp64 (by omega) h))
  · right
    simp only [RCond.of] at h
    cases hρ : rhoOf C.D p ctx.rhos with
    | none => simp [hρ] at h
    | some ρ =>
      simp only [hρ, Bool.or_eq_true] at h ⊢
      have hNR : ctx.N ≤ 2 * ctx.N + 1 := by omega
      rcases h with h | h
      · left
        exact splKillR_imp hp hp64 (emb_coef_modEq hp hNR _ _ ρ) (emb_coef_modEq hp hNR _ _ ρ)
          (emb_coef_modEq hp hNR _ _ ρ) h
      · right
        exact splKillR_imp hp hp64 (emb_coef_modEq hp hNR _ _ (-ρ)) (emb_coef_modEq hp hNR _ _ (-ρ))
          (emb_coef_modEq hp hNR _ _ (-ρ)) h

/-! ### Trees on residues -/

def killAtR (ctx : Ctx) (p : ℕ) (rs : List RCond) (x q : ℕ) : Bool :=
  rs.any fun r => condKillR ctx p r x q

def treeAR (ctx : Ctx) (p : ℕ) (rs : List RCond) : ℕ → ℕ → ℕ → Bool
  | 0, x, k => killAtR ctx p rs x (p ^ k)
  | f + 1, x, k => killAtR ctx p rs x (p ^ k) ||
      (List.range p).all fun t => treeAR ctx p rs f (x + p ^ k * t) (k + 1)

theorem killAtR_imp {p : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) {ctx : Ctx} {cs : List Cond} {x k : ℕ}
    (h : killAtR ctx p (cs.map (RCond.of p (p ^ (2 * ctx.N + 1)))) x (p ^ k) = true) :
    killAt ctx p cs x ((p : ℤ) ^ k) = true := by
  unfold killAtR at h
  unfold killAt
  rw [List.any_map] at h
  obtain ⟨C, hC, hk⟩ := List.any_eq_true.mp h
  refine List.any_eq_true.mpr ⟨C, hC, ?_⟩
  have := condKillR_imp hp hp64 hk
  push_cast at this
  exact this

theorem treeAR_imp {p : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) {ctx : Ctx} {cs : List Cond} :
    ∀ (f x k : ℕ), treeAR ctx p (cs.map (RCond.of p (p ^ (2 * ctx.N + 1)))) f x k = true →
      treeA ctx p cs f x k = true := by
  intro f
  induction f with
  | zero => intro x k h; exact killAtR_imp hp hp64 h
  | succ f ih =>
    intro x k h
    simp only [treeAR, treeA, Bool.or_eq_true, List.all_eq_true, List.mem_range] at h ⊢
    rcases h with h | h
    · exact Or.inl (killAtR_imp hp hp64 h)
    · right
      intro t ht
      have := ih _ _ (h t ht)
      push_cast at this
      exact this

def treeTopR (ctx : Ctx) (p fuel : ℕ) (cs : List Cond) : Bool :=
  (List.range p).all (fun x => treeAR ctx p (cs.map (RCond.of p (p ^ (2 * ctx.N + 1)))) fuel x 1) &&
    treeAR ctx p ((cs.map Cond.swap).map (RCond.of p (p ^ (2 * ctx.N + 1)))) fuel 0 1

theorem treeTopR_imp {p : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) {ctx : Ctx} {cs : List Cond}
    {fuel : ℕ} (h : treeTopR ctx p fuel cs = true) : treeTop ctx p fuel cs = true := by
  simp only [treeTopR, treeTop, Bool.and_eq_true, List.all_eq_true, List.mem_range] at h ⊢
  refine ⟨fun x hx => treeAR_imp hp hp64 fuel x 1 (h.1 x hx), ?_⟩
  have := treeAR_imp hp hp64 fuel 0 1 h.2
  simpa using this

/-! ### The 2-adic tables on residues -/

def evN (a b c x y : ℕ) : ℕ := a * (x * x) + b * (x * y) + c * (y * y)

def maskKillR (ctx : Ctx) (M : ℕ) (r : RCond) (x y : ℕ) : Bool :=
  match maskOf r.D M ctx.masks with
  | some mask => !mask.testBit (M * (evN r.a₁ r.b₁ r.c₁ x y % M) + evN r.a₂ r.b₂ r.c₂ x y % M)
  | none => false

theorem evN_modEq {M : ℕ} {F : BQF} {a b c : ℕ} (ha : (a : ℤ) ≡ F.a [ZMOD M]) (hb : (b : ℤ) ≡ F.b [ZMOD M])
    (hc : (c : ℤ) ≡ F.c [ZMOD M]) (x y : ℕ) : ((evN a b c x y : ℕ) : ℤ) ≡ F.ev x y [ZMOD M] := by
  unfold evN BQF.ev; push_cast
  exact ((ha.mul_right _).add (hb.mul_right _)).add (hc.mul_right _)

theorem keyM_eq {M : ℕ} (hM : 0 < M) {X Y : ℤ} {n m : ℕ} (hX : (n : ℤ) ≡ X [ZMOD M]) (hY : (m : ℤ) ≡ Y [ZMOD M]) :
    keyM M X Y = M * (n % M) + m % M := by
  unfold keyM
  unfold Int.ModEq at hX hY
  rw [← hX, ← hY, ← Int.natCast_mod, ← Int.natCast_mod]
  push_cast
  rfl

theorem maskKillR_eq {M : ℕ} (hM : 0 < M) (p : ℕ) (ctx : Ctx) (C : Cond) (x y : ℕ) :
    maskKillR ctx M (RCond.of p M C) x y = maskKill ctx M C x y := by
  have m := fun z => rz_modEq hM z
  unfold maskKillR maskKill
  simp only [RCond.of]
  rw [keyM_eq hM (evN_modEq (m _) (m _) (m _) x y) (evN_modEq (m _) (m _) (m _) x y)]
  rfl

def tabPTestR (ctx : Ctx) (p M : ℕ) (cs : List Cond) : Bool :=
  (List.range M).all (fun x => cs.any fun C => maskKillR ctx M (RCond.of p M C) x 1) &&
    (List.range M).all (fun y => y % p != 0 || cs.any fun C => maskKillR ctx M (RCond.of p M C) 1 y)

theorem tabPTestR_eq {p M : ℕ} (hM : 0 < M) (ctx : Ctx) (cs : List Cond) :
    tabPTestR ctx p M cs = tabPTest ctx p M cs := by
  unfold tabPTestR tabPTest
  simp only [maskKillR_eq hM]
  rfl

/-! ### The tests -/

def Spec.runR (ctx : Ctx) (cs : List Cond) : Spec → Bool
  | .none => false
  | .tab p M => Spec.run ctx cs (.tab p M)
  | .tree p fuel => decide (p ∈ ctx.primes) && p != 2 && decide ((p - 1) / 2 < 2 ^ 64) && treeTopR ctx p fuel cs
  | .tabP p j => decide (p ∈ ctx.primes) && decide (0 < j) && tabPTestR ctx p (p ^ j) cs

theorem Spec.runR_sound {ctx : Ctx} (hctx : ctx.Valid) {cs : List Cond} {T : Spec}
    (h : T.runR ctx cs = true) {r s : ℤ} (hrs : IsCoprime r s) (hC : ∀ C ∈ cs, C.Holds r s) : False := by
  cases T with
  | none => exact Bool.false_ne_true h
  | tab p M => exact Spec.run_sound (T := .tab p M) hctx h hrs hC
  | tree p fuel =>
    simp only [Spec.runR, Bool.and_eq_true, decide_eq_true_eq, bne_iff_ne, ne_eq] at h
    obtain ⟨⟨⟨hp, hp2⟩, hp64⟩, h⟩ := h
    have hpp := hctx.1 p hp
    exact treeTop_sound hctx hpp hp2 hp64 (treeTopR_imp hpp.pos hp64 h) hrs hC
  | tabP p j =>
    simp only [Spec.runR, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨hp, hj⟩, h⟩ := h
    have hpp := hctx.1 p hp
    rw [tabPTestR_eq (pow_pos hpp.pos j)] at h
    exact tabPTest_sound hctx hpp hj h hrs hC

end LeanRank.QF78

#print axioms LeanRank.QF78.splKillR_imp
#print axioms LeanRank.QF78.nrmKillR_imp
#print axioms LeanRank.QF78.ramKillR_imp
#print axioms LeanRank.QF78.condKillR_imp
#print axioms LeanRank.QF78.treeTopR_imp
#print axioms LeanRank.QF78.tabPTestR_eq
#print axioms LeanRank.QF78.Spec.runR_sound
