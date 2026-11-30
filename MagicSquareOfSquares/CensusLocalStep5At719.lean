import MagicSquareOfSquares.CensusLocalStep5
import MagicSquareOfSquares.CensusLink

/-!
# The five-class local step at `719 : 161`, and NR-1 step 4 for its two mirror quartics

Written by an AI model (k5, run 17), not read by a person. Part of the proof of
`NoMSS719.lean`, on which the census counts `(719,161)` and `(440,279)` as closed since run 17 (`docs/DECISIONS.md`).

`719² + 161² = 2·521²`. X9's route (`x9_plain_descent_routes/LEANABLE_ROUTES.md`; round 14's NR-1,
`nine_ratios_routes/NR_LEMMA.md`) splits by the tuple of a solution: case `t = 0` uses the quartic
`Q0 = q₊·L3·L5`, case `t = ∞` the mirror quartic `Q∞ = q₊·L2·L5`, both with `d = 322`
(`Q0(0) = 161·S`, `lc(Q∞) = −161·S`, `S = 542882 = 2·521²`).

* `e719five_ok` (`decide +kernel`): the certificate (lines modulo `8, 5, 13, 17, 41`) of the five-class
  step; after it the only boxes are the tuples `(719, 161, 2, 1, 2)` (that of `t = 0`) and
  `(322, 1438, 1, 1, 2)` (that of `t = ∞`), and the two rules hold:
  for `d4 = 2`, `644·d8·d4·dL·dU` is a square; for `d4 = 1`, `644·d0·d4·dL·dU` is a square
  (generator and twin: `scripts/census_local_step5/gen_cert5.py`, `sim5.py`).
* `VQ0`, `VQinf`: `v⁴·Q0(−iu/v)` and `v⁴·Q∞(−iu/v)` in integer coordinates; `two_VQ0`, `two_VQinf`:
  `2·VQ0 = conj(P8·P4·PL·PU)`, `2·VQinf = conj(P0·P4·PL·PU)` (from `v·L3 = conj α8`, `v·L2 = conj α0`,
  `v·L5 = i·conj γ4`, `2v²q₊ = −i·conj(PL·PU)`).
* **`class5_719_161`** (NR-1 step 4, both cases): at coprime `u, v` with the five norms squares,
  **`322·VQ0` or `322·VQinf` is a Gaussian square** (the first when the class of `γ4` is `i`, the
  second when it is `1`).
* `class5_719_161_of_fullSquares`: the same from a rational solution `t` of `G1.FullSquares 719 161`,
  at the coprime `(u, V)` with `u/V = |t|`.
* Controls: both conclusions are attained (`gsq_VQ0_zero`: `(u, v) = (0, 1)`; `gsq_VQinf_inf`:
  `(1, 0)`), and eight forged certificates are refused (`decide +kernel`, below).
-/

namespace MagicSquareOfSquares.CoverDescent

/-- The entry: `(m, n, primes of 2mn(m − n)(m + n), lines)`. -/
abbrev e719five : ℕ × ℕ × List ℕ × List (ℕ × ℕ) :=
  (719, 161, [2, 3, 5, 7, 11, 23, 31, 719], [(2, 3), (5, 1), (13, 1), (17, 1), (41, 1)])

/-- The rules: `d4 = 2` (case `t = 0`, `Q0 = q₊L3L5`: classes of `P8, P4, PL, PU`) and `d4 = 1`
(case `t = ∞`, `Q∞ = q₊L2L5`: classes of `P0, P4, PL, PU`), both with `C = 644 = 2·322`. -/
abbrev rules719 : List Rule5 :=
  [⟨2, (false, true, true, true, true), 644⟩, ⟨1, (true, false, true, true, true), 644⟩]

/-- The square roots used by the final check. -/
abbrev roots719 : List ℕ := [644]

theorem e719five_ok : entryCls5 masks e719five rules719 roots719 = true := by
  decide +kernel

/-- `v⁴·Q0(−iu/v)`, `Q0 = q₊·L3·L5 = 87404002 + 144813276s − 850928796s² + 1009043676s³ − 390332158s⁴`. -/
def VQ0 (u v : ℤ) : ℤ × ℤ := VQ 87404002 144813276 (-850928796) 1009043676 (-390332158) u v

/-- `v⁴·Q∞(−iu/v)`, `Q∞ = q₊·L2·L5 = 390332158 − 1009043676s + 850928796s² − 144813276s³ − 87404002s⁴`. -/
def VQinf (u v : ℤ) : ℤ × ℤ := VQ 390332158 (-1009043676) 850928796 (-144813276) (-87404002) u v

/-- The quartics, as products of the linear factors (a check of the coefficients). -/
theorem Q0_eq (s : ℤ) :
    (542882 * s ^ 2 - 2 * 491040 * s + 542882) * (161 + 719 * s) * (1 - s) =
      87404002 + 144813276 * s - 850928796 * s ^ 2 + 1009043676 * s ^ 3 - 390332158 * s ^ 4 := by
  ring

theorem Qinf_eq (s : ℤ) :
    (542882 * s ^ 2 - 2 * 491040 * s + 542882) * (719 + 161 * s) * (1 - s) =
      390332158 - 1009043676 * s + 850928796 * s ^ 2 - 144813276 * s ^ 3 - 87404002 * s ^ 4 := by
  ring

theorem two_VQ0 (u v : ℤ) :
    (2 * (VQ0 u v).1, 2 * (VQ0 u v).2) =
      cj (gm (gm (gm (P8 719 161 u v) (P4 u v)) (PL 719 161 u v)) (PU 719 161 u v)) := by
  simp only [VQ0, VQ, cj, gm, P8, P4, PL, PU, Prod.mk.injEq]
  constructor <;> ring

theorem two_VQinf (u v : ℤ) :
    (2 * (VQinf u v).1, 2 * (VQinf u v).2) =
      cj (gm (gm (gm (P0 719 161 u v) (P4 u v)) (PL 719 161 u v)) (PU 719 161 u v)) := by
  simp only [VQinf, VQ, cj, gm, P0, P4, PL, PU, Prod.mk.injEq]
  constructor <;> ring

theorem pos_of_sq_eq {c x : ℕ} {r : ℕ} (hc : 0 < c) (hx : 0 < x) (h : c * x = r ^ 2) : 0 < r := by
  rcases Nat.eq_zero_or_pos r with h0 | h0
  · subst h0
    have : 0 < c * x := Nat.mul_pos hc hx
    rw [h] at this
    norm_num at this
  · exact h0

/-- **NR-1 step 4 at `719 : 161`, both cases.** At coprime `u, v` with the five norms squares,
`322·v⁴·Q0(−iu/v)` or `322·v⁴·Q∞(−iu/v)` is a Gaussian square. -/
theorem class5_719_161 {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 719 161 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 719 161 u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 719 161 u v) = w ^ 2) (hU : ∃ w, nrm (PU 719 161 u v) = w ^ 2) :
    GSqP 322 (VQ0 u v) ∨ GSqP 322 (VQinf u v) := by
  obtain ⟨d0, d8, d4, dL, dU, hd0, hd8, hd4, hdL, hdU, g0, g8, g4, gL, gU, hr⟩ :=
    cls_of_entryCls5' (m := 719) (n := 161) masks_ok e719five_ok hcop (by exact_mod_cast h0)
      (by exact_mod_cast h8) h4 (by exact_mod_cast hL) (by exact_mod_cast hU)
  have g0' : GSqP (d0 : ℤ) (P0 719 161 u v) := by exact_mod_cast g0
  have g8' : GSqP (d8 : ℤ) (P8 719 161 u v) := by exact_mod_cast g8
  have gL' : GSqP (dL : ℤ) (PL 719 161 u v) := by exact_mod_cast gL
  have gU' : GSqP (dU : ℤ) (PU 719 161 u v) := by exact_mod_cast gU
  rcases hd4 with rfl | rfl
  · -- `d4 = 1`: case `t = ∞`
    right
    obtain ⟨r, hr0⟩ := hr ⟨1, (true, false, true, true, true), 644⟩
      (List.mem_cons_of_mem _ (List.mem_singleton.mpr rfl)) rfl
    have hr1 : 644 * (d0 * 1 * 1 * dL * dU) = r ^ 2 := hr0
    have hx : 0 < d0 * 1 * 1 * dL * dU := by positivity
    have hrpos := pos_of_sq_eq (by norm_num) hx hr1
    have hP : GSqP ((d0 : ℤ) * 1 * dL * dU)
        (cj (gm (gm (gm (P0 719 161 u v) (P4 u v)) (PL 719 161 u v)) (PU 719 161 u v))) :=
      GSqP.cj (GSqP.gm (GSqP.gm (GSqP.gm g0' g4) gL') gU')
    rw [← two_VQinf] at hP
    have h2 := GSqP.of_two_mul hP
    refine gsq_class_of_rule hrpos h2 ?_
    have := congrArg (fun x : ℕ => (x : ℤ)) hr1
    push_cast at this
    linear_combination this
  · -- `d4 = 2`: case `t = 0`
    left
    obtain ⟨r, hr0⟩ := hr ⟨2, (false, true, true, true, true), 644⟩ List.mem_cons_self rfl
    have hr1 : 644 * (1 * d8 * 2 * dL * dU) = r ^ 2 := hr0
    have hx : 0 < 1 * d8 * 2 * dL * dU := by positivity
    have hrpos := pos_of_sq_eq (by norm_num) hx hr1
    have hP : GSqP ((d8 : ℤ) * 2 * dL * dU)
        (cj (gm (gm (gm (P8 719 161 u v) (P4 u v)) (PL 719 161 u v)) (PU 719 161 u v))) :=
      GSqP.cj (GSqP.gm (GSqP.gm (GSqP.gm g8' g4) gL') gU')
    rw [← two_VQ0] at hP
    have h2 := GSqP.of_two_mul hP
    refine gsq_class_of_rule hrpos h2 ?_
    have := congrArg (fun x : ℕ => (x : ℤ)) hr1
    push_cast at this
    linear_combination this

/-- **The same from a rational solution `t`** of the five-form system at `719 : 161`, at the coprime
`(u, V)` of `G1.exists_coprime_squares_full_abs` (`u/V = |t|`). -/
theorem class5_719_161_of_fullSquares {t : ℚ} (h : G1.FullSquares 719 161 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ (u : ℚ) / V = |t| ∧
      (GSqP 322 (VQ0 u V) ∨ GSqP 322 (VQinf u V)) := by
  obtain ⟨u, V, hV, hcop, habs, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  have hsq : IsSquare ((u : ℤ) ^ 2 + (V : ℤ) ^ 2) :=
    isSquare_of_mul_sq_eq (y := 1042) (z := w) (by norm_num) (by push_cast at hw; linear_combination hw)
  obtain ⟨r, hr⟩ := hsq
  refine ⟨u, V, hV, hcop, habs, ?_⟩
  exact class5_719_161 (Nat.isCoprime_iff_coprime.mpr hcop) (by exact_mod_cast n0)
    (by exact_mod_cast n8) ⟨r, by simp only [nrm, P4]; linear_combination hr⟩
    (by exact_mod_cast nL) (by exact_mod_cast nU)

/-! ### Controls -/

/-- Non-vacuity: at `(u, v) = (0, 1)` (`t = 0`) the first alternative holds,
`322·Q0(0) = 322·161·542882 = 167762²`. -/
theorem gsq_VQ0_zero : GSqP 322 (VQ0 0 1) := ⟨167762, 0, by norm_num [VQ0, VQ], by norm_num [VQ0, VQ]⟩

/-- … and at `(1, 0)` (`t = ∞`) the second, `322·lc(Q∞) = −167762²`. -/
theorem gsq_VQinf_inf : GSqP 322 (VQinf 1 0) :=
  ⟨0, 167762, by norm_num [VQinf, VQ], by norm_num [VQinf, VQ]⟩

/-- Forged certificates are refused: a line dropped (at `41`, at `2`), the factor `2` of
`2v²q₊ = −i·conj(PL·PU)` dropped, the two cases swapped, one quartic for both cases (round 14's F2),
a wrong square root, a prime of `2mn(m − n)(m + n)` missing, the class of `P4` left out of the
products (the four-class mistake, F1). -/
example : entryCls5 masks (719, 161, [2, 3, 5, 7, 11, 23, 31, 719], [(2, 3), (5, 1), (13, 1), (17, 1)])
    rules719 roots719 = false := by decide +kernel
example : entryCls5 masks (719, 161, [2, 3, 5, 7, 11, 23, 31, 719], [(5, 1), (13, 1), (17, 1), (41, 1)])
    rules719 roots719 = false := by decide +kernel
example : entryCls5 masks e719five
    [⟨2, (false, true, true, true, true), 322⟩, ⟨1, (true, false, true, true, true), 322⟩]
    roots719 = false := by decide +kernel
example : entryCls5 masks e719five
    [⟨1, (false, true, true, true, true), 644⟩, ⟨2, (true, false, true, true, true), 644⟩]
    roots719 = false := by decide +kernel
example : entryCls5 masks e719five
    [⟨2, (false, true, true, true, true), 644⟩, ⟨1, (false, true, true, true, true), 644⟩]
    roots719 = false := by decide +kernel
example : entryCls5 masks e719five rules719 [643] = false := by decide +kernel
example : entryCls5 masks (719, 161, [2, 3, 5, 7, 11, 23, 719], [(2, 3), (5, 1), (13, 1), (17, 1), (41, 1)])
    rules719 roots719 = false := by decide +kernel
example : entryCls5 masks e719five
    [⟨2, (false, true, false, true, true), 644⟩, ⟨1, (true, false, false, true, true), 644⟩]
    roots719 = false := by decide +kernel

end MagicSquareOfSquares.CoverDescent

#print axioms MagicSquareOfSquares.CoverDescent.e719five_ok
#print axioms MagicSquareOfSquares.CoverDescent.Q0_eq
#print axioms MagicSquareOfSquares.CoverDescent.Qinf_eq
#print axioms MagicSquareOfSquares.CoverDescent.two_VQ0
#print axioms MagicSquareOfSquares.CoverDescent.two_VQinf
#print axioms MagicSquareOfSquares.CoverDescent.pos_of_sq_eq
#print axioms MagicSquareOfSquares.CoverDescent.class5_719_161
#print axioms MagicSquareOfSquares.CoverDescent.class5_719_161_of_fullSquares
#print axioms MagicSquareOfSquares.CoverDescent.gsq_VQ0_zero
#print axioms MagicSquareOfSquares.CoverDescent.gsq_VQinf_inf
