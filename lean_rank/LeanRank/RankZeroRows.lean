import LeanRank.RankZeroIsog

/-!
# `rank E(ℚ) = 0` from the class of `x` and a few rows of the full test

Written by an AI model (k7, run 17); not read by a person.  Part of the Lean proofs of 125 census closures (`CensusRows.no_mss_rows`; run 17, a tier promotion, no count change).

For `E : y² = x(x − e₂)(x − e₃)` the run-3 certificate (`Cert.check`, `finrank_eq_zero_of`) tests every class
`(d₁, d₂)` of `classesOf S₁ × classesOf S₂`, `2^(|S₁| + |S₂| + 2)` of them.  Here the class `d₁` of `x` is first
restricted by an `ICert` of run 16 (`RankZeroIsog`, the quartic `d₁u⁴ + a u²e² + (b/d₁)e⁴` of
`y² = x(x² + ax + b)`, `a = −(e₂ + e₃)`, `b = e₂e₃`), and only the rows `d₁ ∈ ci.good` of the full test are
checked.  The descent data of `descent_gen` give the input of `ICert.good_of_check` directly (`u = a`, `M = b·t`;
`(bt)² = d₁(d₁²a⁴ + a d₁a²e² + b e⁴)`), so `d₁ ∈ ci.good`, and then the row of `d₁` gives `(d₁, d₂) ∈ c.good`.
The rest is the proof of `finrank_eq_zero_of` (Stoll's `card_range_μ`, the injective `Ψ`), unchanged.

* `Cert.good_of_classOK`: `Cert.good_of_check` for one class (its proof, without the first line).
* `finrank_eq_zero_of_rows`: `finrank_eq_zero_of` with `hc : c.check = true` replaced by an `ICert` on the class of
  `x` and the rows `d₁ ∈ ci.good`.
* `curve_comm`: `curve e₂ e₃ = curve e₃ e₂`.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.RankZero (int_sq_of_rat_sq cls cls_eq cls_one)
open LeanRank.RankZeroIsog (ICert ITest)

namespace LeanRank.RankZeroGen

/-- `Cert.good_of_check` for a single class. -/
theorem Cert.good_of_classOK (c : Cert) (hT : c.TablesOK) {d₁ d₂ n e a b t : ℤ}
    (hok : c.classOK d₁ d₂ = true)
    (he : e ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : t ≠ 0) (hna : n = d₁ * a ^ 2)
    (hgb : n - c.e₂ * e ^ 2 = d₂ * b ^ 2) (hgt : d₁ * d₂ * (n - c.e₃ * e ^ 2) = t ^ 2)
    (hne : IsCoprime n e) : (d₁, d₂) ∈ c.good := by
  simp only [Cert.classOK, Bool.or_eq_true, decide_eq_true_eq] at hok
  rcases hok with (hg | hr) | hx
  · exact hg
  · rw [realExcluded_eq_false he ha hb ht hna hgb hgt] at hr
    exact absurd hr Bool.false_ne_true
  · exfalso
    obtain ⟨T, hTm, hTx⟩ := List.any_eq_true.mp hx
    obtain ⟨hp, hM, hpM, hL⟩ := hT T hTm
    have hprim : ¬ (T.1 ∣ d₁ * a ^ 2 ∧ T.1 ∣ e) := by
      rintro ⟨h1, h2⟩
      rw [← hna] at h1
      exact hp.not_isUnit (hne.isUnit_of_dvd' h1 h2)
    rw [excludedAt_eq_false hM hp hpM hL (by rw [← hna]; exact hgb) (by rw [← hna]; exact hgt)
      hprim] at hTx
    exact Bool.false_ne_true hTx

theorem curve_comm (e₂ e₃ : ℤ) : curve e₂ e₃ = curve e₃ e₂ := by
  ext <;> simp only [curve] <;> ring

/-- **`rank E(ℚ) = 0` from an `ICert` on the class of `x` and the rows `d₁ ∈ ci.good` of a certificate.** -/
theorem finrank_eq_zero_of_rows (c : Cert) (ci : ICert) (h2 : c.e₂ ≠ 0) (h3 : c.e₃ ≠ 0) (h23 : c.e₂ ≠ c.e₃)
    (hS₁ : ∀ p ∈ c.S₁, p.Prime) (hS₂ : ∀ p ∈ c.S₂, p.Prime)
    (hd₁ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * c.e₃ → p ∈ c.S₁)
    (hd₂ : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.e₂ * (c.e₂ - c.e₃) → p ∈ c.S₂)
    (hciS : ci.S = c.S₁) (hcia : ci.a = -(c.e₂ + c.e₃)) (hcib : ci.b = c.e₂ * c.e₃)
    (hci : ci.check = true) (hciT : ∀ T ∈ ci.tests, T.OK)
    (hrows : ci.good.all (fun d₁ => (classesOf c.S₂).all (c.classOK d₁)) = true)
    (hT : c.TablesOK) (hlen : c.good.length ≤ 4)
    (h11 : ((1 : ℤ), (1 : ℤ)) ∈ c.good)
    (t0 : RealizesTriple c.good ((c.e₂ : ℚ) * c.e₃) (-(c.e₂ : ℚ)) (-(c.e₃ : ℚ)))
    (t2 : RealizesTriple c.good (c.e₂ : ℚ) ((c.e₂ : ℚ) * (c.e₂ - c.e₃)) ((c.e₂ : ℚ) - c.e₃))
    (t3 : RealizesTriple c.good (c.e₃ : ℚ) ((c.e₃ : ℚ) - c.e₂) ((c.e₃ : ℚ) * (c.e₃ - c.e₂))) :
    Module.finrank ℤ (curve c.e₂ c.e₃).Point = 0 := by
  classical
  haveI := isElliptic h2 h3 h23
  haveI : IsAddFG (curve c.e₂ c.e₃).Point := fg_point_of_numberField
  have a2 : (c.e₂ : ℚ) ≠ 0 := by exact_mod_cast h2
  have a3 : (c.e₃ : ℚ) ≠ 0 := by exact_mod_cast h3
  have a23 : (c.e₂ : ℚ) ≠ c.e₃ := by exact_mod_cast h23
  -- every point lands in `Tset c.good`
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
        rw [eval_f] at hx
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
        have hxe : y ^ 2 = x * (x - c.e₂) * (x - c.e₃) := (equation_iff' x y).mp h.1
        rw [eval_f] at hx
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
  -- counting
  have hcard : Nat.card (μ (W := curve c.e₂ c.e₃)).range ≤ 4 := by
    have hmem : ∀ m ∈ (μ (W := curve c.e₂ c.e₃)).range,
        Ψ (e₂ := c.e₂) (e₃ := c.e₃) m ∈ Tset c.good := by
      rintro _ ⟨P, rfl⟩
      exact hmemT (Multiplicative.toAdd P)
    have hinj : Function.Injective
        (fun m : (μ (W := curve c.e₂ c.e₃)).range =>
          (⟨Ψ (e₂ := c.e₂) (e₃ := c.e₃) (m : (curve c.e₂ c.e₃).M), hmem m m.2⟩ :
            Tset c.good)) := by
      intro m m' hmm
      exact Subtype.ext (Ψ_injective h2 h3 h23 (congrArg Subtype.val hmm))
    calc Nat.card (μ (W := curve c.e₂ c.e₃)).range ≤ Nat.card (Tset c.good) :=
          Nat.card_le_card_of_injective _ hinj
      _ = (Tset c.good).card := by rw [Nat.card_eq_fintype_card, Fintype.card_coe]
      _ ≤ 4 := (card_Tset _).trans hlen
  have hroots : Nat.card {x : ℚ // (curve c.e₂ c.e₃).f.eval x = 0} = 3 := by
    have : {x : ℚ // (curve c.e₂ c.e₃).f.eval x = 0} ≃
        ({0, (c.e₂ : ℚ), (c.e₃ : ℚ)} : Finset ℚ) := by
      refine Equiv.subtypeEquivRight fun x => ?_
      rw [eval_f]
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

end LeanRank.RankZeroGen

#print axioms LeanRank.RankZeroGen.Cert.good_of_classOK
#print axioms LeanRank.RankZeroGen.curve_comm
#print axioms LeanRank.RankZeroGen.finrank_eq_zero_of_rows
