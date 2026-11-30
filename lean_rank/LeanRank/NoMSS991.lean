import LeanRank.SecondDescent991
import LeanRank.NoMSS195

/-!
# No magic square of nine distinct squares has edge ratio `991 : 263` or `627 : 364` (given step 3)

Written by an AI model (k6, run 17), not read by a person. Part of the proof of
`NoMSS991Final.lean`, on which the census counts `(991,263)` and `(627,364)` as closed since run 17 (`docs/DECISIONS.md`); separate Lean review R17M (run 17): holds (`reviews/review_r17m.md`).

X9's route for the last pair, end to end, with two hypotheses: `hrank` (rank 0 of `C991`, K1's
`RankZero991.finrank_C991`) and `hcls : Step3Case0` (the local step with five classes, in the one form used here;
supplied by a kernel-checked certificate in `NoMSS991Final.lean`). Standard axioms only.

* step 1, `MagicSquareOfSquares.IsMSS.fullSquares`;
* `G1.exists_coprime_squares_full_abs`: coprime `u, V`, `u/V = |t|`, five integer squares (`Five u V`);
* **the case split** (X9; NR-1 (1), (4)): `u² + V²` is a square (`F4 = 4·725²·(u² + V²)`), so `u` and `V` are not
  both odd (`not_both_odd`, modulo 16). If `u` is even (case `t = 0`), `hcls` gives the class `263` of
  `v⁴·Q₀(−iu/v)`, `Q₀ = L1·L2·L3·L5`, and `SecondDescent991.core_991` gives `u = 0`. If `V` is even (case `t = ∞`),
  the five integer squares are symmetric under `(u, V) ↦ (V, u)` (`five_swap`: `F0 ↔ F8`, the others fixed), so the
  case `t = 0` applies to `(V, u)` and gives `V = 0`: impossible. Hence **`fullSquares_991_263`: `t = 0`**;
* step 10, partners: `627 + 364 = 991`, `627 − 364 = 263`, so `G1.fullSquares_partner` sends a solution `t ≠ 1` of
  `627 : 364` to the solution `(t + 1)/(t − 1)` of `991 : 263`, which is `0`: `t = −1`. Hence
  **`fullSquares_627_364`: `t = ±1`**;
* step 11 (`NoMSS195.step11`, which is not specific to `195 : 28`): `t ∈ {0, 1, −1}` gives repeated entries.

Controls: `fullSquares_991_263_at_zero`, `fullSquares_627_364_one`, `fullSquares_627_364_neg_one` (the values left
are solutions), `core_991_hyps_sat` (the hypotheses of `core_991` are satisfiable), `control_991_263`,
`control_627_364` (without distinctness both statements are false).
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS991

/-- The five integer squares of `G1.exists_coprime_squares_full` at `(u, V)` for `991 : 263`
(`991² = 982081`, `263² = 69169`, `2(991² + 263²) = 2102500`, `8·991·263 = 2085064`). -/
def Five (u V : ℤ) : Prop :=
  IsSquare (982081 * V ^ 2 + 69169 * u ^ 2) ∧ IsSquare (2102500 * (u ^ 2 + V ^ 2)) ∧
    IsSquare (69169 * V ^ 2 + 982081 * u ^ 2) ∧
    IsSquare (2102500 * (u ^ 2 + V ^ 2) - 2085064 * u * V) ∧
    IsSquare (2102500 * (u ^ 2 + V ^ 2) + 2085064 * u * V)

/-- **The local step (step 3, five classes) in the form used here, case `t = 0`**: at coprime `u, V ≥ 0`,
`V > 0`, with the five squares and `u` even, `263·v⁴·Q₀(−iu/v)` is a Gaussian square at `v = V`,
`Q₀ = L1·L2·L3·L5`, `v⁴·Q₀(−iu/v) = (991²v² + 263²u²)·((263v² + 991u²) − 728·uv·i)`. -/
def Step3Case0 : Prop :=
  ∀ u V : ℤ, IsCoprime u V → 0 ≤ u → 0 < V → Five u V → 2 ∣ u →
    ∃ a b : ℤ, 263 * ((982081 * V ^ 2 + 69169 * u ^ 2) * (263 * V ^ 2 + 991 * u ^ 2)) = a ^ 2 - b ^ 2 ∧
      263 * ((982081 * V ^ 2 + 69169 * u ^ 2) * (-728 * u * V)) = 2 * a * b

theorem isSq_of_eq {x y : ℤ} (h : IsSquare x) (e : x = y) : IsSquare y := e ▸ h

/-- **`Step3Case0` from the class of `α8` alone.** In case `t = 0` it is enough that `263·α8 = 263·(263V + 991u·i)`
is a Gaussian square: then `263·conj(α8)` is one, `N(α0) = 991²V² + 263²u²` is a square (`F0`), and
`V + iu = (p + iq)²` (`u² + V² = k²` from `F4`, `V` odd, Euclid's parametrisation
`PythagoreanTriple.coprime_classification'`), so `263·v⁴·Q₀(−iu/v) = (w·(c − id)·(p + iq))²`. -/
theorem step3Case0_of_alpha8 (h8 : ∀ u V : ℤ, IsCoprime u V → 0 ≤ u → 0 < V → Five u V → 2 ∣ u →
    ∃ c d : ℤ, 263 * (263 * V) = c ^ 2 - d ^ 2 ∧ 263 * (991 * u) = 2 * c * d) : Step3Case0 := by
  intro u V hcop hu0 hV hF h2u
  obtain ⟨c, d, hc1, hc2⟩ := h8 u V hcop hu0 hV hF h2u
  obtain ⟨w, hw⟩ := hF.1
  obtain ⟨r, hr⟩ := hF.2.1
  have h1450 : (1450 : ℤ) ∣ r := by
    have h2 : (1450 : ℤ) ^ 2 ∣ r ^ 2 := ⟨u ^ 2 + V ^ 2, by linear_combination -hr⟩
    exact (UniqueFactorizationMonoid.pow_dvd_pow_iff_dvd two_ne_zero).mp h2
  obtain ⟨k, rfl⟩ := h1450
  have hk : V * V + u * u = k * k := by
    have h3 : (2102500 : ℤ) * (V * V + u * u) = 2102500 * (k * k) := by linear_combination hr
    exact mul_left_cancel₀ (by norm_num) h3
  have hpt : PythagoreanTriple V u |k| := by
    unfold PythagoreanTriple
    rw [abs_mul_abs_self]
    exact hk
  have hgcd : Int.gcd V u = 1 := Int.isCoprime_iff_gcd_eq_one.mp hcop.symm
  have hVodd : V % 2 = 1 := by
    rcases Int.emod_two_eq_zero_or_one V with h | h
    · exfalso
      have hu2 := hcop.isUnit_of_dvd' h2u (Int.dvd_of_emod_eq_zero h)
      rcases Int.isUnit_iff.mp hu2 with h' | h' <;> norm_num at h'
    · exact h
  have hkpos : 0 < |k| := by
    refine abs_pos.mpr ?_
    rintro rfl
    nlinarith [mul_self_nonneg u]
  obtain ⟨p, q, hp1, hp2, -⟩ := PythagoreanTriple.coprime_classification' hpt hgcd hVodd hkpos
  refine ⟨w * (c * p + d * q), w * (c * q - d * p), ?_, ?_⟩
  · linear_combination w ^ 2 * (p ^ 2 - q ^ 2) * hc1 + 2 * w ^ 2 * p * q * hc2 + 263 ^ 2 * w ^ 2 * V * hp1
      + 263 * 991 * w ^ 2 * u * hp2 + 263 * (263 * V ^ 2 + 991 * u ^ 2) * hw
  · linear_combination 2 * w ^ 2 * p * q * hc1 - w ^ 2 * (p ^ 2 - q ^ 2) * hc2 + 263 ^ 2 * w ^ 2 * V * hp2
      - 263 * 991 * w ^ 2 * u * hp1 + 263 * (-728 * u * V) * hw

/-- `(u, V) ↦ (V, u)` permutes the five squares (`F0 ↔ F8`). -/
theorem five_swap {u V : ℤ} (h : Five u V) : Five V u := by
  obtain ⟨h0, h4, h8, hL, hU⟩ := h
  exact ⟨isSq_of_eq h8 (by ring), isSq_of_eq h4 (by ring), isSq_of_eq h0 (by ring),
    isSq_of_eq hL (by ring), isSq_of_eq hU (by ring)⟩

/-- `2102500·(u² + V²)` is not a square when `u` and `V` are both odd (it is `8` modulo `16`). -/
theorem not_both_odd {u V : ℤ} (hu : Odd u) (hV : Odd V) (h : IsSquare (2102500 * (u ^ 2 + V ^ 2))) :
    False := by
  obtain ⟨r, hr⟩ := h
  obtain ⟨k, rfl⟩ := hu
  obtain ⟨l, rfl⟩ := hV
  have h2 : r * r = 8 + 16 * (525625 * (k * k + k + l * l + l) + 262812) := by linear_combination -hr
  have h3 : r * r % 16 = 8 := by rw [h2, Int.add_mul_emod_self_left]; norm_num
  have h4 : (r % 16) * (r % 16) % 16 = 8 := by rw [← Int.mul_emod, h3]
  have h5 : 0 ≤ r % 16 := Int.emod_nonneg r (by norm_num)
  have h6 : r % 16 < 16 := Int.emod_lt_of_pos r (by norm_num)
  generalize r % 16 = s at h4 h5 h6
  interval_cases s <;> omega

/-- **Steps 1–9 at `991 : 263`, on the five-form system**: a rational solution `t` of
`G1.FullSquares 991 263` is `0`. -/
theorem fullSquares_991_263 (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 42978642333 (-43697445792)).Point = 0)
    (hcls : Step3Case0) {t : ℚ} (h : G1.FullSquares 991 263 t) : t = 0 := by
  obtain ⟨u, V, hV, hcop, habs, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  have hF : Five u V := ⟨isSq_of_eq h0 (by push_cast; ring), isSq_of_eq h4 (by push_cast; ring),
    isSq_of_eq h8 (by push_cast; ring), isSq_of_eq hL (by push_cast; ring),
    isSq_of_eq hU (by push_cast; ring)⟩
  have hcopZ : IsCoprime (u : ℤ) (V : ℤ) := Nat.isCoprime_iff_coprime.mpr hcop
  have hVpos : (0 : ℤ) < V := by exact_mod_cast hV
  rcases Int.even_or_odd (u : ℤ) with hu | hu
  · -- case `t = 0`: `u` even
    obtain ⟨a, b, h1, h2⟩ := hcls u V hcopZ (by positivity) hVpos hF (even_iff_two_dvd.mp hu)
    have hu0 := SecondDescent991.core_991 hrank hVpos.ne' hcopZ h1 h2
    have hu0' : (u : ℚ) = 0 := by exact_mod_cast hu0
    rw [hu0', zero_div] at habs
    exact abs_eq_zero.mp habs.symm
  · -- case `t = ∞`: `V` even; the swap `(u, V) ↦ (V, u)` gives case `t = 0` for `(V, u)`
    exfalso
    have hVe : Even (V : ℤ) := by
      rcases Int.even_or_odd (V : ℤ) with h' | h'
      · exact h'
      · exact (not_both_odd hu h' hF.2.1).elim
    have hupos : (0 : ℤ) < u := by
      obtain ⟨k, hk⟩ := hu
      omega
    obtain ⟨a, b, h1, h2⟩ := hcls V u hcopZ.symm hVpos.le hupos (five_swap hF) (even_iff_two_dvd.mp hVe)
    exact hVpos.ne' (SecondDescent991.core_991 hrank hupos.ne' hcopZ.symm h1 h2)

/-- `t = 0` is a solution at `991 : 263` (`(991² + 263²)/2 = 725²`). -/
theorem fullSquares_991_263_at_zero : G1.FullSquares 991 263 0 := by
  refine ⟨⟨⟨991, by norm_num⟩, ⟨725, by norm_num⟩, ⟨263, by norm_num⟩⟩, ⟨725, by norm_num⟩,
    ⟨725, by norm_num⟩⟩

/-- **Step 10 at `627 : 364`**: a rational solution of `G1.FullSquares 627 364` is `1` or `−1` (through the partner
`t' = (t + 1)/(t − 1)` of `991 : 263`, `G1.fullSquares_partner`). -/
theorem fullSquares_627_364 (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 42978642333 (-43697445792)).Point = 0)
    (hcls : Step3Case0) {t : ℚ} (h : G1.FullSquares 627 364 t) : t = 1 ∨ t = -1 := by
  by_cases ht : t = 1
  · exact Or.inl ht
  · right
    have h' := G1.fullSquares_partner (m := 627) (n := 364) (M := 991) (N := 263) (by norm_num) (by norm_num) ht h
    have h0 := fullSquares_991_263 hrank hcls h'
    have ht1 : t - 1 ≠ 0 := sub_ne_zero.mpr ht
    rcases div_eq_zero_iff.mp h0 with h1 | h1
    · linarith
    · exact absurd h1 ht1

/-- `t = 1` is a solution at `627 : 364` (`627² + 364² = 725²`, `725² ∓ 2·627·364 = 263², 991²`). -/
theorem fullSquares_627_364_one : G1.FullSquares 627 364 1 := by
  refine ⟨⟨⟨725, by norm_num⟩, ⟨725, by norm_num⟩, ⟨725, by norm_num⟩⟩, ⟨263, by norm_num⟩,
    ⟨991, by norm_num⟩⟩

/-- … and so is `t = −1`. -/
theorem fullSquares_627_364_neg_one : G1.FullSquares 627 364 (-1) := by
  refine ⟨⟨⟨725, by norm_num⟩, ⟨725, by norm_num⟩, ⟨725, by norm_num⟩⟩, ⟨991, by norm_num⟩,
    ⟨263, by norm_num⟩⟩

/-- **The hypotheses of `core_991` are satisfiable**: `(u, v, a, b) = (0, 1, 260633, 0)` (the degenerate point
`t = 0`; `260633 = 263·991`). -/
theorem core_991_hyps_sat : ∃ u v a b : ℤ, v ≠ 0 ∧ IsCoprime u v ∧
    263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (263 * v ^ 2 + 991 * u ^ 2)) = a ^ 2 - b ^ 2 ∧
    263 * ((982081 * v ^ 2 + 69169 * u ^ 2) * (-728 * u * v)) = 2 * a * b :=
  ⟨0, 1, 260633, 0, by norm_num, isCoprime_zero_left.mpr isUnit_one, by norm_num, by norm_num⟩

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 991 : 263`.**
(Main library's `IsMSS`; distinctness as in `CensusClosureMSS`; the entries may have any signs.) -/
theorem no_mss_991_263 (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 42978642333 (-43697445792)).Point = 0)
    (hcls : Step3Case0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 263 ≠ (h + f) * 991 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := NoMSS195.prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 991) (n := 263) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inl (fullSquares_991_263 hrank hcls hfs))

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 627 : 364`.** -/
theorem no_mss_627_364 (hrank : Module.finrank ℤ (LeanRank.RankZeroGen.curve 42978642333 (-43697445792)).Point = 0)
    (hcls : Step3Case0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 364 ≠ (h + f) * 627 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := NoMSS195.prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 627) (n := 364) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (fullSquares_627_364 hrank hcls hfs))

/-- **Control**: the square `991 263 725 / (−263) 725 991 / 725 (−991) 263` (repeated entries, `t = 0`) is an
`IsMSS` with `(b + d)·263 = (h + f)·991 = 0`, so `no_mss_991_263` needs distinctness. -/
theorem control_991_263 :
    IsMSS 991 263 725 (-263) 725 991 725 (-991) 263 1576875 ∧
      ((263 : ℤ) + -263) * 263 = (-991 + 991) * 991 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_991_263_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 263 ≠ (h + f) * 991 := by
  intro H
  exact H 991 263 725 (-263) 725 991 725 (-991) 263 1576875 control_991_263.1 control_991_263.2

/-- **Control**: the square `725 991 263 / 263 725 991 / 991 (−263) 725` (repeated entries, `t = 1`) is an
`IsMSS` with `(b + d)·364 = (h + f)·627`, so `no_mss_627_364` needs distinctness. -/
theorem control_627_364 :
    IsMSS 725 991 263 263 725 991 991 (-263) 725 1576875 ∧
      ((991 : ℤ) + 263) * 364 = (-263 + 991) * 627 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_627_364_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 364 ≠ (h + f) * 627 := by
  intro H
  exact H 725 991 263 263 725 991 991 (-263) 725 1576875 control_627_364.1 control_627_364.2

end LeanRank.NoMSS991

#print axioms LeanRank.NoMSS991.step3Case0_of_alpha8
#print axioms LeanRank.NoMSS991.five_swap
#print axioms LeanRank.NoMSS991.not_both_odd
#print axioms LeanRank.NoMSS991.fullSquares_991_263
#print axioms LeanRank.NoMSS991.fullSquares_991_263_at_zero
#print axioms LeanRank.NoMSS991.fullSquares_627_364
#print axioms LeanRank.NoMSS991.fullSquares_627_364_one
#print axioms LeanRank.NoMSS991.fullSquares_627_364_neg_one
#print axioms LeanRank.NoMSS991.core_991_hyps_sat
#print axioms LeanRank.NoMSS991.no_mss_991_263
#print axioms LeanRank.NoMSS991.no_mss_627_364
#print axioms LeanRank.NoMSS991.control_991_263_not_vacuous
#print axioms LeanRank.NoMSS991.control_627_364_not_vacuous
