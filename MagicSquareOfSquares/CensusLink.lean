import MagicSquareOfSquares.CensusLocalStep

/-!
# The link `u / V = |t|` (review z39's optional strengthening)

Written by an AI model (L4), not read by a person.

`G1.exists_coprime_squares_full` clears denominators: from a rational solution `t` of the
five-form system it gives coprime `u, V` at which five integers are squares, but it does not say
how `u, V` are related to `t`. `exists_coprime_squares_full_abs` is the same statement with
`u / V = |t|` added (`t = U/V` in lowest terms, `u = |U|`); its proof is new (each of the five
squares by one `linear_combination`), the old theorem is unchanged.

* `class_861_620_of_fullSquares_abs`, `class_627_364_of_fullSquares_abs` (the quartic classes of
  `CensusCertificates.lean`) and `class_195_28_of_fullSquares_abs`, `class_440_279_…`,
  `class_223_167_…`, `class_719_161_…` (the classes of `Vb`, `CensusLocalStep.lean`), each at
  `(u, V)` with `u / V = |t|`.
-/

namespace MagicSquareOfSquares.G1

/-- **`exists_coprime_squares_full` with the link to `t`**: `u / V = |t|`. -/
theorem exists_coprime_squares_full_abs {m n : ℕ} {t : ℚ} (h : FullSquares m n t) :
    ∃ (u V : ℕ), 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧
      IsSquare ((m : ℤ) * m * V * V + n * n * (u * u)) ∧
      IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V)) ∧
      IsSquare ((n : ℤ) * n * V * V + m * m * (u * u)) ∧
      IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V) - 8 * m * n * u * V) ∧
      IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V) + 8 * m * n * u * V) := by
  obtain ⟨⟨⟨a0, h0⟩, ⟨a4, h4⟩, ⟨a8, h8⟩⟩, ⟨aL, hL⟩, ⟨aU, hU⟩⟩ := h
  obtain ⟨U, hUdef⟩ : ∃ U : ℤ, U = t.num := ⟨_, rfl⟩
  obtain ⟨V, hVdef⟩ : ∃ V : ℕ, V = t.den := ⟨_, rfl⟩
  have hVpos : 0 < V := by rw [hVdef]; exact t.den_pos
  have hcop : Nat.Coprime U.natAbs V := by rw [hUdef, hVdef]; exact t.reduced
  have hUt : (U : ℚ) = t * V := by
    rw [hUdef, hVdef]
    exact (Rat.mul_den_eq_num t).symm
  have hVq : (0 : ℚ) < V := by exact_mod_cast hVpos
  have hu0 : (0 : ℚ) ≤ (U.natAbs : ℚ) := by positivity
  refine ⟨U.natAbs, V, hVpos, hcop, ?_⟩
  obtain ⟨u, hu⟩ : ∃ u : ℕ, u = U.natAbs := ⟨_, rfl⟩
  rw [← hu] at hu0 ⊢
  rcases Int.natAbs_eq U with hs | hs
  · rw [← hu] at hs
    have hc := congrArg (Int.cast : ℤ → ℚ) hs
    push_cast at hc
    have hut : (u : ℚ) = t * V := by linear_combination hUt - hc
    have huq : (u : ℚ) * u = t * t * (V * V) := by linear_combination ((u : ℚ) + t * V) * hut
    have ht : t = (u : ℚ) / V := by
      rw [eq_div_iff hVq.ne']
      exact hut.symm
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [ht, abs_div, abs_of_nonneg hu0, abs_of_pos hVq]
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨a0 * V, ?_⟩
      push_cast
      linear_combination (V : ℚ) ^ 2 * h0 + (n : ℚ) ^ 2 * huq
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨2 * a4 * V, ?_⟩
      push_cast
      linear_combination (4 * (V : ℚ) ^ 2) * h4 + (2 * ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) * huq
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨a8 * V, ?_⟩
      push_cast
      linear_combination (V : ℚ) ^ 2 * h8 + (m : ℚ) ^ 2 * huq
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨2 * aL * V, ?_⟩
      push_cast
      linear_combination (4 * (V : ℚ) ^ 2) * hL + (2 * ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) * huq -
        8 * (m : ℚ) * n * V * hut
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨2 * aU * V, ?_⟩
      push_cast
      linear_combination (4 * (V : ℚ) ^ 2) * hU + (2 * ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) * huq +
        8 * (m : ℚ) * n * V * hut
  · rw [← hu] at hs
    have hc := congrArg (Int.cast : ℤ → ℚ) hs
    push_cast at hc
    have hut : (u : ℚ) = -(t * V) := by linear_combination hc - hUt
    have huq : (u : ℚ) * u = t * t * (V * V) := by linear_combination ((u : ℚ) - t * V) * hut
    have ht : t = -(u : ℚ) / V := by
      rw [eq_div_iff hVq.ne']
      linear_combination hut
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [ht, abs_div, abs_neg, abs_of_nonneg hu0, abs_of_pos hVq]
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨a0 * V, ?_⟩
      push_cast
      linear_combination (V : ℚ) ^ 2 * h0 + (n : ℚ) ^ 2 * huq
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨2 * a4 * V, ?_⟩
      push_cast
      linear_combination (4 * (V : ℚ) ^ 2) * h4 + (2 * ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) * huq
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨a8 * V, ?_⟩
      push_cast
      linear_combination (V : ℚ) ^ 2 * h8 + (m : ℚ) ^ 2 * huq
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨2 * aU * V, ?_⟩
      push_cast
      linear_combination (4 * (V : ℚ) ^ 2) * hU + (2 * ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) * huq -
        8 * (m : ℚ) * n * V * hut
    · rw [← Rat.isSquare_intCast_iff]
      refine ⟨2 * aL * V, ?_⟩
      push_cast
      linear_combination (4 * (V : ℚ) ^ 2) * hL + (2 * ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) * huq +
        8 * (m : ℚ) * n * V * hut

end MagicSquareOfSquares.G1

namespace MagicSquareOfSquares.CoverDescent

/-- `class_861_620_of_fullSquares` at `(u, V)` with `u / V = |t|`. -/
theorem class_861_620_of_fullSquares_abs {t : ℚ} (h : G1.FullSquares 861 620 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧ GSqP 713842 (V23 861 620 u V) := by
  obtain ⟨u, V, hV, hcop, habs, h0, _, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  obtain ⟨n0, n8, nL, nU⟩ := norms_of_full h0 h8 hL hU
  exact ⟨u, V, hV, hcop, habs, class_861_620 (Nat.isCoprime_iff_coprime.mpr hcop)
    (by exact_mod_cast n0) (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)⟩

/-- `class_627_364_of_fullSquares` at `(u, V)` with `u / V = |t|`. -/
theorem class_627_364_of_fullSquares_abs {t : ℚ} (h : G1.FullSquares 627 364 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧
      GSqP 521266 (V13 627 364 u V) ∧ GSqP 521266 (V24 627 364 u V) := by
  obtain ⟨u, V, hV, hcop, habs, h0, _, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  obtain ⟨n0, n8, nL, nU⟩ := norms_of_full h0 h8 hL hU
  exact ⟨u, V, hV, hcop, habs, class_627_364 (Nat.isCoprime_iff_coprime.mpr hcop)
    (by exact_mod_cast n0) (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)⟩

/-- `class_195_28_of_fullSquares` at `(u, V)` with `u / V = |t|`. -/
theorem class_195_28_of_fullSquares_abs {t : ℚ} (h : G1.FullSquares 195 28 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧ GSqP 1 (Vb 195 28 u V) := by
  obtain ⟨u, V, hV, hcop, habs, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  exact ⟨u, V, hV, hcop, habs, class_195_28 (Nat.isCoprime_iff_coprime.mpr hcop)
    (by exact_mod_cast n0) (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)
    (w := w) (by exact_mod_cast hw)⟩

/-- `class_440_279_of_fullSquares` at `(u, V)` with `u / V = |t|`. -/
theorem class_440_279_of_fullSquares_abs {t : ℚ} (h : G1.FullSquares 440 279 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧ GSqP 1 (Vb 440 279 u V) := by
  obtain ⟨u, V, hV, hcop, habs, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  exact ⟨u, V, hV, hcop, habs, class_440_279 (Nat.isCoprime_iff_coprime.mpr hcop)
    (by exact_mod_cast n0) (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)
    (w := w) (by exact_mod_cast hw)⟩

/-- `class_223_167_of_fullSquares` at `(u, V)` with `u / V = |t|`. -/
theorem class_223_167_of_fullSquares_abs {t : ℚ} (h : G1.FullSquares 223 167 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧
      GSqP 37241 (Vb 223 167 u V) := by
  obtain ⟨u, V, hV, hcop, habs, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  exact ⟨u, V, hV, hcop, habs, class_223_167 (Nat.isCoprime_iff_coprime.mpr hcop)
    (by exact_mod_cast n0) (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)
    (w := w) (by exact_mod_cast hw)⟩

/-- `class_719_161_of_fullSquares` at `(u, V)` with `u / V = |t|`. -/
theorem class_719_161_of_fullSquares_abs {t : ℚ} (h : G1.FullSquares 719 161 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧
      GSqP 115759 (Vb 719 161 u V) := by
  obtain ⟨u, V, hV, hcop, habs, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  exact ⟨u, V, hV, hcop, habs, class_719_161 (Nat.isCoprime_iff_coprime.mpr hcop)
    (by exact_mod_cast n0) (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)
    (w := w) (by exact_mod_cast hw)⟩

end MagicSquareOfSquares.CoverDescent

#print axioms MagicSquareOfSquares.G1.exists_coprime_squares_full_abs
#print axioms MagicSquareOfSquares.CoverDescent.class_861_620_of_fullSquares_abs
#print axioms MagicSquareOfSquares.CoverDescent.class_627_364_of_fullSquares_abs
#print axioms MagicSquareOfSquares.CoverDescent.class_195_28_of_fullSquares_abs
#print axioms MagicSquareOfSquares.CoverDescent.class_440_279_of_fullSquares_abs
#print axioms MagicSquareOfSquares.CoverDescent.class_223_167_of_fullSquares_abs
#print axioms MagicSquareOfSquares.CoverDescent.class_719_161_of_fullSquares_abs
