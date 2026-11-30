import MagicSquareOfSquares.CensusLocalStep5
import MagicSquareOfSquares.CensusLink

/-!
# The five-class local step at `991 : 263`, case `t = 0`: the class `263` of `α8`

Written by an AI model (k6, run 17), not read by a person. Part of the proof of
`NoMSS991Final.lean`, on which the census counts `(991,263)` and `(627,364)` as closed since run 17 (`docs/DECISIONS.md`).

`991² + 263² = 2·725²`. X9's route (`x9_plain_descent_routes/LEANABLE_ROUTES.md`; round 14's NR-1,
`nine_ratios_routes/NR_LEMMA.md`) needs, in case `t = 0` (`u` even), the class of
`v⁴·Q₀(−iu/v) = N(α0)·conj(α8)·(v + iu)`, `Q₀ = L1·L2·L3·L5`. Its only non-elementary part is the class
of `α8` (`N(α0)` is the square `F0`, and `v + iu` is a square when `u` is even: Euclid's parametrisation,
in `lean_rank/LeanRank/NoMSS991.lean`). That class is fixed by the five-class step 3 (K5's
`CensusLocalStep5.lean`), which has to carry the class of `γ4 = u + iv` because the case is read off it
(`class4_two_of_even`: `u` even gives the class `2`, that of `i`).

* `e991five_ok` (`decide +kernel`): the certificate (lines modulo `8, 5, 41`; found with K5's generator
  `scripts/census_local_step5/gen_cert5.py`; the forged variants below are refused by the kernel); after it the only
  boxes are the tuples `(991, 263, 2, 2, 1)` (that of `t = 0`) and `(526, 1982, 1, 2, 1)` (that of
  `t = ∞`), and the rule holds: for `d4 = 2`, `263·d8` is a square.
* **`class5_991_263`**: at coprime `u, v` with the five norms squares and `u` even,
  **`263·α8 = 263·(263v + 991u·i)` is a Gaussian square**.
* `class5_991_263_int`: the same with the five squares written as in `G1.exists_coprime_squares_full`
  (the form used in `lean_rank`).
* Controls: the conclusion is attained (`gsq_alpha8_zero`, `(u, v) = (0, 1)`), and six forged
  certificates are refused (`decide +kernel`, below).
-/

namespace MagicSquareOfSquares.CoverDescent

/-- The entry: `(m, n, primes of 2mn(m − n)(m + n), lines)`. -/
abbrev e991five : ℕ × ℕ × List ℕ × List (ℕ × ℕ) :=
  (991, 263, [2, 3, 7, 11, 13, 19, 263, 991], [(2, 3), (5, 1), (41, 1)])

/-- The rule: for `d4 = 2` (case `t = 0`), `263·d8` is a square (the class of `α8` is `263`). -/
abbrev rules991 : List Rule5 := [⟨2, (false, true, false, false, false), 263⟩]

/-- The square roots used by the final check. -/
abbrev roots991 : List ℕ := [263]

theorem e991five_ok : entryCls5 masks e991five rules991 roots991 = true := by
  decide +kernel

/-- **The class of `α8` at `991 : 263` in case `t = 0`.** At coprime `u, v` with the five norms squares
and `u` even, `263·(263v + 991u·i)` is a Gaussian square. -/
theorem class5_991_263 {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 991 263 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 991 263 u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 991 263 u v) = w ^ 2) (hU : ∃ w, nrm (PU 991 263 u v) = w ^ 2)
    (hu : 2 ∣ u) : GSqP 263 (P8 991 263 u v) := by
  obtain ⟨d0, d8, d4, dL, dU, hd0, hd8, hd4, hdL, hdU, g0, g8, g4, gL, gU, hr⟩ :=
    cls_of_entryCls5' (m := 991) (n := 263) masks_ok e991five_ok hcop (by exact_mod_cast h0)
      (by exact_mod_cast h8) h4 (by exact_mod_cast hL) (by exact_mod_cast hU)
  have h2 := class4_two_of_even hcop hd4 g4 hu
  subst h2
  obtain ⟨r, hr0⟩ := hr ⟨2, (false, true, false, false, false), 263⟩ List.mem_cons_self rfl
  have hr1 : 263 * (1 * d8 * 1 * 1 * 1) = r ^ 2 := hr0
  have hr2 : 263 * d8 = r ^ 2 := by simpa using hr1
  have g8' : GSqP (d8 : ℤ) (P8 991 263 u v) := by exact_mod_cast g8
  have k := gsq_of_mul_sq (c := 263) (by norm_num) hd8 g8' hr2
  exact_mod_cast k

/-- **`class5_991_263` with the five squares of `G1.exists_coprime_squares_full`** at `(u, V)`
(`991² = 982081`, `263² = 69169`, `2(991² + 263²) = 2102500 = 1450²`, `8·991·263 = 2085064`). -/
theorem class5_991_263_int {u V : ℤ} (hcop : IsCoprime u V)
    (h0 : IsSquare (982081 * V ^ 2 + 69169 * u ^ 2)) (h4 : IsSquare (2102500 * (u ^ 2 + V ^ 2)))
    (h8 : IsSquare (69169 * V ^ 2 + 982081 * u ^ 2))
    (hL : IsSquare (2102500 * (u ^ 2 + V ^ 2) - 2085064 * u * V))
    (hU : IsSquare (2102500 * (u ^ 2 + V ^ 2) + 2085064 * u * V)) (hu : 2 ∣ u) :
    ∃ c d : ℤ, 263 * (263 * V) = c ^ 2 - d ^ 2 ∧ 263 * (991 * u) = 2 * c * d := by
  obtain ⟨w0, hw0⟩ := h0
  obtain ⟨w4, hw4⟩ := h4
  obtain ⟨w8, hw8⟩ := h8
  obtain ⟨wL, hwL⟩ := hL
  obtain ⟨wU, hwU⟩ := hU
  obtain ⟨s, hs⟩ : IsSquare (u ^ 2 + V ^ 2) :=
    isSquare_of_mul_sq_eq (y := 1450) (z := w4) (by norm_num) (by linear_combination hw4)
  have n0 : ∃ w, nrm (P0 991 263 u V) = w ^ 2 := ⟨w0, by simp only [nrm, P0]; linear_combination hw0⟩
  have n8 : ∃ w, nrm (P8 991 263 u V) = w ^ 2 := ⟨w8, by simp only [nrm, P8]; linear_combination hw8⟩
  have n4 : ∃ w, nrm (P4 u V) = w ^ 2 := ⟨s, by simp only [nrm, P4]; linear_combination hs⟩
  have nL : ∃ w, nrm (PL 991 263 u V) = w ^ 2 := ⟨wL, by simp only [nrm, PL]; linear_combination hwL⟩
  have nU : ∃ w, nrm (PU 991 263 u V) = w ^ 2 := ⟨wU, by simp only [nrm, PU]; linear_combination hwU⟩
  obtain ⟨c, d, hc1, hc2⟩ := class5_991_263 hcop n0 n8 n4 nL nU hu
  exact ⟨c, d, hc1, hc2⟩

/-! ### Controls -/

/-- Non-vacuity: at `(u, v) = (0, 1)` (`t = 0`) the conclusion holds, `263·263 = 263²`. -/
theorem gsq_alpha8_zero : GSqP 263 (P8 991 263 0 1) := ⟨263, 0, by norm_num [P8], by norm_num [P8]⟩

/-- Forged certificates are refused: a line dropped (at `41`, at `5`, at `2`), the class `1` claimed for
`α8`, the two cases swapped (the rule for `d4 = 1`), a wrong square root, the prime `263` missing. -/
example : entryCls5 masks (991, 263, [2, 3, 7, 11, 13, 19, 263, 991], [(2, 3), (5, 1)])
    rules991 roots991 = false := by decide +kernel
example : entryCls5 masks (991, 263, [2, 3, 7, 11, 13, 19, 263, 991], [(2, 3), (41, 1)])
    rules991 roots991 = false := by decide +kernel
example : entryCls5 masks (991, 263, [2, 3, 7, 11, 13, 19, 263, 991], [(5, 1), (41, 1)])
    rules991 roots991 = false := by decide +kernel
example : entryCls5 masks e991five [⟨2, (false, true, false, false, false), 1⟩] [1] = false := by
  decide +kernel
example : entryCls5 masks e991five [⟨1, (false, true, false, false, false), 263⟩] roots991 = false := by
  decide +kernel
example : entryCls5 masks e991five rules991 [262] = false := by decide +kernel
example : entryCls5 masks (991, 263, [2, 3, 7, 11, 13, 19, 991], [(2, 3), (5, 1), (41, 1)])
    rules991 roots991 = false := by decide +kernel

end MagicSquareOfSquares.CoverDescent

#print axioms MagicSquareOfSquares.CoverDescent.e991five_ok
#print axioms MagicSquareOfSquares.CoverDescent.class5_991_263
#print axioms MagicSquareOfSquares.CoverDescent.class5_991_263_int
#print axioms MagicSquareOfSquares.CoverDescent.gsq_alpha8_zero
