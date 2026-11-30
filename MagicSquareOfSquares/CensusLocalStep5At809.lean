import MagicSquareOfSquares.CensusLocalStep5
import MagicSquareOfSquares.CensusLink

/-!
# The five-class local step at `809 : 409`, case `t = 0`: the class `809` of `α0`

Written by an AI model (k9, run 17), not read by a person. Part of the proof of `NoMSS809Closed.lean`, on which the
census counts `(809,409)` and `(609,200)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3).

`809² + 409² = 2·641²`. X9's route (`x9_plain_descent_routes/LEANABLE_ROUTES.md`; round 14's NR-1,
`nine_ratios_routes/NR_LEMMA.md`) needs, in case `t = 0` (`u` even), the class of
`v⁴·Q₀(−iu/v) = α0·N(α8)·(v + iu)`, `Q₀ = L1·L3·L4·L5`. Its only non-elementary part is the class
of `α0 = 809v + 409u·i` (`N(α8)` is the square `F8`, and `v + iu` is a square when `u` is even:
Euclid's parametrisation, in `lean_rank/LeanRank/NoMSS809.lean`). That class is fixed by the
five-class step 3 (K5's `CensusLocalStep5.lean`), which has to carry the class of `γ4 = u + iv`
because the case is read off it (`class4_two_of_even`: `u` even gives the class `2`, that of `i`).

* `e809five_ok` (`decide +kernel`): the certificate (lines modulo `8, 13, 17, 29`; found and checked
  first with K5's exact twin `sim5.py`, and build agent K9's scripts, not in the repository);
  after it the only boxes are the tuples `(809, 409, 2, 2, 1)` (that of `t = 0`) and
  `(818, 1618, 1, 2, 1)` (that of `t = ∞`), and the rule holds: for `d4 = 2`, `809·d0` is a square.
* **`class5_809_409`**: at coprime `u, v` with the five norms squares and `u` even,
  **`809·α0 = 809·(809v + 409u·i)` is a Gaussian square**.
* `class5_809_409_int`: the same with the five squares written as in `G1.exists_coprime_squares_full`
  (the form used in `lean_rank`).
* Controls: the conclusion is attained (`gsq_alpha0_zero`, `(u, v) = (0, 1)`); the parity hypothesis is
  needed (`class5_809_409_needs_even`, `norms_one_zero`: at `(1, 0)` the five norms are squares and the
  conclusion is false); nine forged certificates are refused (`decide +kernel`, below).
-/

namespace MagicSquareOfSquares.CoverDescent

/-- The entry: `(m, n, primes of 2mn(m − n)(m + n), lines)`. -/
abbrev e809five : ℕ × ℕ × List ℕ × List (ℕ × ℕ) :=
  (809, 409, [2, 3, 5, 7, 29, 409, 809], [(2, 3), (13, 1), (17, 1), (29, 1)])

/-- The rule: for `d4 = 2` (case `t = 0`), `809·d0` is a square (the class of `α0` is `809`). -/
abbrev rules809 : List Rule5 := [⟨2, (true, false, false, false, false), 809⟩]

/-- The square roots used by the final check. -/
abbrev roots809 : List ℕ := [809]

theorem e809five_ok : entryCls5 masks e809five rules809 roots809 = true := by
  decide +kernel

/-- **The class of `α0` at `809 : 409` in case `t = 0`.** At coprime `u, v` with the five norms squares
and `u` even, `809·(809v + 409u·i)` is a Gaussian square. -/
theorem class5_809_409 {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 809 409 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 809 409 u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 809 409 u v) = w ^ 2) (hU : ∃ w, nrm (PU 809 409 u v) = w ^ 2)
    (hu : 2 ∣ u) : GSqP 809 (P0 809 409 u v) := by
  obtain ⟨d0, d8, d4, dL, dU, hd0, hd8, hd4, hdL, hdU, g0, g8, g4, gL, gU, hr⟩ :=
    cls_of_entryCls5' (m := 809) (n := 409) masks_ok e809five_ok hcop (by exact_mod_cast h0)
      (by exact_mod_cast h8) h4 (by exact_mod_cast hL) (by exact_mod_cast hU)
  have h2 := class4_two_of_even hcop hd4 g4 hu
  subst h2
  obtain ⟨r, hr0⟩ := hr ⟨2, (true, false, false, false, false), 809⟩ List.mem_cons_self rfl
  have hr1 : 809 * (d0 * 1 * 1 * 1 * 1) = r ^ 2 := hr0
  have hr2 : 809 * d0 = r ^ 2 := by simpa using hr1
  have g0' : GSqP (d0 : ℤ) (P0 809 409 u v) := by exact_mod_cast g0
  have k := gsq_of_mul_sq (c := 809) (by norm_num) hd0 g0' hr2
  exact_mod_cast k

/-- **`class5_809_409` with the five squares of `G1.exists_coprime_squares_full`** at `(u, V)`
(`809² = 654481`, `409² = 167281`, `2(809² + 409²) = 1643524 = 1282²`, `8·809·409 = 2647048`). -/
theorem class5_809_409_int {u V : ℤ} (hcop : IsCoprime u V)
    (h0 : IsSquare (654481 * V ^ 2 + 167281 * u ^ 2)) (h4 : IsSquare (1643524 * (u ^ 2 + V ^ 2)))
    (h8 : IsSquare (167281 * V ^ 2 + 654481 * u ^ 2))
    (hL : IsSquare (1643524 * (u ^ 2 + V ^ 2) - 2647048 * u * V))
    (hU : IsSquare (1643524 * (u ^ 2 + V ^ 2) + 2647048 * u * V)) (hu : 2 ∣ u) :
    ∃ c d : ℤ, 809 * (809 * V) = c ^ 2 - d ^ 2 ∧ 809 * (409 * u) = 2 * c * d := by
  obtain ⟨w0, hw0⟩ := h0
  obtain ⟨w4, hw4⟩ := h4
  obtain ⟨w8, hw8⟩ := h8
  obtain ⟨wL, hwL⟩ := hL
  obtain ⟨wU, hwU⟩ := hU
  obtain ⟨s, hs⟩ : IsSquare (u ^ 2 + V ^ 2) :=
    isSquare_of_mul_sq_eq (y := 1282) (z := w4) (by norm_num) (by linear_combination hw4)
  have n0 : ∃ w, nrm (P0 809 409 u V) = w ^ 2 := ⟨w0, by simp only [nrm, P0]; linear_combination hw0⟩
  have n8 : ∃ w, nrm (P8 809 409 u V) = w ^ 2 := ⟨w8, by simp only [nrm, P8]; linear_combination hw8⟩
  have n4 : ∃ w, nrm (P4 u V) = w ^ 2 := ⟨s, by simp only [nrm, P4]; linear_combination hs⟩
  have nL : ∃ w, nrm (PL 809 409 u V) = w ^ 2 := ⟨wL, by simp only [nrm, PL]; linear_combination hwL⟩
  have nU : ∃ w, nrm (PU 809 409 u V) = w ^ 2 := ⟨wU, by simp only [nrm, PU]; linear_combination hwU⟩
  obtain ⟨c, d, hc1, hc2⟩ := class5_809_409 hcop n0 n8 n4 nL nU hu
  exact ⟨c, d, hc1, hc2⟩

/-! ### Controls -/

/-- Non-vacuity: at `(u, v) = (0, 1)` (`t = 0`) the conclusion holds, `809·809 = 809²`. -/
theorem gsq_alpha0_zero : GSqP 809 (P0 809 409 0 1) := ⟨809, 0, by norm_num [P0], by norm_num [P0]⟩

/-- The parity hypothesis is needed: at `(u, v) = (1, 0)` (`t = ∞`, `u` odd) the five norms are squares
(`409², 809², 1, 1282², 1282²`) but `809·α0 = 809·409·i` is not a Gaussian square (`2ab = 809·409` is odd). -/
theorem class5_809_409_needs_even : ¬ GSqP 809 (P0 809 409 1 0) := by
  rintro ⟨a, b, -, h2⟩
  have h3 : (330881 : ℤ) = 2 * (a * b) := by simp only [P0] at h2; linarith
  obtain ⟨k, hk⟩ : ∃ k : ℤ, k = a * b := ⟨_, rfl⟩
  rw [← hk] at h3
  omega

/-- … and the five norms are squares there. -/
theorem norms_one_zero : (∃ w, nrm (P0 809 409 1 0) = w ^ 2) ∧ (∃ w, nrm (P8 809 409 1 0) = w ^ 2) ∧
    (∃ w, nrm (P4 1 0) = w ^ 2) ∧ (∃ w, nrm (PL 809 409 1 0) = w ^ 2) ∧
    (∃ w, nrm (PU 809 409 1 0) = w ^ 2) :=
  ⟨⟨409, by norm_num [nrm, P0]⟩, ⟨809, by norm_num [nrm, P8]⟩, ⟨1, by norm_num [nrm, P4]⟩,
    ⟨1282, by norm_num [nrm, PL]⟩, ⟨1282, by norm_num [nrm, PU]⟩⟩

/-- Forged certificates are refused: a line dropped (each of the four), the class `1` claimed for `α0`,
the two cases swapped (the rule for `d4 = 1`), the class `809` claimed for `α8`, a wrong square root, the
prime `809` missing. -/
example : entryCls5 masks (809, 409, [2, 3, 5, 7, 29, 409, 809], [(13, 1), (17, 1), (29, 1)])
    rules809 roots809 = false := by decide +kernel
example : entryCls5 masks (809, 409, [2, 3, 5, 7, 29, 409, 809], [(2, 3), (17, 1), (29, 1)])
    rules809 roots809 = false := by decide +kernel
example : entryCls5 masks (809, 409, [2, 3, 5, 7, 29, 409, 809], [(2, 3), (13, 1), (29, 1)])
    rules809 roots809 = false := by decide +kernel
example : entryCls5 masks (809, 409, [2, 3, 5, 7, 29, 409, 809], [(2, 3), (13, 1), (17, 1)])
    rules809 roots809 = false := by decide +kernel
example : entryCls5 masks e809five [⟨2, (true, false, false, false, false), 1⟩] [1] = false := by
  decide +kernel
example : entryCls5 masks e809five [⟨1, (true, false, false, false, false), 809⟩] roots809 = false := by
  decide +kernel
example : entryCls5 masks e809five [⟨2, (false, true, false, false, false), 809⟩] roots809 = false := by
  decide +kernel
example : entryCls5 masks e809five rules809 [808] = false := by decide +kernel
example : entryCls5 masks (809, 409, [2, 3, 5, 7, 29, 409], [(2, 3), (13, 1), (17, 1), (29, 1)])
    rules809 roots809 = false := by decide +kernel

end MagicSquareOfSquares.CoverDescent

#print axioms MagicSquareOfSquares.CoverDescent.e809five_ok
#print axioms MagicSquareOfSquares.CoverDescent.class5_809_409
#print axioms MagicSquareOfSquares.CoverDescent.class5_809_409_int
#print axioms MagicSquareOfSquares.CoverDescent.gsq_alpha0_zero
#print axioms MagicSquareOfSquares.CoverDescent.class5_809_409_needs_even
#print axioms MagicSquareOfSquares.CoverDescent.norms_one_zero
