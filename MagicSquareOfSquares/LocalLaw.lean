import MagicSquareOfSquares.ClassPadic

/-!
# The exact local test of a tuple at a prime, over `ℤ_p` (definitions, LL-S, the step to `ZMod`)

Written by an AI model (k4), not read by a person.

Source of the definition: `experiments/research-pairing/local_law_2_5/LOCAL_LAW.md`, section 1, and
`scripts/cover_descent/tuple_descent.py` (docstring and `Local`, `magic`). For coprime integers
`m, n` the four forms over `ℤ[i]` are

  `γ0 = mv + i·nu`, `γ8 = nv − i·mu`, `γL = (m+n)(u−v) + i(m−n)(u+v)`, `γU = (m−n)(u−v) + i(m+n)(u+v)`,

and a tuple `(d0, d8, dL, dU)` **passes at `p`** when there is a primitive `(u, v) ∈ ℤ_p²` with
`d_j · γ_j(u, v)` a square of `(ℚ_p ⊗ ℚ(i))^*` for `j = 0, 8, L, U`.

In Lean, `ℚ_p ⊗ ℚ(i) = ℚ_p[i]/(i² + 1)` is written in coordinates: `d · (x + iy)` is a square of the
unit group when `d·x = a² − b²` and `d·y = 2ab` for some `a, b ∈ ℚ_p` (that is,
`d(x + iy) = (a + ib)²`) and `d · (x + iy)` is a unit, i.e. its norm `(dx)² + (dy)²` is not `0`
(`GSqF`). "Primitive" is `IsUnit u ∨ IsUnit v` in `ℤ_p` (not both in `pℤ_p`). `Passes` is that
definition, nothing else: no depth, no modulus, no table.

What is here:

* `GSqF.conj`, `GSqF.swap_two`, `GSqF.of_sq_mul`: algebra of the coordinates.
* **LL-S** (`passes_swap`, `passes_tau_iff`): `(d0, d8, dL, dU)` passes at `p` iff `(d0, d8, 2dU, 2dL)`
  does (the substitution `(u, v) ↦ (−u, v)`); so `τ⁺ = (2,1,1,7)` passes iff `τ⁻ = (2,1,14,2)` does.
* `gsq_integral`: a square root in `ℚ_p[i]` of an element of `ℤ_p[i]` has coordinates in `ℤ_p`
  (by the norm: `a² + b²` is integral and `2a² = (a² + b²) + (a² − b²)`).
* `passes_reduce`: a witness of `Passes` gives, modulo any `p^k`, a point `(ū, v̄)` with a unit
  coordinate at which each `d_j γ_j` is a Gaussian square of `ZMod (p^k)` (the necessary direction of
  the precision lemma).
-/

namespace MagicSquareOfSquares.LocalLaw

/-! ### Definitions -/

/-- `d · (x + iy)` is a square of the unit group of `K[i] = K[X]/(X² + 1)`: `d(x + iy) = (a + ib)²`
with `a, b ∈ K`, and the norm `(dx)² + (dy)²` of `d(x + iy)` is not `0`. -/
def GSqF {K : Type*} [Field K] (d x y : K) : Prop :=
  (d * x) ^ 2 + (d * y) ^ 2 ≠ 0 ∧ ∃ a b : K, d * x = a ^ 2 - b ^ 2 ∧ d * y = 2 * a * b

/-- `GSqF` on a pair `(x, y)`, standing for `x + iy`. -/
def GSqPair {K : Type*} [Field K] (d : K) (z : K × K) : Prop := GSqF d z.1 z.2

/-- `γ0 = mv + i·nu`, as the pair (real part, imaginary part). -/
def g0 {R : Type*} [CommRing R] (m n u v : R) : R × R := (m * v, n * u)
/-- `γ8 = nv − i·mu`. -/
def g8 {R : Type*} [CommRing R] (m n u v : R) : R × R := (n * v, -(m * u))
/-- `γL = (m+n)(u−v) + i(m−n)(u+v)`. -/
def gL {R : Type*} [CommRing R] (m n u v : R) : R × R := ((m + n) * (u - v), (m - n) * (u + v))
/-- `γU = (m−n)(u−v) + i(m+n)(u+v)`. -/
def gU {R : Type*} [CommRing R] (m n u v : R) : R × R := ((m - n) * (u - v), (m + n) * (u + v))

/-- **The exact local test at `p`** (LOCAL_LAW.md §1): there is a primitive `(u, v) ∈ ℤ_p²` with
`d_j · γ_j(u, v)` a square of `(ℚ_p ⊗ ℚ(i))^*` for the four forms. -/
def Passes (p : ℕ) [Fact p.Prime] (d0 d8 dL dU m n : ℤ) : Prop :=
  ∃ u v : ℤ_[p], (IsUnit u ∨ IsUnit v) ∧
    GSqPair (d0 : ℚ_[p]) (g0 (m : ℚ_[p]) n u v) ∧ GSqPair (d8 : ℚ_[p]) (g8 (m : ℚ_[p]) n u v) ∧
    GSqPair (dL : ℚ_[p]) (gL (m : ℚ_[p]) n u v) ∧ GSqPair (dU : ℚ_[p]) (gU (m : ℚ_[p]) n u v)

/-! ### Algebra of `GSqF` -/

section Field

variable {K : Type*} [Field K]

theorem GSqF.conj {d x y : K} (h : GSqF d x y) : GSqF d x (-y) := by
  obtain ⟨hn, a, b, h1, h2⟩ := h
  refine ⟨by rw [mul_neg, neg_sq]; exact hn, a, -b, by rw [h1]; ring, by rw [mul_neg, h2]; ring⟩

/-- `2 · (−i) · conj(x + iy) = −y − ix`, and `2(−i) = (1 − i)²`: `d(x + iy) = (a + ib)²` gives
`2d(−y − ix) = ((a − b) − i(a + b))²`. -/
theorem GSqF.swap_two [CharZero K] {d x y : K} (h : GSqF d x y) : GSqF (2 * d) (-y) (-x) := by
  obtain ⟨hn, a, b, h1, h2⟩ := h
  refine ⟨?_, a - b, -(a + b), ?_, ?_⟩
  · have e : (2 * d * -y) ^ 2 + (2 * d * -x) ^ 2 = 4 * ((d * x) ^ 2 + (d * y) ^ 2) := by ring
    rw [e]
    exact mul_ne_zero (by norm_num) hn
  · linear_combination (-2 : K) * h2
  · linear_combination (-2 : K) * h1

/-- Multiplying `d` by a nonzero square does not change the class. -/
theorem GSqF.of_sq_mul {c d x y : K} (hc : c ≠ 0) (h : GSqF (c ^ 2 * d) x y) : GSqF d x y := by
  obtain ⟨hn, a, b, h1, h2⟩ := h
  refine ⟨?_, a / c, b / c, ?_, ?_⟩
  · intro h0
    apply hn
    have e : (c ^ 2 * d * x) ^ 2 + (c ^ 2 * d * y) ^ 2 = c ^ 4 * ((d * x) ^ 2 + (d * y) ^ 2) := by
      ring
    rw [e, h0, mul_zero]
  · rw [show (a / c) ^ 2 - (b / c) ^ 2 = (a ^ 2 - b ^ 2) / c ^ 2 by ring, ← h1, mul_assoc,
      mul_div_cancel_left₀ _ (pow_ne_zero 2 hc)]
  · rw [show 2 * (a / c) * (b / c) = 2 * a * b / c ^ 2 by ring, ← h2, mul_assoc,
      mul_div_cancel_left₀ _ (pow_ne_zero 2 hc)]

end Field

/-! ### LL-S: the sign symmetry -/

variable {p : ℕ} [hp : Fact p.Prime]

/-- **LL-S.** `(u, v) ↦ (−u, v)`: `γ0, γ8` go to their conjugates, `γL(−u, v) = −i · conj γU(u, v)` and
`γU(−u, v) = −i · conj γL(u, v)`, and `−i ~ 2`. So if `(d0, d8, dL, dU)` passes at `p`, so does
`(d0, d8, 2dU, 2dL)`. -/
theorem passes_swap {d0 d8 dL dU m n : ℤ} (h : Passes p d0 d8 dL dU m n) :
    Passes p d0 d8 (2 * dU) (2 * dL) m n := by
  obtain ⟨u, v, huv, h0, h8, hL, hU⟩ := h
  refine ⟨-u, v, huv.imp (fun h => h.neg) id, ?_, ?_, ?_, ?_⟩
  · have e := GSqF.conj h0
    simp only [GSqPair, g0, PadicInt.coe_neg] at e ⊢
    convert e using 2; ring
  · have e := GSqF.conj h8
    simp only [GSqPair, g8, PadicInt.coe_neg] at e ⊢
    convert e using 2; ring
  · have e := GSqF.swap_two hU
    simp only [GSqPair, gL, gU, PadicInt.coe_neg] at e ⊢
    push_cast
    convert e using 2 <;> ring
  · have e := GSqF.swap_two hL
    simp only [GSqPair, gL, gU, PadicInt.coe_neg] at e ⊢
    push_cast
    convert e using 2 <;> ring

/-- Multiplying the four `d_j` by nonzero squares of integers does not change `Passes`. -/
theorem passes_of_sq_mul {d0 d8 dL dU m n c0 c8 cL cU : ℤ} (h0 : c0 ≠ 0) (h8 : c8 ≠ 0)
    (hL : cL ≠ 0) (hU : cU ≠ 0)
    (h : Passes p (c0 ^ 2 * d0) (c8 ^ 2 * d8) (cL ^ 2 * dL) (cU ^ 2 * dU) m n) :
    Passes p d0 d8 dL dU m n := by
  obtain ⟨u, v, huv, e0, e8, eL, eU⟩ := h
  refine ⟨u, v, huv, ?_, ?_, ?_, ?_⟩
  · exact GSqF.of_sq_mul (c := (c0 : ℚ_[p])) (by exact_mod_cast h0) (by push_cast at e0; exact e0)
  · exact GSqF.of_sq_mul (c := (c8 : ℚ_[p])) (by exact_mod_cast h8) (by push_cast at e8; exact e8)
  · exact GSqF.of_sq_mul (c := (cL : ℚ_[p])) (by exact_mod_cast hL) (by push_cast at eL; exact eL)
  · exact GSqF.of_sq_mul (c := (cU : ℚ_[p])) (by exact_mod_cast hU) (by push_cast at eU; exact eU)

/-- **LL-S for `τ^±`**: at every prime and every ratio, `τ⁺ = (2,1,1,7)` passes iff
`τ⁻ = (2,1,14,2)` passes. -/
theorem passes_tau_iff {m n : ℤ} : Passes p 2 1 1 7 m n ↔ Passes p 2 1 14 2 m n := by
  constructor
  · intro h
    convert passes_swap h using 1 <;> norm_num
  · intro h
    apply passes_of_sq_mul (c0 := 1) (c8 := 1) (cL := 2) (cU := 2) one_ne_zero one_ne_zero
      two_ne_zero two_ne_zero
    convert passes_swap h using 1 <;> norm_num

/-! ### Square roots of integral elements are integral -/

/-- A `p`-adic number of norm `< p` has norm `≤ 1` (the norm takes the values `p^z`). -/
theorem norm_le_one_of_lt {x : ℚ_[p]} (h : ‖x‖ < p) : ‖x‖ ≤ 1 := by
  by_cases hx : x = 0
  · simp [hx]
  rw [Padic.norm_le_one_iff_val_nonneg]
  rw [Padic.norm_eq_zpow_neg_valuation hx] at h
  have hp1 : (1 : ℝ) < p := by exact_mod_cast hp.out.one_lt
  have h' : (p : ℝ) ^ (-x.valuation) < (p : ℝ) ^ (1 : ℤ) := by simpa using h
  rw [zpow_lt_zpow_iff_right₀ hp1] at h'
  omega

/-- `‖2‖ > p⁻²` in `ℚ_p`. -/
theorem norm_two_gt : (p : ℝ) ^ (-((2 : ℕ) : ℤ)) < ‖(2 : ℚ_[p])‖ := by
  rw [← not_le]
  intro h
  have h2 : ‖((2 : ℤ) : ℚ_[p])‖ ≤ (p : ℝ) ^ (-((2 : ℕ) : ℤ)) := by simpa using h
  rw [Padic.norm_int_le_pow_iff_dvd] at h2
  have hp2 : (2 : ℤ) ≤ p := by exact_mod_cast hp.out.two_le
  have : (p : ℤ) ^ 2 ≤ 2 := Int.le_of_dvd (by norm_num) h2
  nlinarith

/-- If `x² ‖2‖ ≤ 1` then `‖x‖ ≤ 1`. -/
theorem norm_le_one_of_two_sq {x : ℚ_[p]} (h : ‖(2 : ℚ_[p])‖ * ‖x‖ ^ 2 ≤ 1) : ‖x‖ ≤ 1 := by
  apply norm_le_one_of_lt
  have h2 := norm_two_gt (p := p)
  have hp0 : (0 : ℝ) < p := by exact_mod_cast hp.out.pos
  have e : (p : ℝ) ^ (-((2 : ℕ) : ℤ)) = ((p : ℝ) ^ 2)⁻¹ := by rw [zpow_neg, zpow_natCast]
  rw [e] at h2
  by_contra hc
  have hsq : (p : ℝ) ^ 2 ≤ ‖x‖ ^ 2 := pow_le_pow_left₀ hp0.le (not_lt.mp hc) 2
  have : 1 < ‖(2 : ℚ_[p])‖ * ‖x‖ ^ 2 := by
    calc (1 : ℝ) = ((p : ℝ) ^ 2)⁻¹ * (p : ℝ) ^ 2 := (inv_mul_cancel₀ (pow_pos hp0 2).ne').symm
      _ < ‖(2 : ℚ_[p])‖ * (p : ℝ) ^ 2 := by
          exact mul_lt_mul_of_pos_right h2 (pow_pos hp0 2)
      _ ≤ ‖(2 : ℚ_[p])‖ * ‖x‖ ^ 2 := by
          apply mul_le_mul_of_nonneg_left hsq (norm_nonneg _)
  linarith

/-- **Square roots of integral Gaussian numbers are integral.** If `X, Y ∈ ℤ_p` and
`X = a² − b²`, `Y = 2ab` with `a, b ∈ ℚ_p`, then `a, b ∈ ℤ_p`. -/
theorem gsq_integral {X Y : ℤ_[p]} {a b : ℚ_[p]} (h1 : (X : ℚ_[p]) = a ^ 2 - b ^ 2)
    (h2 : (Y : ℚ_[p]) = 2 * a * b) : ‖a‖ ≤ 1 ∧ ‖b‖ ≤ 1 := by
  have hX : ‖(X : ℚ_[p])‖ ≤ 1 := X.norm_le_one
  have hY : ‖(Y : ℚ_[p])‖ ≤ 1 := Y.norm_le_one
  set N : ℚ_[p] := a ^ 2 + b ^ 2 with hN
  have eN : N ^ 2 = (X : ℚ_[p]) ^ 2 + (Y : ℚ_[p]) ^ 2 := by
    rw [h1, h2, hN]; ring
  have hN1 : ‖N‖ ≤ 1 := by
    have h3 : ‖N‖ ^ 2 ≤ 1 := by
      rw [← norm_pow, eN]
      refine (Padic.nonarchimedean _ _).trans (max_le ?_ ?_)
      · rw [norm_pow]; exact pow_le_one₀ (norm_nonneg _) hX
      · rw [norm_pow]; exact pow_le_one₀ (norm_nonneg _) hY
    nlinarith [norm_nonneg N]
  constructor
  · apply norm_le_one_of_two_sq
    have e : (2 : ℚ_[p]) * a ^ 2 = N + X := by rw [hN, h1]; ring
    have := congrArg norm e
    rw [norm_mul, norm_pow] at this
    rw [this]
    exact (Padic.nonarchimedean _ _).trans (max_le hN1 hX)
  · apply norm_le_one_of_two_sq
    have e : (2 : ℚ_[p]) * b ^ 2 = N + -X := by rw [hN, h1]; ring
    have := congrArg norm e
    rw [norm_mul, norm_pow] at this
    rw [this]
    exact (Padic.nonarchimedean _ _).trans (max_le hN1 (by rw [norm_neg]; exact hX))

/-- `GSqF` at a pair of integral elements gives a Gaussian square over `ℤ_p`. -/
theorem gsq_int_of_gsqF {d X Y : ℤ_[p]} (h : GSqF (d : ℚ_[p]) X Y) :
    ∃ a b : ℤ_[p], d * X = a ^ 2 - b ^ 2 ∧ d * Y = 2 * a * b := by
  obtain ⟨-, a, b, h1, h2⟩ := h
  have h1' : ((d * X : ℤ_[p]) : ℚ_[p]) = a ^ 2 - b ^ 2 := by push_cast; exact h1
  have h2' : ((d * Y : ℤ_[p]) : ℚ_[p]) = 2 * a * b := by push_cast; exact h2
  obtain ⟨ha, hb⟩ := gsq_integral h1' h2'
  refine ⟨⟨a, ha⟩, ⟨b, hb⟩, PadicInt.ext ?_, PadicInt.ext ?_⟩
  · simp only [PadicInt.coe_mul, PadicInt.coe_sub]; exact h1
  · simp only [PadicInt.coe_mul]; exact h2

/-! ### From `ℤ_p` to `ZMod (p^k)` -/

/-- A Gaussian square modulo `q`, in coordinates. -/
def GSqZ {q : ℕ} (d : ZMod q) (z : ZMod q × ZMod q) : Prop :=
  ∃ a b : ZMod q, d * z.1 = a ^ 2 - b ^ 2 ∧ d * z.2 = 2 * a * b

theorem map_pair {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (d : R) (z : R × R)
    (h : ∃ a b : R, d * z.1 = a ^ 2 - b ^ 2 ∧ d * z.2 = 2 * a * b) :
    ∃ a b : S, f d * f z.1 = a ^ 2 - b ^ 2 ∧ f d * f z.2 = 2 * a * b := by
  obtain ⟨a, b, h1, h2⟩ := h
  refine ⟨f a, f b, ?_, ?_⟩
  · rw [← map_mul, h1]; simp
  · rw [← map_mul, h2, show (2 : R) * a * b = a * b + a * b by ring, map_add, map_mul]; ring

/-- One form: `GSqPair` of the coerced `ℤ_p` values gives `GSqZ` of their images under any ring hom
`f : ℤ_p → ZMod q`. -/
theorem gsqZ_of_gsqPair {q : ℕ} (f : ℤ_[p] →+* ZMod q) {d : ℤ} {z : ℤ_[p] × ℤ_[p]}
    (h : GSqPair (d : ℚ_[p]) ((z.1 : ℚ_[p]), (z.2 : ℚ_[p]))) :
    GSqZ (d : ZMod q) (f z.1, f z.2) := by
  have h' : GSqF (((d : ℤ_[p]) : ℚ_[p])) (z.1 : ℚ_[p]) (z.2 : ℚ_[p]) := by
    simpa [GSqPair] using h
  obtain ⟨a, b, h1, h2⟩ := map_pair f (d : ℤ_[p]) z (gsq_int_of_gsqF h')
  refine ⟨a, b, ?_, ?_⟩
  · simpa using h1
  · simpa using h2

theorem map_g0 {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (m n u v : R) :
    (f (g0 m n u v).1, f (g0 m n u v).2) = g0 (f m) (f n) (f u) (f v) := by simp [g0]
theorem map_g8 {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (m n u v : R) :
    (f (g8 m n u v).1, f (g8 m n u v).2) = g8 (f m) (f n) (f u) (f v) := by simp [g8]
theorem map_gL {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (m n u v : R) :
    (f (gL m n u v).1, f (gL m n u v).2) = gL (f m) (f n) (f u) (f v) := by simp [gL]
theorem map_gU {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (m n u v : R) :
    (f (gU m n u v).1, f (gU m n u v).2) = gU (f m) (f n) (f u) (f v) := by simp [gU]

/-- **The necessary direction of the precision lemma.** A witness of `Passes p d m n` gives, for
every ring hom `f : ℤ_p → ZMod q` (for instance reduction modulo `p^k`), a point `(ū, v̄)` of
`ZMod q` with a unit coordinate at which each `d_j γ_j(m, n; ū, v̄)` is a Gaussian square of
`ZMod q`. -/
theorem passes_reduce {q : ℕ} (f : ℤ_[p] →+* ZMod q) {d0 d8 dL dU m n : ℤ}
    (h : Passes p d0 d8 dL dU m n) :
    ∃ u v : ZMod q, (IsUnit u ∨ IsUnit v) ∧
      GSqZ (d0 : ZMod q) (g0 (m : ZMod q) n u v) ∧ GSqZ (d8 : ZMod q) (g8 (m : ZMod q) n u v) ∧
      GSqZ (dL : ZMod q) (gL (m : ZMod q) n u v) ∧ GSqZ (dU : ZMod q) (gU (m : ZMod q) n u v) := by
  obtain ⟨u, v, huv, h0, h8, hL, hU⟩ := h
  refine ⟨f u, f v, huv.imp (fun h => h.map f) (fun h => h.map f), ?_, ?_, ?_, ?_⟩
  · have e := gsqZ_of_gsqPair f (z := g0 (m : ℤ_[p]) n u v) (by simpa [GSqPair, g0] using h0)
    rw [map_g0] at e; simpa using e
  · have e := gsqZ_of_gsqPair f (z := g8 (m : ℤ_[p]) n u v) (by simpa [GSqPair, g8] using h8)
    rw [map_g8] at e; simpa using e
  · have e := gsqZ_of_gsqPair f (z := gL (m : ℤ_[p]) n u v) (by simpa [GSqPair, gL] using hL)
    rw [map_gL] at e; simpa using e
  · have e := gsqZ_of_gsqPair f (z := gU (m : ℤ_[p]) n u v) (by simpa [GSqPair, gU] using hU)
    rw [map_gU] at e; simpa using e

end MagicSquareOfSquares.LocalLaw
