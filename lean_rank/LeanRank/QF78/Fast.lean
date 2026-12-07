-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Chunk
import LeanRank.QF78.TreeR

/-!
# 4-descent, part 6: the same checks, cheaper for the kernel

Written by an AI model (LR78); not read by a person.

The coset checks of `Coset.lean`, cheaper for the kernel, with the same soundness:
* the tests run on natural-number residues (`Spec.runR`, `TreeR.lean`; sound by `Spec.runR_sound`);
* survivors are the classes whose test is `.none` (`survOf`), so no list of classes is searched;
* `qrN`: Euler's test by `Nat.pow` (`qrN_eq`: equal to the repository's `qrI`; used by the forge script).
-/

open LeanRank.GaussDescent (qrI pmA pmA_modEq)
open LeanRank.RankZeroGen (classesOf prods)

namespace LeanRank.QF78

/-- Euler's test by `Nat.pow`: `(z mod p)^((p−1)/2) ≡ 1 (mod p)`. -/
def qrN (p : ℕ) (z : ℤ) : Bool := (z % (p : ℤ)).toNat ^ ((p - 1) / 2) % p == 1

theorem qrN_eq {p : ℕ} (hp : 0 < p) (hp64 : (p - 1) / 2 < 2 ^ 64) (z : ℤ) : qrN p z = qrI p z := by
  have hc := pmA_modEq (p : ℤ) 64 (z % p) ((p - 1) / 2) 1 hp64
  rw [one_mul] at hc
  unfold Int.ModEq at hc
  have h0 : (0 : ℤ) ≤ z % p := Int.emod_nonneg _ (by exact_mod_cast hp.ne')
  have key : (((z % (p : ℤ)).toNat ^ ((p - 1) / 2) % p : ℕ) : ℤ) = (z % p) ^ ((p - 1) / 2) % p := by
    push_cast [Int.toNat_of_nonneg h0] <;> rfl
  unfold qrN qrI
  rw [hc, ← key]
  rw [Bool.eq_iff_iff, beq_iff_eq, beq_iff_eq]
  constructor <;> intro h <;> exact_mod_cast h

/-! ### Survivors marked by `.none` -/

def Spec.isNone : Spec → Bool
  | .none => true
  | _ => false

/-- One class: a survivor (`.none`), or the test refutes its condition. -/
def gSc (ctx : Ctx) (F : FieldData) (x : ℤ × Spec) : Bool :=
  x.2.isNone || x.2.runR ctx [F.cond x.1]

def checkSc (ctx : Ctx) (F : FieldData) (sp : List Spec) : Bool :=
  (classesOf F.S).length == sp.length && ((classesOf F.S).zip sp).all (gSc ctx F)

/-- The survivors of a list of tests. -/
def survOf {α : Type} (l : List (α × Spec)) : List α :=
  l.filterMap fun x => if x.2.isNone then some x.1 else none

theorem mem_survOf {α : Type} {l : List (α × Spec)} {a : α} {T : Spec} (h : (a, T) ∈ l)
    (hn : T.isNone = true) : a ∈ survOf l := by
  simp only [survOf, List.mem_filterMap]
  exact ⟨(a, T), h, by simp [hn]⟩

def gPc (ctx : Ctx) (F G : FieldData) (x : (ℤ × ℤ) × Spec) : Bool :=
  x.2.isNone || x.2.runR ctx [F.cond x.1.1, G.cond x.1.2]

def checkPc (ctx : Ctx) (F G : FieldData) (L₁ L₂ : List ℤ) (sp : List Spec) : Bool :=
  (prodL L₁ L₂).length == sp.length && ((prodL L₁ L₂).zip sp).all (gPc ctx F G)

/-- A natural-number code of an integer (`2k` or `2|k| + 1`): pairs of classes are compared as codes. -/
def zc (k : ℤ) : ℕ := if 0 ≤ k then 2 * k.toNat else 2 * (-k).toNat + 1

def zcP (p : ℤ × ℤ) : ℕ × ℕ := (zc p.1, zc p.2)

def g3c (ctx : Ctx) (F G H : FieldData) (C₁₃ C₂₃ : List (ℕ × ℕ)) (x : ((ℤ × ℤ) × ℤ) × Spec) : Bool :=
  !(decide ((zc x.1.1.1, zc x.1.2) ∈ C₁₃) && decide ((zc x.1.1.2, zc x.1.2) ∈ C₂₃)) ||
    x.2.runR ctx [F.cond x.1.1.1, G.cond x.1.1.2, H.cond x.1.2]

def check3c (ctx : Ctx) (F G H : FieldData) (L₁₂ : List (ℤ × ℤ)) (L₃ : List ℤ) (C₁₃ C₂₃ : List (ℕ × ℕ))
    (sp : List Spec) : Bool :=
  (prodL L₁₂ L₃).length == sp.length && ((prodL L₁₂ L₃).zip sp).all (g3c ctx F G H C₁₃ C₂₃)

theorem checkSc_of {ctx : Ctx} {F : FieldData} {sp : List Spec}
    (hl : (classesOf F.S).length = sp.length) (h : ((classesOf F.S).zip sp).all (gSc ctx F) = true) :
    checkSc ctx F sp = true := by
  unfold checkSc; rw [hl, beq_self_eq_true, Bool.true_and]; exact h

theorem checkPc_of {ctx : Ctx} {F G : FieldData} {L₁ L₂ : List ℤ} {sp : List Spec}
    (hl : (prodL L₁ L₂).length = sp.length) (h : ((prodL L₁ L₂).zip sp).all (gPc ctx F G) = true) :
    checkPc ctx F G L₁ L₂ sp = true := by
  unfold checkPc; rw [hl, beq_self_eq_true, Bool.true_and]; exact h

theorem check3c_of {ctx : Ctx} {F G H : FieldData} {L₁₂ : List (ℤ × ℤ)} {L₃ : List ℤ}
    {C₁₃ C₂₃ : List (ℕ × ℕ)} {sp : List Spec}
    (hl : (prodL L₁₂ L₃).length = sp.length)
    (h : ((prodL L₁₂ L₃).zip sp).all (g3c ctx F G H C₁₃ C₂₃) = true) :
    check3c ctx F G H L₁₂ L₃ C₁₃ C₂₃ sp = true := by
  unfold check3c; rw [hl, beq_self_eq_true, Bool.true_and]; exact h

section Sound

variable {ctx : Ctx} (hctx : ctx.Valid) {r s : ℤ} (hrs : IsCoprime r s)
include hctx hrs

theorem checkSc_sound {F : FieldData} {sp : List Spec} (h : checkSc ctx F sp = true) {k : ℤ}
    (hk : k ∈ classesOf F.S) (hC : (F.cond k).Holds r s) : k ∈ survOf ((classesOf F.S).zip sp) := by
  simp only [checkSc, Bool.and_eq_true, beq_iff_eq, List.all_eq_true] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 hk
  have h' := h.2 _ hT
  simp only [gSc, Bool.or_eq_true] at h'
  rcases h' with hn | hr
  · exact mem_survOf hT hn
  · exact (Spec.runR_sound hctx hr hrs (by simpa using hC)).elim

theorem checkPc_sound {F G : FieldData} {L₁ L₂ : List ℤ} {sp : List Spec}
    (h : checkPc ctx F G L₁ L₂ sp = true) {k₁ k₂ : ℤ} (h₁ : k₁ ∈ L₁) (h₂ : k₂ ∈ L₂)
    (hC₁ : (F.cond k₁).Holds r s) (hC₂ : (G.cond k₂).Holds r s) :
    (k₁, k₂) ∈ survOf ((prodL L₁ L₂).zip sp) := by
  simp only [checkPc, Bool.and_eq_true, beq_iff_eq, List.all_eq_true] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 (mem_prodL.mpr ⟨h₁, h₂⟩)
  have h' := h.2 _ hT
  simp only [gPc, Bool.or_eq_true] at h'
  rcases h' with hn | hr
  · exact mem_survOf hT hn
  · refine (Spec.runR_sound hctx hr hrs ?_).elim
    intro C hC
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
    rcases hC with rfl | rfl
    · exact hC₁
    · exact hC₂

theorem check3c_sound {F G H : FieldData} {L₁₂ : List (ℤ × ℤ)} {L₃ : List ℤ} {C₁₃ C₂₃ : List (ℕ × ℕ)}
    {sp : List Spec} (h : check3c ctx F G H L₁₂ L₃ C₁₃ C₂₃ sp = true) {k₁ k₂ k₃ : ℤ}
    (h₁₂ : (k₁, k₂) ∈ L₁₂) (h₃ : k₃ ∈ L₃) (h₁₃ : (zc k₁, zc k₃) ∈ C₁₃) (h₂₃ : (zc k₂, zc k₃) ∈ C₂₃)
    (hC₁ : (F.cond k₁).Holds r s) (hC₂ : (G.cond k₂).Holds r s) (hC₃ : (H.cond k₃).Holds r s) : False := by
  simp only [check3c, Bool.and_eq_true, beq_iff_eq, List.all_eq_true] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 (mem_prodL.mpr ⟨h₁₂, h₃⟩)
  have h' := h.2 _ hT
  simp only [g3c, Bool.or_eq_true] at h'
  rcases h' with hn | hr
  · simp [h₁₃, h₂₃] at hn
  · refine Spec.runR_sound hctx hr hrs ?_
    intro C hC
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
    rcases hC with rfl | rfl | rfl
    · exact hC₁
    · exact hC₂
    · exact hC₃

end Sound

/-! ### The cosets -/

theorem noPt1c {e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ} (hK : Conic e₂ e₃ d₁ d₂ p₀ p₁ p₂) {ctx : Ctx} (hctx : ctx.Valid)
    {F : FieldData} (hF : F.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂)) {sp : List Spec}
    (h : checkSc ctx F sp = true) (hL : survOf ((classesOf F.S).zip sp) = []) :
    NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  obtain ⟨r, s, Y, hrs, hY⟩ := map_quartic hK.hP hK.hp₂ hK.hd₁ hK.hns hK.hG0 hu hv hw
  obtain ⟨k, hk, hC⟩ := FieldData.step hF hrs hY
  have := checkSc_sound hctx hrs h hk hC
  rw [hL] at this
  simp at this

theorem noPt2c {e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ} (hK : Conic e₂ e₃ d₁ d₂ p₀ p₁ p₂) {ctx : Ctx} (hctx : ctx.Valid)
    {F G : FieldData} (hF : F.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂)) (hG : G.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    {L₁ L₂ : List ℤ} {sp₁ sp₂ sp₁₂ : List Spec}
    (h₁ : checkSc ctx F sp₁ = true) (hL₁ : survOf ((classesOf F.S).zip sp₁) = L₁)
    (h₂ : checkSc ctx G sp₂ = true) (hL₂ : survOf ((classesOf G.S).zip sp₂) = L₂)
    (h₁₂ : checkPc ctx F G L₁ L₂ sp₁₂ = true) (hL₁₂ : survOf ((prodL L₁ L₂).zip sp₁₂) = []) :
    NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  obtain ⟨r, s, Y, hrs, hY⟩ := map_quartic hK.hP hK.hp₂ hK.hd₁ hK.hns hK.hG0 hu hv hw
  obtain ⟨k₁, hk₁, hC₁⟩ := FieldData.step hF hrs hY
  obtain ⟨k₂, hk₂, hC₂⟩ := FieldData.step hG hrs hY
  have m₁ := checkSc_sound hctx hrs h₁ hk₁ hC₁
  have m₂ := checkSc_sound hctx hrs h₂ hk₂ hC₂
  rw [hL₁] at m₁
  rw [hL₂] at m₂
  have := checkPc_sound hctx hrs h₁₂ m₁ m₂ hC₁ hC₂
  rw [hL₁₂] at this
  simp at this

theorem noPt3c {e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ} (hK : Conic e₂ e₃ d₁ d₂ p₀ p₁ p₂) {ctx : Ctx} (hctx : ctx.Valid)
    {F G H : FieldData} (hF : F.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂)) (hG : G.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    (hH : H.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    {L₁ L₂ L₃ : List ℤ} {L₁₂ L₁₃ L₂₃ : List (ℤ × ℤ)} {C₁₃ C₂₃ : List (ℕ × ℕ)}
    {sp₁ sp₂ sp₃ sp₁₂ sp₁₃ sp₂₃ sp₁₂₃ : List Spec}
    (h₁ : checkSc ctx F sp₁ = true) (hL₁ : survOf ((classesOf F.S).zip sp₁) = L₁)
    (h₂ : checkSc ctx G sp₂ = true) (hL₂ : survOf ((classesOf G.S).zip sp₂) = L₂)
    (h₃ : checkSc ctx H sp₃ = true) (hL₃ : survOf ((classesOf H.S).zip sp₃) = L₃)
    (h₁₂ : checkPc ctx F G L₁ L₂ sp₁₂ = true) (hL₁₂ : survOf ((prodL L₁ L₂).zip sp₁₂) = L₁₂)
    (h₁₃ : checkPc ctx F H L₁ L₃ sp₁₃ = true) (hL₁₃ : survOf ((prodL L₁ L₃).zip sp₁₃) = L₁₃)
    (h₂₃ : checkPc ctx G H L₂ L₃ sp₂₃ = true) (hL₂₃ : survOf ((prodL L₂ L₃).zip sp₂₃) = L₂₃)
    (hC₁₃ : L₁₃.map zcP = C₁₃) (hC₂₃ : L₂₃.map zcP = C₂₃)
    (h₁₂₃ : check3c ctx F G H L₁₂ L₃ C₁₃ C₂₃ sp₁₂₃ = true) :
    NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  obtain ⟨r, s, Y, hrs, hY⟩ := map_quartic hK.hP hK.hp₂ hK.hd₁ hK.hns hK.hG0 hu hv hw
  obtain ⟨k₁, hk₁, hC₁⟩ := FieldData.step hF hrs hY
  obtain ⟨k₂, hk₂, hC₂⟩ := FieldData.step hG hrs hY
  obtain ⟨k₃, hk₃, hC₃⟩ := FieldData.step hH hrs hY
  have m₁ := checkSc_sound hctx hrs h₁ hk₁ hC₁
  have m₂ := checkSc_sound hctx hrs h₂ hk₂ hC₂
  have m₃ := checkSc_sound hctx hrs h₃ hk₃ hC₃
  rw [hL₁] at m₁
  rw [hL₂] at m₂
  rw [hL₃] at m₃
  have m₁₂ := checkPc_sound hctx hrs h₁₂ m₁ m₂ hC₁ hC₂
  have m₁₃ := checkPc_sound hctx hrs h₁₃ m₁ m₃ hC₁ hC₃
  have m₂₃ := checkPc_sound hctx hrs h₂₃ m₂ m₃ hC₂ hC₃
  rw [hL₁₂] at m₁₂
  rw [hL₁₃] at m₁₃
  rw [hL₂₃] at m₂₃
  have c₁₃ : (zc k₁, zc k₃) ∈ C₁₃ := hC₁₃ ▸ List.mem_map_of_mem (f := zcP) m₁₃
  have c₂₃ : (zc k₂, zc k₃) ∈ C₂₃ := hC₂₃ ▸ List.mem_map_of_mem (f := zcP) m₂₃
  exact check3c_sound hctx hrs h₁₂₃ m₁₂ m₃ c₁₃ c₂₃ hC₁ hC₂ hC₃

/-! Non-vacuity: `qrN` separates residues from non-residues (`2` is not a square modulo `5`, `4` is). -/

example : qrN 5 4 = true ∧ qrN 5 2 = false := by decide

end LeanRank.QF78

#print axioms LeanRank.QF78.qrN_eq
#print axioms LeanRank.QF78.Spec.runR_sound
#print axioms LeanRank.QF78.checkSc_sound
#print axioms LeanRank.QF78.checkPc_sound
#print axioms LeanRank.QF78.check3c_sound
#print axioms LeanRank.QF78.noPt1c
#print axioms LeanRank.QF78.noPt2c
#print axioms LeanRank.QF78.noPt3c
