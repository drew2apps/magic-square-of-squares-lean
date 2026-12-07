-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.FastT

/-!
# 4-descent, part 9: the pair and triple checks in chunks of rows

Written by an AI model (LR78); not read by a person.

`all_drop_step` (`Chunk.lean`) cuts a check `((prodL L₁ L₂).zip sp).all f = true` into chunks
`((((prodL L₁ L₂).zip sp).drop a).take n).all f`; the kernel then walks the first `a` entries of the product again in
every chunk, which for products of 32768 or 65536 entries costs more than the tests themselves. Here a chunk is a
block of rows instead: rows `[a, a + b)` of `L₁` against all of `L₂`, with the tests
`(sp.drop (a · |L₂|)).take (b · |L₂|)`; only the short list `L₁` and the list of tests are walked to reach it.
`rows_step` glues a block to the rest, given `sp.length = L₁.length · L₂.length` (checked once). Nothing here is
about curves: only lists.
-/

namespace LeanRank.QF78

theorem prodL_append {α β : Type} (A B : List α) (L : List β) : prodL (A ++ B) L = prodL A L ++ prodL B L := by
  simp only [prodL, List.flatMap_append]

theorem length_prodL {α β : Type} (A : List α) (L : List β) : (prodL A L).length = A.length * L.length := by
  induction A with
  | nil => simp [prodL]
  | cons a A ih =>
    rw [List.length_cons, Nat.add_mul, Nat.one_mul, ← ih]
    simp only [prodL, List.flatMap_cons, List.length_append, List.length_map]
    omega

theorem qf78_min_mul (x y n : ℕ) : min x y * n = min (x * n) (y * n) := by
  rcases le_total x y with h | h
  · rw [min_eq_left h, min_eq_left (Nat.mul_le_mul h (le_refl n))]
  · rw [min_eq_right h, min_eq_right (Nat.mul_le_mul h (le_refl n))]

/-- Glue the rows `[a, a + b)` of `prodL L₁ L₂` (with their tests) to the rows from `a + b` on. -/
theorem rows_step {α β γ : Type} (L₁ : List α) (L₂ : List β) (sp : List γ) (f : (α × β) × γ → Bool) (a b : ℕ)
    (hl : sp.length = L₁.length * L₂.length)
    (h₁ : ((prodL ((L₁.drop a).take b) L₂).zip ((sp.drop (a * L₂.length)).take (b * L₂.length))).all f = true)
    (h₂ : ((prodL (L₁.drop (a + b)) L₂).zip (sp.drop ((a + b) * L₂.length))).all f = true) :
    ((prodL (L₁.drop a) L₂).zip (sp.drop (a * L₂.length))).all f = true := by
  have e₁ : L₁.drop a = (L₁.drop a).take b ++ L₁.drop (a + b) := by
    rw [← drop_drop' L₁ a b, List.take_append_drop]
  have e₂ : sp.drop (a * L₂.length) =
      (sp.drop (a * L₂.length)).take (b * L₂.length) ++ sp.drop ((a + b) * L₂.length) := by
    rw [Nat.add_mul, ← drop_drop' sp (a * L₂.length) (b * L₂.length), List.take_append_drop]
  have hlen : (prodL ((L₁.drop a).take b) L₂).length =
      ((sp.drop (a * L₂.length)).take (b * L₂.length)).length := by
    rw [length_prodL, List.length_take, List.length_take, List.length_drop, List.length_drop, hl,
      qf78_min_mul, Nat.sub_mul]
  rw [e₁, e₂, prodL_append, List.zip_append hlen, List.all_append, h₁, h₂]
  all_goals rfl

theorem all_of_rows_zero {α β γ : Type} {L₁ : List α} {L₂ : List β} {sp : List γ} {f : (α × β) × γ → Bool}
    (h : ((prodL (L₁.drop 0) L₂).zip (sp.drop (0 * L₂.length))).all f = true) :
    ((prodL L₁ L₂).zip sp).all f = true := by
  simpa using h

/-- Glue the rows `[a, a + b)` of `prodL L₁ L₂`, with their own list of tests `S`, to the rows from `a + b` on with the
tests `R`: the tests of the whole product are then `S ++ R`, so no chunk walks the tests before it; the length
equation is glued along. -/
theorem rows_blk {α β γ : Type} (L₁ : List α) (L₂ : List β) (S R : List γ) (f : (α × β) × γ → Bool) (a b : ℕ)
    (h₁ : (prodL ((L₁.drop a).take b) L₂).length = S.length ∧ ((prodL ((L₁.drop a).take b) L₂).zip S).all f = true)
    (h₂ : (prodL (L₁.drop (a + b)) L₂).length = R.length ∧ ((prodL (L₁.drop (a + b)) L₂).zip R).all f = true) :
    (prodL (L₁.drop a) L₂).length = (S ++ R).length ∧ ((prodL (L₁.drop a) L₂).zip (S ++ R)).all f = true := by
  have e₁ : L₁.drop a = (L₁.drop a).take b ++ L₁.drop (a + b) := by
    rw [← drop_drop' L₁ a b, List.take_append_drop]
  refine ⟨?_, ?_⟩
  · rw [e₁, prodL_append, List.length_append, List.length_append, h₁.1, h₂.1]
  · rw [e₁, prodL_append, List.zip_append h₁.1, List.all_append, h₁.2, h₂.2]
    all_goals rfl

theorem all_of_blk_zero {α β γ : Type} {L₁ : List α} {L₂ : List β} {sp : List γ} {f : (α × β) × γ → Bool}
    (h : (prodL (L₁.drop 0) L₂).length = sp.length ∧ ((prodL (L₁.drop 0) L₂).zip sp).all f = true) :
    (prodL L₁ L₂).length = sp.length ∧ ((prodL L₁ L₂).zip sp).all f = true := by
  simpa using h

/-! Non-vacuity of the glue: `prodL [1, 2, 3] [1, 2]` (six entries) in blocks of two rows and one row; and a forged
block (a test that fails in the third row) is refused below by `decide`. -/

example : ((prodL ([1, 2, 3] : List ℕ) ([1, 2] : List ℕ)).zip ([0, 0, 0, 0, 0, 0] : List ℕ)).all
    (fun x => decide (0 < x.1.1 * x.1.2)) = true :=
  all_of_rows_zero (rows_step _ _ _ _ 0 2 (by decide) (by decide)
    (rows_step _ _ _ _ 2 1 (by decide) (by decide) (by decide)))

example : ((prodL ((([1, 2, 0] : List ℕ).drop 2).take 1) ([1, 2] : List ℕ)).zip
    ((([0, 0, 0, 0, 0, 0] : List ℕ).drop (2 * 2)).take (1 * 2))).all (fun x => decide (0 < x.1.1 * x.1.2)) = false := by
  decide

example : (prodL ([1, 2, 3] : List ℕ) ([1, 2] : List ℕ)).length = (([0, 0, 0, 0] : List ℕ) ++ (([0, 0] : List ℕ) ++ [])).length ∧
    ((prodL ([1, 2, 3] : List ℕ) ([1, 2] : List ℕ)).zip (([0, 0, 0, 0] : List ℕ) ++ (([0, 0] : List ℕ) ++ []))).all
      (fun x => decide (0 < x.1.1 * x.1.2)) = true :=
  all_of_blk_zero (rows_blk _ _ _ _ _ 0 2 (by decide) (rows_blk _ _ _ _ _ 2 1 (by decide) (by decide)))

example : ¬ ((prodL ((([1, 2, 0] : List ℕ).drop 2).take 1) ([1, 2] : List ℕ)).length = ([0] : List ℕ).length) := by decide

end LeanRank.QF78

#print axioms LeanRank.QF78.prodL_append
#print axioms LeanRank.QF78.length_prodL
#print axioms LeanRank.QF78.rows_step
#print axioms LeanRank.QF78.all_of_rows_zero
#print axioms LeanRank.QF78.rows_blk
#print axioms LeanRank.QF78.all_of_blk_zero
