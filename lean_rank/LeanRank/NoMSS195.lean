import LeanRank.SecondDescent195
import LeanRank.CensusClosureMSS
import MagicSquareOfSquares.CensusLink
import MagicSquareOfSquares.CensusPartners
import MagicSquareOfSquares.G1Bridge

/-!
# No magic square of nine distinct squares has edge ratio `195 : 28` or `223 : 167`

Written by an AI model (k2, run 16), not read by a person. Since run 16 the census counts `(195,28)` and
`(223,167)` as closed on `NoMSS195Final.no_mss_195_28`, `no_mss_223_167`, by the repository owner's decision
(`docs/DECISIONS.md`; `LEDGER.md`: tier A, counted in the census).

The second-descent chain of `SECOND_DESCENT_CHAIN.md` for `(195,28)`, end to end, in one Lean environment
(lean_rank, Lean v4.36.0, Mathlib v4.36.0 and M. Stoll's `EllipticCurves`), standard axioms only:

* step 1, `MagicSquareOfSquares.IsMSS.fullSquares` (`G1Bridge.lean`): a square with
  `(b + d)·28 = (h + f)·195`, `h + f ≠ 0`, `b ≠ d` gives `G1.FullSquares 195 28 t`, `t = (h + f)/(b − d)`;
* steps 2–4 (L4, `CensusLocalStep.lean`, from review z43's certificate):
  `class_195_28_of_fullSquares`: coprime `u, V`, `u/V = |t|`, with `v⁴·Q_b(−iu/v)` a Gaussian square
  (`GSqP 1 (Vb 195 28 u V)`);
* step 7 (L4, `RankZero195.lean`): `finrank_195_28`, rank `0` of `y² = x(x − 77618)(x − 49729)`; here it is the
  hypothesis `hrank` of the four main theorems, discharged in `NoMSS195Final.lean`;
* steps 5, 6, 8, 9 (`SecondDescent195.lean`): `core_195`, `u = 0` or `u = ±V`;
* step 11 (here): `t ∈ {0, 1, −1}` means `h + f = 0` or `h + f = ±(b − d)`, and with
  `b² + h² = d² + f²` (two lines of the square) these give `b² = d²` or `b² = f²`: repeated entries;
* step 10 (here, with L4's `G1.fullSquares_223_167`): `223 : 167` through its partner `195 : 28`.

`fullSquares_195_28`, `fullSquares_223_167_zero`: the statements about the five-form system itself.
Controls: `fullSquares_195_28_one`, `fullSquares_195_28_neg_one`, `fullSquares_223_167_at_zero` (the
values left are solutions), `core_195_sharp` (the conclusion `u = −v` cannot be dropped),
`control_195_28`, `control_223_167` (without distinctness both statements are false).
-/

open MagicSquareOfSquares MagicSquareOfSquares.CoverDescent

namespace LeanRank.NoMSS195

/-- **Steps 1–9 at `195 : 28`, on the five-form system**: a rational solution `t` of
`G1.FullSquares 195 28` is `0`, `1` or `−1`. -/
theorem fullSquares_195_28 (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 77618 49729).Point = 0)
    {t : ℚ} (h : G1.FullSquares 195 28 t) :
    t = 0 ∨ t = 1 ∨ t = -1 := by
  obtain ⟨u, V, hV, -, habs, hsq⟩ := class_195_28_of_fullSquares_abs h
  obtain ⟨a, b, h1, h2⟩ := hsq
  simp only [Vb] at h1 h2
  have hv : (V : ℤ) ≠ 0 := by exact_mod_cast hV.ne'
  have hV' : (V : ℚ) ≠ 0 := by exact_mod_cast hV.ne'
  rcases SecondDescent195.core_195 hrank hv (u := (u : ℤ)) (a := a)
      (b := b) (by linear_combination h1) (by linear_combination h2) with hu | hu | hu
  · left
    have hu' : (u : ℚ) = 0 := by exact_mod_cast hu
    rw [hu', zero_div] at habs
    exact abs_eq_zero.mp habs.symm
  · right
    have hu' : (u : ℚ) = V := by exact_mod_cast hu
    rw [hu', div_self hV'] at habs
    exact (abs_eq zero_le_one).mp habs.symm
  · exfalso
    have : (0 : ℤ) < V := by exact_mod_cast hV
    have : (0 : ℤ) ≤ u := Int.natCast_nonneg u
    omega

/-- `t = 1` is a solution at `195 : 28` (`195² + 28² = 197²`, `197² ∓ 2·195·28 = 167², 223²`). -/
theorem fullSquares_195_28_one : G1.FullSquares 195 28 1 := by
  refine ⟨⟨⟨197, by norm_num⟩, ⟨197, by norm_num⟩, ⟨197, by norm_num⟩⟩, ⟨167, by norm_num⟩,
    ⟨223, by norm_num⟩⟩

/-- … and so is `t = −1`. -/
theorem fullSquares_195_28_neg_one : G1.FullSquares 195 28 (-1) := by
  refine ⟨⟨⟨197, by norm_num⟩, ⟨197, by norm_num⟩, ⟨197, by norm_num⟩⟩, ⟨223, by norm_num⟩,
    ⟨167, by norm_num⟩⟩

/-- **Sharpness of `core_195`**: `(u, v, a, b) = (−1, 1, 223, 167)` satisfies its hypotheses, so its
conclusion without `u = −v` is false. -/
theorem core_195_sharp : ¬ ∀ u v a b : ℤ, v ≠ 0 → 5460 * (u ^ 2 + v ^ 2) ^ 2 = a ^ 2 - b ^ 2 →
    -(37241 * u * v * (u ^ 2 + v ^ 2)) = 2 * a * b → u = 0 ∨ u = v := by
  intro H
  rcases H (-1) 1 223 167 (by norm_num) (by norm_num) (by norm_num) with h | h <;> norm_num at h

/-- Distinct entries give `b ≠ d` and `h + f ≠ 0` from the ratio. -/
theorem prelude_of {a b c d e f g h i : ℤ} {m n : ℤ} (hn : n ≠ 0)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    (hmn : (b + d) * n = (h + f) * m) :
    b ≠ d ∧ h + f ≠ 0 ∧ b ^ 2 ≠ d ^ 2 ∧ b ^ 2 ≠ f ^ 2 := by
  obtain ⟨hbd2, hbf2⟩ := LeanRank.CensusClosureMSS.bd_bf_of_nodup hd
  refine ⟨fun h0 => hbd2 (by rw [h0]), ?_, hbd2, hbf2⟩
  intro h0
  rw [h0, zero_mul] at hmn
  have : b = -d := by
    rcases mul_eq_zero.mp hmn with h1 | h1
    · linarith
    · exact absurd h1 hn
  exact hbd2 (by rw [this, neg_sq])

/-- **Step 11**: at `t = (h + f)/(b − d) ∈ {0, 1, −1}` two entries of the square coincide. -/
theorem step11 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) (hbd : b ≠ d)
    (hne : h + f ≠ 0) (hbf2 : b ^ 2 ≠ f ^ 2)
    (ht : ((h : ℚ) + f) / (b - d) = 0 ∨ ((h : ℚ) + f) / (b - d) = 1 ∨ ((h : ℚ) + f) / (b - d) = -1) :
    False := by
  obtain ⟨r1, r2, r3, c1, c2, c3, dg, ad⟩ := hs
  have e1 : b ^ 2 + h ^ 2 = d ^ 2 + f ^ 2 := by linarith
  have hbdq : (b : ℚ) - d ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast hbd)
  rcases ht with ht | ht | ht
  · rw [div_eq_zero_iff] at ht
    rcases ht with ht | ht
    · exact hne (by exact_mod_cast ht)
    · exact hbdq ht
  · rw [div_eq_one_iff_eq hbdq] at ht
    have ht' : h + f = b - d := by exact_mod_cast ht
    have key : (b - d) * (b + d - (f - h)) = 0 := by linear_combination e1 + (f - h) * ht'
    have h3 := (mul_eq_zero.mp key).resolve_left (sub_ne_zero.mpr hbd)
    have hfb : f = b := by linarith
    exact hbf2 (by rw [hfb])
  · rw [div_eq_iff hbdq] at ht
    have ht' : h + f = d - b := by
      have : ((h + f : ℤ) : ℚ) = ((d - b : ℤ) : ℚ) := by push_cast; linear_combination ht
      exact_mod_cast this
    have key : (b - d) * (b + d + (f - h)) = 0 := by linear_combination e1 + (f - h) * ht'
    have h3 := (mul_eq_zero.mp key).resolve_left (sub_ne_zero.mpr hbd)
    have hfb : f = -b := by linarith
    exact hbf2 (by rw [hfb, neg_sq])

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 195 : 28`.**
(Main library's `IsMSS`; distinctness as in `CensusClosureMSS`; the entries may have any signs.) -/
theorem no_mss_195_28 (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 77618 49729).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 28 ≠ (h + f) * 195 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 195) (n := 28) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact step11 hs hbd hne hbf2 (fullSquares_195_28 hrank hfs)

/-- **Step 10 at `223 : 167`**: a rational solution of `G1.FullSquares 223 167` is `t = 0`
(through the partner `t' = (t + 1)/(t − 1)` of `195 : 28`, L4's `G1.fullSquares_223_167`). -/
theorem fullSquares_223_167_zero (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 77618 49729).Point = 0)
    {t : ℚ} (h : G1.FullSquares 223 167 t) : t = 0 := by
  have ht1 : t - 1 ≠ 0 := by
    intro h0
    have : t = 1 := by linarith
    subst this
    exact G1.not_fullSquares_one G1.not_isSquare_223_167 h
  have htm : t + 1 ≠ 0 := by
    intro h0
    have : t = -1 := by linarith
    subst this
    apply G1.not_isSquare_223_167
    have h0 := h.1.1
    simpa only [neg_one_sq, mul_one] using h0
  rcases fullSquares_195_28 hrank (G1.fullSquares_223_167 h) with h0 | h0 | h0
  · rcases div_eq_zero_iff.mp h0 with h0 | h0
    · exact absurd h0 htm
    · exact absurd h0 ht1
  · rw [div_eq_one_iff_eq ht1] at h0
    linarith
  · rw [div_eq_iff ht1] at h0
    linarith

/-- `t = 0` is a solution at `223 : 167` (`(223² + 167²)/2 = 197²`). -/
theorem fullSquares_223_167_at_zero : G1.FullSquares 223 167 0 := by
  refine ⟨⟨⟨223, by norm_num⟩, ⟨197, by norm_num⟩, ⟨167, by norm_num⟩⟩, ⟨197, by norm_num⟩,
    ⟨197, by norm_num⟩⟩

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 223 : 167`.** -/
theorem no_mss_223_167 (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 77618 49729).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 167 ≠ (h + f) * 223 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 223) (n := 167) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact step11 hs hbd hne hbf2 (Or.inl (fullSquares_223_167_zero hrank hfs))

/-- **Control**: the square `197 223 167 / 167 197 223 / 223 (−167) 197` (repeated entries, `t = 1`)
is an `IsMSS` with `(b + d)·28 = (h + f)·195`, so `no_mss_195_28` needs distinctness. -/
theorem control_195_28 :
    IsMSS 197 223 167 167 197 223 223 (-167) 197 116427 ∧
      ((223 : ℤ) + 167) * 28 = (-167 + 223) * 195 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_195_28_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 28 ≠ (h + f) * 195 := by
  intro H
  exact H 197 223 167 167 197 223 223 (-167) 197 116427 control_195_28.1 control_195_28.2

/-- **Control**: the square `223 167 197 / (−167) 197 223 / 197 (−223) 167` (repeated entries,
`t = 0`) is an `IsMSS` with `(b + d)·167 = (h + f)·223 = 0`. -/
theorem control_223_167 :
    IsMSS 223 167 197 (-167) 197 223 197 (-223) 167 116427 ∧
      ((167 : ℤ) + -167) * 167 = (-223 + 223) * 223 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_223_167_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 167 ≠ (h + f) * 223 := by
  intro H
  exact H 223 167 197 (-167) 197 223 197 (-223) 167 116427 control_223_167.1 control_223_167.2

end LeanRank.NoMSS195

#print axioms LeanRank.NoMSS195.fullSquares_195_28
#print axioms LeanRank.NoMSS195.fullSquares_195_28_one
#print axioms LeanRank.NoMSS195.fullSquares_195_28_neg_one
#print axioms LeanRank.NoMSS195.core_195_sharp
#print axioms LeanRank.NoMSS195.step11
#print axioms LeanRank.NoMSS195.no_mss_195_28
#print axioms LeanRank.NoMSS195.fullSquares_223_167_zero
#print axioms LeanRank.NoMSS195.fullSquares_223_167_at_zero
#print axioms LeanRank.NoMSS195.no_mss_223_167
#print axioms LeanRank.NoMSS195.control_195_28_not_vacuous
#print axioms LeanRank.NoMSS195.control_223_167_not_vacuous
