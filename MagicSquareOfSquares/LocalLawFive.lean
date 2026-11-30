import MagicSquareOfSquares.LocalLawTwo
import MagicSquareOfSquares.LocalLawFiveTable

/-!
# LL-5: the local law at 5 for `τ⁺ = (2,1,1,7)` and `τ⁻ = (2,1,14,2)`

Written by an AI model (k4), not read by a person.

**Theorem LL-5** (`passes_five_iff`, `passes_five_iff_minus`). For coprime integers `m, n`, the tuple
`τ⁺` (and `τ⁻`) passes the exact local test at 5 (`Passes 5`, `LocalLaw.lean`) **iff
`25 ∣ m² + n²`**.

* Necessary (`dvd_of_passes_five`): a witness over `ℤ_5` gives, modulo 25, a point with a unit
  coordinate at which each `d_j γ_j` is a Gaussian square of `ZMod 25` (`passes_reduce`). Scaling
  `(m, n)` and `(u, v)` by units brings it to a chart `(t : 1)` or `(1 : t)` (`5 ∣ t`) and
  `(s : 1)` or `(1 : s)` (`5 ∣ s`) with an extra unit class `e ∈ {1, 2}`; the kernel checks every
  chart point (`cert25`, `decide +kernel`): a Gaussian square modulo 25 has both components
  `x ± 7y` squares modulo 25 (`7² = −1`), and only `t² + 1 = 0` survives.
* Sufficient (`passes_five_of_dvd`): for each of the 250 classes `t` of `ZMod 5⁵` with
  `25 ∣ t² + 1`, the table `table5` (generated, `LocalLawFiveTable.lean`) gives a point `(u, v)` and
  square roots `r` modulo `5⁵`, not divisible by `5³`, of the eight numbers `D_j (X_j ± ι Y_j)`,
  `ι = 2057`; the kernel checks all of them (`table5_ok`) and that the table covers every such `t`
  (`table5_complete`). For coprime `m, n` with `25 ∣ m² + n²`, `n` is a unit mod 5; with
  `n n' ≡ 1 (mod 5⁵)` and `t ≡ m n'`, the point `(n'u, n'v)` is a witness: each component is a
  square modulo every `5^k` (`sq_lift`, roots of valuation `≤ 2` lift from `5⁵`), the two components
  recombine (`gsq_of_two_roots`), and compactness gives `ℤ_5` (`padic_gsq_of_forall`).

So the test at 5 is decided modulo `5²` in the necessary direction and modulo `5⁵` (`ℙ¹(ℤ/5⁵)`) in
the sufficient one. The hand proof of LOCAL_LAW.md §4 is not used (in particular not its case D2).
-/

namespace MagicSquareOfSquares.LocalLaw

open MagicSquareOfSquares.CoverDescent (padic_gsq_of_forall sq_lift exists_sq_modEq_pow gsq_of_two_roots not_pow_dvd_mul)

instance fact_prime_five : Fact (Nat.Prime 5) := ⟨by norm_num⟩

/-! ### The certificate modulo 25 -/

/-- The squares of `ZMod 25`. -/
def sqList25 : List (ZMod 25) := [0, 1, 4, 6, 9, 11, 14, 16, 19, 21, 24]

/-- Both components `x ± 7y` (`7² = −1` in `ZMod 25`) are squares. -/
abbrev Ok25 (z : ZMod 25 × ZMod 25) : Prop := z.1 + 7 * z.2 ∈ sqList25 ∧ z.1 - 7 * z.2 ∈ sqList25

theorem ok25_sq : ∀ a b : ZMod 25, Ok25 (a ^ 2 - b ^ 2, 2 * a * b) := by decide +kernel

theorem ok25_of_gsqZ {d : ZMod 25} {z : ZMod 25 × ZMod 25} (h : GSqZ d z) :
    Ok25 (d * z.1, d * z.2) := by
  obtain ⟨a, b, h1, h2⟩ := h
  rw [h1, h2]
  exact ok25_sq a b

/-- The four conditions for `τ⁺`, with the unit class `e`, at a point of `ZMod 25`. -/
abbrev OK5 (e m n u v : ZMod 25) : Prop :=
  Ok25 (((2 : ℤ) : ZMod 25) * e * (g0 m n u v).1, ((2 : ℤ) : ZMod 25) * e * (g0 m n u v).2) ∧
  Ok25 (((1 : ℤ) : ZMod 25) * e * (g8 m n u v).1, ((1 : ℤ) : ZMod 25) * e * (g8 m n u v).2) ∧
  Ok25 (((1 : ℤ) : ZMod 25) * e * (gL m n u v).1, ((1 : ℤ) : ZMod 25) * e * (gL m n u v).2) ∧
  Ok25 (((7 : ℤ) : ZMod 25) * e * (gU m n u v).1, ((7 : ℤ) : ZMod 25) * e * (gU m n u v).2)

/-! The kernel certificate at 5, in eight chunks (two unit classes `e`, four charts). -/

theorem cert25_A1 : ∀ t s : ZMod 25, OK5 1 t 1 s 1 → t ^ 2 + 1 = 0 := by decide +kernel
theorem cert25_A2 : ∀ t s : ZMod 25, OK5 2 t 1 s 1 → t ^ 2 + 1 = 0 := by decide +kernel
theorem cert25_B1 : ∀ t s : ZMod 25, 5 * s = 0 → OK5 1 t 1 1 s → t ^ 2 + 1 = 0 := by decide +kernel
theorem cert25_B2 : ∀ t s : ZMod 25, 5 * s = 0 → OK5 2 t 1 1 s → t ^ 2 + 1 = 0 := by decide +kernel
theorem cert25_C1 : ∀ t s : ZMod 25, 5 * t = 0 → ¬OK5 1 1 t s 1 := by decide +kernel
theorem cert25_C2 : ∀ t s : ZMod 25, 5 * t = 0 → ¬OK5 2 1 t s 1 := by decide +kernel
theorem cert25_D1 : ∀ t s : ZMod 25, 5 * t = 0 → 5 * s = 0 → ¬OK5 1 1 t 1 s := by decide +kernel
theorem cert25_D2 : ∀ t s : ZMod 25, 5 * t = 0 → 5 * s = 0 → ¬OK5 2 1 t 1 s := by decide +kernel

/-- **The kernel certificate at 5**, on the four charts. -/
theorem cert25 (e : ZMod 25) (he : e = 1 ∨ e = 2) (t s : ZMod 25) :
    (OK5 e t 1 s 1 → t ^ 2 + 1 = 0) ∧ (5 * s = 0 → OK5 e t 1 1 s → t ^ 2 + 1 = 0) ∧
    (5 * t = 0 → ¬OK5 e 1 t s 1) ∧ (5 * t = 0 → 5 * s = 0 → ¬OK5 e 1 t 1 s) := by
  rcases he with rfl | rfl
  · exact ⟨cert25_A1 t s, cert25_B1 t s, cert25_C1 t s, cert25_D1 t s⟩
  · exact ⟨cert25_A2 t s, cert25_B2 t s, cert25_C2 t s, cert25_D2 t s⟩

theorem unit25_inv : ∀ y : ZMod 25, 5 * y ≠ 0 → ∃ w : ZMod 25, y * w = 1 := by decide +kernel

theorem sqclass25 : ∀ c : ZMod 25, 5 * c ≠ 0 → ∃ w : ZMod 25, 5 * w ≠ 0 ∧ (c = w ^ 2 ∨ c = 2 * w ^ 2) := by
  decide +kernel

theorem mul_unit25 : ∀ a b : ZMod 25, 5 * a ≠ 0 → 5 * b ≠ 0 → 5 * (a * b) ≠ 0 := by decide +kernel

/-- A point with a unit coordinate is a unit times `(t, 1)` or `(1, t)` with `5 ∣ t`. -/
theorem chart25 {x y : ZMod 25} (h : 5 * x ≠ 0 ∨ 5 * y ≠ 0) :
    ∃ c t : ZMod 25, 5 * c ≠ 0 ∧ ((x = c * t ∧ y = c * 1) ∨ (x = c * 1 ∧ y = c * t ∧ 5 * t = 0)) := by
  by_cases hy : 5 * y = 0
  · have hx : 5 * x ≠ 0 := h.resolve_right (not_not.mpr hy)
    obtain ⟨x', hx'⟩ := unit25_inv x hx
    refine ⟨x, y * x', hx, Or.inr ⟨by ring, by linear_combination (-y) * hx', ?_⟩⟩
    rw [← mul_assoc, hy, zero_mul]
  · obtain ⟨y', hy'⟩ := unit25_inv y hy
    exact ⟨y, x * y', hy, Or.inl ⟨by linear_combination (-x) * hy', by ring⟩⟩

theorem gsqZ_scale {q : ℕ} {d k e w w' : ZMod q} {z : ZMod q × ZMod q} (hk : k = e * w ^ 2)
    (hw : w * w' = 1) (h : GSqZ d (k * z.1, k * z.2)) : GSqZ (d * e) z := by
  obtain ⟨a, b, h1, h2⟩ := h
  have h1 : d * (k * z.1) = a ^ 2 - b ^ 2 := h1
  have h2 : d * (k * z.2) = 2 * a * b := h2
  refine ⟨a * w', b * w', ?_, ?_⟩
  · linear_combination w' ^ 2 * h1 - w' ^ 2 * d * z.1 * hk - d * e * z.1 * (w * w' + 1) * hw
  · linear_combination w' ^ 2 * h2 - w' ^ 2 * d * z.2 * hk - d * e * z.2 * (w * w' + 1) * hw

theorem g0_smul {R : Type*} [CommRing R] (a b m n u v : R) :
    g0 (a * m) (a * n) (b * u) (b * v) = (a * b * (g0 m n u v).1, a * b * (g0 m n u v).2) := by
  simp only [g0, Prod.mk.injEq]; constructor <;> ring
theorem g8_smul {R : Type*} [CommRing R] (a b m n u v : R) :
    g8 (a * m) (a * n) (b * u) (b * v) = (a * b * (g8 m n u v).1, a * b * (g8 m n u v).2) := by
  simp only [g8, Prod.mk.injEq]; constructor <;> ring
theorem gL_smul {R : Type*} [CommRing R] (a b m n u v : R) :
    gL (a * m) (a * n) (b * u) (b * v) = (a * b * (gL m n u v).1, a * b * (gL m n u v).2) := by
  simp only [gL, Prod.mk.injEq]; constructor <;> ring
theorem gU_smul {R : Type*} [CommRing R] (a b m n u v : R) :
    gU (a * m) (a * n) (b * u) (b * v) = (a * b * (gU m n u v).1, a * b * (gU m n u v).2) := by
  simp only [gU, Prod.mk.injEq]; constructor <;> ring

/-- The four conditions at a scaled point give `OK5` at the chart point. -/
theorem ok5_of_scaled {e w w' a b m n u v : ZMod 25} (hk : a * b = e * w ^ 2) (hw : w * w' = 1)
    (h0 : GSqZ ((2 : ℤ) : ZMod 25) (g0 (a * m) (a * n) (b * u) (b * v)))
    (h8 : GSqZ ((1 : ℤ) : ZMod 25) (g8 (a * m) (a * n) (b * u) (b * v)))
    (hL : GSqZ ((1 : ℤ) : ZMod 25) (gL (a * m) (a * n) (b * u) (b * v)))
    (hU : GSqZ ((7 : ℤ) : ZMod 25) (gU (a * m) (a * n) (b * u) (b * v))) : OK5 e m n u v := by
  rw [g0_smul] at h0
  rw [g8_smul] at h8
  rw [gL_smul] at hL
  rw [gU_smul] at hU
  exact ⟨ok25_of_gsqZ (gsqZ_scale hk hw h0), ok25_of_gsqZ (gsqZ_scale hk hw h8),
    ok25_of_gsqZ (gsqZ_scale hk hw hL), ok25_of_gsqZ (gsqZ_scale hk hw hU)⟩

/-- Coprime integers: one of them is a unit modulo 25 (`5x ≠ 0`). -/
theorem coprime_mod25 {m n : ℤ} (hc : IsCoprime m n) :
    5 * (m : ZMod 25) ≠ 0 ∨ 5 * (n : ZMod 25) ≠ 0 := by
  obtain ⟨a, b, h⟩ := hc
  by_contra hh
  simp only [not_or, ne_eq, not_not] at hh
  have e : ((a * m + b * n : ℤ) : ZMod 25) = 1 := by rw [h]; simp
  push_cast at e
  have : (5 : ZMod 25) = a * (5 * m) + b * (5 * n) := by
    calc (5 : ZMod 25) = 5 * ((a : ZMod 25) * m + b * n) := by rw [e, mul_one]
      _ = a * (5 * m) + b * (5 * n) := by ring
  rw [hh.1, hh.2, mul_zero, mul_zero, add_zero] at this
  exact absurd this (by decide)

/-- **The necessary direction modulo 25.** -/
theorem sum_sq_zero_of_ok {M N U V : ZMod 25} (hMN : 5 * M ≠ 0 ∨ 5 * N ≠ 0)
    (hUV : 5 * U ≠ 0 ∨ 5 * V ≠ 0) (h0 : GSqZ ((2 : ℤ) : ZMod 25) (g0 M N U V))
    (h8 : GSqZ ((1 : ℤ) : ZMod 25) (g8 M N U V)) (hL : GSqZ ((1 : ℤ) : ZMod 25) (gL M N U V))
    (hU : GSqZ ((7 : ℤ) : ZMod 25) (gU M N U V)) : M ^ 2 + N ^ 2 = 0 := by
  obtain ⟨c₁, t, hc₁, hch⟩ := chart25 hMN
  obtain ⟨c₂, s, hc₂, hcs⟩ := chart25 hUV
  obtain ⟨w, hw, hcw⟩ := sqclass25 (c₁ * c₂) (mul_unit25 _ _ hc₁ hc₂)
  obtain ⟨w', hww'⟩ := unit25_inv w hw
  obtain ⟨e, he, hk⟩ : ∃ e : ZMod 25, (e = 1 ∨ e = 2) ∧ c₁ * c₂ = e * w ^ 2 := by
    rcases hcw with h | h
    · exact ⟨1, Or.inl rfl, by rw [h]; ring⟩
    · exact ⟨2, Or.inr rfl, h⟩
  have C := cert25 e he t s
  rcases hch with ⟨rfl, rfl⟩ | ⟨rfl, rfl, ht⟩ <;> rcases hcs with ⟨rfl, rfl⟩ | ⟨rfl, rfl, hs⟩
  · have := C.1 (ok5_of_scaled hk hww' h0 h8 hL hU)
    linear_combination c₁ ^ 2 * this
  · have := C.2.1 hs (ok5_of_scaled hk hww' h0 h8 hL hU)
    linear_combination c₁ ^ 2 * this
  · exact absurd (ok5_of_scaled hk hww' h0 h8 hL hU) (C.2.2.1 ht)
  · exact absurd (ok5_of_scaled hk hww' h0 h8 hL hU) (C.2.2.2 ht hs)

/-- **LL-5, necessary direction.** -/
theorem dvd_of_passes_five {m n : ℤ} (hc : IsCoprime m n) (h : Passes 5 2 1 1 7 m n) :
    (25 : ℤ) ∣ m ^ 2 + n ^ 2 := by
  let f : ℤ_[5] →+* ZMod 25 :=
    (ZMod.castHom (show 25 ∣ 5 ^ 2 by norm_num) (ZMod 25)).comp (PadicInt.toZModPow 2)
  obtain ⟨u, v, huv, h0, h8, hL, hU⟩ := passes_reduce f h
  have huv' : 5 * u ≠ 0 ∨ 5 * v ≠ 0 :=
    huv.imp (fun h => unit_ne h (by decide)) (fun h => unit_ne h (by decide))
  have h2 := sum_sq_zero_of_ok (coprime_mod25 hc) huv' h0 h8 hL hU
  have h3 : ((m ^ 2 + n ^ 2 : ℤ) : ZMod 25) = 0 := by push_cast; exact h2
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at h3
  exact_mod_cast h3

/-! ### Lifting at 5 -/

/-- **Lifting from `5⁵`.** If `X ± 2057 Y` are squares modulo `5⁵` of integers not divisible by `5³`
(`2057² ≡ −1`), then `X + iY` is a Gaussian square modulo every power of 5. -/
theorem gsq5_lift {X Y r₁ r₂ : ℤ} (h1 : X + 2057 * Y ≡ r₁ ^ 2 [ZMOD ((5 : ℕ) : ℤ) ^ 5])
    (h2 : X + -2057 * Y ≡ r₂ ^ 2 [ZMOD ((5 : ℕ) : ℤ) ^ 5]) (n1 : ¬((5 : ℕ) : ℤ) ^ 3 ∣ r₁)
    (n2 : ¬((5 : ℕ) : ℤ) ^ 3 ∣ r₂) (k : ℕ) :
    ∃ a b : ℤ, X ≡ a ^ 2 - b ^ 2 [ZMOD ((5 : ℕ) : ℤ) ^ k] ∧ Y ≡ 2 * a * b [ZMOD ((5 : ℕ) : ℤ) ^ k] := by
  have hp5 : Nat.Prime 5 := by norm_num
  have hp' : Prime ((5 : ℕ) : ℤ) := Nat.prime_iff_prime_int.mp hp5
  obtain ⟨x, hx, hx5⟩ := exists_sq_modEq_pow hp5 (by norm_num) (a := -1) (c := 2057)
    (by norm_num) (by decide) (k + 5)
  -- the root `x` agrees with `2057` modulo `5⁵`
  have hx55 : x ≡ 2057 [ZMOD ((5 : ℕ) : ℤ) ^ 5] := by
    have hx' : x ^ 2 ≡ -1 [ZMOD ((5 : ℕ) : ℤ) ^ 5] := hx.of_dvd (pow_dvd_pow _ (by omega))
    have hd : ((5 : ℕ) : ℤ) ^ 5 ∣ (x - 2057) * (x + 2057) := by
      obtain ⟨c, hc⟩ := Int.modEq_iff_dvd.mp hx'.symm
      exact ⟨c - 1354, by push_cast at hc ⊢; linear_combination hc⟩
    have hnd : ¬((5 : ℕ) : ℤ) ∣ x + 2057 := by
      intro h5
      obtain ⟨c, hc⟩ := Int.modEq_iff_dvd.mp hx5
      obtain ⟨c', hc'⟩ := h5
      push_cast at hc hc'
      omega
    have hcop : IsCoprime (((5 : ℕ) : ℤ) ^ 5) (x + 2057) :=
      ((hp'.irreducible.coprime_iff_not_dvd.mpr hnd).symm.pow_right).symm
    have hd' : ((5 : ℕ) : ℤ) ^ 5 ∣ x - 2057 := by
      exact hcop.dvd_of_dvd_mul_right hd
    exact (Int.modEq_iff_dvd.mpr hd').symm
  have hxk : x ^ 2 ≡ -1 [ZMOD ((5 : ℕ) : ℤ) ^ k] := hx.of_dvd (pow_dvd_pow _ (by omega))
  have e1 : X + x * Y ≡ r₁ ^ 2 [ZMOD ((5 : ℕ) : ℤ) ^ 5] := ((hx55.mul_right Y).add_left X).trans h1
  have e2 : X + -x * Y ≡ r₂ ^ 2 [ZMOD ((5 : ℕ) : ℤ) ^ 5] :=
    ((hx55.neg.mul_right Y).add_left X).trans h2
  obtain ⟨t₁, ht₁, -⟩ := sq_lift hp5 (by norm_num) (K := 5) (j := 3) (by norm_num) e1 n1 k
  obtain ⟨t₂, ht₂, -⟩ := sq_lift hp5 (by norm_num) (K := 5) (j := 3) (by norm_num) e2 n2 k
  have hcop : IsCoprime (2 : ℤ) (((5 : ℕ) : ℤ) ^ k) := IsCoprime.pow_right ⟨-2, 1, by norm_num⟩
  obtain ⟨α, β, e⟩ := hcop
  have hh : 2 * α ≡ 1 [ZMOD ((5 : ℕ) : ℤ) ^ k] :=
    Int.modEq_iff_dvd.mpr ⟨β, by linear_combination -e⟩
  exact gsq_of_two_roots hxk hh ht₁ ht₂

/-- `ι = 2057` in `ZMod 5⁵`. -/
def ι5 : ZMod 3125 := 2057

/-- `D (x + ιy)`. -/
def compP {R : Type*} [CommRing R] (D ι : R) (z : R × R) : R := D * (z.1 + ι * z.2)
/-- `D (x − ιy)`. -/
def compM {R : Type*} [CommRing R] (D ι : R) (z : R × R) : R := D * (z.1 - ι * z.2)

/-- **The sufficient direction of the precision lemma at 5**, at an integer point: if the two
components of `D (x + iy)` are, modulo `5⁵`, squares of integers not divisible by `125`, then
`D (x + iy)` is a square of `(ℚ_5 ⊗ ℚ(i))^*`. -/
theorem gsqF_of_comps {D x y : ℤ} {r₁ r₂ : ℕ}
    (h1 : compP (D : ZMod 3125) ι5 ((x : ZMod 3125), (y : ZMod 3125)) = (r₁ : ZMod 3125) ^ 2)
    (h2 : compM (D : ZMod 3125) ι5 ((x : ZMod 3125), (y : ZMod 3125)) = (r₂ : ZMod 3125) ^ 2)
    (n1 : r₁ % 125 ≠ 0) (n2 : r₂ % 125 ≠ 0) : GSqF (D : ℚ_[5]) (x : ℚ_[5]) (y : ℚ_[5]) := by
  have e5 : ((3125 : ℕ) : ℤ) = ((5 : ℕ) : ℤ) ^ 5 := by norm_num
  have m1 : D * x + 2057 * (D * y) ≡ ((r₁ : ℤ)) ^ 2 [ZMOD ((5 : ℕ) : ℤ) ^ 5] := by
    rw [← e5, ← ZMod.intCast_eq_intCast_iff]
    push_cast
    simp only [compP, ι5] at h1
    linear_combination h1
  have m2 : D * x + -2057 * (D * y) ≡ ((r₂ : ℤ)) ^ 2 [ZMOD ((5 : ℕ) : ℤ) ^ 5] := by
    rw [← e5, ← ZMod.intCast_eq_intCast_iff]
    push_cast
    simp only [compM, ι5] at h2
    linear_combination h2
  have e125 : ((5 : ℕ) : ℤ) ^ 3 = 125 := by norm_num
  have n1' : ¬((5 : ℕ) : ℤ) ^ 3 ∣ (r₁ : ℤ) := by rw [e125]; omega
  have n2' : ¬((5 : ℕ) : ℤ) ^ 3 ∣ (r₂ : ℤ) := by rw [e125]; omega
  obtain ⟨a, b, ha, hb⟩ := padic_gsq_of_forall (p := 5) (gsq5_lift m1 m2 n1' n2')
  refine ⟨?_, a, b, ?_, ?_⟩
  · have hne : D * x ≠ 0 ∨ D * y ≠ 0 := by
      by_contra hh
      simp only [not_or, ne_eq, not_not] at hh
      rw [hh.1, hh.2] at m1
      have hp' : Prime ((5 : ℕ) : ℤ) := Nat.prime_iff_prime_int.mp (by norm_num)
      have h5 : ¬((5 : ℕ) : ℤ) ^ 5 ∣ (r₁ : ℤ) * r₁ := not_pow_dvd_mul hp' n1' n1' (by norm_num)
      apply h5
      have := Int.modEq_iff_dvd.mp m1
      simpa [sq] using this
    have : ((D * x) ^ 2 + (D * y) ^ 2 : ℤ) ≠ 0 := by
      rcases hne with h | h
      · have : 0 < (D * x) ^ 2 := lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 h))
        exact (lt_of_lt_of_le this (le_add_of_nonneg_right (sq_nonneg _))).ne'
      · have : 0 < (D * y) ^ 2 := lt_of_le_of_ne (sq_nonneg _) (Ne.symm (pow_ne_zero 2 h))
        exact (lt_of_lt_of_le this (le_add_of_nonneg_left (sq_nonneg _))).ne'
    have h' : (((D * x) ^ 2 + (D * y) ^ 2 : ℤ) : ℚ_[5]) ≠ 0 := by exact_mod_cast this
    simpa using h'
  · have := congrArg (fun z : ℤ_[5] => (z : ℚ_[5])) ha
    simpa using this
  · have hb' : ((D * y : ℤ) : ℤ_[5]) = a * b + a * b := by rw [hb]; ring
    have := congrArg (fun z : ℤ_[5] => (z : ℚ_[5])) hb'
    simp only [PadicInt.coe_add, PadicInt.coe_mul, PadicInt.coe_intCast, Int.cast_mul] at this
    rw [this]; ring

/-- One form at the witness `(n'u, n'v)`: from the table's two components at `(t, 1; u, v)` to a
square of `(ℚ_5 ⊗ ℚ(i))^*` at `(m, n; n'u, n'v)`. -/
theorem form_gsq5 (G : ∀ {R : Type} [CommRing R], R → R → R → R → R × R)
    (hmap : ∀ {R S : Type} [CommRing R] [CommRing S] (f : R →+* S) (m n u v : R),
      (f (G m n u v).1, f (G m n u v).2) = G (f m) (f n) (f u) (f v))
    (hscale : ∀ a b m n u v : ZMod 3125,
      G (a * m) (a * n) (b * u) (b * v) = (a * b * (G m n u v).1, a * b * (G m n u v).2))
    {D m n n' : ℤ} {T : ZMod 3125} {u v r₁ r₂ : ℕ}
    (hn' : (n : ZMod 3125) * n' = 1) (hT : (m : ZMod 3125) * n' = T)
    (h1 : compP (D : ZMod 3125) ι5 (G T 1 (u : ZMod 3125) (v : ZMod 3125)) = (r₁ : ZMod 3125) ^ 2)
    (h2 : compM (D : ZMod 3125) ι5 (G T 1 (u : ZMod 3125) (v : ZMod 3125)) = (r₂ : ZMod 3125) ^ 2)
    (n1 : r₁ % 125 ≠ 0) (n2 : r₂ % 125 ≠ 0) :
    GSqPair (D : ℚ_[5]) (G (m : ℚ_[5]) (n : ℚ_[5]) ((((n' * u : ℤ) : ℤ_[5])) : ℚ_[5])
      ((((n' * v : ℤ) : ℤ_[5])) : ℚ_[5])) := by
  have eQ := hmap (Int.castRingHom ℚ_[5]) m n (n' * u) (n' * v)
  simp only [eq_intCast] at eQ
  have eZ := hmap (Int.castRingHom (ZMod 3125)) m n (n' * u) (n' * v)
  simp only [eq_intCast, Int.cast_mul, Int.cast_natCast] at eZ
  have hm : (m : ZMod 3125) = n * T := by
    linear_combination (-(m : ZMod 3125)) * hn' + (n : ZMod 3125) * hT
  have key := hscale (n : ZMod 3125) (n' : ZMod 3125) T 1 u v
  rw [mul_one, ← hm, hn', one_mul, one_mul] at key
  rw [key] at eZ
  have h1' : compP (D : ZMod 3125) ι5 (((G m n (n' * u) (n' * v)).1 : ZMod 3125),
      ((G m n (n' * u) (n' * v)).2 : ZMod 3125)) = (r₁ : ZMod 3125) ^ 2 := by
    rw [eZ]; exact h1
  have h2' : compM (D : ZMod 3125) ι5 (((G m n (n' * u) (n' * v)).1 : ZMod 3125),
      ((G m n (n' * u) (n' * v)).2 : ZMod 3125)) = (r₂ : ZMod 3125) ^ 2 := by
    rw [eZ]; exact h2
  simp only [PadicInt.coe_intCast]
  rw [← eQ]
  exact gsqF_of_comps h1' h2' n1 n2

/-! ### The table -/

/-- What `table5` must satisfy at an entry: `(u, v)` has a unit coordinate, and the eight
components `D_j (X_j ± ι Y_j)` at `(t, 1; u, v)` are `r_i²` modulo `5⁵` with `125 ∤ r_i`. -/
abbrev EntryOk (w : W5) : Prop :=
  (w.u % 5 ≠ 0 ∨ w.v % 5 ≠ 0) ∧
  compP ((2 : ℤ) : ZMod 3125) ι5 (g0 (w.t : ZMod 3125) 1 w.u w.v) = (w.r0 : ZMod 3125) ^ 2 ∧
    w.r0 % 125 ≠ 0 ∧
  compM ((2 : ℤ) : ZMod 3125) ι5 (g0 (w.t : ZMod 3125) 1 w.u w.v) = (w.r1 : ZMod 3125) ^ 2 ∧
    w.r1 % 125 ≠ 0 ∧
  compP ((1 : ℤ) : ZMod 3125) ι5 (g8 (w.t : ZMod 3125) 1 w.u w.v) = (w.r2 : ZMod 3125) ^ 2 ∧
    w.r2 % 125 ≠ 0 ∧
  compM ((1 : ℤ) : ZMod 3125) ι5 (g8 (w.t : ZMod 3125) 1 w.u w.v) = (w.r3 : ZMod 3125) ^ 2 ∧
    w.r3 % 125 ≠ 0 ∧
  compP ((1 : ℤ) : ZMod 3125) ι5 (gL (w.t : ZMod 3125) 1 w.u w.v) = (w.r4 : ZMod 3125) ^ 2 ∧
    w.r4 % 125 ≠ 0 ∧
  compM ((1 : ℤ) : ZMod 3125) ι5 (gL (w.t : ZMod 3125) 1 w.u w.v) = (w.r5 : ZMod 3125) ^ 2 ∧
    w.r5 % 125 ≠ 0 ∧
  compP ((7 : ℤ) : ZMod 3125) ι5 (gU (w.t : ZMod 3125) 1 w.u w.v) = (w.r6 : ZMod 3125) ^ 2 ∧
    w.r6 % 125 ≠ 0 ∧
  compM ((7 : ℤ) : ZMod 3125) ι5 (gU (w.t : ZMod 3125) 1 w.u w.v) = (w.r7 : ZMod 3125) ^ 2 ∧
    w.r7 % 125 ≠ 0

theorem table5_ok_0 : ∀ w ∈ table5_0, EntryOk w := by decide +kernel
theorem table5_ok_1 : ∀ w ∈ table5_1, EntryOk w := by decide +kernel
theorem table5_ok_2 : ∀ w ∈ table5_2, EntryOk w := by decide +kernel
theorem table5_ok_3 : ∀ w ∈ table5_3, EntryOk w := by decide +kernel
theorem table5_ok_4 : ∀ w ∈ table5_4, EntryOk w := by decide +kernel

/-- **The kernel checks every entry of the table** (in five chunks of 50). -/
theorem table5_ok : ∀ w ∈ table5, EntryOk w := by
  intro w hw
  simp only [table5, List.mem_append] at hw
  rcases hw with h | h | h | h | h
  · exact table5_ok_0 w h
  · exact table5_ok_1 w h
  · exact table5_ok_2 w h
  · exact table5_ok_3 w h
  · exact table5_ok_4 w h

/-! The table covers every class: chunk `k` holds `t = 25q + 7` and `t = 25q + 18` for
`25k ≤ q < 25k + 25` (five kernel checks, each over 25 values of `q` and a list of 50). -/

theorem table5_cover_0 : ∀ q < 25, (∃ w ∈ table5_0, w.t = 25 * q + 7) ∧
    (∃ w ∈ table5_0, w.t = 25 * q + 18) := by decide +kernel
theorem table5_cover_1 : ∀ q < 25, (∃ w ∈ table5_1, w.t = 25 * (q + 25) + 7) ∧
    (∃ w ∈ table5_1, w.t = 25 * (q + 25) + 18) := by decide +kernel
theorem table5_cover_2 : ∀ q < 25, (∃ w ∈ table5_2, w.t = 25 * (q + 50) + 7) ∧
    (∃ w ∈ table5_2, w.t = 25 * (q + 50) + 18) := by decide +kernel
theorem table5_cover_3 : ∀ q < 25, (∃ w ∈ table5_3, w.t = 25 * (q + 75) + 7) ∧
    (∃ w ∈ table5_3, w.t = 25 * (q + 75) + 18) := by decide +kernel
theorem table5_cover_4 : ∀ q < 25, (∃ w ∈ table5_4, w.t = 25 * (q + 100) + 7) ∧
    (∃ w ∈ table5_4, w.t = 25 * (q + 100) + 18) := by decide +kernel

/-- The residues `r` modulo 25 with `25 ∣ r² + 1`. -/
theorem res25 : ∀ r < 25, (r * r + 1) % 25 = 0 → r = 7 ∨ r = 18 := by decide +kernel

/-- **The table covers every class `t` of `ZMod 5⁵` with `25 ∣ t² + 1`.** -/
theorem table5_complete : ∀ t < 3125, (t * t + 1) % 25 = 0 → ∃ w ∈ table5, w.t = t := by
  intro t ht h
  have hm : t % 25 ≡ t [MOD 25] := Nat.mod_modEq t 25
  have h2 : (t % 25 * (t % 25) + 1) % 25 = 0 := by
    have e := (hm.mul hm).add_right 1
    unfold Nat.ModEq at e
    rw [e]; exact h
  have hr := res25 (t % 25) (Nat.mod_lt _ (by norm_num)) h2
  have hq : t / 25 < 125 := by omega
  have ht' : t = 25 * (t / 25) + t % 25 := (Nat.div_add_mod t 25).symm
  generalize t / 25 = q at hq ht'
  generalize t % 25 = r at hr ht'
  subst ht'
  have mem : ∀ {w : W5} {l : List W5}, w ∈ l → (l = table5_0 ∨ l = table5_1 ∨ l = table5_2 ∨
      l = table5_3 ∨ l = table5_4) → w ∈ table5 := by
    intro w l hw hl
    simp only [table5, List.mem_append]
    rcases hl with rfl | rfl | rfl | rfl | rfl <;> simp [hw]
  obtain hk | hk | hk | hk | hk : q < 25 ∨ (25 ≤ q ∧ q < 50) ∨ (50 ≤ q ∧ q < 75) ∨
      (75 ≤ q ∧ q < 100) ∨ (100 ≤ q ∧ q < 125) := by omega
  · obtain ⟨⟨w₁, h₁, e₁⟩, ⟨w₂, h₂, e₂⟩⟩ := table5_cover_0 q hk
    rcases hr with rfl | rfl
    · exact ⟨w₁, mem h₁ (by simp), by omega⟩
    · exact ⟨w₂, mem h₂ (by simp), by omega⟩
  · obtain ⟨⟨w₁, h₁, e₁⟩, ⟨w₂, h₂, e₂⟩⟩ := table5_cover_1 (q - 25) (by omega)
    rcases hr with rfl | rfl
    · exact ⟨w₁, mem h₁ (by simp), by omega⟩
    · exact ⟨w₂, mem h₂ (by simp), by omega⟩
  · obtain ⟨⟨w₁, h₁, e₁⟩, ⟨w₂, h₂, e₂⟩⟩ := table5_cover_2 (q - 50) (by omega)
    rcases hr with rfl | rfl
    · exact ⟨w₁, mem h₁ (by simp), by omega⟩
    · exact ⟨w₂, mem h₂ (by simp), by omega⟩
  · obtain ⟨⟨w₁, h₁, e₁⟩, ⟨w₂, h₂, e₂⟩⟩ := table5_cover_3 (q - 75) (by omega)
    rcases hr with rfl | rfl
    · exact ⟨w₁, mem h₁ (by simp), by omega⟩
    · exact ⟨w₂, mem h₂ (by simp), by omega⟩
  · obtain ⟨⟨w₁, h₁, e₁⟩, ⟨w₂, h₂, e₂⟩⟩ := table5_cover_4 (q - 100) (by omega)
    rcases hr with rfl | rfl
    · exact ⟨w₁, mem h₁ (by simp), by omega⟩
    · exact ⟨w₂, mem h₂ (by simp), by omega⟩

/-- The table has exactly 250 entries (one per class). -/
theorem table5_length : table5.length = 250 := by decide +kernel

/-- **LL-5, sufficient direction.** -/
theorem passes_five_of_dvd {m n : ℤ} (hc : IsCoprime m n) (h25 : (25 : ℤ) ∣ m ^ 2 + n ^ 2) :
    Passes 5 2 1 1 7 m n := by
  have hp5' : Prime (5 : ℤ) := Int.prime_iff_natAbs_prime.mpr (by norm_num)
  have hn5 : ¬(5 : ℤ) ∣ n := by
    intro h5
    have hm2 : (5 : ℤ) ∣ m ^ 2 := by
      have h1 : (5 : ℤ) ∣ m ^ 2 + n ^ 2 := dvd_trans (by norm_num) h25
      have h2 : (5 : ℤ) ∣ n ^ 2 := dvd_pow h5 two_ne_zero
      have h3 := dvd_sub h1 h2
      simpa using h3
    have hm := hp5'.dvd_of_dvd_pow hm2
    obtain ⟨a, b, hab⟩ := hc
    have h6 : (5 : ℤ) ∣ a * m + b * n :=
      dvd_add (dvd_mul_of_dvd_right hm a) (dvd_mul_of_dvd_right h5 b)
    rw [hab] at h6
    norm_num at h6
  -- an inverse `n'` of `n` modulo `5⁵`
  have hcop : IsCoprime n ((5 : ℤ) ^ 5) :=
    (hp5'.irreducible.coprime_iff_not_dvd.mpr hn5).symm.pow_right
  obtain ⟨n', β, hnb⟩ := hcop
  have hn'5 : IsCoprime n' ((5 : ℕ) : ℤ) :=
    ⟨n, β * 5 ^ 4, by push_cast; linear_combination hnb⟩
  have hn' : (n : ZMod 3125) * n' = 1 := by
    have hmod : n * n' ≡ 1 [ZMOD ((3125 : ℕ) : ℤ)] :=
      Int.modEq_iff_dvd.mpr ⟨β, by push_cast; linear_combination (-1 : ℤ) * hnb⟩
    have := (ZMod.intCast_eq_intCast_iff _ _ _).mpr hmod
    push_cast at this
    exact this
  set T : ZMod 3125 := (m : ZMod 3125) * n' with hTdef
  have hT25 : (T.val * T.val + 1) % 25 = 0 := by
    have e0 : ((T.val * T.val + 1 : ℕ) : ZMod 3125) =
        ((n' ^ 2 * (m ^ 2 + n ^ 2) : ℤ) : ZMod 3125) := by
      rw [Nat.cast_add, Nat.cast_mul, ZMod.natCast_zmod_val, Nat.cast_one, hTdef]
      push_cast
      linear_combination (-((n : ZMod 3125) * n' + 1)) * hn'
    have e1 : (((T.val * T.val + 1 : ℕ) : ℤ) : ZMod 3125) =
        ((n' ^ 2 * (m ^ 2 + n ^ 2) : ℤ) : ZMod 3125) := by
      rw [Int.cast_natCast]; exact e0
    have e2 := (ZMod.intCast_eq_intCast_iff _ _ _).mp e1
    have e3 := e2.of_dvd (show (25 : ℤ) ∣ ((3125 : ℕ) : ℤ) by norm_num)
    unfold Int.ModEq at e3
    have hz : n' ^ 2 * (m ^ 2 + n ^ 2) % 25 = 0 := by
      exact Int.emod_eq_zero_of_dvd (dvd_mul_of_dvd_right h25 _)
    rw [hz] at e3
    generalize T.val * T.val + 1 = N at e3 ⊢
    omega
  obtain ⟨w, hw, hwt⟩ := table5_complete T.val (ZMod.val_lt T) hT25
  obtain ⟨huv, e0p, n0p, e0m, n0m, e8p, n8p, e8m, n8m, eLp, nLp, eLm, nLm, eUp, nUp, eUm, nUm⟩ :=
    table5_ok w hw
  have hT : (m : ZMod 3125) * n' = (w.t : ZMod 3125) := by
    simp only [hwt, ZMod.natCast_zmod_val, hTdef]
  have unit_of : ∀ k : ℕ, k % 5 ≠ 0 → IsUnit ((n' * k : ℤ) : ℤ_[5]) := by
    intro k hk
    have hk5 : ¬(5 : ℤ) ∣ (k : ℤ) := by omega
    have hk' : IsCoprime (k : ℤ) ((5 : ℕ) : ℤ) := by
      have := (hp5'.irreducible.coprime_iff_not_dvd.mpr hk5).symm
      exact_mod_cast this
    exact PadicInt.isUnit_iff.mpr (PadicInt.norm_intCast_eq_one_iff.mpr (hn'5.mul_left hk'))
  refine ⟨((n' * w.u : ℤ) : ℤ_[5]), ((n' * w.v : ℤ) : ℤ_[5]),
    huv.imp (unit_of w.u) (unit_of w.v), ?_, ?_, ?_, ?_⟩
  · exact form_gsq5 g0 (fun f m n u v => map_g0 f m n u v) (fun a b m n u v => g0_smul a b m n u v)
      hn' hT e0p e0m n0p n0m
  · exact form_gsq5 g8 (fun f m n u v => map_g8 f m n u v) (fun a b m n u v => g8_smul a b m n u v)
      hn' hT e8p e8m n8p n8m
  · exact form_gsq5 gL (fun f m n u v => map_gL f m n u v) (fun a b m n u v => gL_smul a b m n u v)
      hn' hT eLp eLm nLp nLm
  · exact form_gsq5 gU (fun f m n u v => map_gU f m n u v) (fun a b m n u v => gU_smul a b m n u v)
      hn' hT eUp eUm nUp nUm

/-- **Theorem LL-5** for `τ⁺ = (2,1,1,7)`. -/
theorem passes_five_iff {m n : ℤ} (hc : IsCoprime m n) :
    Passes 5 2 1 1 7 m n ↔ (25 : ℤ) ∣ m ^ 2 + n ^ 2 :=
  ⟨dvd_of_passes_five hc, passes_five_of_dvd hc⟩

/-- **Theorem LL-5** for `τ⁻ = (2,1,14,2)` (by LL-S). -/
theorem passes_five_iff_minus {m n : ℤ} (hc : IsCoprime m n) :
    Passes 5 2 1 14 2 m n ↔ (25 : ℤ) ∣ m ^ 2 + n ^ 2 :=
  passes_tau_iff.symm.trans (passes_five_iff hc)

/-! ### Controls -/

/-- Non-vacuity: `τ⁺` and `τ⁻` pass at 5 for the ratio `4 : 3` (`4² + 3² = 25`). -/
theorem passes_five_four_three : Passes 5 2 1 1 7 4 3 ∧ Passes 5 2 1 14 2 4 3 :=
  ⟨(passes_five_iff ⟨1, -1, by norm_num⟩).mpr (by norm_num),
    (passes_five_iff_minus ⟨1, -1, by norm_num⟩).mpr (by norm_num)⟩

/-- Negative controls: `τ⁺` fails at 5 for `2 : 1` (`5 ∥ m² + n²`, the hardest case) and for
`3 : 1`. -/
theorem not_passes_five_controls : ¬Passes 5 2 1 1 7 2 1 ∧ ¬Passes 5 2 1 1 7 3 1 :=
  ⟨fun h => absurd ((passes_five_iff ⟨0, 1, by norm_num⟩).mp h) (by norm_num),
    fun h => absurd ((passes_five_iff ⟨0, 1, by norm_num⟩).mp h) (by norm_num)⟩

/-- **The rule of `l6_law_check.py`, in Lean**: for coprime `m, n`, `τ⁺` and `τ⁻` pass at 2 and at 5
exactly when `4 ∣ m` and `25 ∣ m² + n²`. -/
theorem passes_two_five_iff {m n : ℤ} (hc : IsCoprime m n) :
    ((Passes 2 2 1 1 7 m n ∧ Passes 5 2 1 1 7 m n) ↔ (4 ∣ m ∧ (25 : ℤ) ∣ m ^ 2 + n ^ 2)) ∧
    ((Passes 2 2 1 14 2 m n ∧ Passes 5 2 1 14 2 m n) ↔ (4 ∣ m ∧ (25 : ℤ) ∣ m ^ 2 + n ^ 2)) :=
  ⟨and_congr (passes_two_iff hc) (passes_five_iff hc),
    and_congr (passes_two_iff_minus hc) (passes_five_iff_minus hc)⟩

end MagicSquareOfSquares.LocalLaw

#print axioms MagicSquareOfSquares.LocalLaw.cert25
#print axioms MagicSquareOfSquares.LocalLaw.sum_sq_zero_of_ok
#print axioms MagicSquareOfSquares.LocalLaw.dvd_of_passes_five
#print axioms MagicSquareOfSquares.LocalLaw.gsq5_lift
#print axioms MagicSquareOfSquares.LocalLaw.gsqF_of_comps
#print axioms MagicSquareOfSquares.LocalLaw.table5_ok
#print axioms MagicSquareOfSquares.LocalLaw.table5_cover_0
#print axioms MagicSquareOfSquares.LocalLaw.table5_cover_4
#print axioms MagicSquareOfSquares.LocalLaw.res25
#print axioms MagicSquareOfSquares.LocalLaw.table5_complete
#print axioms MagicSquareOfSquares.LocalLaw.table5_length
#print axioms MagicSquareOfSquares.LocalLaw.passes_five_of_dvd
#print axioms MagicSquareOfSquares.LocalLaw.passes_five_iff
#print axioms MagicSquareOfSquares.LocalLaw.passes_five_iff_minus
#print axioms MagicSquareOfSquares.LocalLaw.passes_five_four_three
#print axioms MagicSquareOfSquares.LocalLaw.not_passes_five_controls
#print axioms MagicSquareOfSquares.LocalLaw.passes_two_five_iff
