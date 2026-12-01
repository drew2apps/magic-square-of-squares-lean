import LeanRank.M3Finite
import Mathlib.FieldTheory.Finiteness
import Mathlib.Data.ZMod.Basic
import Mathlib.SetTheory.Cardinal.Finite

/-!
# Theorem M3-12: for each row of Table 1, the dimension `r + 1` of the `F₂`-span of `1` and the parity vectors

Written by an AI model (k13, run 19) on 1 December 2026 (UTC); not read by a person.

The paper, cited as [M3]: D. Carlson, "Rational curves on the surface of 3×3 magic squares of squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source
read is `Carlson_rational_curves_magic_squares_v3.tex` (dated 30 November 2026, file header "v5h"), SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea`; the numbering used here was checked against that
file. The posted aiXiv v1 LaTeX source (https://aixiv.online/src/2612.00004v1, SHA-256 `1211b25ac0b1d0ecc52748a0041d80f9c49b1446bdb5ddf8918e97469da04b98`, the record's content hash) differs from that file only in two LaTeX comment lines at its top; the text, and so the numbering, is the same (compared by diff, 1 December 2026).

`LeanRank.M3Finite` checks, row by row of Table 1 of [M3], that the list `xorSpan (1 :: v_P)` of all sums of sub-lists of the parity vectors and `1`
(9-bit numbers under XOR) has `2^(r+1)` distinct elements (`spanCard`). This file proves, for every list `vs` of
9-bit numbers, that `spanCard vs = 2 ^ finrank` of the `F₂`-span of the corresponding vectors of `(ZMod 2)⁹`
(`two_pow_finrank_span`), so for every row of Table 1 the `F₂`-span of `1` and the parity vectors has dimension `r + 1` in Mathlib's sense
(`table1_ranks`, all seventeen rows: `α = 0`, `β = 0`, the four lines `α ± β = ±√3E`, `Γ±`, the nine cell lines). Since `1` lies in that span, the image of the span of the
parity vectors in `F₂^𝓘/⟨1⟩` has dimension `r` (not formalised: one line of linear algebra).
-/

namespace LeanRank.M3Rank

open LeanRank.M3Finite

/-- The vector of `(ZMod 2)⁹` with the bits of `m`. -/
def toVec (m : ℕ) : Fin 9 → ZMod 2 := fun i => if m.testBit i then 1 else 0

/-- The set of vectors of the numbers in `vs`. -/
def vecSet (vs : List ℕ) : Set (Fin 9 → ZMod 2) := {y | ∃ v ∈ vs, toVec v = y}

theorem toVec_zero : toVec 0 = 0 := by
  funext i
  simp [toVec]

theorem toVec_xor (a b : ℕ) : toVec (a ^^^ b) = toVec a + toVec b := by
  funext i
  simp only [toVec, Nat.testBit_xor, Pi.add_apply]
  cases a.testBit i <;> cases b.testBit i <;> decide

theorem ZMod2_cases (a : ZMod 2) : a = 0 ∨ a = 1 := by
  revert a
  decide

theorem toVec_inj {a b : ℕ} (ha : a < 2 ^ 9) (hb : b < 2 ^ 9) (h : toVec a = toVec b) : a = b := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < 9
  · have e := congrFun h ⟨i, hi⟩
    simp only [toVec] at e
    cases ha' : a.testBit i <;> cases hb' : b.testBit i <;> simp_all
  · have h9 : 2 ^ 9 ≤ 2 ^ i := Nat.pow_le_pow_right (by norm_num) (Nat.le_of_not_lt hi)
    rw [Nat.testBit_lt_two_pow (lt_of_lt_of_le ha h9), Nat.testBit_lt_two_pow (lt_of_lt_of_le hb h9)]

theorem vecSet_nil : vecSet [] = ∅ := by
  ext y
  simp [vecSet]

theorem vecSet_cons (v : ℕ) (vs : List ℕ) : vecSet (v :: vs) = insert (toVec v) (vecSet vs) := by
  ext y
  simp only [vecSet, Set.mem_ofPred_eq, Set.mem_insert_iff, List.mem_cons]
  constructor
  · rintro ⟨u, rfl | hu, rfl⟩
    · exact Or.inl rfl
    · exact Or.inr ⟨u, hu, rfl⟩
  · rintro (rfl | ⟨u, hu, rfl⟩)
    · exact ⟨v, Or.inl rfl, rfl⟩
    · exact ⟨u, Or.inr hu, rfl⟩

theorem xorSpan_cons (v : ℕ) (vs : List ℕ) :
    xorSpan (v :: vs) = xorSpan vs ++ (xorSpan vs).map (fun w => w ^^^ v) := rfl

/-- The `F₂`-span of the vectors of `vs` is the set of vectors of the elements of `xorSpan vs`. -/
theorem mem_span_iff (vs : List ℕ) (x : Fin 9 → ZMod 2) :
    x ∈ Submodule.span (ZMod 2) (vecSet vs) ↔ ∃ w ∈ xorSpan vs, toVec w = x := by
  induction vs generalizing x with
  | nil =>
    rw [vecSet_nil, Submodule.span_empty, Submodule.mem_bot]
    have e : xorSpan [] = [0] := rfl
    rw [e]
    simp only [List.mem_singleton, exists_eq_left, toVec_zero]
    exact eq_comm
  | cons v vs ih =>
    rw [vecSet_cons, Submodule.mem_span_insert, xorSpan_cons]
    simp only [List.mem_append, List.mem_map]
    constructor
    · rintro ⟨a, z, hz, rfl⟩
      obtain ⟨w, hw, rfl⟩ := (ih z).1 hz
      rcases ZMod2_cases a with rfl | rfl
      · exact ⟨w, Or.inl hw, by rw [zero_smul, zero_add]⟩
      · exact ⟨w ^^^ v, Or.inr ⟨w, hw, rfl⟩, by rw [toVec_xor, one_smul]; exact add_comm _ _⟩
    · rintro ⟨w, hw | ⟨w', hw', rfl⟩, rfl⟩
      · exact ⟨0, toVec w, (ih _).2 ⟨w, hw, rfl⟩, by rw [zero_smul, zero_add]⟩
      · exact ⟨1, toVec w', (ih _).2 ⟨w', hw', rfl⟩, by rw [toVec_xor, one_smul]; exact add_comm _ _⟩

/-- `spanCard vs` is the number of elements of the `F₂`-span of the vectors of `vs`, i.e. `2 ^ dim`. -/
theorem two_pow_finrank_span (vs : List ℕ) (hlt : ∀ w ∈ xorSpan vs, w < 2 ^ 9) :
    2 ^ Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet vs)) = spanCard vs := by
  have hcard := Module.natCard_eq_pow_finrank (K := ZMod 2) (V := Submodule.span (ZMod 2) (vecSet vs))
  rw [Nat.card_zmod] at hcard
  rw [← hcard]
  have hT : ∀ x, x ∈ Submodule.span (ZMod 2) (vecSet vs) ↔ x ∈ ((xorSpan vs).toFinset.image toVec) := by
    intro x
    rw [mem_span_iff, Finset.mem_image]
    simp only [List.mem_toFinset]
  have h2 : Nat.card (Submodule.span (ZMod 2) (vecSet vs)) = Nat.card ((xorSpan vs).toFinset.image toVec) :=
    Nat.card_congr (Equiv.subtypeEquivRight hT)
  show Nat.card (Submodule.span (ZMod 2) (vecSet vs)) = (xorSpan vs).dedup.length
  rw [h2, Nat.card_eq_finsetCard, Finset.card_image_of_injOn, List.card_toFinset]
  intro a ha b hb h
  simp only [Finset.mem_coe, List.mem_toFinset] at ha hb
  exact toVec_inj (hlt a ha) (hlt b hb) h

/-- From `spanCard vs = 2^(r+1)` to `dim = r + 1`. -/
theorem finrank_span_eq (vs : List ℕ) (r : ℕ) (hlt : ∀ w ∈ xorSpan vs, w < 2 ^ 9)
    (h : spanCard vs = 2 ^ (r + 1)) :
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet vs)) = r + 1 := by
  have e := two_pow_finrank_span vs hlt
  rw [h] at e
  exact Nat.pow_right_injective (le_refl 2) e

/-- The last component of `LineRow`: the span has `2^(r+1)` elements. -/
theorem LineRow_span {R : Type*} [CommRing R] [DecidableEq R] {n : R × R × R} {ps : List (R × R × R)}
    {S : List (List Cell)} {b r : ℕ} (h : LineRow n ps S b r) :
    spanCard (mask cells :: S.map mask) = 2 ^ (r + 1) := by
  unfold LineRow at h
  exact h.2.2.2.2.2.2

/-- [M3], Table 1 / Proposition 6.2, the dimension `r + 1` of the span of `1` and the parity vectors: for each row, the `F₂`-span of `1` (resp. `1` on the
eight other cells) and the parity vectors has dimension `r + 1`: `r = 2` for `α = 0` and `β = 0`, `6` for each
of the four lines `α ± β = ±√3E`, `3` for `Γ+` and for `Γ-`, `5` for the corner lines, `4` for the edge lines, `3` for the centre line. -/
theorem table1_ranks :
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]].map mask))) = 2 + 1 ∧
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (-1, 0), (-1, 1)], [(1, -1), (1, 0), (1, 1)], [(0, -1), (0, 0), (0, 1)]].map mask))) = 2 + 1 ∧
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]].map mask)))
      = 6 + 1 ∧
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map mask)))
      = 6 + 1 ∧
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]].map mask)))
      = 6 + 1 ∧
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map mask)))
      = 6 + 1 ∧
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells :: gamParity.map mask))) = 3 + 1 ∧
    Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (vecSet (mask cells :: gamParityM.map mask))) = 3 + 1 ∧
    (∀ c ∈ corners, Module.finrank (ZMod 2)
      (Submodule.span (ZMod 2) (vecSet (mask (cells.erase c) :: (cellParity c).map mask))) = 5 + 1) ∧
    (∀ c ∈ edges, Module.finrank (ZMod 2)
      (Submodule.span (ZMod 2) (vecSet (mask (cells.erase c) :: (cellParity c).map mask))) = 4 + 1) ∧
    Module.finrank (ZMod 2)
      (Submodule.span (ZMod 2) (vecSet (mask (cells.erase (0, 0)) :: (cellParity (0, 0)).map mask))) = 3 + 1 := by
  refine ⟨finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_alpha0),
    finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_beta0),
    finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_sqrt3_pp),
    finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_sqrt3_pm),
    finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_sqrt3_mp),
    finrank_span_eq _ _ (by decide +kernel) (LineRow_span row_sqrt3_mm),
    finrank_span_eq _ _ (by decide +kernel) row_gamma.2.2.2.2.2,
    finrank_span_eq _ _ (by decide +kernel) row_gamma_minus.2.2.2.2,
    fun c hc => finrank_span_eq _ _ ?_ ((rows_cells.2.1 c hc).2),
    fun c hc => finrank_span_eq _ _ ?_ ((rows_cells.2.2.1 c hc).2),
    finrank_span_eq _ _ (by decide +kernel) rows_cells.2.2.2.2⟩
  · revert c
    decide +kernel
  · revert c
    decide +kernel

end LeanRank.M3Rank

#print axioms LeanRank.M3Rank.toVec_zero
#print axioms LeanRank.M3Rank.toVec_xor
#print axioms LeanRank.M3Rank.ZMod2_cases
#print axioms LeanRank.M3Rank.toVec_inj
#print axioms LeanRank.M3Rank.vecSet_nil
#print axioms LeanRank.M3Rank.vecSet_cons
#print axioms LeanRank.M3Rank.xorSpan_cons
#print axioms LeanRank.M3Rank.mem_span_iff
#print axioms LeanRank.M3Rank.two_pow_finrank_span
#print axioms LeanRank.M3Rank.finrank_span_eq
#print axioms LeanRank.M3Rank.LineRow_span
#print axioms LeanRank.M3Rank.table1_ranks
