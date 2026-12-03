import LeanRank.SecondDescent719
import LeanRank.NoMSS195
import MagicSquareOfSquares.CensusPartners

/-!
# No magic square of nine distinct squares has edge ratio `719 : 161` or `440 : 279`

Written by an AI model (k5, run 17), not read by a person. Since run 17 the census counts
`(719,161)` and `(440,279)` as closed on `no_mss_719_161`, `no_mss_440_279` below, in their census form
(`NoMSS719Census.lean`), by the repository owner's decision (`docs/DECISIONS.md`; `LEDGER.md`: tier A, counted in the census);
separate Lean review R17M (run 17): holds (`reviews/review_r17m.md`).

X9's route for the pair `(440,279)/(719,161)` (`x9_plain_descent_routes/LEANABLE_ROUTES.md`), with round 14's
case split NR-1 (`nine_ratios_routes/NR_LEMMA.md`), end to end in one Lean environment (lean_rank, Lean
v4.36.0, Mathlib v4.36.0 and M. Stoll's `EllipticCurves`), standard axioms only, no hypothesis:

* step 1, `MagicSquareOfSquares.IsMSS.fullSquares` (`G1Bridge.lean`): a square with `(b + d)·n = (h + f)·m`,
  `h + f ≠ 0`, `b ≠ d` gives `G1.FullSquares m n t`, `t = (h + f)/(b − d)`;
* steps 2–4 (`CensusLocalStep5.lean`, `CensusLocalStep5At719.lean`, k5): the five-class local step at
  `719 : 161` by a kernel-checked certificate, and NR-1 step 4: at the coprime `(u, V)` with `u/V = |t|`,
  `322·V⁴·Q0(−iu/V)` or `322·V⁴·Q∞(−iu/V)` is a Gaussian square (`class5_719_161_of_fullSquares`);
* step 7 (K1, `RankZero719.lean`): `Einv719(ℚ)`, `Einf719(ℚ)` finite (a 2-isogeny descent on `W719`);
* steps 5, 6, 8, 9 (`SecondDescent719.lean`): `zero_of_VQ0`, `zero_of_VQinf`: `u = 0`;
* so a rational solution at `719 : 161` is `t = 0` (`fullSquares_719_161`);
* step 10 (L4's `G1.fullSquares_partner`, `t ≠ 1`): a solution `t ≠ 1` at `440 : 279` gives the solution
  `(t + 1)/(t − 1)` at `719 : 161`, which is `0`, so `t = −1` (`fullSquares_440_279`);
* step 11 (K2's `NoMSS195.step11`, `prelude_of`): `t ∈ {0, 1, −1}` means two entries of the square coincide.

Controls: `fullSquares_719_161_at_zero`, `fullSquares_440_279_one`, `fullSquares_440_279_neg_one` (the values
left are solutions), `control_719_161`, `control_440_279` (squares with repeated entries and these ratios:
distinctness cannot be dropped), and `SecondDescent719.zero_of_VQinf_sharp`.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS719

/-- **A rational solution `t` of the five-form system at `719 : 161` is `0`.** -/
theorem fullSquares_719_161 {t : ℚ} (h : G1.FullSquares 719 161 t) : t = 0 := by
  obtain ⟨u, V, hV, -, habs, hcase⟩ := CoverDescent.class5_719_161_of_fullSquares h
  have hv : (V : ℤ) ≠ 0 := by exact_mod_cast hV.ne'
  have hu : (u : ℤ) = 0 := by
    rcases hcase with h0 | h0
    · exact SecondDescent719.zero_of_VQ0 hv h0
    · exact SecondDescent719.zero_of_VQinf hv h0
  have hu' : (u : ℚ) = 0 := by exact_mod_cast hu
  rw [hu', zero_div] at habs
  exact abs_eq_zero.mp habs.symm

/-- **A rational solution `t` of the five-form system at `440 : 279` is `1` or `−1`.** -/
theorem fullSquares_440_279 {t : ℚ} (h : G1.FullSquares 440 279 t) : t = 1 ∨ t = -1 := by
  by_cases ht : t = 1
  · exact Or.inl ht
  · right
    have h' := fullSquares_719_161 (G1.fullSquares_partner (m := 440) (n := 279) (M := 719) (N := 161)
      (by norm_num) (by norm_num) ht h)
    have ht1 : t - 1 ≠ 0 := sub_ne_zero.mpr ht
    rcases div_eq_zero_iff.mp h' with h0 | h0
    · linarith
    · exact absurd h0 ht1

/-- `t = 0` is a solution at `719 : 161` (`719² + 161² = 2·521²`). -/
theorem fullSquares_719_161_at_zero : G1.FullSquares 719 161 0 := by
  refine ⟨⟨⟨719, by norm_num⟩, ⟨521, by norm_num⟩, ⟨161, by norm_num⟩⟩, ⟨521, by norm_num⟩,
    ⟨521, by norm_num⟩⟩

/-- `t = 1` is a solution at `440 : 279` (`440² + 279² = 521²`, `521² ∓ 2·440·279 = 161², 719²`). -/
theorem fullSquares_440_279_one : G1.FullSquares 440 279 1 := by
  refine ⟨⟨⟨521, by norm_num⟩, ⟨521, by norm_num⟩, ⟨521, by norm_num⟩⟩, ⟨161, by norm_num⟩,
    ⟨719, by norm_num⟩⟩

/-- … and so is `t = −1`. -/
theorem fullSquares_440_279_neg_one : G1.FullSquares 440 279 (-1) := by
  refine ⟨⟨⟨521, by norm_num⟩, ⟨521, by norm_num⟩, ⟨521, by norm_num⟩⟩, ⟨719, by norm_num⟩,
    ⟨161, by norm_num⟩⟩

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 719 : 161`.**
(Main library's `IsMSS`; distinctness as in `NoMSS195`; the entries may have any signs.) -/
theorem no_mss_719_161 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 161 ≠ (h + f) * 719 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := NoMSS195.prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 719) (n := 161) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inl (fullSquares_719_161 hfs))

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 440 : 279`.** -/
theorem no_mss_440_279 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 279 ≠ (h + f) * 440 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := NoMSS195.prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 440) (n := 279) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (fullSquares_440_279 hfs))

/-- **Control**: the square `719 161 521 / (−161) 521 719 / 521 (−719) 161` (repeated entries, `t = 0`) is an
`IsMSS` with `(b + d)·161 = (h + f)·719 = 0`, so `no_mss_719_161` needs distinctness. -/
theorem control_719_161 :
    IsMSS 719 161 521 (-161) 521 719 521 (-719) 161 814323 ∧
      ((161 : ℤ) + -161) * 161 = (-719 + 719) * 719 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_719_161_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 161 ≠ (h + f) * 719 := by
  intro H
  exact H 719 161 521 (-161) 521 719 521 (-719) 161 814323 control_719_161.1 control_719_161.2

/-- **Control**: the square `521 719 161 / 161 521 719 / 719 (−161) 521` (repeated entries, `t = 1`) is an
`IsMSS` with `(b + d)·279 = (h + f)·440`. -/
theorem control_440_279 :
    IsMSS 521 719 161 161 521 719 719 (-161) 521 814323 ∧
      ((719 : ℤ) + 161) * 279 = (-161 + 719) * 440 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_440_279_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 279 ≠ (h + f) * 440 := by
  intro H
  exact H 521 719 161 161 521 719 719 (-161) 521 814323 control_440_279.1 control_440_279.2

end LeanRank.NoMSS719

#print axioms LeanRank.NoMSS719.fullSquares_719_161
#print axioms LeanRank.NoMSS719.fullSquares_440_279
#print axioms LeanRank.NoMSS719.fullSquares_719_161_at_zero
#print axioms LeanRank.NoMSS719.fullSquares_440_279_one
#print axioms LeanRank.NoMSS719.fullSquares_440_279_neg_one
#print axioms LeanRank.NoMSS719.no_mss_719_161
#print axioms LeanRank.NoMSS719.no_mss_440_279
#print axioms LeanRank.NoMSS719.control_719_161_not_vacuous
#print axioms LeanRank.NoMSS719.control_440_279_not_vacuous
