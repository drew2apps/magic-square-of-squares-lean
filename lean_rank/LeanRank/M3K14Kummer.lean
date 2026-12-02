import LeanRank.M3Finite
import LeanRank.M3Rank

/-!
# Theorem M3-12, second Lean pass (K14): the linear algebra of Lemma 6.1, row by row of Table 1

Written by an AI model (k14, run 20) on 2 December 2026 (UTC); not read by a person.

The paper, cited as [M3] with its own numbering: D. Carlson, "Rational curves on the surface of 3×3 magic squares of
squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source read is
`Carlson_rational_curves_magic_squares_v3.tex`, SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea`. Data (`cells`, `mask` (indicator vector of a set
of cells as a 9-bit number, `mask cells = 511`), `cellParity`, `gamParity`, `gamParityM`, `corners`, `edges`) are
`LeanRank.M3Finite`'s; `toVec`, `vecSet`, `finrank_span_eq` are `LeanRank.M3Rank`'s.

**What this file checks** (REFK13's W2: "`r + 1 → r` is not formalised").

* The passage `r + 1 → r` of Lemma 6.1: for a subspace `W` of a finite-dimensional space containing a non-zero vector
  `e`, the image of `W` in the quotient by `⟨e⟩` has dimension `dim W - 1` (`finrank_map_mkQ_add_one`); with K13's
  `spanCard … = 2^(r+1)` this gives, for every row of Table 1, `r` = the dimension of the image of the span of `1` and
  the parity vectors in `F₂^𝓘/⟨1⟩` (resp. `F₂^{𝓘∖{c}}/⟨1⟩`, with `1 = 1_{𝓘∖{c}}`), i.e. of the span of the `v_P` there,
  [M3]'s `r` (`table1_r`, all seventeen rows).
* The kernel of the Kummer pairing of Lemma 6.1: the number of even subsets `T ⊆ 𝓘` (resp. `T ⊆ 𝓘∖{c}`) with
  `|T ∩ v_P|` even for every parity vector `v_P` is `2^(8-r)` (resp. `2^(7-r)`) for every row of Table 1
  (`kummer_*`, by `decide +kernel` over the 512 subsets). In [M3]'s proof these `T` are exactly those whose function
  `f_T` is a square in `k(ℙ¹)`, so the Kummer group (even subsets modulo the kernel) has `2^8/2^(8-r) = 2^r` elements
  (resp. `2^7/2^(7-r)`), and `2^(8-r)` (resp. `2^(7-r)`) is the number of components in Lemma 6.1.

**What it does not check.** Kummer theory itself (that `f_T` is a square iff `T ⊥ v_P` for all `P`: "on `ℙ¹` a function
with even divisor is a square up to a constant"; that the algebra is a product of `2^(8-r)` fields of degree `2^r`),
Riemann–Hurwitz, and that the parity vectors are those of the curve (orders of vanishing on the normalisation):
Lemma 6.1 itself stays the paper's.
-/

namespace LeanRank.M3K14

open LeanRank.M3Finite LeanRank.M3Rank

/-! ## `r + 1 → r` -/

/-- Rank–nullity for the quotient map: if `e ≠ 0` lies in `W`, then `dim (W/⟨e⟩) + 1 = dim W`, where `W/⟨e⟩` is
the image of `W` in `V/⟨e⟩`. -/
theorem finrank_map_mkQ_add_one {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (W : Submodule K V) (e : V) (he : e ≠ 0) (heW : e ∈ W) :
    Module.finrank K (W.map (Submodule.span K {e}).mkQ) + 1 = Module.finrank K W := by
  have h := LinearMap.finrank_range_add_finrank_ker ((Submodule.span K {e}).mkQ.comp W.subtype)
  rw [LinearMap.range_comp, Submodule.range_subtype, LinearMap.ker_comp, Submodule.ker_mkQ] at h
  have hle : Submodule.span K {e} ≤ W := (Submodule.span_singleton_le_iff_mem e W).2 heW
  rw [(Submodule.comapSubtypeEquivOfLe hle).finrank_eq, finrank_span_singleton he] at h
  exact h

/-- From K13's `spanCard (u :: vs) = 2^(r+1)` to `r` = the dimension of the image of the span of `u` and `vs` in the
quotient by `⟨u⟩` (`u ≠ 0`): the `r` of Lemma 6.1 when `u` is `1` (resp. `1_{𝓘∖{c}}`). -/
theorem rank_quot_of_spanCard (u : ℕ) (vs : List ℕ) (r : ℕ) (hu : toVec u ≠ 0)
    (hlt : ∀ w ∈ xorSpan (u :: vs), w < 2 ^ 9) (h : spanCard (u :: vs) = 2 ^ (r + 1)) :
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (u :: vs))).map
      (Submodule.span (ZMod 2) {toVec u}).mkQ) = r := by
  have h1 := finrank_span_eq (u :: vs) r hlt h
  have hmem : toVec u ∈ vecSet (u :: vs) := by
    simp only [vecSet, Set.mem_ofPred_eq]
    exact ⟨u, List.mem_cons.2 (Or.inl rfl), rfl⟩
  have h2 := finrank_map_mkQ_add_one (Submodule.span (ZMod 2) (vecSet (u :: vs))) (toVec u) hu
    (Submodule.subset_span hmem)
  omega

/-- `toVec u ≠ 0` when bit `i < 9` of `u` is set. -/
theorem toVec_ne_zero (u i : ℕ) (hi : i < 9) (hb : u.testBit i = true) : toVec u ≠ 0 := by
  intro h
  have e := congrFun h ⟨i, hi⟩
  have e1 : toVec u ⟨i, hi⟩ = 1 := by simp [toVec, hb]
  rw [e1] at e
  exact one_ne_zero e

/-- [M3], Lemma 6.1 and Table 1, `r` itself: for every row, the image of the `F₂`-span of `1` and the parity vectors
in the quotient by `⟨1⟩` (`1 = 1_𝓘`, resp. `1_{𝓘∖{c}}` over a cell line `L_c`) has dimension `r`: `2` for `α = 0` and
`β = 0`, `6` for the four lines `α ± β = ±√3E` (in the order `pp`, `pm`, `mp`, `mm` of `M3Finite`), `3` for `Γ+` and `Γ-`, `5` for the corner lines, `4` for the edge
lines, `3` for the centre line. The parity lists are K13's (`M3Finite.row_alpha0`, …, `cellParity`, `gamParity`). -/
theorem table1_r :
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]].map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 2 ∧
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (-1, 0), (-1, 1)], [(1, -1), (1, 0), (1, 1)], [(0, -1), (0, 0), (0, 1)]].map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 2 ∧
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]].map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 6 ∧
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 6 ∧
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]].map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 6 ∧
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells ::
      [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 6 ∧
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells :: gamParity.map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 3 ∧
    Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells :: gamParityM.map mask))).map
      (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 3 ∧
    (∀ c ∈ corners, Module.finrank (ZMod 2)
      ((Submodule.span (ZMod 2) (vecSet (mask (cells.erase c) :: (cellParity c).map mask))).map
        (Submodule.span (ZMod 2) {toVec (mask (cells.erase c))}).mkQ) = 5) ∧
    (∀ c ∈ edges, Module.finrank (ZMod 2)
      ((Submodule.span (ZMod 2) (vecSet (mask (cells.erase c) :: (cellParity c).map mask))).map
        (Submodule.span (ZMod 2) {toVec (mask (cells.erase c))}).mkQ) = 4) ∧
    Module.finrank (ZMod 2)
      ((Submodule.span (ZMod 2) (vecSet (mask (cells.erase (0, 0)) :: (cellParity (0, 0)).map mask))).map
        (Submodule.span (ZMod 2) {toVec (mask (cells.erase (0, 0)))}).mkQ) = 3 := by
  have h511 : toVec (mask cells) ≠ 0 := toVec_ne_zero _ 0 (by norm_num) (by decide +kernel)
  have hc : ∀ c ∈ cells, toVec (mask (cells.erase c)) ≠ 0 := by
    intro c hc
    -- every `1_{𝓘∖{c}}` has bit 0 or bit 8 set
    have hb : ∀ c ∈ cells, (mask (cells.erase c)).testBit 0 = true ∨ (mask (cells.erase c)).testBit 8 = true := by
      decide +kernel
    rcases hb c hc with h | h
    · exact toVec_ne_zero _ 0 (by norm_num) h
    · exact toVec_ne_zero _ 8 (by norm_num) h
  have hcor : ∀ c ∈ corners, c ∈ cells := by decide +kernel
  have hedg : ∀ c ∈ edges, c ∈ cells := by decide +kernel
  refine ⟨rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) (LineRow_span row_alpha0),
    rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) (LineRow_span row_beta0),
    rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) (LineRow_span row_sqrt3_pp),
    rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) (LineRow_span row_sqrt3_pm),
    rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) (LineRow_span row_sqrt3_mp),
    rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) (LineRow_span row_sqrt3_mm),
    rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) row_gamma.2.2.2.2.2,
    rank_quot_of_spanCard _ _ _ h511 (by decide +kernel) row_gamma_minus.2.2.2.2,
    fun c hc' => rank_quot_of_spanCard _ _ _ (hc c (hcor c hc')) ?_ ((rows_cells.2.1 c hc').2),
    fun c hc' => rank_quot_of_spanCard _ _ _ (hc c (hedg c hc')) ?_ ((rows_cells.2.2.1 c hc').2),
    rank_quot_of_spanCard _ _ _ (hc (0, 0) (by decide +kernel)) (by decide +kernel) rows_cells.2.2.2.2⟩
  · revert c
    decide +kernel
  · revert c
    decide +kernel

/-! ## The kernel of the Kummer pairing -/

/-- Parity of a 9-bit mask (`true` iff an odd number of the bits `0, …, 8` are set). -/
def oddMask (x : ℕ) : Bool := ((List.range 9).filter (fun i => x.testBit i)).length % 2 == 1

/-- The kernel of the Kummer pairing of Lemma 6.1: the even subsets `T ⊆ U` (9-bit masks) with `|T ∩ v|` even for
every parity vector `v` of `vs`. -/
def kummerKer (U : ℕ) (vs : List ℕ) : List ℕ :=
  (List.range 512).filter (fun T => T &&& U == T && !oddMask T && vs.all (fun v => !oddMask (T &&& v)))

/-- [M3], Lemma 6.1, rows `α = 0` and `β = 0` of Table 1 (`r = 2`): `2^(8-2) = 64` even subsets in the kernel. -/
theorem kummer_lines0 :
    (kummerKer 511 ([[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]].map mask)).length
      = 2 ^ (8 - 2) ∧
    (kummerKer 511 ([[(-1, -1), (-1, 0), (-1, 1)], [(1, -1), (1, 0), (1, 1)], [(0, -1), (0, 0), (0, 1)]].map mask)).length
      = 2 ^ (8 - 2) ∧
    mask cells = 511 := by
  decide +kernel

/-- [M3], Lemma 6.1, the four rows `α ± β = ±√3E` (`r = 6`; the parity lists of K13's `M3Finite.row_sqrt3_pp`,
`_pm`, `_mp`, `_mm`, in this order): `2^(8-6) = 4`. -/
theorem kummer_sqrt3 :
    (kummerKer 511 ([[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]].map
      mask)).length = 2 ^ (8 - 6) ∧
    (kummerKer 511 ([[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map
      mask)).length = 2 ^ (8 - 6) ∧
    (kummerKer 511 ([[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]].map
      mask)).length = 2 ^ (8 - 6) ∧
    (kummerKer 511 ([[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]].map
      mask)).length = 2 ^ (8 - 6) := by
  decide +kernel

/-- [M3], Lemma 6.1, rows `Γ+` and `Γ-` (`r = 3`): `2^(8-3) = 32`. -/
theorem kummer_gamma :
    (kummerKer 511 (gamParity.map mask)).length = 2 ^ (8 - 3) ∧
    (kummerKer 511 (gamParityM.map mask)).length = 2 ^ (8 - 3) := by
  decide +kernel

/-- [M3], Lemma 6.1, the nine cell lines (subsets of `𝓘∖{c}`): corner lines `2^(7-5) = 4`, edge lines `2^(7-4) = 8`,
the centre line `2^(7-3) = 16`. -/
theorem kummer_cells :
    (∀ c ∈ corners, (kummerKer (mask (cells.erase c)) ((cellParity c).map mask)).length = 2 ^ (7 - 5)) ∧
    (∀ c ∈ edges, (kummerKer (mask (cells.erase c)) ((cellParity c).map mask)).length = 2 ^ (7 - 4)) ∧
    (kummerKer (mask (cells.erase (0, 0))) ((cellParity (0, 0)).map mask)).length = 2 ^ (7 - 3) := by
  decide +kernel

end LeanRank.M3K14

#print axioms LeanRank.M3K14.finrank_map_mkQ_add_one
#print axioms LeanRank.M3K14.rank_quot_of_spanCard
#print axioms LeanRank.M3K14.toVec_ne_zero
#print axioms LeanRank.M3K14.table1_r
#print axioms LeanRank.M3K14.kummer_lines0
#print axioms LeanRank.M3K14.kummer_sqrt3
#print axioms LeanRank.M3K14.kummer_gamma
#print axioms LeanRank.M3K14.kummer_cells
