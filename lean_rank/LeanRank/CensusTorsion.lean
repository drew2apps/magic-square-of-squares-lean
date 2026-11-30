import LeanRank.RankZeroNode
import LeanRank.CensusClosure

/-!
# `#E(ℚ) ≤ 8` when every reduction has 16 points

Written by an AI model (k7, run 17); not read by a person.  Part of the Lean proofs of 125 census closures (`CensusRows.no_mss_rows`; run 17, a tier promotion, no count change).

For some census curves `E : y² = x(x − e₂)(x − e₃)` of rank 0, `E(ℚ)` has 8 points but every good reduction has a
multiple of 16 points (a curve isogenous to `E` has 16 rational torsion points), so `CensusClosure.card_le` gives only
`#E(ℚ) ≤ 16`.  Here:

* `card_dvd`: reduction at `p` is injective (rank 0), so `#E(ℚ)` divides `#Ẽ(𝔽_p)` (Lagrange in `Ẽ(𝔽_p)`).
* `sq_of_double_eq`: if `2(x, y) = (0, 0)` then `x² = e₂e₃` (the tangent at `(x, y)` meets the curve again at
  `x = 0`: `(3x² − 2(e₂+e₃)x + e₂e₃)² − 4y²(2x − e₂ − e₃) = (x² − e₂e₃)²`).
* `card_le_eight`: if `#E(ℚ) ∣ 16`, `e₂` and `e₃` are not squares, and for `r² = e₂e₃` neither `r − e₂` nor `−r` is a
  square, then `#E(ℚ) ≤ 8`.  Proof: `#E(ℚ) = #E[2]·#2E = 4·#2E`; if `#2E = 4`, then `2E` meets `E[2]` only in
  `0, (0, 0)` (a double has trivial `x − T` class `Ψ(μ ·)`, and `(e₂, 0)`, `(e₃, 0)` do not), so some `s ∈ 2E` has
  `2s = (0, 0)`, hence `x(s) = ±r`, and the class of `s` is not trivial.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.RankZeroGen LeanRank.CensusClosure
open LeanRank.RankZero (intPrime cls cls_eq cls_one)

namespace LeanRank.CensusTorsion

/-! ### 1. `#E(ℚ)` divides `#Ẽ(𝔽_p)` -/

theorem card_dvd (p : ℕ) [Fact p.Prime] [NeZero p] (a b : ℤ) [(curve (-a) (-b)).IsElliptic]
    [(redCurve (intPrime p) (W₀ a b)).IsElliptic]
    (hram : ¬ ((p : ℤ) ^ (p - 1) ∣ (p : ℤ)))
    (h0 : Module.finrank ℤ (curve (-a) (-b)).Point = 0) (Ep : WeierstrassCurve (ZMod p))
    (hE : (((W₀ a b).toAffine ⁄ (ZMod p)) : WeierstrassCurve _).toAffine = Ep.toAffine) {N : ℕ}
    (hN : Fintype.card Ep.toAffine.Point = N) :
    Nat.card (curve (-a) (-b)).Point ∣ N := by
  have hc := natCard_red p a b Ep hE hN
  have hinj := red_injective p a b hram (isOfFinAddOrder_of_finrank h0)
  rw [← hc, Nat.card_congr (AddMonoidHom.ofInjective hinj).toEquiv]
  exact AddSubgroup.card_addSubgroup_dvd_card _

/-! ### 2. Square classes -/

theorem modPow_mul_self (z : Units.modPow ℚ 2) : z * z = 1 := by
  induction z using QuotientGroup.induction_on with
  | H u =>
    rw [← QuotientGroup.mk_mul, Units.modPow.mk_eq_one_iff_isSquare]
    exact ⟨u, rfl⟩

theorem isSquare_of_cls_eq_one {x : ℚ} (hx : x ≠ 0) (h : cls x = 1) : IsSquare x := by
  rw [LeanRank.RankZero.cls, dif_neg hx, Units.modPow.mk_eq_one_iff_isSquare] at h
  obtain ⟨r, hr⟩ := h
  exact ⟨r, by simpa using hr⟩

theorem not_isSquare_between {N k : ℕ} (h1 : k * k < N) (h2 : N < (k + 1) * (k + 1)) {q : ℚ}
    (hq : q = N) : ¬ IsSquare q := by
  rintro ⟨r, hr⟩
  exact not_sq_between h1 h2 (r := r) (by rw [← hq, hr]; ring)

theorem not_isSquare_neg {q : ℚ} (hq : q < 0) : ¬ IsSquare q := by
  rintro ⟨r, hr⟩
  nlinarith [mul_self_nonneg r]

open Classical in
theorem cls_one_of_mem {d : ℤ × ℤ}
    (h : (1 : Units.modPow ℚ 2 × Units.modPow ℚ 2 × Units.modPow ℚ 2) ∈ Tset [d]) :
    cls (d.1 : ℚ) = 1 ∧ cls (d.2 : ℚ) = 1 := by
  unfold Tset at h
  rw [List.mem_toFinset, List.map_singleton, List.mem_singleton] at h
  exact ⟨(congrArg Prod.fst h).symm, (congrArg (fun z => z.2.1) h).symm⟩

/-! ### 3. Doubling to `(0, 0)` -/

section

variable {e₂ e₃ : ℤ}

theorem sq_of_double_eq {x y : ℚ} (h : (curve e₂ e₃).Nonsingular x y)
    (h0 : (curve e₂ e₃).Nonsingular 0 0)
    (hS : (Point.some x y h : (curve e₂ e₃).Point) + Point.some x y h = Point.some 0 0 h0) :
    x ^ 2 = (e₂ : ℚ) * e₃ := by
  by_cases hy : y = (curve e₂ e₃).negY x y
  · rw [Point.add_self_of_Y_eq hy] at hS
    exact absurd hS.symm (Point.some_ne_zero _)
  · rw [Point.add_self_of_Y_ne hy] at hS
    simp only [Point.some.injEq] at hS
    obtain ⟨hX, -⟩ := hS
    have hEq : y ^ 2 = x * (x - e₂) * (x - e₃) := (LeanRank.RankZeroGen.equation_iff' x y).mp h.1
    have hneg : (curve e₂ e₃).negY x y = -y := by simp only [negY, curve]; ring
    have hy0 : y ≠ 0 := by
      intro h1
      apply hy
      rw [hneg, h1, neg_zero]
    have h2y : (2 : ℚ) * y ≠ 0 := mul_ne_zero two_ne_zero hy0
    set ℓ := (curve e₂ e₃).slope x x y y with hℓ
    have key : ℓ * (2 * y) = 3 * x ^ 2 - 2 * ((e₂ : ℚ) + e₃) * x + (e₂ : ℚ) * e₃ := by
      rw [hℓ, slope_of_Y_ne rfl hy, hneg]
      have e1 : y - -y = 2 * y := by ring
      rw [e1, div_mul_cancel₀ _ h2y]
      simp only [curve]
      ring
    have hX' : ℓ ^ 2 = 2 * x - ((e₂ : ℚ) + e₃) := by
      simp only [addX, curve] at hX
      linarith
    have h4 : (x ^ 2 - (e₂ : ℚ) * e₃) ^ 2 = 0 := by
      have e1 : (x ^ 2 - (e₂ : ℚ) * e₃) ^ 2 =
          (3 * x ^ 2 - 2 * ((e₂ : ℚ) + e₃) * x + (e₂ : ℚ) * e₃) ^ 2 -
            4 * (x * (x - e₂) * (x - e₃)) * (2 * x - ((e₂ : ℚ) + e₃)) := by ring
      rw [e1, ← key, ← hEq, ← hX']
      ring
    have h5 := (pow_eq_zero_iff (n := 2) (by norm_num)).mp h4
    linarith

/-! ### 4. `#E(ℚ) ≤ 8` -/

theorem card_le_eight (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃)
    [(curve e₂ e₃).IsElliptic] [Finite (curve e₂ e₃).Point]
    (hdvd : Nat.card (curve e₂ e₃).Point ∣ 16)
    (hT2 : ¬ IsSquare (e₂ : ℚ)) (hT3 : ¬ IsSquare (e₃ : ℚ))
    (r : ℤ) (hr : r * r = e₂ * e₃) (hrp : ¬ IsSquare ((r : ℚ) - e₂)) (hrm : ¬ IsSquare (-(r : ℚ))) :
    Nat.card (curve e₂ e₃).Point ≤ 8 := by
  classical
  have a2 : (e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a3 : (e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  have a23 : (e₂ : ℚ) ≠ e₃ := by exact_mod_cast h23
  have hrQ : (r : ℚ) * r = (e₂ : ℚ) * e₃ := by exact_mod_cast hr
  have hr0 : (r : ℚ) ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hrQ
    exact mul_ne_zero a2 a3 hrQ.symm
  -- `#E[2] = 4`
  have hroots : Nat.card {x : ℚ // (curve e₂ e₃).f.eval x = 0} = 3 := by
    have : {x : ℚ // (curve e₂ e₃).f.eval x = 0} ≃
        ({0, (e₂ : ℚ), (e₃ : ℚ)} : Finset ℚ) := by
      refine Equiv.subtypeEquivRight fun x => ?_
      rw [LeanRank.RankZeroGen.eval_f]
      simp only [Finset.mem_insert, Finset.mem_singleton]
      constructor
      · intro hx
        rcases mul_eq_zero.mp hx with h1 | h1
        · rcases mul_eq_zero.mp h1 with h2 | h2
          · exact Or.inl h2
          · exact Or.inr (Or.inl (by linarith))
        · exact Or.inr (Or.inr (by linarith))
      · rintro (rfl | rfl | rfl) <;> ring
    rw [Nat.card_congr this, Nat.card_eq_fintype_card, Fintype.card_coe]
    rw [Finset.card_insert_of_notMem, Finset.card_pair a23]
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
    exact ⟨Ne.symm a2, Ne.symm a3⟩
  set ψ := nsmulAddMonoidHom (α := (curve e₂ e₃).Point) 2 with hψ
  have hK : Nat.card ψ.ker = 4 := by rw [hψ, card_ker_nsmul_two, hroots]
  have hGKR := AddSubgroup.card_ker_mul_card_range ψ
  rw [hK] at hGKR
  by_contra hgt
  push Not at hgt
  -- `#2E = 4`
  have hR : Nat.card ψ.range ∣ 4 := by
    have h16 := hdvd
    rw [← hGKR] at h16
    exact Nat.dvd_of_mul_dvd_mul_left (by norm_num : 0 < 4) (by simpa using h16)
  have hRle : Nat.card ψ.range ≤ 4 := Nat.le_of_dvd (by norm_num) hR
  have hR3 : Nat.card ψ.range ≠ 3 := by
    intro h
    rw [h] at hR
    norm_num at hR
  have hR4 : Nat.card ψ.range = 4 := by omega
  -- the elements of `2E` are killed by `4`
  have h4 : ∀ s ∈ ψ.range, 4 • s = 0 := by
    intro s hs
    have := card_nsmul_eq_zero' (x := (⟨s, hs⟩ : ψ.range))
    rw [hR4] at this
    simpa using congrArg Subtype.val this
  -- doubles have trivial class
  have hdbl : ∀ s ∈ ψ.range, Ψ (μ (Multiplicative.ofAdd s)) = 1 := by
    rintro s ⟨u, rfl⟩
    have e1 : ψ u = u + u := by rw [hψ, nsmulAddMonoidHom_apply, two_nsmul]
    rw [e1, ofAdd_add, map_mul, map_mul]
    simp only [Prod.ext_iff, Prod.fst_mul, Prod.snd_mul, Prod.fst_one, Prod.snd_one, modPow_mul_self,
      and_self]
  have h0ns : (curve e₂ e₃).Nonsingular 0 0 := ns (by ring)
  -- a point of order 2 in `2E` is `0` or `(0, 0)`
  have hRK : ∀ t ∈ ψ.range, t + t = 0 → t = 0 ∨ t = Point.some 0 0 h0ns := by
    intro t ht htt
    rcases t with _ | ⟨x, y, h⟩
    · exact Or.inl rfl
    · right
      have hneg : (curve e₂ e₃).negY x y = -y := by simp only [negY, curve]; ring
      have hy : y = (curve e₂ e₃).negY x y := by
        by_contra hne
        rw [Point.add_self_of_Y_ne hne] at htt
        exact Point.some_ne_zero _ htt
      have hy0 : y = 0 := by rw [hneg] at hy; linarith
      have hEq : y ^ 2 = x * (x - e₂) * (x - e₃) := (LeanRank.RankZeroGen.equation_iff' x y).mp h.1
      rw [hy0] at hEq
      have hx : x = 0 ∨ x = e₂ ∨ x = e₃ := by
        have e0 : x * (x - e₂) * (x - e₃) = 0 := by rw [← hEq]; ring
        rcases mul_eq_zero.mp e0 with h1 | h1
        · rcases mul_eq_zero.mp h1 with h4 | h4
          · exact Or.inl h4
          · exact Or.inr (Or.inl (by linarith))
        · exact Or.inr (Or.inr (by linarith))
      subst hy0
      rcases hx with rfl | rfl | rfl
      · rfl
      · exfalso
        have hd := hdbl _ ht
        have hx0 : (curve e₂ e₃).f.eval (e₂ : ℚ) = 0 := by rw [LeanRank.RankZeroGen.eval_f]; ring
        have hmem : Ψ (μ (Multiplicative.ofAdd (Point.some (e₂ : ℚ) 0 h))) ∈
            Tset [(e₂, e₂ * (e₂ - e₃))] := by
          rw [μ_apply, μ₀_some, μX_of_eval_f_eq_zero hx0]
          exact mem_Tset_of _ (v₁ := (e₂ : ℚ)) (v₂ := (e₂ : ℚ) * (e₂ - e₃)) (v₃ := (e₂ : ℚ) - e₃)
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)
            ⟨(e₂, e₂ * (e₂ - e₃)), by simp, 1, 1, 1 / (e₂ : ℚ), one_ne_zero, one_ne_zero,
              one_div_ne_zero a2, by simp, by push_cast; ring, by
                push_cast
                rw [div_pow, one_pow, mul_one_div, eq_div_iff (pow_ne_zero 2 a2)]
                ring⟩
        rw [hd] at hmem
        exact hT2 (isSquare_of_cls_eq_one a2 (cls_one_of_mem hmem).1)
      · exfalso
        have hd := hdbl _ ht
        have hx0 : (curve e₂ e₃).f.eval (e₃ : ℚ) = 0 := by rw [LeanRank.RankZeroGen.eval_f]; ring
        have hmem : Ψ (μ (Multiplicative.ofAdd (Point.some (e₃ : ℚ) 0 h))) ∈
            Tset [(e₃, e₃ - e₂)] := by
          rw [μ_apply, μ₀_some, μX_of_eval_f_eq_zero hx0]
          exact mem_Tset_of _ (v₁ := (e₃ : ℚ)) (v₂ := (e₃ : ℚ) - e₂) (v₃ := (e₃ : ℚ) * (e₃ - e₂))
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)
            ⟨(e₃, e₃ - e₂), by simp, 1, 1, 1, one_ne_zero, one_ne_zero, one_ne_zero,
              by simp, by push_cast; ring, by push_cast; ring⟩
        rw [hd] at hmem
        exact hT3 (isSquare_of_cls_eq_one a3 (cls_one_of_mem hmem).1)
  -- some `s ∈ 2E` is neither `0` nor `(0, 0)`
  obtain ⟨s, hs, hs0, hsT⟩ : ∃ s ∈ ψ.range, s ≠ 0 ∧ s ≠ Point.some 0 0 h0ns := by
    by_contra hall
    push Not at hall
    have hinj : Function.Injective (fun t : ψ.range => decide ((t : (curve e₂ e₃).Point) = 0)) := by
      rintro ⟨t, ht⟩ ⟨t', ht'⟩ htt
      dsimp only at htt
      apply Subtype.ext
      show t = t'
      by_cases h1 : t = 0
      · have h2 : t' = 0 := by simpa [h1] using htt.symm
        rw [h1, h2]
      · have h2 : t' ≠ 0 := by simpa [h1] using htt.symm
        rw [hall t ht h1, hall t' ht' h2]
    have := Nat.card_le_card_of_injective _ hinj
    rw [hR4, Nat.card_eq_fintype_card, Fintype.card_bool] at this
    omega
  -- `2s = (0, 0)`
  have hss : s + s = Point.some 0 0 h0ns := by
    have hs2 : s + s ∈ ψ.range := ⟨s, by rw [hψ, nsmulAddMonoidHom_apply, two_nsmul]⟩
    have h44 : (s + s) + (s + s) = 0 := by
      have := h4 s hs
      rw [show (4 : ℕ) = 2 + 2 from rfl, add_nsmul, two_nsmul] at this
      exact this
    rcases hRK _ hs2 h44 with h1 | h1
    · exfalso
      rcases hRK s hs h1 with h2 | h2
      · exact hs0 h2
      · exact hsT h2
    · exact h1
  -- `s = (x, y)` with `x = ±r`
  rcases s with _ | ⟨x, y, h⟩
  · exact hs0 rfl
  have hx2 := sq_of_double_eq h h0ns hss
  have hd := hdbl _ hs
  have hEq : y ^ 2 = x * (x - e₂) * (x - e₃) := (LeanRank.RankZeroGen.equation_iff' x y).mp h.1
  have hxr : x = r ∨ x = -r := by
    have e1 : (x - r) * (x + r) = 0 := by linear_combination hx2 - hrQ
    rcases mul_eq_zero.mp e1 with h1 | h1
    · left; linarith
    · right; linarith
  have hx0 : x ≠ 0 := by
    rintro rfl
    rcases hxr with h1 | h1
    · exact hr0 h1.symm
    · exact hr0 (by linarith)
  have hxe2 : x - e₂ ≠ 0 := by
    intro h1
    have : x = e₂ := by linarith
    rw [this] at hx2
    apply a23
    apply mul_left_cancel₀ a2
    linear_combination hx2
  have hxe3 : x - e₃ ≠ 0 := by
    intro h1
    have : x = e₃ := by linarith
    rw [this] at hx2
    apply a23
    apply mul_right_cancel₀ a3
    linear_combination -hx2
  have hy0 : y ≠ 0 := by
    intro h1
    rw [h1] at hEq
    have : x * (x - e₂) * (x - e₃) = 0 := by rw [← hEq]; ring
    exact mul_ne_zero (mul_ne_zero hx0 hxe2) hxe3 this
  have hfx : (curve e₂ e₃).f.eval x ≠ 0 := by
    rw [LeanRank.RankZeroGen.eval_f]; exact mul_ne_zero (mul_ne_zero hx0 hxe2) hxe3
  rcases hxr with rfl | rfl
  · -- `x = r`: the class of `x − e₂` is trivial
    have hmem : Ψ (μ (Multiplicative.ofAdd (Point.some (r : ℚ) y h))) ∈ Tset [(r, r - e₂)] := by
      rw [μ_apply, μ₀_some, μX_of_eval_f_ne_zero hfx]
      exact mem_Tset_of _ (v₁ := (r : ℚ)) (v₂ := (r : ℚ) - e₂) (v₃ := (r : ℚ) - e₃)
        (by rw [ev_mk]; simp) (by rw [ev_mk]; simp) (by rw [ev_mk]; simp)
        ⟨(r, r - e₂), by simp, 1, 1, y / ((r : ℚ) * (r - e₂)), one_ne_zero, one_ne_zero,
          div_ne_zero hy0 (mul_ne_zero hx0 hxe2), by simp, by push_cast; ring, by
            push_cast
            rw [div_pow, mul_div_assoc', eq_div_iff (pow_ne_zero 2 (mul_ne_zero hx0 hxe2)), hEq]
            ring⟩
    rw [hd] at hmem
    exact hrp (isSquare_of_cls_eq_one hxe2 (by simpa using (cls_one_of_mem hmem).2))
  · -- `x = −r`: the class of `x` is trivial
    have hmem : Ψ (μ (Multiplicative.ofAdd (Point.some (-(r : ℚ)) y h))) ∈ Tset [(-r, -r - e₂)] := by
      rw [μ_apply, μ₀_some, μX_of_eval_f_ne_zero hfx]
      exact mem_Tset_of _ (v₁ := -(r : ℚ)) (v₂ := -(r : ℚ) - e₂) (v₃ := -(r : ℚ) - e₃)
        (by rw [ev_mk]; simp) (by rw [ev_mk]; simp) (by rw [ev_mk]; simp)
        ⟨(-r, -r - e₂), by simp, 1, 1, y / (-(r : ℚ) * (-(r : ℚ) - e₂)), one_ne_zero, one_ne_zero,
          div_ne_zero hy0 (mul_ne_zero hx0 hxe2), by simp, by push_cast; ring, by
            push_cast
            rw [div_pow, mul_div_assoc', eq_div_iff (pow_ne_zero 2 (mul_ne_zero hx0 hxe2)), hEq]
            ring⟩
    rw [hd] at hmem
    exact hrm (isSquare_of_cls_eq_one hx0 (by simpa using (cls_one_of_mem hmem).1))

end

end LeanRank.CensusTorsion

#print axioms LeanRank.CensusTorsion.card_dvd
#print axioms LeanRank.CensusTorsion.modPow_mul_self
#print axioms LeanRank.CensusTorsion.isSquare_of_cls_eq_one
#print axioms LeanRank.CensusTorsion.not_isSquare_between
#print axioms LeanRank.CensusTorsion.not_isSquare_neg
#print axioms LeanRank.CensusTorsion.cls_one_of_mem
#print axioms LeanRank.CensusTorsion.sq_of_double_eq
#print axioms LeanRank.CensusTorsion.card_le_eight
