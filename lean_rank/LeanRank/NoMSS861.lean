import LeanRank.SecondDescent861
import LeanRank.NoMSS195
import MagicSquareOfSquares.CensusLink

/-!
# No magic square of nine distinct squares has edge ratio `861 : 620` (given rank 0)

Written by an AI model (k10, run 17), not read by a person. The theorems here assume `hrank` (rank 0 of the
chain's curve); with it discharged by K8's `Descent861.finrank_E861` (`NoMSS861Final.lean`) the census counts
`(861,620)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). Separate Lean review r17m
(run 17): holds, given `hrank`.

The direct second-descent chain of `SECOND_DESCENT_CHAIN.md` at `861 : 620`, end to end, with one hypothesis:
`hrank`, rank 0 of `E0 = E1Rank.Wc 2289517201409088004 1384466520307932706250913766056326404` (builder K8's theorem,
run 17; discharged in a separate file when it lands). Standard axioms only.

* step 1, `MagicSquareOfSquares.IsMSS.fullSquares` (`G1Bridge.lean`): a square with `(b + d)·620 = (h + f)·861`,
  `h + f ≠ 0`, `b ≠ d` gives `G1.FullSquares 861 620 t`, `t = (h + f)/(b − d)`;
* steps 2–4 (L4, run 16, `CensusCertificates.lean`, `CensusLink.lean`): `class_861_620_of_fullSquares_abs`: coprime
  `u, V`, `u/V = |t|`, with `713842·v⁴·q₊L2L3(−iu/v)` a Gaussian square (`GSqP 713842 (V23 861 620 u V)`, the
  structTable entry `mem_861_620`, four rational classes);
* step 7: `hrank`;
* steps 5, 6, 8, 9 (`SecondDescent861.core_861`): `u = 0` or `u = ±V`, so `t ∈ {0, 1, −1}`; and `t = 0` is not a
  solution (`not_fullSquares_zero`: `(861² + 620²)/2 = 1061²/2` is not a square), so **`fullSquares_861_620`:
  `t = ±1`**;
* step 11 (`NoMSS195.step11`, which is not specific to `195 : 28`): `t = ±1` gives two equal entries.

Controls: `fullSquares_861_620_one`, `fullSquares_861_620_neg_one` (both values left are solutions), `core_861_sharp`
(the conclusion `u = −v` of `core_861` cannot be dropped), `core_861_hyps_sat`, `control_861_620_not_vacuous` (without
distinctness the statement is false: the square `1061 1481 241 / 241 1061 1481 / 1481 (−241) 1061`, `t = 1`).
-/

open MagicSquareOfSquares MagicSquareOfSquares.CoverDescent

namespace LeanRank.NoMSS861

/-- **`t = 0` is not a solution at `861 : 620`**: `(861² + 620²)/2 = 1125721/2` is not a rational square
(`2·1125721 = 2251442` lies strictly between `1500²` and `1501²`). -/
theorem not_fullSquares_zero : ¬ G1.FullSquares 861 620 0 := by
  rintro ⟨⟨-, ⟨r, hr⟩, -⟩, -, -⟩
  have h2 : (2 * r) ^ 2 = ((2251442 : ℕ) : ℚ) := by
    push_cast at hr ⊢
    linear_combination -4 * hr
  exact LeanRank.CensusClosure.not_sq_between (k := 1500) (by norm_num) (by norm_num) h2

/-- **Steps 1–9 at `861 : 620`, on the five-form system**: a rational solution `t` of `G1.FullSquares 861 620`
is `1` or `−1`, given rank 0 of `E0`. -/
theorem fullSquares_861_620
    (hrank : Module.finrank ℤ
      (MagicSquareOfSquares.E1Rank.Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Point = 0)
    {t : ℚ} (h : G1.FullSquares 861 620 t) : t = 1 ∨ t = -1 := by
  obtain ⟨u, V, hV, -, habs, hsq⟩ := class_861_620_of_fullSquares_abs h
  obtain ⟨a, b, h1, h2⟩ := hsq
  simp only [V23] at h1 h2
  have hv : (V : ℤ) ≠ 0 := by exact_mod_cast hV.ne'
  have hV' : (V : ℚ) ≠ 0 := by exact_mod_cast hV.ne'
  rcases SecondDescent861.core_861 hrank hv (u := (u : ℤ)) (a := a) (b := b)
      (by linear_combination h1) (by linear_combination h2) with hu | hu | hu
  · exfalso
    have hu' : (u : ℚ) = 0 := by exact_mod_cast hu
    rw [hu', zero_div] at habs
    have ht : t = 0 := abs_eq_zero.mp habs.symm
    rw [ht] at h
    exact not_fullSquares_zero h
  · have hu' : (u : ℚ) = V := by exact_mod_cast hu
    rw [hu', div_self hV'] at habs
    exact (abs_eq zero_le_one).mp habs.symm
  · exfalso
    have : (0 : ℤ) < V := by exact_mod_cast hV
    have : (0 : ℤ) ≤ u := Int.natCast_nonneg u
    omega

/-- `t = 1` is a solution at `861 : 620` (`861² + 620² = 1061²`, `1061² ∓ 2·861·620 = 241², 1481²`). -/
theorem fullSquares_861_620_one : G1.FullSquares 861 620 1 := by
  refine ⟨⟨⟨1061, by norm_num⟩, ⟨1061, by norm_num⟩, ⟨1061, by norm_num⟩⟩, ⟨241, by norm_num⟩,
    ⟨1481, by norm_num⟩⟩

/-- … and so is `t = −1`. -/
theorem fullSquares_861_620_neg_one : G1.FullSquares 861 620 (-1) := by
  refine ⟨⟨⟨1061, by norm_num⟩, ⟨1061, by norm_num⟩, ⟨1061, by norm_num⟩⟩, ⟨1481, by norm_num⟩,
    ⟨241, by norm_num⟩⟩

/-- **The hypotheses of `core_861` are satisfiable**: `(u, v, a, b) = (1, 1, 757386362, 0)` (the degenerate point
`t = 1`; `757386362 = 713842·1061`). -/
theorem core_861_hyps_sat : ∃ u v a b : ℤ, v ≠ 0 ∧
    713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4) = a ^ 2 - b ^ 2 ∧
    713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)) = 2 * a * b :=
  ⟨1, 1, 757386362, 0, by norm_num, by norm_num, by norm_num⟩

/-- **Sharpness of `core_861`**: `(u, v, a, b) = (−1, 1, 757386362, 0)` satisfies its hypotheses, so its conclusion
without `u = −v` is false. -/
theorem core_861_sharp : ¬ ∀ u v a b : ℤ, v ≠ 0 →
    713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4) = a ^ 2 - b ^ 2 →
    713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)) = 2 * a * b → u = 0 ∨ u = v := by
  intro H
  rcases H (-1) 1 757386362 0 (by norm_num) (by norm_num) (by norm_num) with h | h <;> norm_num at h

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 861 : 620`**, given rank 0 of
`E0`. (Main library's `IsMSS`; distinctness as in `CensusClosureMSS`; the entries may have any signs.) -/
theorem no_mss_861_620
    (hrank : Module.finrank ℤ
      (MagicSquareOfSquares.E1Rank.Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 620 ≠ (h + f) * 861 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := NoMSS195.prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 861) (n := 620) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (fullSquares_861_620 hrank hfs))

/-- **Control**: the square `1061 1481 241 / 241 1061 1481 / 1481 (−241) 1061` (repeated entries, `t = 1`) is an
`IsMSS` with `(b + d)·620 = (h + f)·861`, so `no_mss_861_620` needs distinctness. -/
theorem control_861_620 :
    IsMSS 1061 1481 241 241 1061 1481 1481 (-241) 1061 3377163 ∧
      ((1481 : ℤ) + 241) * 620 = (-241 + 1481) * 861 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_861_620_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 620 ≠ (h + f) * 861 := by
  intro H
  exact H 1061 1481 241 241 1061 1481 1481 (-241) 1061 3377163 control_861_620.1 control_861_620.2

end LeanRank.NoMSS861

#print axioms LeanRank.NoMSS861.not_fullSquares_zero
#print axioms LeanRank.NoMSS861.fullSquares_861_620
#print axioms LeanRank.NoMSS861.fullSquares_861_620_one
#print axioms LeanRank.NoMSS861.fullSquares_861_620_neg_one
#print axioms LeanRank.NoMSS861.core_861_hyps_sat
#print axioms LeanRank.NoMSS861.core_861_sharp
#print axioms LeanRank.NoMSS861.no_mss_861_620
#print axioms LeanRank.NoMSS861.control_861_620
#print axioms LeanRank.NoMSS861.control_861_620_not_vacuous
