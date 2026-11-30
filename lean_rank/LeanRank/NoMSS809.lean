import LeanRank.SecondDescent809
import LeanRank.NoMSS195

/-!
# No magic square of nine distinct squares has edge ratio `809 : 409` or `609 : 200` (given step 3 and rank 0)

Written by an AI model (k9, run 17), not read by a person. The theorems here assume `hrank` (rank 0 of the
chain's curve); with it discharged by K8's `Descent809.finrank_E809` (`NoMSS809Closed.lean`) the census counts
`(809,409)` and `(609,200)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). Separate Lean
review r17m (run 17): holds, given `hrank`.

X9's route for the pair, end to end, with two hypotheses: `hrank` (rank 0 of the ℤ/2 curve
`E′ : y² = x(x² + 3729952748x + 286616173619549764)`, in the form agreed with K8 through the conductor) and
`hcls : Step3Case0` (the local step with five classes, in the one form used here; supplied by a kernel-checked
certificate in `NoMSS809Final.lean`). Standard axioms only. The structure follows K6's `NoMSS991.lean`.

* step 1, `MagicSquareOfSquares.IsMSS.fullSquares`;
* `G1.exists_coprime_squares_full_abs`: coprime `u, V`, `u/V = |t|`, five integer squares (`Five u V`);
* **the case split** (X9; NR-1 (1), (4)): `u² + V²` is a square (`F4 = 4·641²·(u² + V²)`), so `u` and `V` are not
  both odd (`not_both_odd`, modulo 16). If `u` is even (case `t = 0`), `hcls` gives the class `809` of
  `v⁴·Q₀(−iu/v)`, `Q₀ = L1·L3·L4·L5`, and `SecondDescent809.core_809` gives `u = 0`. If `V` is even (case `t = ∞`),
  the five integer squares are symmetric under `(u, V) ↦ (V, u)` (`five_swap`: `F0 ↔ F8`, the others fixed), so the
  case `t = 0` applies to `(V, u)` and gives `V = 0`: impossible. (So the mirror quartic `L1·L2·L3·L6` of case
  `t = ∞` is not needed: NR-1 (4).) Hence **`fullSquares_809_409`: `t = 0`**;
* step 10, partners: `609 + 200 = 809`, `609 − 200 = 409`, so `G1.fullSquares_partner` sends a solution `t ≠ 1` of
  `609 : 200` to the solution `(t + 1)/(t − 1)` of `809 : 409`, which is `0`: `t = −1`. Hence
  **`fullSquares_609_200`: `t = ±1`**;
* step 11 (`NoMSS195.step11`, which is not specific to `195 : 28`): `t ∈ {0, 1, −1}` gives repeated entries.

Controls: `fullSquares_809_409_at_zero`, `fullSquares_609_200_one`, `fullSquares_609_200_neg_one` (the values left
are solutions), `core_809_hyps_sat` (the hypotheses of `core_809` are satisfiable), `control_809_409`,
`control_609_200` (without distinctness both statements are false).
-/

open MagicSquareOfSquares
open MagicSquareOfSquares.E1Rank (Wc)

namespace LeanRank.NoMSS809

/-- The five integer squares of `G1.exists_coprime_squares_full` at `(u, V)` for `809 : 409`
(`809² = 654481`, `409² = 167281`, `2(809² + 409²) = 1643524 = 1282²`, `8·809·409 = 2647048`). -/
def Five (u V : ℤ) : Prop :=
  IsSquare (654481 * V ^ 2 + 167281 * u ^ 2) ∧ IsSquare (1643524 * (u ^ 2 + V ^ 2)) ∧
    IsSquare (167281 * V ^ 2 + 654481 * u ^ 2) ∧
    IsSquare (1643524 * (u ^ 2 + V ^ 2) - 2647048 * u * V) ∧
    IsSquare (1643524 * (u ^ 2 + V ^ 2) + 2647048 * u * V)

/-- **The local step (step 3, five classes) in the form used here, case `t = 0`**: at coprime `u, V ≥ 0`,
`V > 0`, with the five squares and `u` even, `809·v⁴·Q₀(−iu/v)` is a Gaussian square at `v = V`,
`Q₀ = L1·L3·L4·L5`, `v⁴·Q₀(−iu/v) = (409²v² + 809²u²)·((809v² − 409u²) + 1218·uv·i)`. -/
def Step3Case0 : Prop :=
  ∀ u V : ℤ, IsCoprime u V → 0 ≤ u → 0 < V → Five u V → 2 ∣ u →
    ∃ a b : ℤ, 809 * ((167281 * V ^ 2 + 654481 * u ^ 2) * (809 * V ^ 2 - 409 * u ^ 2)) = a ^ 2 - b ^ 2 ∧
      809 * ((167281 * V ^ 2 + 654481 * u ^ 2) * (1218 * u * V)) = 2 * a * b

theorem isSq_of_eq {x y : ℤ} (h : IsSquare x) (e : x = y) : IsSquare y := e ▸ h

/-- **`Step3Case0` from the class of `α0` alone.** In case `t = 0` it is enough that `809·α0 = 809·(809V + 409u·i)`
is a Gaussian square: `N(α8) = 409²V² + 809²u²` is a square (`F8`), and `V + iu = (p + iq)²` (`u² + V² = k²` from
`F4`, `V` odd, Euclid's parametrisation `PythagoreanTriple.coprime_classification'`), so
`809·v⁴·Q₀(−iu/v) = (w·(c + id)·(p + iq))²`. -/
theorem step3Case0_of_alpha0 (h0 : ∀ u V : ℤ, IsCoprime u V → 0 ≤ u → 0 < V → Five u V → 2 ∣ u →
    ∃ c d : ℤ, 809 * (809 * V) = c ^ 2 - d ^ 2 ∧ 809 * (409 * u) = 2 * c * d) : Step3Case0 := by
  intro u V hcop hu0 hV hF h2u
  obtain ⟨c, d, hc1, hc2⟩ := h0 u V hcop hu0 hV hF h2u
  obtain ⟨w, hw⟩ := hF.2.2.1
  obtain ⟨r, hr⟩ := hF.2.1
  have h1282 : (1282 : ℤ) ∣ r := by
    have h2 : (1282 : ℤ) ^ 2 ∣ r ^ 2 := ⟨u ^ 2 + V ^ 2, by linear_combination -hr⟩
    exact (UniqueFactorizationMonoid.pow_dvd_pow_iff_dvd two_ne_zero).mp h2
  obtain ⟨k, rfl⟩ := h1282
  have hk : V * V + u * u = k * k := by
    have h3 : (1643524 : ℤ) * (V * V + u * u) = 1643524 * (k * k) := by linear_combination hr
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
  refine ⟨w * (c * p - d * q), w * (c * q + d * p), ?_, ?_⟩
  · linear_combination w ^ 2 * (p ^ 2 - q ^ 2) * hc1 - 2 * w ^ 2 * p * q * hc2 + 809 ^ 2 * w ^ 2 * V * hp1
      - 809 * 409 * w ^ 2 * u * hp2 + 809 * (809 * V ^ 2 - 409 * u ^ 2) * hw
  · linear_combination 2 * w ^ 2 * p * q * hc1 + w ^ 2 * (p ^ 2 - q ^ 2) * hc2 + 809 * 409 * w ^ 2 * u * hp1
      + 809 ^ 2 * w ^ 2 * V * hp2 + 809 * (1218 * u * V) * hw

/-- `(u, V) ↦ (V, u)` permutes the five squares (`F0 ↔ F8`). -/
theorem five_swap {u V : ℤ} (h : Five u V) : Five V u := by
  obtain ⟨h0, h4, h8, hL, hU⟩ := h
  exact ⟨isSq_of_eq h8 (by ring), isSq_of_eq h4 (by ring), isSq_of_eq h0 (by ring),
    isSq_of_eq hL (by ring), isSq_of_eq hU (by ring)⟩

/-- `1643524·(u² + V²)` is not a square when `u` and `V` are both odd (it is `8` modulo `16`). -/
theorem not_both_odd {u V : ℤ} (hu : Odd u) (hV : Odd V) (h : IsSquare (1643524 * (u ^ 2 + V ^ 2))) :
    False := by
  obtain ⟨r, hr⟩ := h
  obtain ⟨k, rfl⟩ := hu
  obtain ⟨l, rfl⟩ := hV
  have h2 : r * r = 8 + 16 * (410881 * (k * k + k + l * l + l) + 205440) := by linear_combination -hr
  have h3 : r * r % 16 = 8 := by rw [h2, Int.add_mul_emod_self_left]; norm_num
  have h4 : (r % 16) * (r % 16) % 16 = 8 := by rw [← Int.mul_emod, h3]
  have h5 : 0 ≤ r % 16 := Int.emod_nonneg r (by norm_num)
  have h6 : r % 16 < 16 := Int.emod_lt_of_pos r (by norm_num)
  generalize r % 16 = s at h4 h5 h6
  interval_cases s <;> omega

/-- **Steps 1–9 at `809 : 409`, on the five-form system**: a rational solution `t` of
`G1.FullSquares 809 409` is `0`. -/
theorem fullSquares_809_409
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    (hcls : Step3Case0) {t : ℚ} (h : G1.FullSquares 809 409 t) : t = 0 := by
  obtain ⟨u, V, hV, hcop, habs, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full_abs h
  have hF : Five u V := ⟨isSq_of_eq h0 (by push_cast; ring), isSq_of_eq h4 (by push_cast; ring),
    isSq_of_eq h8 (by push_cast; ring), isSq_of_eq hL (by push_cast; ring),
    isSq_of_eq hU (by push_cast; ring)⟩
  have hcopZ : IsCoprime (u : ℤ) (V : ℤ) := Nat.isCoprime_iff_coprime.mpr hcop
  have hVpos : (0 : ℤ) < V := by exact_mod_cast hV
  rcases Int.even_or_odd (u : ℤ) with hu | hu
  · -- case `t = 0`: `u` even
    obtain ⟨a, b, h1, h2⟩ := hcls u V hcopZ (by positivity) hVpos hF (even_iff_two_dvd.mp hu)
    have hu0 := SecondDescent809.core_809 hrank hVpos.ne' h1 h2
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
    exact hVpos.ne' (SecondDescent809.core_809 hrank hupos.ne' h1 h2)

/-- `t = 0` is a solution at `809 : 409` (`(809² + 409²)/2 = 641²`). -/
theorem fullSquares_809_409_at_zero : G1.FullSquares 809 409 0 := by
  refine ⟨⟨⟨809, by norm_num⟩, ⟨641, by norm_num⟩, ⟨409, by norm_num⟩⟩, ⟨641, by norm_num⟩,
    ⟨641, by norm_num⟩⟩

/-- **Step 10 at `609 : 200`**: a rational solution of `G1.FullSquares 609 200` is `1` or `−1` (through the partner
`t' = (t + 1)/(t − 1)` of `809 : 409`, `G1.fullSquares_partner`). -/
theorem fullSquares_609_200
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    (hcls : Step3Case0) {t : ℚ} (h : G1.FullSquares 609 200 t) : t = 1 ∨ t = -1 := by
  by_cases ht : t = 1
  · exact Or.inl ht
  · right
    have h' := G1.fullSquares_partner (m := 609) (n := 200) (M := 809) (N := 409) (by norm_num) (by norm_num) ht h
    have h0 := fullSquares_809_409 hrank hcls h'
    have ht1 : t - 1 ≠ 0 := sub_ne_zero.mpr ht
    rcases div_eq_zero_iff.mp h0 with h1 | h1
    · linarith
    · exact absurd h1 ht1

/-- `t = 1` is a solution at `609 : 200` (`609² + 200² = 641²`, `641² ∓ 2·609·200 = 409², 809²`). -/
theorem fullSquares_609_200_one : G1.FullSquares 609 200 1 := by
  refine ⟨⟨⟨641, by norm_num⟩, ⟨641, by norm_num⟩, ⟨641, by norm_num⟩⟩, ⟨409, by norm_num⟩,
    ⟨809, by norm_num⟩⟩

/-- … and so is `t = −1`. -/
theorem fullSquares_609_200_neg_one : G1.FullSquares 609 200 (-1) := by
  refine ⟨⟨⟨641, by norm_num⟩, ⟨641, by norm_num⟩, ⟨641, by norm_num⟩⟩, ⟨809, by norm_num⟩,
    ⟨409, by norm_num⟩⟩

/-- **The hypotheses of `core_809` are satisfiable**: `(u, v, a, b) = (0, 1, 330881, 0)` (the degenerate point
`t = 0`; `330881 = 809·409`). -/
theorem core_809_hyps_sat : ∃ u v a b : ℤ, v ≠ 0 ∧
    809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (809 * v ^ 2 - 409 * u ^ 2)) = a ^ 2 - b ^ 2 ∧
    809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (1218 * u * v)) = 2 * a * b :=
  ⟨0, 1, 330881, 0, by norm_num, by norm_num, by norm_num⟩

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 809 : 409`**, given rank `0`
of `E′`. (Main library's `IsMSS`; distinctness as in `CensusClosureMSS`; the entries may have any signs.) -/
theorem no_mss_809_409
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    (hcls : Step3Case0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 409 ≠ (h + f) * 809 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := NoMSS195.prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 809) (n := 409) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inl (fullSquares_809_409 hrank hcls hfs))

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 609 : 200`**, given rank `0`
of `E′`. -/
theorem no_mss_609_200
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    (hcls : Step3Case0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 200 ≠ (h + f) * 609 := by
  intro hmn
  obtain ⟨hbd, hne, -, hbf2⟩ := NoMSS195.prelude_of (by norm_num) hd hmn
  have hfs := hs.fullSquares (m := 609) (n := 200) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (fullSquares_609_200 hrank hcls hfs))

/-- **Control**: the square `809 409 641 / (−409) 641 809 / 641 (−809) 409` (repeated entries, `t = 0`) is an
`IsMSS` with `(b + d)·409 = (h + f)·809 = 0`, so `no_mss_809_409` needs distinctness. -/
theorem control_809_409 :
    IsMSS 809 409 641 (-409) 641 809 641 (-809) 409 1232643 ∧
      ((409 : ℤ) + -409) * 409 = (-809 + 809) * 809 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_809_409_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 409 ≠ (h + f) * 809 := by
  intro H
  exact H 809 409 641 (-409) 641 809 641 (-809) 409 1232643 control_809_409.1 control_809_409.2

/-- **Control**: the square `641 809 409 / 409 641 809 / 809 (−409) 641` (repeated entries, `t = 1`) is an
`IsMSS` with `(b + d)·200 = (h + f)·609`, so `no_mss_609_200` needs distinctness. -/
theorem control_609_200 :
    IsMSS 641 809 409 409 641 809 809 (-409) 641 1232643 ∧
      ((809 : ℤ) + 409) * 200 = (-409 + 809) * 609 := by
  refine ⟨?_, by norm_num⟩
  unfold IsMSS
  constructor <;> norm_num

theorem control_609_200_not_vacuous :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d) * 200 ≠ (h + f) * 609 := by
  intro H
  exact H 641 809 409 409 641 809 809 (-409) 641 1232643 control_609_200.1 control_609_200.2

end LeanRank.NoMSS809

#print axioms LeanRank.NoMSS809.step3Case0_of_alpha0
#print axioms LeanRank.NoMSS809.five_swap
#print axioms LeanRank.NoMSS809.not_both_odd
#print axioms LeanRank.NoMSS809.fullSquares_809_409
#print axioms LeanRank.NoMSS809.fullSquares_809_409_at_zero
#print axioms LeanRank.NoMSS809.fullSquares_609_200
#print axioms LeanRank.NoMSS809.fullSquares_609_200_one
#print axioms LeanRank.NoMSS809.fullSquares_609_200_neg_one
#print axioms LeanRank.NoMSS809.core_809_hyps_sat
#print axioms LeanRank.NoMSS809.no_mss_809_409
#print axioms LeanRank.NoMSS809.no_mss_609_200
#print axioms LeanRank.NoMSS809.control_809_409_not_vacuous
#print axioms LeanRank.NoMSS809.control_609_200_not_vacuous
