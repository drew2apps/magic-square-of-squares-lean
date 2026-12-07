-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Coset

/-!
# 4-descent, part 5: the coset checks in chunks

Written by an AI model (LR78); not read by a person.

A long check `l.all f = true` (`checkS`, `checkP`, `check3`) is split into chunks
`((l.drop a).take n).all f = true`, each a theorem of its own (one kernel check each, so that no single check
is long or large); `all_drop_step` glues them back.  Nothing here is about curves: only lists.
-/

open LeanRank.RankZeroGen (classesOf prods)

namespace LeanRank.QF78

theorem drop_drop' {α : Type} : ∀ (l : List α) (a n : ℕ), (l.drop a).drop n = l.drop (a + n)
  | l, 0, n => by simp
  | [], _ + 1, n => by simp
  | x :: l, a + 1, n => by
    rw [List.drop_succ_cons, drop_drop' l a n, show a + 1 + n = (a + n) + 1 by omega, List.drop_succ_cons]

/-- Glue a chunk `[a, a + n)` to the rest `[a + n, …)`. -/
theorem all_drop_step {α : Type} (l : List α) (f : α → Bool) (a n : ℕ)
    (h₁ : ((l.drop a).take n).all f = true) (h₂ : (l.drop (a + n)).all f = true) :
    (l.drop a).all f = true := by
  rw [← List.take_append_drop n (l.drop a), List.all_append, h₁, drop_drop', h₂]
  all_goals rfl

theorem all_of_drop_zero {α : Type} {l : List α} {f : α → Bool} (h : (l.drop 0).all f = true) :
    l.all f = true := by
  simpa using h

/-- The test of one class in `checkS`. -/
def gS (ctx : Ctx) (F : FieldData) (L : List ℤ) (x : ℤ × Spec) : Bool :=
  decide (x.1 ∈ L) || x.2.run ctx [F.cond x.1]

/-- The test of one pair in `checkP`. -/
def gP (ctx : Ctx) (F G : FieldData) (L₁₂ : List (ℤ × ℤ)) (x : (ℤ × ℤ) × Spec) : Bool :=
  decide (x.1 ∈ L₁₂) || x.2.run ctx [F.cond x.1.1, G.cond x.1.2]

/-- The test of one triple in `check3`. -/
def g3 (ctx : Ctx) (F G H : FieldData) (L₁₃ L₂₃ : List (ℤ × ℤ)) (x : ((ℤ × ℤ) × ℤ) × Spec) : Bool :=
  !(decide ((x.1.1.1, x.1.2) ∈ L₁₃) && decide ((x.1.1.2, x.1.2) ∈ L₂₃)) ||
    x.2.run ctx [F.cond x.1.1.1, G.cond x.1.1.2, H.cond x.1.2]

theorem checkS_of {ctx : Ctx} {F : FieldData} {L : List ℤ} {sp : List Spec}
    (hl : (classesOf F.S).length = sp.length) (h : ((classesOf F.S).zip sp).all (gS ctx F L) = true) :
    checkS ctx F L sp = true := by
  unfold checkS
  rw [hl, beq_self_eq_true, Bool.true_and]
  exact h

theorem checkP_of {ctx : Ctx} {F G : FieldData} {L₁ L₂ : List ℤ} {L₁₂ : List (ℤ × ℤ)} {sp : List Spec}
    (hl : (prodL L₁ L₂).length = sp.length) (h : ((prodL L₁ L₂).zip sp).all (gP ctx F G L₁₂) = true) :
    checkP ctx F G L₁ L₂ L₁₂ sp = true := by
  unfold checkP
  rw [hl, beq_self_eq_true, Bool.true_and]
  exact h

theorem check3_of {ctx : Ctx} {F G H : FieldData} {L₁₂ : List (ℤ × ℤ)} {L₃ : List ℤ}
    {L₁₃ L₂₃ : List (ℤ × ℤ)} {sp : List Spec}
    (hl : (prodL L₁₂ L₃).length = sp.length) (h : ((prodL L₁₂ L₃).zip sp).all (g3 ctx F G H L₁₃ L₂₃) = true) :
    check3 ctx F G H L₁₂ L₃ L₁₃ L₂₃ sp = true := by
  unfold check3
  rw [hl, beq_self_eq_true, Bool.true_and]
  exact h

/-! Non-vacuity of the glue: a list of three, in chunks of two; and a forged chunk (`f` false at the third
entry) is refused below by `decide`. -/

example : ([1, 2, 3] : List ℕ).all (fun x => decide (0 < x)) = true :=
  all_of_drop_zero (all_drop_step _ _ 0 2 (by decide) (all_drop_step _ _ 2 2 (by decide) (by decide)))

example : ((([1, 2, 0] : List ℕ).drop 2).take 2).all (fun x => decide (0 < x)) = false := by decide

end LeanRank.QF78

#print axioms LeanRank.QF78.all_drop_step
#print axioms LeanRank.QF78.checkS_of
#print axioms LeanRank.QF78.checkP_of
#print axioms LeanRank.QF78.check3_of
