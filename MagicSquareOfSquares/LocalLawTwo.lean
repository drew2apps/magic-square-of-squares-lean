import MagicSquareOfSquares.LocalLaw

/-!
# LL-2: the local law at 2 for `τ⁺ = (2,1,1,7)` and `τ⁻ = (2,1,14,2)`

Written by an AI model (k4), not read by a person.

**Theorem LL-2** (`passes_two_iff`, `passes_two_iff_minus`). For coprime integers `m, n`, the tuple
`τ⁺` (and `τ⁻`) passes the exact local test at 2 (`Passes 2`, `LocalLaw.lean`: a primitive
`(u, v) ∈ ℤ_2²` with each `d_j γ_j(u, v)` a square of `ℚ_2(i)^*`) **iff `4 ∣ m`**.

* Necessary (`dvd_of_passes_two`): a witness over `ℤ_2` gives, modulo 8, a point with a unit
  coordinate at which each `d_j γ_j` is a Gaussian square of `ZMod 8` (`passes_reduce`); the kernel
  checks all `8⁴` points `(m, n, u, v)` of `ZMod 8` (`cert8`, `decide +kernel`): at every such point
  with `m` or `n` odd and `u` or `v` odd, `2m = 0` in `ZMod 8`.
* Sufficient (`passes_two_of_dvd`): if `4 ∣ m` then `n` is odd and `(u, v) = (c, c)`, `c = 1` if
  `m + n ≡ ±1 (mod 8)` and `c = 3` otherwise, is a witness. Each `d_j γ_j(c, c)` is, up to the
  square `2i = (1 + i)²`, a Gaussian integer `x + iy` with `(x, y) ≡ (1, 0), (5, 4), (7, 0)` or
  `(3, 4) (mod 8)`; these lift to squares modulo every `2^k` (`gsq2_lift`, Hensel for `ℤ[i]` at
  `1 + i`, by hand: `a + b` odd keeps the Jacobian invertible modulo 2), and then to `ℤ_2`
  (`padic_gsq_of_forall`, compactness, `ClassPadic.lean`).

So the test at 2 is decided modulo 8: the necessary direction uses only the classes modulo 8, the
sufficient one only the classes modulo 8 of `m, n` and of the four values.
-/

namespace MagicSquareOfSquares.LocalLaw

open MagicSquareOfSquares.CoverDescent (padic_gsq_of_forall)

/-! ### The certificate modulo 8 -/

/-- The Gaussian squares `(a² − b², 2ab)` of `ZMod 8`. -/
def sq8 : List (ZMod 8 × ZMod 8) := [(0, 0), (0, 2), (0, 6), (1, 0), (3, 4), (4, 0), (5, 4), (7, 0)]

theorem sq8_complete : ∀ a b : ZMod 8, ((a ^ 2 - b ^ 2, 2 * a * b) : ZMod 8 × ZMod 8) ∈ sq8 := by
  decide +kernel

theorem mem_sq8 {d : ZMod 8} {z : ZMod 8 × ZMod 8} (h : GSqZ d z) : (d * z.1, d * z.2) ∈ sq8 := by
  obtain ⟨a, b, h1, h2⟩ := h
  rw [h1, h2]
  exact sq8_complete a b

/-- The statement checked at one point `(m, n, u, v)` of `ZMod 8`. -/
abbrev C8 (m n u v : ZMod 8) : Prop :=
  (4 * m ≠ 0 ∨ 4 * n ≠ 0) → (4 * u ≠ 0 ∨ 4 * v ≠ 0) →
    (((2 : ℤ) : ZMod 8) * (g0 m n u v).1, ((2 : ℤ) : ZMod 8) * (g0 m n u v).2) ∈ sq8 →
    (((1 : ℤ) : ZMod 8) * (g8 m n u v).1, ((1 : ℤ) : ZMod 8) * (g8 m n u v).2) ∈ sq8 →
    (((1 : ℤ) : ZMod 8) * (gL m n u v).1, ((1 : ℤ) : ZMod 8) * (gL m n u v).2) ∈ sq8 →
    (((7 : ℤ) : ZMod 8) * (gU m n u v).1, ((7 : ℤ) : ZMod 8) * (gU m n u v).2) ∈ sq8 →
    2 * m = 0

theorem cert8_lo : ∀ m n u v : ZMod 8, m.val < 4 → C8 m n u v := by decide +kernel
theorem cert8_hi : ∀ m n u v : ZMod 8, 4 ≤ m.val → C8 m n u v := by decide +kernel

/-- **The kernel certificate at 2** (in two chunks). At every point of `ZMod 8` with `m` or `n` odd
and `u` or `v` odd at which `2γ0, γ8, γL, 7γU` are Gaussian squares modulo 8, `2m = 0`, i.e.
`4 ∣ m`. -/
theorem cert8 (m n u v : ZMod 8) : C8 m n u v := by
  by_cases h : m.val < 4
  · exact cert8_lo m n u v h
  · exact cert8_hi m n u v (by omega)

theorem unit_ne {q : ℕ} {x c : ZMod q} (hx : IsUnit x) (hc : c ≠ 0) : c * x ≠ 0 := by
  intro h
  exact hc ((IsUnit.mul_left_eq_zero hx).mp h)

/-- Coprime integers: one of them is odd modulo 8 (`4x ≠ 0`). -/
theorem coprime_mod8 {m n : ℤ} (hc : IsCoprime m n) :
    4 * (m : ZMod 8) ≠ 0 ∨ 4 * (n : ZMod 8) ≠ 0 := by
  obtain ⟨a, b, h⟩ := hc
  by_contra hh
  simp only [not_or, ne_eq, not_not] at hh
  have e : ((a * m + b * n : ℤ) : ZMod 8) = 1 := by rw [h]; simp
  push_cast at e
  have : (4 : ZMod 8) = a * (4 * m) + b * (4 * n) := by
    calc (4 : ZMod 8) = 4 * ((a : ZMod 8) * m + b * n) := by rw [e, mul_one]
      _ = a * (4 * m) + b * (4 * n) := by ring
  rw [hh.1, hh.2, mul_zero, mul_zero, add_zero] at this
  exact absurd this (by decide)

/-- **LL-2, necessary direction.** -/
theorem dvd_of_passes_two {m n : ℤ} (hc : IsCoprime m n) (h : Passes 2 2 1 1 7 m n) : 4 ∣ m := by
  let f : ℤ_[2] →+* ZMod 8 :=
    (ZMod.castHom (show 8 ∣ 2 ^ 3 by norm_num) (ZMod 8)).comp (PadicInt.toZModPow 3)
  obtain ⟨u, v, huv, h0, h8, hL, hU⟩ := passes_reduce f h
  have huv' : 4 * u ≠ 0 ∨ 4 * v ≠ 0 :=
    huv.imp (fun h => unit_ne h (by decide)) (fun h => unit_ne h (by decide))
  have h2 := cert8 (m : ZMod 8) n u v (coprime_mod8 hc) huv' (mem_sq8 h0) (mem_sq8 h8)
    (mem_sq8 hL) (mem_sq8 hU)
  have h3 : ((2 * m : ℤ) : ZMod 8) = 0 := by push_cast; exact h2
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at h3
  simp only [Nat.cast_ofNat] at h3
  omega

/-! ### Lifting Gaussian squares at 2 -/

/-- **Hensel at `1 + i`.** A Gaussian square modulo `2^k`, `k ≥ 3`, with a root `a + ib`, `a + b`
odd, is one modulo `2^(k+1)`, with such a root: `a' = a + 2^(k−1)(ae + bf)`,
`b' = b + 2^(k−1)(af − be)` where `X − (a² − b²) = 2^k e`, `Y − 2ab = 2^k f`. -/
theorem gsq2_lift {X Y : ℤ} {j : ℕ}
    (h : ∃ a b : ℤ, Odd (a + b) ∧ X ≡ a ^ 2 - b ^ 2 [ZMOD 2 ^ (j + 3)] ∧
      Y ≡ 2 * a * b [ZMOD 2 ^ (j + 3)]) :
    ∃ a b : ℤ, Odd (a + b) ∧ X ≡ a ^ 2 - b ^ 2 [ZMOD 2 ^ (j + 4)] ∧
      Y ≡ 2 * a * b [ZMOD 2 ^ (j + 4)] := by
  obtain ⟨a, b, ⟨r, hr⟩, h1, h2⟩ := h
  obtain ⟨e, he⟩ := Int.modEq_iff_dvd.mp h1.symm
  obtain ⟨f, hf⟩ := Int.modEq_iff_dvd.mp h2.symm
  refine ⟨a + 2 ^ (j + 2) * (a * e + b * f), b + 2 ^ (j + 2) * (a * f - b * e),
    ⟨r + 2 ^ (j + 1) * (a * e + b * f + (a * f - b * e)), ?_⟩, ?_, ?_⟩
  · linear_combination hr
  · apply Int.modEq_iff_dvd.mpr
    refine ⟨e * (2 * r ^ 2 + 2 * r - a * b) + 2 ^ j * ((a * e + b * f) ^ 2 - (a * f - b * e) ^ 2), ?_⟩
    linear_combination (-1 : ℤ) * he + (8 * 2 ^ j * e * (a + b + 2 * r + 1)) * hr
  · apply Int.modEq_iff_dvd.mpr
    refine ⟨f * (2 * r ^ 2 + 2 * r - a * b) + 2 * 2 ^ j * ((a * e + b * f) * (a * f - b * e)), ?_⟩
    linear_combination (-1 : ℤ) * hf + (8 * 2 ^ j * f * (a + b + 2 * r + 1)) * hr

/-- A Gaussian square modulo 8 with a root `a + ib`, `a + b` odd, is a Gaussian square modulo every
power of 2. -/
theorem gsq2_all {X Y : ℤ}
    (h : ∃ a b : ℤ, Odd (a + b) ∧ X ≡ a ^ 2 - b ^ 2 [ZMOD 8] ∧ Y ≡ 2 * a * b [ZMOD 8]) (k : ℕ) :
    ∃ a b : ℤ, X ≡ a ^ 2 - b ^ 2 [ZMOD ((2 : ℕ) : ℤ) ^ k] ∧
      Y ≡ 2 * a * b [ZMOD ((2 : ℕ) : ℤ) ^ k] := by
  have H : ∀ j : ℕ, ∃ a b : ℤ, Odd (a + b) ∧ X ≡ a ^ 2 - b ^ 2 [ZMOD 2 ^ (j + 3)] ∧
      Y ≡ 2 * a * b [ZMOD 2 ^ (j + 3)] := by
    intro j
    induction j with
    | zero => simpa using h
    | succ j ih => exact gsq2_lift ih
  obtain ⟨a, b, -, h1, h2⟩ := H k
  have hd : ((2 : ℕ) : ℤ) ^ k ∣ 2 ^ (k + 3) := by
    rw [Nat.cast_ofNat]; exact pow_dvd_pow 2 (by omega)
  exact ⟨a, b, h1.of_dvd hd, h2.of_dvd hd⟩

/-- The residues modulo 8 of the "unit" Gaussian squares `(a² − b², 2ab)`, `a + b` odd. -/
def Base8 (x y : ℤ) : Prop :=
  (x % 8 = 1 ∧ y % 8 = 0) ∨ (x % 8 = 5 ∧ y % 8 = 4) ∨ (x % 8 = 7 ∧ y % 8 = 0) ∨
    (x % 8 = 3 ∧ y % 8 = 4)

theorem base8_root {x y : ℤ} (h : Base8 x y) :
    ∃ a b : ℤ, Odd (a + b) ∧ x ≡ a ^ 2 - b ^ 2 [ZMOD 8] ∧ y ≡ 2 * a * b [ZMOD 8] := by
  rcases h with ⟨hx, hy⟩ | ⟨hx, hy⟩ | ⟨hx, hy⟩ | ⟨hx, hy⟩
  · exact ⟨1, 0, ⟨0, by norm_num⟩, by unfold Int.ModEq; rw [hx]; norm_num,
      by unfold Int.ModEq; rw [hy]; norm_num⟩
  · exact ⟨1, 2, ⟨1, by norm_num⟩, by unfold Int.ModEq; rw [hx]; norm_num,
      by unfold Int.ModEq; rw [hy]; norm_num⟩
  · exact ⟨0, 1, ⟨0, by norm_num⟩, by unfold Int.ModEq; rw [hx]; norm_num,
      by unfold Int.ModEq; rw [hy]; norm_num⟩
  · exact ⟨2, 1, ⟨1, by norm_num⟩, by unfold Int.ModEq; rw [hx]; norm_num,
      by unfold Int.ModEq; rw [hy]; norm_num⟩

/-- **The sufficient direction of the precision lemma at 2**, for "unit" classes: integers `x, y`
with `Base8 x y` make `x + iy` a square of `ℚ_2(i)^*`. -/
theorem gsqF_of_base8 {x y : ℤ} (h : Base8 x y) : GSqF (1 : ℚ_[2]) (x : ℚ_[2]) (y : ℚ_[2]) := by
  have hx : x ≠ 0 := by rintro rfl; rcases h with ⟨h, -⟩ | ⟨h, -⟩ | ⟨h, -⟩ | ⟨h, -⟩ <;> simp at h
  obtain ⟨a, b, h1, h2⟩ := padic_gsq_of_forall (p := 2) (gsq2_all (base8_root h))
  refine ⟨?_, a, b, ?_, ?_⟩
  · have : ((x ^ 2 + y ^ 2 : ℤ) : ℚ_[2]) ≠ 0 := by
      have hx2 : 0 < x ^ 2 := lt_of_le_of_ne (sq_nonneg x) (Ne.symm (pow_ne_zero 2 hx))
      have : 0 < x ^ 2 + y ^ 2 := lt_of_lt_of_le hx2 (le_add_of_nonneg_right (sq_nonneg y))
      exact_mod_cast this.ne'
    simpa using this
  · have := congrArg (fun z : ℤ_[2] => (z : ℚ_[2])) h1
    simpa using this
  · have h2' : ((y : ℤ) : ℤ_[2]) = a * b + a * b := by rw [h2]; ring
    have := congrArg (fun z : ℤ_[2] => (z : ℚ_[2])) h2'
    simp only [PadicInt.coe_add, PadicInt.coe_mul, PadicInt.coe_intCast] at this
    rw [one_mul, this]; ring

theorem GSqF.congr {K : Type*} [Field K] {d x y d' x' y' : K} (h : GSqF d x y) (h1 : d * x = d' * x')
    (h2 : d * y = d' * y') : GSqF d' x' y' := by
  obtain ⟨hn, a, b, e1, e2⟩ := h
  exact ⟨by rw [← h1, ← h2]; exact hn, a, b, by rw [← h1, e1], by rw [← h2, e2]⟩

/-- `(1 + i)²(x + iy) = 2i(x + iy) = −2y + 2ix`: a square class times `2i` is a square class. -/
theorem GSqF.two_i {K : Type*} [Field K] [CharZero K] {x y : K} (h : GSqF 1 x y) :
    GSqF 2 (-y) x := by
  obtain ⟨hn, a, b, e1, e2⟩ := h
  refine ⟨?_, a - b, a + b, ?_, ?_⟩
  · have e : (2 * -y) ^ 2 + (2 * x) ^ 2 = 4 * ((1 * x) ^ 2 + (1 * y) ^ 2) := by ring
    rw [e]; exact mul_ne_zero (by norm_num) hn
  · linear_combination (-2 : K) * e2
  · linear_combination (2 : K) * e1

/-- **LL-2, sufficient direction.** -/
theorem passes_two_of_dvd {m n : ℤ} (hc : IsCoprime m n) (h4 : 4 ∣ m) : Passes 2 2 1 1 7 m n := by
  have hn : n % 2 = 1 := by
    rcases Int.emod_two_eq_zero_or_one n with h | h
    · exfalso
      obtain ⟨a, b, hab⟩ := hc
      have h2 : (2 : ℤ) ∣ a * m + b * n :=
        dvd_add (dvd_mul_of_dvd_right (dvd_trans (by norm_num) h4) a)
          (dvd_mul_of_dvd_right (Int.dvd_of_emod_eq_zero h) b)
      rw [hab] at h2
      norm_num at h2
    · exact h
  -- the witness `(c, c)`
  obtain ⟨c, hcu, h8, hL, hU⟩ : ∃ c : ℤ, IsCoprime c 2 ∧
      Base8 (n * c) (-(m * c)) ∧ Base8 (c * (m - n)) 0 ∧ Base8 (7 * c * (m + n)) 0 := by
    have hm8 : m % 8 = 0 ∨ m % 8 = 4 := by omega
    have hn8 : n % 8 = 1 ∨ n % 8 = 3 ∨ n % 8 = 5 ∨ n % 8 = 7 := by omega
    -- `c = 1` when `m + n ≡ ±1 (mod 8)`, `c = 3` otherwise
    rcases hm8 with h1 | h1 <;> rcases hn8 with h2 | h2 | h2 | h2
    · exact ⟨1, ⟨1, 0, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
    · exact ⟨3, ⟨1, -1, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
    · exact ⟨3, ⟨1, -1, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
    · exact ⟨1, ⟨1, 0, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
    · exact ⟨3, ⟨1, -1, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
    · exact ⟨1, ⟨1, 0, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
    · exact ⟨1, ⟨1, 0, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
    · exact ⟨3, ⟨1, -1, by norm_num⟩, by unfold Base8; omega, by unfold Base8; omega,
        by unfold Base8; omega⟩
  have hcunit : IsUnit (c : ℤ_[2]) :=
    PadicInt.isUnit_iff.mpr (PadicInt.norm_intCast_eq_one_iff.mpr (by exact_mod_cast hcu))
  refine ⟨c, c, Or.inl hcunit, ?_, ?_, ?_, ?_⟩
  · -- `2 γ0(c, c) = 2(mc + i nc) = 2i (nc − i mc)`
    have g := GSqF.two_i (gsqF_of_base8 h8)
    simp only [GSqPair, g0, PadicInt.coe_intCast]
    refine g.congr ?_ ?_ <;> push_cast <;> ring
  · have g := gsqF_of_base8 h8
    simp only [GSqPair, g8, PadicInt.coe_intCast]
    refine g.congr ?_ ?_ <;> push_cast <;> ring
  · have g := GSqF.two_i (gsqF_of_base8 hL)
    simp only [GSqPair, gL, PadicInt.coe_intCast]
    refine g.congr ?_ ?_ <;> push_cast <;> ring
  · have g := GSqF.two_i (gsqF_of_base8 hU)
    simp only [GSqPair, gU, PadicInt.coe_intCast]
    refine g.congr ?_ ?_ <;> push_cast <;> ring

/-- **Theorem LL-2** for `τ⁺ = (2,1,1,7)`. -/
theorem passes_two_iff {m n : ℤ} (hc : IsCoprime m n) : Passes 2 2 1 1 7 m n ↔ 4 ∣ m :=
  ⟨dvd_of_passes_two hc, passes_two_of_dvd hc⟩

/-- **Theorem LL-2** for `τ⁻ = (2,1,14,2)` (by LL-S). -/
theorem passes_two_iff_minus {m n : ℤ} (hc : IsCoprime m n) : Passes 2 2 1 14 2 m n ↔ 4 ∣ m :=
  passes_tau_iff.symm.trans (passes_two_iff hc)

/-! ### Controls -/

/-- Non-vacuity: `τ⁺` and `τ⁻` pass at 2 for the ratio `4 : 3`. -/
theorem passes_two_four_three : Passes 2 2 1 1 7 4 3 ∧ Passes 2 2 1 14 2 4 3 :=
  ⟨(passes_two_iff ⟨1, -1, by norm_num⟩).mpr (by norm_num),
    (passes_two_iff_minus ⟨1, -1, by norm_num⟩).mpr (by norm_num)⟩

/-- Negative control: `τ⁺` fails at 2 for the ratio `2 : 1` (`4 ∤ 2`) and for `3 : 4`. -/
theorem not_passes_two_controls : ¬Passes 2 2 1 1 7 2 1 ∧ ¬Passes 2 2 1 1 7 3 4 :=
  ⟨fun h => absurd ((passes_two_iff ⟨0, 1, by norm_num⟩).mp h) (by norm_num),
    fun h => absurd ((passes_two_iff ⟨-1, 1, by norm_num⟩).mp h) (by norm_num)⟩

end MagicSquareOfSquares.LocalLaw

#print axioms MagicSquareOfSquares.LocalLaw.passes_swap
#print axioms MagicSquareOfSquares.LocalLaw.passes_tau_iff
#print axioms MagicSquareOfSquares.LocalLaw.passes_reduce
#print axioms MagicSquareOfSquares.LocalLaw.cert8_lo
#print axioms MagicSquareOfSquares.LocalLaw.cert8_hi
#print axioms MagicSquareOfSquares.LocalLaw.cert8
#print axioms MagicSquareOfSquares.LocalLaw.gsq2_lift
#print axioms MagicSquareOfSquares.LocalLaw.gsqF_of_base8
#print axioms MagicSquareOfSquares.LocalLaw.dvd_of_passes_two
#print axioms MagicSquareOfSquares.LocalLaw.passes_two_of_dvd
#print axioms MagicSquareOfSquares.LocalLaw.passes_two_iff
#print axioms MagicSquareOfSquares.LocalLaw.passes_two_iff_minus
#print axioms MagicSquareOfSquares.LocalLaw.passes_two_four_three
#print axioms MagicSquareOfSquares.LocalLaw.not_passes_two_controls
