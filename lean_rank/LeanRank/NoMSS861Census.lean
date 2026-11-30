import LeanRank.NoMSS861

/-!
# `861 : 620` in the census's form `|b + d| : |h + f|` (given rank 0)

Written by an AI model (k10, run 17), not read by a person. The theorems here assume `hrank` (rank 0 of the
chain's curve); with it discharged by K8's `Descent861.finrank_E861` (`NoMSS861Final.lean`) the census counts
`(861,620)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). Separate Lean review r17m
(run 17): holds, given `hrank`.

`NoMSS861.no_mss_861_620` states the signed ratio `(b + d)·620 ≠ (h + f)·861`; the census means `|b + d| : |h + f|`,
in either orientation. Here, on the model of review R17L's `R17lControls.lean` and K6's `NoMSS991Census.lean`
(run 17), with the same hypothesis `hrank` (rank 0 of `E0`, builder K8's theorem):

* `no_mss_861_620_weak`: the end-to-end content uses only `b² ≠ d²` and `b² ≠ f²` (the values left are `t = ±1`);
  `counted_861_of_weak`: the counted form follows.
* `need_bd_861`, `need_bf_861`: neither inequality can be dropped (explicit squares with repeated entries).
* `no_mss_861_620_abs`, `no_mss_861_620_abs_rev`: the census's `|b + d| : |h + f|` in both orientations, by the
  symmetries `f, h ↦ −f, −h` (`neg_hf`) and the half turn (`rot180`); `no_mss_861_620_rot90_weak`: the other pairing
  of edges `(d + h) : (f + b)` (the quarter turn, `rot90`).

`neg_hf`, `rot180`, `rot90`, `hf_hd_of_nodup` are R17L's lemmas, restated here (as K6 did) so that this file depends
only on the library.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS861Census

/-! ### Symmetries of the square (R17L's) -/

theorem neg_hf {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS a b c d e (-f) g (-h) i T := by
  unfold IsMSS at *
  simpa only [neg_sq] using hs

theorem rot180 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS i h g f e d c b a T := by
  unfold IsMSS at *
  obtain ⟨r1, r2, r3, c1, c2, c3, dg, ad⟩ := hs
  constructor <;> linarith

theorem rot90 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS g d a h e b i f c T := by
  unfold IsMSS at *
  exact hs.rotate

theorem hf_hd_of_nodup {a b c d e f g h i : ℤ}
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    h ^ 2 ≠ f ^ 2 ∧ h ^ 2 ≠ d ^ 2 := by
  have hr : [i ^ 2, h ^ 2, g ^ 2, f ^ 2, e ^ 2, d ^ 2, c ^ 2, b ^ 2, a ^ 2].Nodup :=
    (List.reverse_perm _).nodup_iff.mpr hd
  exact CensusClosureMSS.bd_bf_of_nodup hr

/-- The rank-0 hypothesis, as builder K8's theorem states it. -/
abbrev Rank0 : Prop :=
  Module.finrank ℤ
    (MagicSquareOfSquares.E1Rank.Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Point = 0

/-! ### The weak form: the inequalities the proof uses -/

/-- **`861 : 620` with only `b² ≠ d²` and `b² ≠ f²`.** -/
theorem no_mss_861_620_weak (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : (b + d) * 620 ≠ (h + f) * 861 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 861) (n := 620) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (NoMSS861.fullSquares_861_620 hrank hfs))

/-- The counted theorem at `861 : 620` follows from the weak form. -/
theorem counted_861_of_weak (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 620 ≠ (h + f) * 861 :=
  no_mss_861_620_weak hrank hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- `b² ≠ f²` cannot be dropped: the control square `1061 1481 241 / 241 1061 1481 / 1481 (−241) 1061` (`t = 1`)
has `b² ≠ d²`. -/
theorem need_bf_861 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 →
    (b + d) * 620 ≠ (h + f) * 861 := by
  intro H
  exact H 1061 1481 241 241 1061 1481 1481 (-241) 1061 3377163 NoMSS861.control_861_620.1 (by norm_num)
    NoMSS861.control_861_620.2

/-- `b² ≠ d²` cannot be dropped: R17L's square `7 1 5 / (−1) 5 (−7) / 5 7 1` (sum 75) has `b + d = h + f = 0` and
`b² ≠ f²`. -/
theorem need_bd_861 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ f ^ 2 →
    (b + d) * 620 ≠ (h + f) * 861 := by
  intro H
  refine H 7 1 5 (-1) 5 (-7) 5 7 1 75 ?_ (by norm_num) (by norm_num)
  unfold IsMSS
  constructor <;> norm_num

/-! ### The census's form `|b + d| : |h + f|`, both orientations, and the other pairing -/

theorem no_mss_861_620_abs_weak (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : |b + d| * 620 ≠ |h + f| * 861 := by
  intro habs
  have hbf2' : b ^ 2 ≠ (-f) ^ 2 := by rwa [neg_sq]
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_861_620_weak hrank hs hbd2 hbf2 (by linear_combination habs - 620 * h1 + 861 * h2)
  · exact no_mss_861_620_weak hrank (neg_hf hs) hbd2 hbf2' (by linear_combination habs - 620 * h1 + 861 * h2)
  · exact no_mss_861_620_weak hrank (neg_hf hs) hbd2 hbf2' (by linear_combination -habs + 620 * h1 - 861 * h2)
  · exact no_mss_861_620_weak hrank hs hbd2 hbf2 (by linear_combination -habs + 620 * h1 - 861 * h2)

/-- **The census form at `861 : 620`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 861 : 620`, given rank 0 of `E0`. -/
theorem no_mss_861_620_abs (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 620 ≠ |h + f| * 861 :=
  no_mss_861_620_abs_weak hrank hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- … nor `|b + d| : |h + f| = 620 : 861` (the square turned through 180°). -/
theorem no_mss_861_620_abs_rev (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 620 ≠ |b + d| * 861 :=
  no_mss_861_620_abs_weak hrank (rot180 hs) (hf_hd_of_nodup hd).1 (hf_hd_of_nodup hd).2

/-- The other pairing of edges, `(d + h) : (f + b) = 861 : 620` (the square turned through 90°). -/
theorem no_mss_861_620_rot90_weak (hrank : Rank0) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hdh : d ^ 2 ≠ h ^ 2) (hdb : d ^ 2 ≠ b ^ 2) : (d + h) * 620 ≠ (f + b) * 861 :=
  no_mss_861_620_weak hrank (rot90 hs) hdh hdb

end LeanRank.NoMSS861Census

#print axioms LeanRank.NoMSS861Census.neg_hf
#print axioms LeanRank.NoMSS861Census.rot180
#print axioms LeanRank.NoMSS861Census.rot90
#print axioms LeanRank.NoMSS861Census.hf_hd_of_nodup
#print axioms LeanRank.NoMSS861Census.no_mss_861_620_weak
#print axioms LeanRank.NoMSS861Census.counted_861_of_weak
#print axioms LeanRank.NoMSS861Census.need_bf_861
#print axioms LeanRank.NoMSS861Census.need_bd_861
#print axioms LeanRank.NoMSS861Census.no_mss_861_620_abs_weak
#print axioms LeanRank.NoMSS861Census.no_mss_861_620_abs
#print axioms LeanRank.NoMSS861Census.no_mss_861_620_abs_rev
#print axioms LeanRank.NoMSS861Census.no_mss_861_620_rot90_weak
