import LeanRank.NoMSS809
import MagicSquareOfSquares.CensusLocalStep5At809

/-!
# `809 : 409` and `609 : 200`, given only rank `0` of `E′`; the census's form `|b + d| : |h + f|`

Written by an AI model (k9, run 17), not read by a person. The theorems here assume `hrank` (rank 0 of the
chain's curve); with it discharged by K8's `Descent809.finrank_E809` (`NoMSS809Closed.lean`) the census counts
`(809,409)` and `(609,200)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). Separate Lean
review r17m (run 17): holds, given `hrank`.

The theorems of `NoMSS809.lean` with the local step discharged: `hcls : Step3Case0` (the five-class local step,
case `t = 0`) is `step3Case0_809`: K5's generic five-class checker (`CensusLocalStep5.lean`) with the certificate
`e809five_ok` (`CensusLocalStep5At809.lean`) gives the class `809` of `α0` when `u` is even, and
`NoMSS809.step3Case0_of_alpha0` turns it into the class `809` of `v⁴·Q₀(−iu/v)`. **The one hypothesis left is
`hrank`**: rank `0` of `E′ : y² = x(x² + 3729952748x + 286616173619549764)` (the ℤ/2 curve of X9's table, minimal
model `[0, −1, 0, −4350899660484700737, 3487581724270396365227526273]`), in the form agreed with K8 (a full
2-descent over `ℚ × ℚ(√2)`, to come). One Lean environment (lean_rank, Lean v4.36.0), standard axioms only.

Then the census's form, on the model of K6's `NoMSS991Census.lean` (itself on review R17L's model): the weak forms
(`b² ≠ d²`, and `b² ≠ f²` at `609 : 200`, are the only inequalities used), `|b + d| : |h + f|` in both
orientations (`neg_hf`, `rot180`), and the other pairing of edges (`rot90`). `neg_hf`, `rot180`, `rot90`,
`hf_hd_of_nodup` are R17L's lemmas as K6 restated them, restated here so that this file depends only on the
library.
-/

open MagicSquareOfSquares
open MagicSquareOfSquares.E1Rank (Wc)

namespace LeanRank.NoMSS809Final

/-- **The local step, case `t = 0`, at `809 : 409`** (kernel-checked certificate). -/
theorem step3Case0_809 : NoMSS809.Step3Case0 :=
  NoMSS809.step3Case0_of_alpha0 fun _ _ hcop _ _ hF hu =>
    CoverDescent.class5_809_409_int hcop hF.1 hF.2.1 hF.2.2.1 hF.2.2.2.1 hF.2.2.2.2 hu

/-- **A rational solution `t` of the five-form system at `809 : 409` is `0`**, given rank `0` of `E′`. -/
theorem fullSquares_809_409
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {t : ℚ} (h : G1.FullSquares 809 409 t) : t = 0 :=
  NoMSS809.fullSquares_809_409 hrank step3Case0_809 h

/-- **A rational solution `t` of the five-form system at `609 : 200` is `1` or `−1`**, given rank `0` of `E′`. -/
theorem fullSquares_609_200
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {t : ℚ} (h : G1.FullSquares 609 200 t) : t = 1 ∨ t = -1 :=
  NoMSS809.fullSquares_609_200 hrank step3Case0_809 h

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 809 : 409`**, given rank `0`
of `E′ : y² = x(x² + 3729952748x + 286616173619549764)`. -/
theorem no_mss_809_409
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 409 ≠ (h + f) * 809 :=
  NoMSS809.no_mss_809_409 hrank step3Case0_809 hs hd

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 609 : 200`**, given rank `0`
of `E′`. -/
theorem no_mss_609_200
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 200 ≠ (h + f) * 609 :=
  NoMSS809.no_mss_609_200 hrank step3Case0_809 hs hd

/-- **The rational points of `y² = x(x − 4800683664)(x − 2659221832)`**, given rank `0` of `E′`: `O` and the three
points of order `2`. -/
theorem points_809
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    (P : (LeanRank.RankZeroGen.curve 4800683664 2659221832).Point) :
    ∃ i, SecondDescent809.pts i = P :=
  SecondDescent809.points_809 (SecondDescent809.finite_C809 hrank) P

/-! ### Symmetries of the square (R17L's, as restated by K6) -/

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

/-! ### The weak forms: the inequalities the proofs use -/

/-- **`809 : 409` with only `b² ≠ d²`**, given rank `0` of `E′`. -/
theorem no_mss_809_409_weak
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : (b + d) * 409 ≠ (h + f) * 809 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 809) (n := 409) (by norm_num) (by exact_mod_cast hmn) hne hbd
  have ht := fullSquares_809_409 hrank hfs
  rw [div_eq_zero_iff] at ht
  rcases ht with ht | ht
  · exact hne (by exact_mod_cast ht)
  · exact (sub_ne_zero.mpr (by exact_mod_cast hbd : (b : ℚ) ≠ d)) ht

/-- **`609 : 200` with only `b² ≠ d²` and `b² ≠ f²`**, given rank `0` of `E′`. -/
theorem no_mss_609_200_weak
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : (b + d) * 200 ≠ (h + f) * 609 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 609) (n := 200) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (fullSquares_609_200 hrank hfs))

/-- `b² ≠ d²` cannot be dropped at `809 : 409`: the control square `809 409 641 / (−409) 641 809 / 641 (−809) 409`. -/
theorem need_bd_809 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    (b + d) * 409 ≠ (h + f) * 809 :=
  NoMSS809.control_809_409_not_vacuous

/-- `b² ≠ f²` cannot be dropped at `609 : 200`: the control square `641 809 409 / 409 641 809 / 809 (−409) 641`
(`t = 1`) has `b² ≠ d²`. -/
theorem need_bf_609 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 →
    (b + d) * 200 ≠ (h + f) * 609 := by
  intro H
  exact H 641 809 409 409 641 809 809 (-409) 641 1232643 NoMSS809.control_609_200.1 (by norm_num)
    NoMSS809.control_609_200.2

/-- `b² ≠ d²` cannot be dropped at `609 : 200`: R17L's square `7 1 5 / (−1) 5 (−7) / 5 7 1` (sum 75) has
`b + d = h + f = 0` and `b² ≠ f²`. -/
theorem need_bd_609 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ f ^ 2 →
    (b + d) * 200 ≠ (h + f) * 609 := by
  intro H
  refine H 7 1 5 (-1) 5 (-7) 5 7 1 75 ?_ (by norm_num) (by norm_num)
  unfold IsMSS
  constructor <;> norm_num

/-! ### The census's form `|b + d| : |h + f|`, both orientations, and the other pairing -/

theorem no_mss_809_409_abs_weak
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : |b + d| * 409 ≠ |h + f| * 809 := by
  intro habs
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_809_409_weak hrank hs hbd2 (by linear_combination habs - 409 * h1 + 809 * h2)
  · exact no_mss_809_409_weak hrank (neg_hf hs) hbd2 (by linear_combination habs - 409 * h1 + 809 * h2)
  · exact no_mss_809_409_weak hrank (neg_hf hs) hbd2 (by linear_combination -habs + 409 * h1 - 809 * h2)
  · exact no_mss_809_409_weak hrank hs hbd2 (by linear_combination -habs + 409 * h1 - 809 * h2)

theorem no_mss_609_200_abs_weak
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : |b + d| * 200 ≠ |h + f| * 609 := by
  intro habs
  have hbf2' : b ^ 2 ≠ (-f) ^ 2 := by rwa [neg_sq]
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_609_200_weak hrank hs hbd2 hbf2 (by linear_combination habs - 200 * h1 + 609 * h2)
  · exact no_mss_609_200_weak hrank (neg_hf hs) hbd2 hbf2'
      (by linear_combination habs - 200 * h1 + 609 * h2)
  · exact no_mss_609_200_weak hrank (neg_hf hs) hbd2 hbf2'
      (by linear_combination -habs + 200 * h1 - 609 * h2)
  · exact no_mss_609_200_weak hrank hs hbd2 hbf2 (by linear_combination -habs + 200 * h1 - 609 * h2)

/-- **The census form at `809 : 409`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 809 : 409`, given rank `0` of `E′`. -/
theorem no_mss_809_409_abs
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 409 ≠ |h + f| * 809 :=
  no_mss_809_409_abs_weak hrank hs (CensusClosureMSS.bd_bf_of_nodup hd).1

/-- … nor `|b + d| : |h + f| = 409 : 809` (the square turned through 180°). -/
theorem no_mss_809_409_abs_rev
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 409 ≠ |b + d| * 809 :=
  no_mss_809_409_abs_weak hrank (rot180 hs) (hf_hd_of_nodup hd).1

/-- **The census form at `609 : 200`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 609 : 200`, given rank `0` of `E′`. -/
theorem no_mss_609_200_abs
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 200 ≠ |h + f| * 609 :=
  no_mss_609_200_abs_weak hrank hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- … nor `|b + d| : |h + f| = 200 : 609` (the square turned through 180°). -/
theorem no_mss_609_200_abs_rev
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 200 ≠ |b + d| * 609 :=
  no_mss_609_200_abs_weak hrank (rot180 hs) (hf_hd_of_nodup hd).1 (hf_hd_of_nodup hd).2

/-- The other pairing of edges, `(d + h) : (f + b) = 809 : 409` (the square turned through 90°). -/
theorem no_mss_809_409_rot90_weak
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hdh : d ^ 2 ≠ h ^ 2) : (d + h) * 409 ≠ (f + b) * 809 :=
  no_mss_809_409_weak hrank (rot90 hs) hdh

/-- The other pairing of edges, `(d + h) : (f + b) = 609 : 200`. -/
theorem no_mss_609_200_rot90_weak
    (hrank : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hdh : d ^ 2 ≠ h ^ 2) (hdb : d ^ 2 ≠ b ^ 2) : (d + h) * 200 ≠ (f + b) * 609 :=
  no_mss_609_200_weak hrank (rot90 hs) hdh hdb

end LeanRank.NoMSS809Final

#print axioms LeanRank.NoMSS809Final.step3Case0_809
#print axioms LeanRank.NoMSS809Final.fullSquares_809_409
#print axioms LeanRank.NoMSS809Final.fullSquares_609_200
#print axioms LeanRank.NoMSS809Final.no_mss_809_409
#print axioms LeanRank.NoMSS809Final.no_mss_609_200
#print axioms LeanRank.NoMSS809Final.points_809
#print axioms LeanRank.NoMSS809Final.neg_hf
#print axioms LeanRank.NoMSS809Final.rot180
#print axioms LeanRank.NoMSS809Final.rot90
#print axioms LeanRank.NoMSS809Final.hf_hd_of_nodup
#print axioms LeanRank.NoMSS809Final.no_mss_809_409_weak
#print axioms LeanRank.NoMSS809Final.no_mss_609_200_weak
#print axioms LeanRank.NoMSS809Final.need_bd_809
#print axioms LeanRank.NoMSS809Final.need_bf_609
#print axioms LeanRank.NoMSS809Final.need_bd_609
#print axioms LeanRank.NoMSS809Final.no_mss_809_409_abs_weak
#print axioms LeanRank.NoMSS809Final.no_mss_609_200_abs_weak
#print axioms LeanRank.NoMSS809Final.no_mss_809_409_abs
#print axioms LeanRank.NoMSS809Final.no_mss_809_409_abs_rev
#print axioms LeanRank.NoMSS809Final.no_mss_609_200_abs
#print axioms LeanRank.NoMSS809Final.no_mss_609_200_abs_rev
#print axioms LeanRank.NoMSS809Final.no_mss_809_409_rot90_weak
#print axioms LeanRank.NoMSS809Final.no_mss_609_200_rot90_weak
