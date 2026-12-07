-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Fast

/-!
# 4-descent, part 8: the triple check with single natural-number codes

Written by an AI model (LR78); not read by a person.

`check3c` (`Fast.lean`) asks, for every triple, whether two pairs of classes are survivors, by a search in a list of
pairs; in the kernel every comparison of two pairs costs many steps. Here a pair of classes is one natural number
(`zcodeP`) and the search is `List.any` with `Nat.beq`, which the kernel computes with GMP. Same soundness
(`noPt3n`, as `noPt3c`).
-/

open LeanRank.RankZeroGen (classesOf prods)

namespace LeanRank.QF78

/-- One natural number for a pair of classes: `zc a · 2^100 + zc b` (`zc` is below `2^100` for the classes here; a
collision would only make more triples need a test, so the bound is not used in the proofs). -/
def zcodeP (p : ℤ × ℤ) : ℕ := zc p.1 * 1267650600228229401496703205376 + zc p.2

def g3n (ctx : Ctx) (F G H : FieldData) (N₁₃ N₂₃ : List ℕ) (x : ((ℤ × ℤ) × ℤ) × Spec) : Bool :=
  !(N₁₃.any (Nat.beq (zcodeP (x.1.1.1, x.1.2))) && N₂₃.any (Nat.beq (zcodeP (x.1.1.2, x.1.2)))) ||
    x.2.runR ctx [F.cond x.1.1.1, G.cond x.1.1.2, H.cond x.1.2]

def check3n (ctx : Ctx) (F G H : FieldData) (L₁₂ : List (ℤ × ℤ)) (L₃ : List ℤ) (N₁₃ N₂₃ : List ℕ)
    (sp : List Spec) : Bool :=
  (prodL L₁₂ L₃).length == sp.length && ((prodL L₁₂ L₃).zip sp).all (g3n ctx F G H N₁₃ N₂₃)

theorem check3n_of {ctx : Ctx} {F G H : FieldData} {L₁₂ : List (ℤ × ℤ)} {L₃ : List ℤ}
    {N₁₃ N₂₃ : List ℕ} {sp : List Spec}
    (hl : (prodL L₁₂ L₃).length = sp.length)
    (h : ((prodL L₁₂ L₃).zip sp).all (g3n ctx F G H N₁₃ N₂₃) = true) :
    check3n ctx F G H L₁₂ L₃ N₁₃ N₂₃ sp = true := by
  unfold check3n; rw [hl, beq_self_eq_true, Bool.true_and]; exact h

theorem any_beq_of_mem {c : ℕ} {l : List ℕ} (h : c ∈ l) : l.any (Nat.beq c) = true :=
  List.any_eq_true.mpr ⟨c, h, Nat.beq_refl c⟩

section Sound

variable {ctx : Ctx} (hctx : ctx.Valid) {r s : ℤ} (hrs : IsCoprime r s)
include hctx hrs

theorem check3n_sound {F G H : FieldData} {L₁₂ : List (ℤ × ℤ)} {L₃ : List ℤ} {N₁₃ N₂₃ : List ℕ}
    {sp : List Spec} (h : check3n ctx F G H L₁₂ L₃ N₁₃ N₂₃ sp = true) {k₁ k₂ k₃ : ℤ}
    (h₁₂ : (k₁, k₂) ∈ L₁₂) (h₃ : k₃ ∈ L₃) (h₁₃ : zcodeP (k₁, k₃) ∈ N₁₃) (h₂₃ : zcodeP (k₂, k₃) ∈ N₂₃)
    (hC₁ : (F.cond k₁).Holds r s) (hC₂ : (G.cond k₂).Holds r s) (hC₃ : (H.cond k₃).Holds r s) : False := by
  simp only [check3n, Bool.and_eq_true, beq_iff_eq, List.all_eq_true] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 (mem_prodL.mpr ⟨h₁₂, h₃⟩)
  have h' := h.2 _ hT
  simp only [g3n, Bool.or_eq_true] at h'
  rcases h' with hn | hr
  · simp [any_beq_of_mem h₁₃, any_beq_of_mem h₂₃] at hn
  · refine Spec.runR_sound hctx hr hrs ?_
    intro C hC
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
    rcases hC with rfl | rfl | rfl
    · exact hC₁
    · exact hC₂
    · exact hC₃

end Sound

theorem noPt3n {e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ} (hK : Conic e₂ e₃ d₁ d₂ p₀ p₁ p₂) {ctx : Ctx} (hctx : ctx.Valid)
    {F G H : FieldData} (hF : F.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂)) (hG : G.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    (hH : H.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    {L₁ L₂ L₃ : List ℤ} {L₁₂ L₁₃ L₂₃ : List (ℤ × ℤ)} {N₁₃ N₂₃ : List ℕ}
    {sp₁ sp₂ sp₃ sp₁₂ sp₁₃ sp₂₃ sp₁₂₃ : List Spec}
    (h₁ : checkSc ctx F sp₁ = true) (hL₁ : survOf ((classesOf F.S).zip sp₁) = L₁)
    (h₂ : checkSc ctx G sp₂ = true) (hL₂ : survOf ((classesOf G.S).zip sp₂) = L₂)
    (h₃ : checkSc ctx H sp₃ = true) (hL₃ : survOf ((classesOf H.S).zip sp₃) = L₃)
    (h₁₂ : checkPc ctx F G L₁ L₂ sp₁₂ = true) (hL₁₂ : survOf ((prodL L₁ L₂).zip sp₁₂) = L₁₂)
    (h₁₃ : checkPc ctx F H L₁ L₃ sp₁₃ = true) (hL₁₃ : survOf ((prodL L₁ L₃).zip sp₁₃) = L₁₃)
    (h₂₃ : checkPc ctx G H L₂ L₃ sp₂₃ = true) (hL₂₃ : survOf ((prodL L₂ L₃).zip sp₂₃) = L₂₃)
    (hN₁₃ : L₁₃.map zcodeP = N₁₃) (hN₂₃ : L₂₃.map zcodeP = N₂₃)
    (h₁₂₃ : check3n ctx F G H L₁₂ L₃ N₁₃ N₂₃ sp₁₂₃ = true) :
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
  have c₁₃ : zcodeP (k₁, k₃) ∈ N₁₃ := by rw [← hN₁₃]; exact List.mem_map_of_mem m₁₃
  have c₂₃ : zcodeP (k₂, k₃) ∈ N₂₃ := by rw [← hN₂₃]; exact List.mem_map_of_mem m₂₃
  exact check3n_sound hctx hrs h₁₂₃ m₁₂ m₃ c₁₃ c₂₃ hC₁ hC₂ hC₃

/-! Non-vacuity: the search finds a code that is there and not one that is not. -/

example : ([zcodeP (3, 5), zcodeP (-7, 2)] : List ℕ).any (Nat.beq (zcodeP (-7, 2))) = true := by decide +kernel
example : ([zcodeP (3, 5), zcodeP (-7, 2)] : List ℕ).any (Nat.beq (zcodeP (7, 2))) = false := by decide +kernel

end LeanRank.QF78

#print axioms LeanRank.QF78.check3n_sound
#print axioms LeanRank.QF78.noPt3n
