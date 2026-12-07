-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Map

/-!
# 4-descent, part 4: one class `ξ` of the 2-Selmer group has no rational point

Written by an AI model (LR78); not read by a person.

`NoPt e₂ e₃ d₁ d₂`: no rational `x, u, v, w` with `x = d₁u²`, `x − e₂ = d₂v²`, `x − e₃ = d₁d₂w²` (the
2-covering of the class `(d₁, d₂)` of `y² = x(x − e₂)(x − e₃)` has no rational point; `u`, `v` or `w` may be `0`).
From `map_quartic` (a primitive point of the quartic `G`) and `FieldData.step` (a class `k` per field), the
certificate refutes every class, every pair of surviving classes, every triple of surviving pairs by a local
test (`Spec.run_sound`):
* `noPt1`: one field, a test for every `k` (`check1`);
* `noPt2`: two fields, survivors `L₁`, `L₂` (`checkS`), a test for every pair (`checkP` with no survivors);
* `noPt3`: three fields, surviving pairs `L₁₂`, `L₁₃`, `L₂₃`, a test for every compatible triple (`check3`).
The lists of tests are in the order of `classesOf` and of `prodL`; the kernel checks each.
-/

open LeanRank.RankZeroGen (classesOf prods)

namespace LeanRank.QF78

/-- No rational point on the 2-covering of the class `(d₁, d₂)`. -/
def NoPt (e₂ e₃ d₁ d₂ : ℤ) : Prop :=
  ∀ x u v w : ℚ, x = d₁ * u ^ 2 → x - e₂ = d₂ * v ^ 2 → x - e₃ = d₁ * d₂ * w ^ 2 → False

def prodL {α β : Type} (l₁ : List α) (l₂ : List β) : List (α × β) :=
  l₁.flatMap fun a => l₂.map fun b => (a, b)

theorem mem_prodL {α β : Type} {l₁ : List α} {l₂ : List β} {a : α} {b : β} :
    (a, b) ∈ prodL l₁ l₂ ↔ a ∈ l₁ ∧ b ∈ l₂ := by
  simp [prodL]

theorem exists_mem_zip {α β : Type} : ∀ {l₁ : List α} {l₂ : List β}, l₁.length = l₂.length → ∀ {a : α},
    a ∈ l₁ → ∃ b, (a, b) ∈ l₁.zip l₂
  | [], _, _, _, ha => by simp at ha
  | _ :: _, [], h, _, _ => by simp at h
  | x :: xs, y :: ys, h, a, ha => by
    simp only [List.length_cons, Nat.add_right_cancel_iff] at h
    rcases List.mem_cons.mp ha with rfl | ha
    · exact ⟨y, by simp⟩
    · obtain ⟨b, hb⟩ := exists_mem_zip h ha
      exact ⟨b, by simp [hb]⟩

/-- Every class has a passing test. -/
def check1 (ctx : Ctx) (F : FieldData) (sp : List Spec) : Bool :=
  (classesOf F.S).length == sp.length && ((classesOf F.S).zip sp).all fun x => x.2.run ctx [F.cond x.1]

/-- Every class outside the survivors `L` has a passing test. -/
def checkS (ctx : Ctx) (F : FieldData) (L : List ℤ) (sp : List Spec) : Bool :=
  (classesOf F.S).length == sp.length &&
    ((classesOf F.S).zip sp).all fun x => decide (x.1 ∈ L) || x.2.run ctx [F.cond x.1]

/-- Every pair of survivors outside `L₁₂` has a passing test. -/
def checkP (ctx : Ctx) (F G : FieldData) (L₁ L₂ : List ℤ) (L₁₂ : List (ℤ × ℤ)) (sp : List Spec) : Bool :=
  (prodL L₁ L₂).length == sp.length &&
    ((prodL L₁ L₂).zip sp).all fun x => decide (x.1 ∈ L₁₂) || x.2.run ctx [F.cond x.1.1, G.cond x.1.2]

/-- Every triple `((k₁, k₂), k₃)` with `(k₁, k₂) ∈ L₁₂`, `k₃ ∈ L₃`, `(k₁, k₃) ∈ L₁₃`, `(k₂, k₃) ∈ L₂₃` has a passing
test. -/
def check3 (ctx : Ctx) (F G H : FieldData) (L₁₂ : List (ℤ × ℤ)) (L₃ : List ℤ) (L₁₃ L₂₃ : List (ℤ × ℤ))
    (sp : List Spec) : Bool :=
  (prodL L₁₂ L₃).length == sp.length &&
    ((prodL L₁₂ L₃).zip sp).all fun x => !(decide ((x.1.1.1, x.1.2) ∈ L₁₃) && decide ((x.1.1.2, x.1.2) ∈ L₂₃)) ||
      x.2.run ctx [F.cond x.1.1.1, G.cond x.1.1.2, H.cond x.1.2]

section Sound

variable {ctx : Ctx} (hctx : ctx.Valid) {r s : ℤ} (hrs : IsCoprime r s)
include hctx hrs

theorem check1_sound {F : FieldData} {sp : List Spec} (h : check1 ctx F sp = true) {k : ℤ}
    (hk : k ∈ classesOf F.S) (hC : (F.cond k).Holds r s) : False := by
  simp only [check1, Bool.and_eq_true, beq_iff_eq, List.all_eq_true] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 hk
  exact Spec.run_sound hctx (h.2 _ hT) hrs (by simpa using hC)

theorem checkS_sound {F : FieldData} {L : List ℤ} {sp : List Spec} (h : checkS ctx F L sp = true) {k : ℤ}
    (hk : k ∈ classesOf F.S) (hC : (F.cond k).Holds r s) : k ∈ L := by
  simp only [checkS, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, Bool.or_eq_true,
    decide_eq_true_eq] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 hk
  rcases h.2 _ hT with h' | h'
  · exact h'
  · exact (Spec.run_sound hctx h' hrs (by simpa using hC)).elim

theorem checkP_sound {F G : FieldData} {L₁ L₂ : List ℤ} {L₁₂ : List (ℤ × ℤ)} {sp : List Spec}
    (h : checkP ctx F G L₁ L₂ L₁₂ sp = true) {k₁ k₂ : ℤ} (h₁ : k₁ ∈ L₁) (h₂ : k₂ ∈ L₂)
    (hC₁ : (F.cond k₁).Holds r s) (hC₂ : (G.cond k₂).Holds r s) : (k₁, k₂) ∈ L₁₂ := by
  simp only [checkP, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, Bool.or_eq_true,
    decide_eq_true_eq] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 (mem_prodL.mpr ⟨h₁, h₂⟩)
  rcases h.2 _ hT with h' | h'
  · exact h'
  · refine (Spec.run_sound hctx h' hrs ?_).elim
    intro C hC
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
    rcases hC with rfl | rfl
    · exact hC₁
    · exact hC₂

theorem check3_sound {F G H : FieldData} {L₁₂ : List (ℤ × ℤ)} {L₃ : List ℤ} {L₁₃ L₂₃ : List (ℤ × ℤ)}
    {sp : List Spec} (h : check3 ctx F G H L₁₂ L₃ L₁₃ L₂₃ sp = true) {k₁ k₂ k₃ : ℤ}
    (h₁₂ : (k₁, k₂) ∈ L₁₂) (h₃ : k₃ ∈ L₃) (h₁₃ : (k₁, k₃) ∈ L₁₃) (h₂₃ : (k₂, k₃) ∈ L₂₃)
    (hC₁ : (F.cond k₁).Holds r s) (hC₂ : (G.cond k₂).Holds r s) (hC₃ : (H.cond k₃).Holds r s) : False := by
  simp only [check3, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, Bool.or_eq_true] at h
  obtain ⟨T, hT⟩ := exists_mem_zip h.1 (mem_prodL.mpr ⟨h₁₂, h₃⟩)
  rcases h.2 _ hT with h' | h'
  · simp [h₁₃, h₂₃] at h'
  · refine Spec.run_sound hctx h' hrs ?_
    intro C hC
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
    rcases hC with rfl | rfl | rfl
    · exact hC₁
    · exact hC₂
    · exact hC₃

end Sound

/-- The conic data of a class: the point `P` and the side conditions of `map_quartic`. -/
structure Conic (e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ) : Prop where
  hP : d₁ * p₀ ^ 2 - d₂ * p₁ ^ 2 - e₂ * p₂ ^ 2 = 0
  hp₂ : p₂ ≠ 0
  hd₁ : d₁ ≠ 0
  hns : NotSq (d₁ * d₂)
  hG0 : NotSq (d₁ * d₂ * (d₁ * p₀ ^ 2 - e₃ * p₂ ^ 2))

theorem noPt1 {e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ} (hK : Conic e₂ e₃ d₁ d₂ p₀ p₁ p₂) {ctx : Ctx} (hctx : ctx.Valid)
    {F : FieldData} (hF : F.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂)) {sp : List Spec} (h : check1 ctx F sp = true) :
    NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  obtain ⟨r, s, Y, hrs, hY⟩ := map_quartic hK.hP hK.hp₂ hK.hd₁ hK.hns hK.hG0 hu hv hw
  obtain ⟨k, hk, hC⟩ := FieldData.step hF hrs hY
  exact check1_sound hctx hrs h hk hC

theorem noPt2 {e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ} (hK : Conic e₂ e₃ d₁ d₂ p₀ p₁ p₂) {ctx : Ctx} (hctx : ctx.Valid)
    {F G : FieldData} (hF : F.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂)) (hG : G.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    {L₁ L₂ : List ℤ} {sp₁ sp₂ sp₁₂ : List Spec} (h₁ : checkS ctx F L₁ sp₁ = true)
    (h₂ : checkS ctx G L₂ sp₂ = true) (h₁₂ : checkP ctx F G L₁ L₂ [] sp₁₂ = true) :
    NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  obtain ⟨r, s, Y, hrs, hY⟩ := map_quartic hK.hP hK.hp₂ hK.hd₁ hK.hns hK.hG0 hu hv hw
  obtain ⟨k₁, hk₁, hC₁⟩ := FieldData.step hF hrs hY
  obtain ⟨k₂, hk₂, hC₂⟩ := FieldData.step hG hrs hY
  have := checkP_sound hctx hrs h₁₂ (checkS_sound hctx hrs h₁ hk₁ hC₁) (checkS_sound hctx hrs h₂ hk₂ hC₂) hC₁ hC₂
  simp at this

theorem noPt3 {e₂ e₃ d₁ d₂ p₀ p₁ p₂ : ℤ} (hK : Conic e₂ e₃ d₁ d₂ p₀ p₁ p₂) {ctx : Ctx} (hctx : ctx.Valid)
    {F G H : FieldData} (hF : F.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂)) (hG : G.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    (hH : H.Valid (quartic d₁ d₂ e₃ p₀ p₁ p₂))
    {L₁ L₂ L₃ : List ℤ} {L₁₂ L₁₃ L₂₃ : List (ℤ × ℤ)} {sp₁ sp₂ sp₃ sp₁₂ sp₁₃ sp₂₃ sp₁₂₃ : List Spec}
    (h₁ : checkS ctx F L₁ sp₁ = true) (h₂ : checkS ctx G L₂ sp₂ = true) (h₃ : checkS ctx H L₃ sp₃ = true)
    (h₁₂ : checkP ctx F G L₁ L₂ L₁₂ sp₁₂ = true) (h₁₃ : checkP ctx F H L₁ L₃ L₁₃ sp₁₃ = true)
    (h₂₃ : checkP ctx G H L₂ L₃ L₂₃ sp₂₃ = true) (h₁₂₃ : check3 ctx F G H L₁₂ L₃ L₁₃ L₂₃ sp₁₂₃ = true) :
    NoPt e₂ e₃ d₁ d₂ := by
  intro x u v w hu hv hw
  obtain ⟨r, s, Y, hrs, hY⟩ := map_quartic hK.hP hK.hp₂ hK.hd₁ hK.hns hK.hG0 hu hv hw
  obtain ⟨k₁, hk₁, hC₁⟩ := FieldData.step hF hrs hY
  obtain ⟨k₂, hk₂, hC₂⟩ := FieldData.step hG hrs hY
  obtain ⟨k₃, hk₃, hC₃⟩ := FieldData.step hH hrs hY
  have m₁ := checkS_sound hctx hrs h₁ hk₁ hC₁
  have m₂ := checkS_sound hctx hrs h₂ hk₂ hC₂
  have m₃ := checkS_sound hctx hrs h₃ hk₃ hC₃
  exact check3_sound hctx hrs h₁₂₃ (checkP_sound hctx hrs h₁₂ m₁ m₂ hC₁ hC₂) m₃
    (checkP_sound hctx hrs h₁₃ m₁ m₃ hC₁ hC₃) (checkP_sound hctx hrs h₂₃ m₂ m₃ hC₂ hC₃) hC₁ hC₂ hC₃

end LeanRank.QF78

#print axioms LeanRank.QF78.noPt1
#print axioms LeanRank.QF78.noPt2
#print axioms LeanRank.QF78.noPt3
