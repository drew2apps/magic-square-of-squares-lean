import LeanRank.NoMSS719

/-!
# `719 : 161` and `440 : 279` in the census's form `|b + d| : |h + f|`, both orientations; weak forms

Written by an AI model (k5, run 17), not read by a person. Since run 17 the census counts
`(719,161)` and `(440,279)` as closed on the `…_abs`, `…_abs_rev` theorems below, by the repository owner's
decision (`docs/DECISIONS.md`; `LEDGER.md`: tier A, counted in the census); separate Lean review R17M (run 17): holds (`reviews/review_r17m.md`).

Review R17L (run 17) found that the counted theorems state the signed ratio `(b + d)·n ≠ (h + f)·m`, while the
census means `|b + d| : |h + f|`, in either orientation. Following R17L's `R17lControls.lean` (its helper lemmas
`neg_hf`, `rot180`, `hf_hd_of_nodup` are restated here under this namespace, to be deduplicated at integration):

* `no_mss_719_161_weak`: the end-to-end content needs only `b² ≠ d²` (the solution left is `t = 0`, i.e.
  `h + f = 0`); `no_mss_440_279_weak`: needs `b² ≠ d²` and `b² ≠ f²` (the solutions left are `t = ±1`).
* `no_mss_719_161_abs`, `no_mss_719_161_abs_rev`, `no_mss_440_279_abs`, `no_mss_440_279_abs_rev`: for nine
  distinct squares, `|b + d|·n ≠ |h + f|·m` and `|h + f|·n ≠ |b + d|·m` (the square turned through 180°); the
  `_abs_weak` forms with the inequalities the proofs use.
* Controls: `need_bd_719`, `need_bd_440`, `need_bf_440` (no inequality can be dropped: explicit squares with
  repeated entries), `counted_719_of_weak`, `counted_440_of_weak` (the counted forms follow).
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS719Census

/-! ### Symmetries of the square (R17L's helpers) -/

theorem neg_hf {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS a b c d e (-f) g (-h) i T := by
  unfold IsMSS at *
  simpa only [neg_sq] using hs

theorem rot180 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS i h g f e d c b a T := by
  unfold IsMSS at *
  obtain ⟨r1, r2, r3, c1, c2, c3, dg, ad⟩ := hs
  constructor <;> linarith

theorem hf_hd_of_nodup {a b c d e f g h i : ℤ}
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    h ^ 2 ≠ f ^ 2 ∧ h ^ 2 ≠ d ^ 2 := by
  have hr : [i ^ 2, h ^ 2, g ^ 2, f ^ 2, e ^ 2, d ^ 2, c ^ 2, b ^ 2, a ^ 2].Nodup :=
    (List.reverse_perm _).nodup_iff.mpr hd
  exact CensusClosureMSS.bd_bf_of_nodup hr

/-! ### Weak forms: exactly the inequalities the proofs use -/

/-- **`719 : 161` with `b² ≠ d²` only** (signed form). -/
theorem no_mss_719_161_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : (b + d) * 161 ≠ (h + f) * 719 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 719) (n := 161) (by norm_num) (by exact_mod_cast hmn) hne hbd
  have ht := NoMSS719.fullSquares_719_161 hfs
  rw [div_eq_zero_iff] at ht
  rcases ht with ht | ht
  · exact hne (by exact_mod_cast ht)
  · exact (sub_ne_zero.mpr (by exact_mod_cast hbd : (b : ℚ) ≠ d)) ht

/-- **`440 : 279` with `b² ≠ d²` and `b² ≠ f²` only** (signed form). -/
theorem no_mss_440_279_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : (b + d) * 279 ≠ (h + f) * 440 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 440) (n := 279) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (NoMSS719.fullSquares_440_279 hfs))

/-- The counted forms follow from the weak forms. -/
theorem counted_719_of_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 161 ≠ (h + f) * 719 :=
  no_mss_719_161_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1

theorem counted_440_of_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 279 ≠ (h + f) * 440 :=
  no_mss_440_279_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- `b² ≠ d²` cannot be dropped at `719 : 161`: `control_719_161` (`b = 161`, `d = −161`). -/
theorem need_bd_719 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    (b + d) * 161 ≠ (h + f) * 719 :=
  NoMSS719.control_719_161_not_vacuous

/-- `b² ≠ f²` cannot be dropped at `440 : 279`: `control_440_279` (`t = 1`) has `b² ≠ d²`. -/
theorem need_bf_440 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 →
    (b + d) * 279 ≠ (h + f) * 440 := by
  intro H
  exact H 521 719 161 161 521 719 719 (-161) 521 814323 NoMSS719.control_440_279.1 (by norm_num)
    NoMSS719.control_440_279.2

/-- `b² ≠ d²` cannot be dropped at `440 : 279`: the square `7 1 5 / (−1) 5 (−7) / 5 7 1` (R17L's) has
`b + d = h + f = 0` and `b² ≠ f²`. -/
theorem need_bd_440 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ f ^ 2 →
    (b + d) * 279 ≠ (h + f) * 440 := by
  intro H
  refine H 7 1 5 (-1) 5 (-7) 5 7 1 75 ?_ (by norm_num) (by norm_num)
  unfold IsMSS
  constructor <;> norm_num

/-! ### The census's `|b + d| : |h + f|`, both orientations -/

theorem no_mss_719_161_abs_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : |b + d| * 161 ≠ |h + f| * 719 := by
  intro habs
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_719_161_weak hs hbd2 (by linear_combination habs - 161 * h1 + 719 * h2)
  · exact no_mss_719_161_weak (neg_hf hs) hbd2 (by linear_combination habs - 161 * h1 + 719 * h2)
  · exact no_mss_719_161_weak (neg_hf hs) hbd2 (by linear_combination -habs + 161 * h1 - 719 * h2)
  · exact no_mss_719_161_weak hs hbd2 (by linear_combination -habs + 161 * h1 - 719 * h2)

theorem no_mss_440_279_abs_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : |b + d| * 279 ≠ |h + f| * 440 := by
  intro habs
  have hbf2' : b ^ 2 ≠ (-f) ^ 2 := by rwa [neg_sq]
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_440_279_weak hs hbd2 hbf2 (by linear_combination habs - 279 * h1 + 440 * h2)
  · exact no_mss_440_279_weak (neg_hf hs) hbd2 hbf2' (by linear_combination habs - 279 * h1 + 440 * h2)
  · exact no_mss_440_279_weak (neg_hf hs) hbd2 hbf2' (by linear_combination -habs + 279 * h1 - 440 * h2)
  · exact no_mss_440_279_weak hs hbd2 hbf2 (by linear_combination -habs + 279 * h1 - 440 * h2)

/-- **The census form at `719 : 161`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 719 : 161`. -/
theorem no_mss_719_161_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 161 ≠ |h + f| * 719 :=
  no_mss_719_161_abs_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1

/-- … nor `|b + d| : |h + f| = 161 : 719` (the square turned through 180°). -/
theorem no_mss_719_161_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 161 ≠ |b + d| * 719 :=
  no_mss_719_161_abs_weak (rot180 hs) (hf_hd_of_nodup hd).1

/-- **The census form at `440 : 279`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 440 : 279`. -/
theorem no_mss_440_279_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 279 ≠ |h + f| * 440 :=
  no_mss_440_279_abs_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- … nor `|b + d| : |h + f| = 279 : 440`. -/
theorem no_mss_440_279_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 279 ≠ |b + d| * 440 :=
  no_mss_440_279_abs_weak (rot180 hs) (hf_hd_of_nodup hd).1 (hf_hd_of_nodup hd).2

end LeanRank.NoMSS719Census

#print axioms LeanRank.NoMSS719Census.neg_hf
#print axioms LeanRank.NoMSS719Census.rot180
#print axioms LeanRank.NoMSS719Census.hf_hd_of_nodup
#print axioms LeanRank.NoMSS719Census.no_mss_719_161_weak
#print axioms LeanRank.NoMSS719Census.no_mss_440_279_weak
#print axioms LeanRank.NoMSS719Census.counted_719_of_weak
#print axioms LeanRank.NoMSS719Census.counted_440_of_weak
#print axioms LeanRank.NoMSS719Census.need_bd_719
#print axioms LeanRank.NoMSS719Census.need_bf_440
#print axioms LeanRank.NoMSS719Census.need_bd_440
#print axioms LeanRank.NoMSS719Census.no_mss_719_161_abs_weak
#print axioms LeanRank.NoMSS719Census.no_mss_440_279_abs_weak
#print axioms LeanRank.NoMSS719Census.no_mss_719_161_abs
#print axioms LeanRank.NoMSS719Census.no_mss_719_161_abs_rev
#print axioms LeanRank.NoMSS719Census.no_mss_440_279_abs
#print axioms LeanRank.NoMSS719Census.no_mss_440_279_abs_rev
