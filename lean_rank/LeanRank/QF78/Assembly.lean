-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Coset
import LeanRank.RankZeroNode

/-!
# 4-descent, part 5: `rank E(ℚ) = 0` from the 2-Selmer classes, the torsion classes and the `Ш` cosets

Written by an AI model (LR78); not read by a person.

`finrank_eq_zero_of_sha`: as `RankZeroGen.finrank_eq_zero_of_rows₂` (Stoll's `card_range_μ`, the injective map
`Ψ`, `descent_gen` with an `XCert` on the class of `x` and an `RCert` on the rows), but the certificate's list
`c.good` may hold more than four classes (the 2-Selmer group, or a superset left by the local tests).  Then:
* `tor` (at most four classes) are realised by rational points (`htor`: `trip τ ∈ range (Ψ ∘ μ)`);
* every class of `c.good` is in `tor`, or is `ξ · τ` up to squares for some `τ ∈ tor` and `ξ ∈ reps`
  (`hdec`, integer square witnesses);
* every `ξ ∈ reps` has no point on its 2-covering (`NoPt`, from the 4-descent) and is not the trivial class.
The image of `Ψ ∘ μ` is a subgroup, so a point of class `ξ · τ` gives one of class `ξ`: impossible.  Hence the image
lies in the classes of `tor`, has at most four elements, and `rank E(ℚ) = 0`.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.RankZero (int_sq_of_rat_sq cls cls_eq cls_one)
open LeanRank.RankZeroGen

namespace LeanRank.QF78

/-- The triple of square classes of a class `(d₁, d₂)` (as in `RankZeroGen.Tset`). -/
noncomputable def trip (d : ℤ × ℤ) : Units.modPow ℚ 2 × Units.modPow ℚ 2 × Units.modPow ℚ 2 :=
  (cls (d.1 : ℚ), cls (d.2 : ℚ), cls ((d.1 * d.2 : ℤ) : ℚ))

theorem cls_mul {a b : ℚ} (ha : a ≠ 0) (hb : b ≠ 0) : cls (a * b) = cls a * cls b := by
  unfold cls
  rw [dif_neg (mul_ne_zero ha hb), dif_neg ha, dif_neg hb, ← QuotientGroup.mk_mul]
  congr 1
  ext
  simp

theorem cls_mul_sq {a w : ℚ} (ha : a ≠ 0) (hw : w ≠ 0) : cls (a * w ^ 2) = cls a := by
  have h0 : a * w ^ 2 ≠ 0 := mul_ne_zero ha (pow_ne_zero 2 hw)
  have := cls_eq (u := Units.mk0 (a * w ^ 2) h0) ha hw (by simp)
  rw [show cls (a * w ^ 2) = QuotientGroup.mk (Units.mk0 (a * w ^ 2) h0) from dif_neg h0]
  exact this

theorem sq_of_cls_eq {a d : ℚ} (ha : a ≠ 0) (hd : d ≠ 0) (h : cls a = cls d) : ∃ q : ℚ, a = d * q ^ 2 := by
  unfold cls at h
  rw [dif_neg ha, dif_neg hd, Units.modPow.mk_eq_mk_iff] at h
  obtain ⟨w, hw⟩ := h
  have hv := congrArg Units.val hw
  simp only [Units.val_mk0, Units.val_mul, Units.val_pow_eq_pow_val] at hv
  have hw0 : (w : ℚ) ≠ 0 := w.ne_zero
  refine ⟨(w : ℚ)⁻¹, ?_⟩
  rw [hv, mul_assoc, ← mul_pow, mul_inv_cancel₀ hw0, one_pow, mul_one]

theorem cls_ne_of_notSq {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) (h : NotSq (a * b)) : cls (a : ℚ) ≠ cls (b : ℚ) := by
  intro he
  obtain ⟨q, hq⟩ := sq_of_cls_eq (by exact_mod_cast ha) (by exact_mod_cast hb) he
  apply notSq_rat h (b * q)
  push_cast; rw [hq]; ring

/-- `trip g = trip x` from integer square witnesses `g.1·x.1 = w₁²`, `g.2·x.2 = w₂²`. -/
theorem trip_eq_of {g x : ℤ × ℤ} (hg1 : g.1 ≠ 0) (hg2 : g.2 ≠ 0) (hx1 : x.1 ≠ 0) (hx2 : x.2 ≠ 0) {w₁ w₂ : ℤ}
    (h1 : g.1 * x.1 = w₁ ^ 2) (h2 : g.2 * x.2 = w₂ ^ 2) : trip g = trip x := by
  have q1 : (x.1 : ℚ) ≠ 0 := by exact_mod_cast hx1
  have q2 : (x.2 : ℚ) ≠ 0 := by exact_mod_cast hx2
  have w1z : w₁ ≠ 0 := by rintro rfl; apply mul_ne_zero hg1 hx1; rw [h1]; ring
  have w2z : w₂ ≠ 0 := by rintro rfl; apply mul_ne_zero hg2 hx2; rw [h2]; ring
  have w1 : (w₁ : ℚ) ≠ 0 := by exact_mod_cast w1z
  have w2 : (w₂ : ℚ) ≠ 0 := by exact_mod_cast w2z
  have c1 : (g.1 : ℚ) * x.1 = w₁ ^ 2 := by exact_mod_cast h1
  have c2 : (g.2 : ℚ) * x.2 = w₂ ^ 2 := by exact_mod_cast h2
  have e1 : (g.1 : ℚ) = x.1 * (w₁ / x.1) ^ 2 := by
    rw [div_pow, ← mul_div_assoc, eq_div_iff (pow_ne_zero 2 q1)]
    linear_combination (x.1 : ℚ) * c1
  have e2 : (g.2 : ℚ) = x.2 * (w₂ / x.2) ^ 2 := by
    rw [div_pow, ← mul_div_assoc, eq_div_iff (pow_ne_zero 2 q2)]
    linear_combination (x.2 : ℚ) * c2
  have e3 : ((g.1 * g.2 : ℤ) : ℚ) = ((x.1 * x.2 : ℤ) : ℚ) * (w₁ * w₂ / (x.1 * x.2)) ^ 2 := by
    push_cast
    rw [div_pow, ← mul_div_assoc, eq_div_iff (pow_ne_zero 2 (mul_ne_zero q1 q2))]
    linear_combination ((x.1 : ℚ) * x.2 * g.2 * x.2) * c1 + ((x.1 : ℚ) * x.2 * w₁ ^ 2) * c2
  have q12 : ((x.1 * x.2 : ℤ) : ℚ) ≠ 0 := by push_cast; exact mul_ne_zero q1 q2
  unfold trip
  rw [e3, e1, e2, cls_mul_sq q1 (div_ne_zero w1 q1), cls_mul_sq q2 (div_ne_zero w2 q2),
    cls_mul_sq q12 (div_ne_zero (mul_ne_zero w1 w2) (mul_ne_zero q1 q2))]

theorem trip_mul {x y : ℤ × ℤ} (hx1 : x.1 ≠ 0) (hx2 : x.2 ≠ 0) (hy1 : y.1 ≠ 0) (hy2 : y.2 ≠ 0) :
    trip (x.1 * y.1, x.2 * y.2) = trip x * trip y := by
  have q : ∀ a : ℤ, a ≠ 0 → (a : ℚ) ≠ 0 := fun a h => by exact_mod_cast h
  unfold trip
  refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> simp only [Prod.fst_mul, Prod.snd_mul]
  · push_cast; exact cls_mul (q _ hx1) (q _ hy1)
  · push_cast; exact cls_mul (q _ hx2) (q _ hy2)
  · rw [← cls_mul (q _ (mul_ne_zero hx1 hx2)) (q _ (mul_ne_zero hy1 hy2))]
    congr 1
    push_cast
    ring

section Curve

variable {e₂ e₃ : ℤ} [(curve e₂ e₃).IsElliptic]

/-- `Ψ` of a unit with known (nonzero) values at the three roots. -/
theorem Ψ_unit_eq {a : (curve e₂ e₃).A} (ha : IsUnit a) {v₁ v₂ v₃ : ℚ} (h₁ : ev 0 r0 a = v₁)
    (h₂ : ev (e₂ : ℚ) r2 a = v₂) (h₃ : ev (e₃ : ℚ) r3 a = v₃) :
    Ψ (ha.unit : (curve e₂ e₃).M) = (cls v₁, cls v₂, cls v₃) := by
  have hΨ : Ψ (ha.unit : (curve e₂ e₃).M) =
      (QuotientGroup.mk (Units.map (ev 0 r0).toMonoidHom ha.unit),
        QuotientGroup.mk (Units.map (ev (e₂ : ℚ) r2).toMonoidHom ha.unit),
        QuotientGroup.mk (Units.map (ev (e₃ : ℚ) r3).toMonoidHom ha.unit)) := rfl
  have u₁ : IsUnit (ev 0 r0 a) := ha.map _
  have u₂ : IsUnit (ev (e₂ : ℚ) r2 a) := ha.map _
  have u₃ : IsUnit (ev (e₃ : ℚ) r3 a) := ha.map _
  rw [hΨ]
  refine Prod.ext (cls_of one_ne_zero ?_) (Prod.ext (cls_of one_ne_zero ?_) (cls_of one_ne_zero ?_))
  · simp [h₁]
  · simp [h₂]
  · simp [h₃]

/-- The value of `Ψ ∘ μ` at every point: `1`, a point of order 2, or `(cls x, cls (x − e₂), cls (x − e₃))`. -/
theorem Ψμ_cases (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) (P : (curve e₂ e₃).Point) :
    Ψ (μ (Multiplicative.ofAdd P)) = 1 ∨
    Ψ (μ (Multiplicative.ofAdd P)) = (cls ((e₂ : ℚ) * e₃), cls (-(e₂ : ℚ)), cls (-(e₃ : ℚ))) ∨
    Ψ (μ (Multiplicative.ofAdd P)) = (cls (e₂ : ℚ), cls ((e₂ : ℚ) * (e₂ - e₃)), cls ((e₂ : ℚ) - e₃)) ∨
    Ψ (μ (Multiplicative.ofAdd P)) = (cls (e₃ : ℚ), cls ((e₃ : ℚ) - e₂), cls ((e₃ : ℚ) * (e₃ - e₂))) ∨
    ∃ x y : ℚ, y ^ 2 = x * (x - e₂) * (x - e₃) ∧ x ≠ 0 ∧ x - e₂ ≠ 0 ∧ x - e₃ ≠ 0 ∧
      Ψ (μ (Multiplicative.ofAdd P)) = (cls x, cls (x - e₂), cls (x - e₃)) := by
  rw [μ_apply]
  rcases P with _ | ⟨x, y, h⟩
  · left
    exact (show Ψ (μ₀ (W := curve e₂ e₃) 0) = 1 by rw [μ₀_zero, map_one])
  · rw [μ₀_some]
    by_cases hx : (curve e₂ e₃).f.eval x = 0
    · rw [μX_of_eval_f_eq_zero hx]
      rw [LeanRank.RankZeroGen.eval_f] at hx
      have hx' : x = 0 ∨ x = e₂ ∨ x = e₃ := by
        rcases mul_eq_zero.mp hx with h1 | h1
        · rcases mul_eq_zero.mp h1 with h2 | h2
          · exact Or.inl h2
          · exact Or.inr (Or.inl (by linarith))
        · exact Or.inr (Or.inr (by linarith))
      rcases hx' with rfl | rfl | rfl
      · right; left
        exact Ψ_unit_eq _ (by rw [ev_mk]; simp [curve]; try ring)
          (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)
      · right; right; left
        exact Ψ_unit_eq _ (by rw [ev_mk]; simp [curve]; try ring)
          (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)
      · right; right; right; left
        exact Ψ_unit_eq _ (by rw [ev_mk]; simp [curve]; try ring)
          (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)
    · right; right; right; right
      rw [μX_of_eval_f_ne_zero hx]
      have hxe : y ^ 2 = x * (x - e₂) * (x - e₃) := (LeanRank.RankZeroGen.equation_iff' x y).mp h.1
      rw [LeanRank.RankZeroGen.eval_f] at hx
      refine ⟨x, y, hxe, fun h0 => hx (by rw [h0]; ring), fun h0 => hx (by rw [h0]; ring),
        fun h0 => hx (by rw [h0]; ring), ?_⟩
      exact Ψ_unit_eq _ (by rw [ev_mk]; simp) (by rw [ev_mk]; simp) (by rw [ev_mk]; simp)

/-- A rational point with `x(x − e₂)(x − e₃) ≠ 0` realises `(cls x, cls (x − e₂), cls (x − e₃))`. -/
theorem mem_range_point (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) {x y : ℚ}
    (hy : y ^ 2 = x * (x - e₂) * (x - e₃)) (hx : x * (x - e₂) * (x - e₃) ≠ 0) :
    (cls x, cls (x - e₂), cls (x - e₃)) ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  have hns : (curve e₂ e₃).Nonsingular x y :=
    (equation_iff_nonsingular).mp ((LeanRank.RankZeroGen.equation_iff' x y).mpr hy)
  refine ⟨Multiplicative.ofAdd (.some x y hns), ?_⟩
  simp only [MonoidHom.comp_apply]
  rw [μ_apply, μ₀_some]
  have hx' : (curve e₂ e₃).f.eval x ≠ 0 := by rw [LeanRank.RankZeroGen.eval_f]; exact hx
  rw [μX_of_eval_f_ne_zero hx']
  exact Ψ_unit_eq _ (by rw [ev_mk]; simp) (by rw [ev_mk]; simp) (by rw [ev_mk]; simp)

/-- The point `(0, 0)` realises `(cls e₂e₃, cls (−e₂), cls (−e₃))`. -/
theorem mem_range_t0 (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) :
    (cls ((e₂ : ℚ) * e₃), cls (-(e₂ : ℚ)), cls (-(e₃ : ℚ))) ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  have hy : (0 : ℚ) ^ 2 = 0 * (0 - e₂) * (0 - e₃) := by ring
  have hns : (curve e₂ e₃).Nonsingular 0 0 :=
    (equation_iff_nonsingular).mp ((LeanRank.RankZeroGen.equation_iff' (0 : ℚ) 0).mpr hy)
  refine ⟨Multiplicative.ofAdd (.some 0 0 hns), ?_⟩
  simp only [MonoidHom.comp_apply]
  rw [μ_apply, μ₀_some]
  have hx : (curve e₂ e₃).f.eval 0 = 0 := by rw [LeanRank.RankZeroGen.eval_f]; ring
  rw [μX_of_eval_f_eq_zero hx]
  exact Ψ_unit_eq _ (by rw [ev_mk]; simp [curve]; try ring)
    (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)

/-- The point `(e₂, 0)` realises `(cls e₂, cls e₂(e₂ − e₃), cls (e₂ − e₃))`. -/
theorem mem_range_t2 (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) :
    (cls (e₂ : ℚ), cls ((e₂ : ℚ) * (e₂ - e₃)), cls ((e₂ : ℚ) - e₃)) ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  have hy : (0 : ℚ) ^ 2 = (e₂ : ℚ) * (e₂ - e₂) * (e₂ - e₃) := by ring
  have hns : (curve e₂ e₃).Nonsingular (e₂ : ℚ) 0 :=
    (equation_iff_nonsingular).mp ((LeanRank.RankZeroGen.equation_iff' _ _).mpr hy)
  refine ⟨Multiplicative.ofAdd (.some _ _ hns), ?_⟩
  simp only [MonoidHom.comp_apply]
  rw [μ_apply, μ₀_some]
  have hx : (curve e₂ e₃).f.eval (e₂ : ℚ) = 0 := by rw [LeanRank.RankZeroGen.eval_f]; ring
  rw [μX_of_eval_f_eq_zero hx]
  exact Ψ_unit_eq _ (by rw [ev_mk]; simp [curve]; try ring)
    (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)

/-- The point `(e₃, 0)` realises `(cls e₃, cls (e₃ − e₂), cls e₃(e₃ − e₂))`. -/
theorem mem_range_t3 (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) :
    (cls (e₃ : ℚ), cls ((e₃ : ℚ) - e₂), cls ((e₃ : ℚ) * (e₃ - e₂))) ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  have hy : (0 : ℚ) ^ 2 = (e₃ : ℚ) * (e₃ - e₂) * (e₃ - e₃) := by ring
  have hns : (curve e₂ e₃).Nonsingular (e₃ : ℚ) 0 :=
    (equation_iff_nonsingular).mp ((LeanRank.RankZeroGen.equation_iff' _ _).mpr hy)
  refine ⟨Multiplicative.ofAdd (.some _ _ hns), ?_⟩
  simp only [MonoidHom.comp_apply]
  rw [μ_apply, μ₀_some]
  have hx : (curve e₂ e₃).f.eval (e₃ : ℚ) = 0 := by rw [LeanRank.RankZeroGen.eval_f]; ring
  rw [μX_of_eval_f_eq_zero hx]
  exact Ψ_unit_eq _ (by rw [ev_mk]; simp [curve]; try ring)
    (by rw [ev_mk]; simp [curve]; try ring) (by rw [ev_mk]; simp [curve]; try ring)

/-- The trivial class is realised by `0`. -/
theorem mem_range_one : trip (1, 1) ∈ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  refine ⟨1, ?_⟩
  rw [map_one]
  unfold trip
  simp only [Int.cast_one, mul_one, cls_one]
  rfl

/-- A triple of classes equal (up to squares) to `trip τ`. -/
theorem trip_eq_cls {τ : ℤ × ℤ} (h1 : τ.1 ≠ 0) (h2 : τ.2 ≠ 0) {a b c : ℚ} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    {w₁ w₂ w₃ : ℚ} (e1 : a * τ.1 = w₁ ^ 2) (e2 : b * τ.2 = w₂ ^ 2) (e3 : c * (τ.1 * τ.2) = w₃ ^ 2) :
    trip τ = (cls a, cls b, cls c) := by
  have q1 : (τ.1 : ℚ) ≠ 0 := by exact_mod_cast h1
  have q2 : (τ.2 : ℚ) ≠ 0 := by exact_mod_cast h2
  have key : ∀ {u d w : ℚ}, u ≠ 0 → d ≠ 0 → u * d = w ^ 2 → cls u = cls d := by
    intro u d w hu hd h
    have hw : w ≠ 0 := by rintro rfl; apply mul_ne_zero hu hd; rw [h]; ring
    have : u = d * (w / d) ^ 2 := by
      rw [div_pow, ← mul_div_assoc, eq_div_iff (pow_ne_zero 2 hd)]
      linear_combination d * h
    rw [this, cls_mul_sq hd (div_ne_zero hw hd)]
  unfold trip
  push_cast
  rw [key ha q1 e1, key hb q2 e2, key hc (mul_ne_zero q1 q2) e3]

/-- **No point of class `ξ`**: from `NoPt` and `ξ` not trivial. -/
theorem not_mem_range {ξ : ℤ × ℤ} (h2 : e₂ ≠ 0) (h3 : e₃ ≠ 0) (h23 : e₂ ≠ e₃) (hξ1 : ξ.1 ≠ 0) (hξ2 : ξ.2 ≠ 0)
    (hno : NoPt e₂ e₃ ξ.1 ξ.2) (hnt : NotSq ξ.1 ∨ NotSq ξ.2) :
    trip ξ ∉ (Ψ.comp (μ (W := curve e₂ e₃))).range := by
  rintro ⟨m, hm⟩
  simp only [MonoidHom.comp_apply] at hm
  have key := Ψμ_cases h2 h3 h23 (Multiplicative.toAdd m)
  simp only [ofAdd_toAdd] at key
  have q1 : (ξ.1 : ℚ) ≠ 0 := by exact_mod_cast hξ1
  have q2 : (ξ.2 : ℚ) ≠ 0 := by exact_mod_cast hξ2
  have q12 : ((ξ.1 * ξ.2 : ℤ) : ℚ) ≠ 0 := by push_cast; exact mul_ne_zero q1 q2
  have a2 : (e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a3 : (e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  have a23 : (e₂ : ℚ) - e₃ ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast h23)
  have a32 : (e₃ : ℚ) - e₂ ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast h23.symm)
  unfold trip at hm
  rcases key with h | h | h | h | ⟨x, y, hy, hx0, hx2, hx3, h⟩ <;> rw [h] at hm
  · -- the trivial class
    have h1 : cls (ξ.1 : ℚ) = 1 := by have := congrArg Prod.fst hm; simpa using this.symm
    have h2' : cls (ξ.2 : ℚ) = 1 := by have := congrArg (fun z => z.2.1) hm; simpa using this.symm
    rcases hnt with hn | hn
    · obtain ⟨q, hq⟩ := sq_of_cls_eq q1 one_ne_zero (by rw [h1, cls_one])
      exact notSq_rat hn q (by rw [hq]; ring)
    · obtain ⟨q, hq⟩ := sq_of_cls_eq q2 one_ne_zero (by rw [h2', cls_one])
      exact notSq_rat hn q (by rw [hq]; ring)
  · simp only [Prod.mk.injEq] at hm
    obtain ⟨-, hb, hc⟩ := hm
    obtain ⟨q₂, hq₂⟩ := sq_of_cls_eq (neg_ne_zero.mpr a2) q2 hb
    obtain ⟨q₃, hq₃⟩ := sq_of_cls_eq (neg_ne_zero.mpr a3) q12 hc
    push_cast at hq₃
    exact hno 0 0 q₂ q₃ (by ring) (by rw [zero_sub, hq₂]) (by rw [zero_sub, hq₃])
  · simp only [Prod.mk.injEq] at hm
    obtain ⟨ha, -, hc⟩ := hm
    obtain ⟨q₁, hq₁⟩ := sq_of_cls_eq a2 q1 ha
    obtain ⟨q₃, hq₃⟩ := sq_of_cls_eq a23 q12 hc
    push_cast at hq₃
    exact hno e₂ q₁ 0 q₃ hq₁ (by ring) hq₃
  · simp only [Prod.mk.injEq] at hm
    obtain ⟨ha, hb, -⟩ := hm
    obtain ⟨q₁, hq₁⟩ := sq_of_cls_eq a3 q1 ha
    obtain ⟨q₂, hq₂⟩ := sq_of_cls_eq a32 q2 hb
    exact hno e₃ q₁ q₂ 0 hq₁ hq₂ (by ring)
  · simp only [Prod.mk.injEq] at hm
    obtain ⟨ha, hb, hc⟩ := hm
    obtain ⟨q₁, hq₁⟩ := sq_of_cls_eq hx0 q1 ha
    obtain ⟨q₂, hq₂⟩ := sq_of_cls_eq hx2 q2 hb
    obtain ⟨q₃, hq₃⟩ := sq_of_cls_eq hx3 q12 hc
    push_cast at hq₃
    exact hno x q₁ q₂ q₃ hq₁ hq₂ hq₃

end Curve

/-- **`rank E(ℚ) = 0` from the Selmer classes, the torsion classes and `NoPt` for the coset representatives.** -/
theorem finrank_eq_zero_of_sha (c : RCert) (ci : XCert) (h2 : c.e₂ ≠ 0) (h3 : c.e₃ ≠ 0) (h23 : c.e₂ ≠ c.e₃)
    (hS₁ : ∀ p ∈ c.S₁, p.Prime) (hS₂ : ∀ p ∈ c.S₂, p.Prime)
    (hd₁ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * c.e₃ → p ∈ c.S₁)
    (hd₂ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * (c.e₂ - c.e₃) → p ∈ c.S₂)
    (hciS : ci.S = c.S₁) (hcia : ci.a = -(c.e₂ + c.e₃)) (hcib : ci.b = c.e₂ * c.e₃)
    (hci : ci.check = true) (hciT : ∀ T ∈ ci.tests, T.OK)
    (hrows : ci.good.all (fun d₁ => (classesOf c.S₂).all (c.classOK d₁)) = true)
    (hT : ∀ T ∈ c.tests, T.OK c.e₂ c.e₃)
    [hE : (curve c.e₂ c.e₃).IsElliptic] (h11 : ((1 : ℤ), (1 : ℤ)) ∈ c.good)
    (t0 : RealizesTriple c.good ((c.e₂ : ℚ) * c.e₃) (-(c.e₂ : ℚ)) (-(c.e₃ : ℚ)))
    (t2 : RealizesTriple c.good (c.e₂ : ℚ) ((c.e₂ : ℚ) * (c.e₂ - c.e₃)) ((c.e₂ : ℚ) - c.e₃))
    (t3 : RealizesTriple c.good (c.e₃ : ℚ) ((c.e₃ : ℚ) - c.e₂) ((c.e₃ : ℚ) * (c.e₃ - c.e₂)))
    (tor : List (ℤ × ℤ)) (hlen : tor.length ≤ 4)
    (htor : ∀ τ ∈ tor, trip τ ∈ (Ψ.comp (μ (W := curve c.e₂ c.e₃))).range)
    (hgood0 : ∀ g ∈ c.good, g.1 ≠ 0 ∧ g.2 ≠ 0) (htor0 : ∀ τ ∈ tor, τ.1 ≠ 0 ∧ τ.2 ≠ 0)
    (reps : List (ℤ × ℤ))
    (hreps : ∀ ξ ∈ reps, ξ.1 ≠ 0 ∧ ξ.2 ≠ 0 ∧ NoPt c.e₂ c.e₃ ξ.1 ξ.2 ∧ (NotSq ξ.1 ∨ NotSq ξ.2))
    (hdec : ∀ g ∈ c.good, g ∈ tor ∨ ∃ ξ ∈ reps, ∃ τ ∈ tor, ∃ w₁ w₂ : ℤ,
      g.1 * (ξ.1 * τ.1) = w₁ ^ 2 ∧ g.2 * (ξ.2 * τ.2) = w₂ ^ 2) :
    Module.finrank ℤ (curve c.e₂ c.e₃).Point = 0 := by
  classical
  haveI : IsAddFG (curve c.e₂ c.e₃).Point := fg_point_of_numberField
  have a2 : (c.e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a3 : (c.e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  have a23 : (c.e₂ : ℚ) ≠ c.e₃ := by exact_mod_cast h23
  -- every point lands in `Tset c.good` (the argument of `finrank_eq_zero_of_rows₂`)
  have hmemT : ∀ P : (curve c.e₂ c.e₃).Point, Ψ (μ (Multiplicative.ofAdd P)) ∈ Tset c.good := by
    intro P
    rw [μ_apply]
    rcases P with _ | ⟨x, y, h⟩
    · have : Ψ (μ₀ (W := curve c.e₂ c.e₃) 0) = 1 := by rw [μ₀_zero, map_one]
      rw [show (0 : (curve c.e₂ c.e₃).Point) = .zero from rfl] at this
      rw [this]
      unfold Tset
      rw [List.mem_toFinset]
      refine List.mem_map.mpr ⟨(1, 1), h11, ?_⟩
      simp [cls_one]
    · rw [μ₀_some]
      by_cases hx : (curve c.e₂ c.e₃).f.eval x = 0
      · rw [μX_of_eval_f_eq_zero hx]
        rw [LeanRank.RankZeroGen.eval_f] at hx
        have hx' : x = 0 ∨ x = c.e₂ ∨ x = c.e₃ := by
          rcases mul_eq_zero.mp hx with h1 | h1
          · rcases mul_eq_zero.mp h1 with h2 | h2
            · exact Or.inl h2
            · exact Or.inr (Or.inl (by linarith))
          · exact Or.inr (Or.inr (by linarith))
        rcases hx' with rfl | rfl | rfl
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) t0
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) t2
        · exact mem_Tset_of _ (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring)
            (by rw [ev_mk]; simp [curve]; try ring) t3
      · rw [μX_of_eval_f_ne_zero hx]
        have hxe : y ^ 2 = x * (x - c.e₂) * (x - c.e₃) := (LeanRank.RankZeroGen.equation_iff' x y).mp h.1
        rw [LeanRank.RankZeroGen.eval_f] at hx
        have hx0 : x ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        have hx2 : x - c.e₂ ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        have hx3 : x - c.e₃ ≠ 0 := fun h0 => hx (by rw [h0]; ring)
        obtain ⟨n, e, a, b, t, d₁, d₂, hd₁m, hd₂m, he, ha, hb, ht, hxn, hna, hgb, hgt, hne⟩ :=
          descent_gen c.S₁ c.S₂ hS₁ hS₂ hd₁ hd₂ hxe hx0 hx2 hx3
        have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he
        have hd1 : (d₁ : ℚ) ≠ 0 := by
          rintro h0; apply hx0
          have : (n : ℚ) = 0 := by rw [show (n : ℚ) = d₁ * a ^ 2 by exact_mod_cast hna, h0]; ring
          rw [← hxn] at this
          exact (mul_eq_zero.mp this).resolve_right (pow_ne_zero 2 heQ)
        have hd2 : (d₂ : ℚ) ≠ 0 := by
          rintro h0; apply hx2
          have : (n : ℚ) - c.e₂ * e ^ 2 = 0 := by
            rw [show (n : ℚ) - c.e₂ * e ^ 2 = d₂ * b ^ 2 by exact_mod_cast hgb, h0]; ring
          have : (x - c.e₂) * (e : ℚ) ^ 2 = 0 := by linear_combination this + hxn
          exact (mul_eq_zero.mp this).resolve_right (pow_ne_zero 2 heQ)
        have hd12 : ((d₁ * d₂ : ℤ) : ℚ) ≠ 0 := by push_cast; exact mul_ne_zero hd1 hd2
        have hgood : (d₁, d₂) ∈ c.good := by
          have hd1z : d₁ ≠ 0 := by exact_mod_cast hd1
          have hd₁c : d₁ ∈ classesOf ci.S := by rw [hciS]; exact hd₁m
          have hae : IsCoprime a e := by
            have h' := hne
            rw [hna, sq] at h'
            exact h'.of_mul_left_right.of_mul_left_left
          have hM : (b * t) ^ 2 =
              d₁ * (d₁ ^ 2 * a ^ 4 + ci.a * d₁ * a ^ 2 * e ^ 2 + ci.b * e ^ 4) := by
            rw [hcia, hcib]
            linear_combination (-b ^ 2) * hgt + (-(d₁ * (n - c.e₃ * e ^ 2))) * hgb +
              (d₁ * (n + d₁ * a ^ 2 - (c.e₂ + c.e₃) * e ^ 2)) * hna
          have hd₁g : d₁ ∈ ci.good := ci.good_of_check hci hciT hd₁c he hd1z hae hM
          have hrow : (classesOf c.S₂).all (c.classOK d₁) = true :=
            List.all_eq_true.mp hrows d₁ hd₁g
          have hok : c.classOK d₁ d₂ = true := List.all_eq_true.mp hrow d₂ hd₂m
          exact c.good_of_classOK hT hok he ha hb ht hna hgb hgt hne
        refine mem_Tset_of _ (v₁ := x) (v₂ := x - c.e₂) (v₃ := x - c.e₃)
          (by rw [ev_mk]; simp)
          (by rw [ev_mk]; simp)
          (by rw [ev_mk]; simp)
          ⟨(d₁, d₂), hgood, a / e, b / e, t / ((d₁ * d₂ : ℤ) * e),
            div_ne_zero (by exact_mod_cast ha) heQ, div_ne_zero (by exact_mod_cast hb) heQ,
            div_ne_zero (by exact_mod_cast ht) (mul_ne_zero hd12 heQ), ?_, ?_, ?_⟩
        · have hnQ : (n : ℚ) = d₁ * a ^ 2 := by exact_mod_cast hna
          field_simp
          linear_combination hxn + hnQ
        · have hgQ : (n : ℚ) - c.e₂ * e ^ 2 = d₂ * b ^ 2 := by exact_mod_cast hgb
          field_simp
          linear_combination hxn + hgQ
        · have htQ : (d₁ : ℚ) * d₂ * (n - c.e₃ * e ^ 2) = t ^ 2 := by exact_mod_cast hgt
          push_cast
          field_simp
          linear_combination (d₁ : ℚ) * d₂ * hxn + htQ
  -- the image lies in the classes of `tor`
  set H := (Ψ.comp (μ (W := curve c.e₂ c.e₃))).range with hH
  have hTset : ∀ m ∈ (μ (W := curve c.e₂ c.e₃)).range,
      Ψ (e₂ := c.e₂) (e₃ := c.e₃) m ∈ (tor.map trip).toFinset := by
    rintro _ ⟨Pm, rfl⟩
    have hP := hmemT (Multiplicative.toAdd Pm)
    simp only [ofAdd_toAdd] at hP
    unfold Tset at hP
    rw [List.mem_toFinset] at hP
    obtain ⟨g, hg, hgq⟩ := List.mem_map.mp hP
    have hgt : trip g = Ψ (μ Pm) := hgq
    rw [List.mem_toFinset]
    rcases hdec g hg with hgτ | ⟨ξ, hξ, τ, hτ, w₁, w₂, e1, e2⟩
    · exact List.mem_map.mpr ⟨g, hgτ, hgt⟩
    · exfalso
      obtain ⟨hξ1, hξ2, hno, hnt⟩ := hreps ξ hξ
      obtain ⟨hτ1, hτ2⟩ := htor0 τ hτ
      obtain ⟨hg1, hg2⟩ := hgood0 g hg
      have hx1 : ξ.1 * τ.1 ≠ 0 := mul_ne_zero hξ1 hτ1
      have hx2 : ξ.2 * τ.2 ≠ 0 := mul_ne_zero hξ2 hτ2
      have h1 : trip g = trip ξ * trip τ := by
        rw [← trip_mul hξ1 hξ2 hτ1 hτ2]
        exact trip_eq_of (x := (ξ.1 * τ.1, ξ.2 * τ.2)) hg1 hg2 hx1 hx2 e1 e2
      have hPm : Ψ (μ Pm) ∈ H := ⟨Pm, rfl⟩
      have hξH : trip ξ ∈ H := by
        have : trip ξ = Ψ (μ Pm) * (trip τ)⁻¹ := by rw [← hgt, h1]; group
        rw [this]
        exact H.mul_mem hPm (H.inv_mem (htor τ hτ))
      exact not_mem_range h2 h3 h23 hξ1 hξ2 hno hnt hξH
  -- counting
  have hcard : Nat.card (μ (W := curve c.e₂ c.e₃)).range ≤ 4 := by
    have hinj : Function.Injective
        (fun m : (μ (W := curve c.e₂ c.e₃)).range =>
          (⟨Ψ (e₂ := c.e₂) (e₃ := c.e₃) (m : (curve c.e₂ c.e₃).M), hTset m m.2⟩ :
            (tor.map trip).toFinset)) := by
      intro m m' hmm
      exact Subtype.ext (Ψ_injective h2 h3 h23 (congrArg Subtype.val hmm))
    calc Nat.card (μ (W := curve c.e₂ c.e₃)).range ≤ Nat.card (tor.map trip).toFinset :=
          Nat.card_le_card_of_injective _ hinj
      _ = ((tor.map trip).toFinset).card := by rw [Nat.card_eq_fintype_card, Fintype.card_coe]
      _ ≤ 4 := ((List.toFinset_card_le _).trans (List.length_map _).le).trans hlen
  have hroots : Nat.card {x : ℚ // (curve c.e₂ c.e₃).f.eval x = 0} = 3 := by
    have : {x : ℚ // (curve c.e₂ c.e₃).f.eval x = 0} ≃
        ({0, (c.e₂ : ℚ), (c.e₃ : ℚ)} : Finset ℚ) := by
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
  have h := card_range_μ (W := curve c.e₂ c.e₃)
  rw [card_ker_nsmul_two, hroots] at h
  rw [h] at hcard
  by_contra hr
  have := Nat.le_self_pow hr 2
  omega

end LeanRank.QF78

#print axioms LeanRank.QF78.not_mem_range
#print axioms LeanRank.QF78.finrank_eq_zero_of_sha
