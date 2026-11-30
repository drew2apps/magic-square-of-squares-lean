import MagicSquareOfSquares.G1Full
import MagicSquareOfSquares.G1Relations

/-!
# Partner implications for four of the ratios open in release 0.7.0

Written by an AI model (L4), not read by a person.

`G1Relations.lean` has the partner map only as identities (`partner_forms`,
`partner_forms_half`). Here they become implications between solutions of the five-form system
`G1.FullSquares`: with `t' = (t + 1)/(t − 1)`, each of the five cells of the partner pair at `t'`
is a cell of `(m, n)` at `t` times a rational square (`(2/(t − 1))²` for `(m + n, m − n)`,
`(1/(t − 1))²` for `((m + n)/2, (m − n)/2)`), the cells in the order `[3, 1, 4, 0, 2]`
(`F0' ← L`, `F4' ← F4`, `F8' ← U`, `L' ← F0`, `U' ← F8`).

* `fullSquares_partner`: `FullSquares m n t → FullSquares (m + n) (m − n) t'` for `t ≠ 1`.
* `fullSquares_partner_half`: the same for the halved pair.
* `not_fullSquares_one`: `t = 1` is no solution when `m² + n²` is not a square (the cell
  `F0 = m² + n²t²` is `m² + n²` there).
* `fullSquares_223_167`, `fullSquares_719_161`, `fullSquares_991_263`: a solution for
  `223 : 167`, `719 : 161`, `991 : 263` gives one for `195 : 28`, `440 : 279`, `627 : 364`
  (`223² + 167² = 77618`, `719² + 161² = 542882`, `991² + 263² = 1051250` are not squares:
  `278 < √77618 < 279`, `736 < √542882 < 737`, `1025 < √1051250 < 1026`).
* `fullSquares_609_200`: a solution for `609 : 200` is `t = 1` or gives one for `809 : 409`
  (`609² + 200² = 641²`, so `t = 1` is not excluded this way).

These are implications only; none of the eight ratios is decided here.
-/

namespace MagicSquareOfSquares.G1

/-- A rational `x` with `x·c² = k²·y`, `c ≠ 0`, `y` a square, is a square. -/
theorem isSquare_of_mul_sq_rat {x y c k : ℚ} (hc : c ≠ 0) (h : x * c ^ 2 = k ^ 2 * y)
    (hy : IsSquare y) : IsSquare x := by
  obtain ⟨w, hw⟩ := hy
  refine ⟨k * w / c, ?_⟩
  rw [div_mul_div_comm, eq_div_iff (mul_ne_zero hc hc)]
  linear_combination h + k ^ 2 * hw

/-- **The partner pair `(m + n, m − n)`.** For `t ≠ 1`, a solution `t` of the five-form system
for `(m, n)` gives the solution `(t + 1)/(t − 1)` for `(M, N) = (m + n, m − n)`. -/
theorem fullSquares_partner {m n M N : ℕ} (hM : (M : ℚ) = m + n) (hN : (N : ℚ) = m - n) {t : ℚ}
    (ht : t ≠ 1) (h : FullSquares m n t) : FullSquares M N ((t + 1) / (t - 1)) := by
  obtain ⟨⟨h0, h4, h8⟩, hL, hU⟩ := h
  have ht1 : t - 1 ≠ 0 := sub_ne_zero.mpr ht
  obtain ⟨r, hrdef⟩ : ∃ r : ℚ, r = (t + 1) / (t - 1) := ⟨_, rfl⟩
  have hr : r * (t - 1) = t + 1 := by rw [hrdef]; exact div_mul_cancel₀ _ ht1
  rw [← hrdef]
  unfold FullSquares DiagonalSquares
  refine ⟨⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · refine isSquare_of_mul_sq_rat (k := 2) ht1 ?_ hL
    rw [hM, hN]
    linear_combination ((m : ℚ) - n) ^ 2 * (r * (t - 1) + t + 1) * hr
  · refine isSquare_of_mul_sq_rat (k := 2) ht1 ?_ h4
    rw [hM, hN]
    linear_combination ((m : ℚ) ^ 2 + (n : ℚ) ^ 2) * (r * (t - 1) + t + 1) * hr
  · refine isSquare_of_mul_sq_rat (k := 2) ht1 ?_ hU
    rw [hM, hN]
    linear_combination ((m : ℚ) + n) ^ 2 * (r * (t - 1) + t + 1) * hr
  · refine isSquare_of_mul_sq_rat (k := 2) ht1 ?_ h0
    rw [hM, hN]
    linear_combination (((m : ℚ) ^ 2 + (n : ℚ) ^ 2) * (r * (t - 1) + t + 1) -
      2 * ((m : ℚ) + n) * ((m : ℚ) - n) * (t - 1)) * hr
  · refine isSquare_of_mul_sq_rat (k := 2) ht1 ?_ h8
    rw [hM, hN]
    linear_combination (((m : ℚ) ^ 2 + (n : ℚ) ^ 2) * (r * (t - 1) + t + 1) +
      2 * ((m : ℚ) + n) * ((m : ℚ) - n) * (t - 1)) * hr

/-- **The halved partner pair `((m + n)/2, (m − n)/2)`.** For `t ≠ 1`, a solution `t` for
`(m, n)` gives the solution `(t + 1)/(t − 1)` for `(M, N)` with `2M = m + n`, `2N = m − n`. -/
theorem fullSquares_partner_half {m n M N : ℕ} (hM : 2 * (M : ℚ) = m + n)
    (hN : 2 * (N : ℚ) = m - n) {t : ℚ} (ht : t ≠ 1) (h : FullSquares m n t) :
    FullSquares M N ((t + 1) / (t - 1)) := by
  obtain ⟨⟨h0, h4, h8⟩, hL, hU⟩ := h
  have ht1 : t - 1 ≠ 0 := sub_ne_zero.mpr ht
  have hM' : (M : ℚ) = ((m : ℚ) + n) / 2 := by linarith
  have hN' : (N : ℚ) = ((m : ℚ) - n) / 2 := by linarith
  obtain ⟨r, hrdef⟩ : ∃ r : ℚ, r = (t + 1) / (t - 1) := ⟨_, rfl⟩
  have hr : r * (t - 1) = t + 1 := by rw [hrdef]; exact div_mul_cancel₀ _ ht1
  rw [← hrdef]
  unfold FullSquares DiagonalSquares
  refine ⟨⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · refine isSquare_of_mul_sq_rat (k := 1) ht1 ?_ hL
    rw [hM', hN']
    linear_combination ((m : ℚ) - n) ^ 2 / 4 * (r * (t - 1) + t + 1) * hr
  · refine isSquare_of_mul_sq_rat (k := 1) ht1 ?_ h4
    rw [hM', hN']
    linear_combination ((m : ℚ) ^ 2 + (n : ℚ) ^ 2) / 4 * (r * (t - 1) + t + 1) * hr
  · refine isSquare_of_mul_sq_rat (k := 1) ht1 ?_ hU
    rw [hM', hN']
    linear_combination ((m : ℚ) + n) ^ 2 / 4 * (r * (t - 1) + t + 1) * hr
  · refine isSquare_of_mul_sq_rat (k := 1) ht1 ?_ h0
    rw [hM', hN']
    linear_combination (((m : ℚ) ^ 2 + (n : ℚ) ^ 2) * (r * (t - 1) + t + 1) -
      2 * ((m : ℚ) + n) * ((m : ℚ) - n) * (t - 1)) / 4 * hr
  · refine isSquare_of_mul_sq_rat (k := 1) ht1 ?_ h8
    rw [hM', hN']
    linear_combination (((m : ℚ) ^ 2 + (n : ℚ) ^ 2) * (r * (t - 1) + t + 1) +
      2 * ((m : ℚ) + n) * ((m : ℚ) - n) * (t - 1)) / 4 * hr

/-- At `t = 1` the cell `F0` is `m² + n²`. -/
theorem not_fullSquares_one {m n : ℕ} (h : ¬ IsSquare ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) :
    ¬ FullSquares m n 1 := by
  intro hf
  apply h
  have h0 := hf.1.1
  simpa only [one_pow, mul_one] using h0

/-- **Square-root bracket.** If `s² < N < (s + 1)²` then `N` is not a square in `ℚ`. -/
theorem not_isSquare_natCast_of_bracket (N s : ℕ) (h1 : s * s < N) (h2 : N < (s + 1) * (s + 1)) :
    ¬ IsSquare (N : ℚ) := by
  rw [Rat.isSquare_natCast_iff]
  rintro ⟨r, rfl⟩
  rcases le_or_gt r s with h | h
  · exact absurd h1 (not_lt.mpr (Nat.mul_self_le_mul_self h))
  · exact absurd h2 (not_lt.mpr (Nat.mul_self_le_mul_self h))

theorem not_isSquare_223_167 : ¬ IsSquare (((223 : ℕ) : ℚ) ^ 2 + ((167 : ℕ) : ℚ) ^ 2) := by
  have e : ((223 : ℕ) : ℚ) ^ 2 + ((167 : ℕ) : ℚ) ^ 2 = ((77618 : ℕ) : ℚ) := by norm_num
  rw [e]
  exact not_isSquare_natCast_of_bracket 77618 278 (by norm_num) (by norm_num)

theorem not_isSquare_719_161 : ¬ IsSquare (((719 : ℕ) : ℚ) ^ 2 + ((161 : ℕ) : ℚ) ^ 2) := by
  have e : ((719 : ℕ) : ℚ) ^ 2 + ((161 : ℕ) : ℚ) ^ 2 = ((542882 : ℕ) : ℚ) := by norm_num
  rw [e]
  exact not_isSquare_natCast_of_bracket 542882 736 (by norm_num) (by norm_num)

theorem not_isSquare_991_263 : ¬ IsSquare (((991 : ℕ) : ℚ) ^ 2 + ((263 : ℕ) : ℚ) ^ 2) := by
  have e : ((991 : ℕ) : ℚ) ^ 2 + ((263 : ℕ) : ℚ) ^ 2 = ((1051250 : ℕ) : ℚ) := by norm_num
  rw [e]
  exact not_isSquare_natCast_of_bracket 1051250 1025 (by norm_num) (by norm_num)

/-- **A solution for `223 : 167` gives one for `195 : 28`.** -/
theorem fullSquares_223_167 {t : ℚ} (h : FullSquares 223 167 t) :
    FullSquares 195 28 ((t + 1) / (t - 1)) := by
  have ht : t ≠ 1 := by
    rintro rfl
    exact not_fullSquares_one not_isSquare_223_167 h
  exact fullSquares_partner_half (by norm_num) (by norm_num) ht h

/-- **A solution for `719 : 161` gives one for `440 : 279`.** -/
theorem fullSquares_719_161 {t : ℚ} (h : FullSquares 719 161 t) :
    FullSquares 440 279 ((t + 1) / (t - 1)) := by
  have ht : t ≠ 1 := by
    rintro rfl
    exact not_fullSquares_one not_isSquare_719_161 h
  exact fullSquares_partner_half (by norm_num) (by norm_num) ht h

/-- **A solution for `991 : 263` gives one for `627 : 364`.** -/
theorem fullSquares_991_263 {t : ℚ} (h : FullSquares 991 263 t) :
    FullSquares 627 364 ((t + 1) / (t - 1)) := by
  have ht : t ≠ 1 := by
    rintro rfl
    exact not_fullSquares_one not_isSquare_991_263 h
  exact fullSquares_partner_half (by norm_num) (by norm_num) ht h

/-- **A solution for `609 : 200` is `t = 1` or gives one for `809 : 409`.** -/
theorem fullSquares_609_200 {t : ℚ} (h : FullSquares 609 200 t) :
    t = 1 ∨ FullSquares 809 409 ((t + 1) / (t - 1)) := by
  by_cases ht : t = 1
  · exact Or.inl ht
  · exact Or.inr (fullSquares_partner (by norm_num) (by norm_num) ht h)

end MagicSquareOfSquares.G1

#print axioms MagicSquareOfSquares.G1.isSquare_of_mul_sq_rat
#print axioms MagicSquareOfSquares.G1.fullSquares_partner
#print axioms MagicSquareOfSquares.G1.fullSquares_partner_half
#print axioms MagicSquareOfSquares.G1.not_fullSquares_one
#print axioms MagicSquareOfSquares.G1.not_isSquare_natCast_of_bracket
#print axioms MagicSquareOfSquares.G1.not_isSquare_223_167
#print axioms MagicSquareOfSquares.G1.not_isSquare_719_161
#print axioms MagicSquareOfSquares.G1.not_isSquare_991_263
#print axioms MagicSquareOfSquares.G1.fullSquares_223_167
#print axioms MagicSquareOfSquares.G1.fullSquares_719_161
#print axioms MagicSquareOfSquares.G1.fullSquares_991_263
#print axioms MagicSquareOfSquares.G1.fullSquares_609_200
