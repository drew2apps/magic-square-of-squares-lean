import LeanRank.NoMSS991Final

/-!
# `991 : 263` and `627 : 364` in the census's form `|b + d| : |h + f|`

Written by an AI model (k6, run 17), not read by a person. Since run 17 the census counts
`(991,263)` and `(627,364)` as closed on the `…_abs`, `…_abs_rev` theorems below, by the repository owner's
decision (`docs/DECISIONS.md`; `LEDGER.md`: tier A, counted in the census); separate Lean review R17M (run 17): holds (`reviews/review_r17m.md`).

The theorems of `NoMSS991Final.lean` state the signed ratio `(b + d)·n ≠ (h + f)·m`; the census means
`|b + d| : |h + f|`, in either orientation. Here, on the model of review R17L's `R17lControls.lean` (run 17, for
`195 : 28` and `223 : 167`):

* `no_mss_991_263_weak`: the end-to-end content at `991 : 263` uses only `b² ≠ d²` (the only value left is
  `t = 0`, i.e. `h + f = 0`); `no_mss_627_364_weak`: at `627 : 364` only `b² ≠ d²` and `b² ≠ f²` (the values left
  are `t = ±1`). The counted forms follow (`counted_991_of_weak`, `counted_627_of_weak`).
* `need_bd_991`, `need_bd_627`, `need_bf_627`: none of these inequalities can be dropped (explicit squares with
  repeated entries).
* `no_mss_991_263_abs`, `no_mss_991_263_abs_rev`, `no_mss_627_364_abs`, `no_mss_627_364_abs_rev`: the census's
  `|b + d| : |h + f|` in both orientations, by the symmetries `f, h ↦ −f, −h` (`neg_hf`) and the half turn
  (`rot180`); `no_mss_991_263_rot90_weak`, `no_mss_627_364_rot90_weak`: the other pairing of edges `(d + h) : (f + b)`
  (the quarter turn, `rot90`).

`neg_hf`, `rot180`, `rot90`, `hf_hd_of_nodup` are R17L's lemmas, restated here so that this file depends only on the
library.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS991Census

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

/-! ### The weak forms: the inequalities the proofs use -/

/-- **`991 : 263` with only `b² ≠ d²`.** -/
theorem no_mss_991_263_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : (b + d) * 263 ≠ (h + f) * 991 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 991) (n := 263) (by norm_num) (by exact_mod_cast hmn) hne hbd
  have ht := NoMSS991Final.fullSquares_991_263 hfs
  rw [div_eq_zero_iff] at ht
  rcases ht with ht | ht
  · exact hne (by exact_mod_cast ht)
  · exact (sub_ne_zero.mpr (by exact_mod_cast hbd : (b : ℚ) ≠ d)) ht

/-- **`627 : 364` with only `b² ≠ d²` and `b² ≠ f²`.** -/
theorem no_mss_627_364_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : (b + d) * 364 ≠ (h + f) * 627 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 627) (n := 364) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (Or.inr (NoMSS991Final.fullSquares_627_364 hfs))

/-- The counted theorem at `991 : 263` follows from the weak form. -/
theorem counted_991_of_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 263 ≠ (h + f) * 991 :=
  no_mss_991_263_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1

/-- The counted theorem at `627 : 364` follows from the weak form. -/
theorem counted_627_of_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 364 ≠ (h + f) * 627 :=
  no_mss_627_364_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- `b² ≠ d²` cannot be dropped at `991 : 263`: the control square `991 263 725 / (−263) 725 991 / 725 (−991) 263`. -/
theorem need_bd_991 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    (b + d) * 263 ≠ (h + f) * 991 :=
  NoMSS991.control_991_263_not_vacuous

/-- `b² ≠ f²` cannot be dropped at `627 : 364`: the control square `725 991 263 / 263 725 991 / 991 (−263) 725`
(`t = 1`) has `b² ≠ d²`. -/
theorem need_bf_627 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 →
    (b + d) * 364 ≠ (h + f) * 627 := by
  intro H
  exact H 725 991 263 263 725 991 991 (-263) 725 1576875 NoMSS991.control_627_364.1 (by norm_num)
    NoMSS991.control_627_364.2

/-- `b² ≠ d²` cannot be dropped at `627 : 364`: R17L's square `7 1 5 / (−1) 5 (−7) / 5 7 1` (sum 75) has
`b + d = h + f = 0` and `b² ≠ f²`. -/
theorem need_bd_627 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ f ^ 2 →
    (b + d) * 364 ≠ (h + f) * 627 := by
  intro H
  refine H 7 1 5 (-1) 5 (-7) 5 7 1 75 ?_ (by norm_num) (by norm_num)
  unfold IsMSS
  constructor <;> norm_num

/-! ### The census's form `|b + d| : |h + f|`, both orientations, and the other pairing -/

theorem no_mss_991_263_abs_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : |b + d| * 263 ≠ |h + f| * 991 := by
  intro habs
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_991_263_weak hs hbd2 (by linear_combination habs - 263 * h1 + 991 * h2)
  · exact no_mss_991_263_weak (neg_hf hs) hbd2 (by linear_combination habs - 263 * h1 + 991 * h2)
  · exact no_mss_991_263_weak (neg_hf hs) hbd2 (by linear_combination -habs + 263 * h1 - 991 * h2)
  · exact no_mss_991_263_weak hs hbd2 (by linear_combination -habs + 263 * h1 - 991 * h2)

theorem no_mss_627_364_abs_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : |b + d| * 364 ≠ |h + f| * 627 := by
  intro habs
  have hbf2' : b ^ 2 ≠ (-f) ^ 2 := by rwa [neg_sq]
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_627_364_weak hs hbd2 hbf2 (by linear_combination habs - 364 * h1 + 627 * h2)
  · exact no_mss_627_364_weak (neg_hf hs) hbd2 hbf2' (by linear_combination habs - 364 * h1 + 627 * h2)
  · exact no_mss_627_364_weak (neg_hf hs) hbd2 hbf2' (by linear_combination -habs + 364 * h1 - 627 * h2)
  · exact no_mss_627_364_weak hs hbd2 hbf2 (by linear_combination -habs + 364 * h1 - 627 * h2)

/-- **The census form at `991 : 263`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 991 : 263`. -/
theorem no_mss_991_263_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 263 ≠ |h + f| * 991 :=
  no_mss_991_263_abs_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1

/-- … nor `|b + d| : |h + f| = 263 : 991` (the square turned through 180°). -/
theorem no_mss_991_263_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 263 ≠ |b + d| * 991 :=
  no_mss_991_263_abs_weak (rot180 hs) (hf_hd_of_nodup hd).1

/-- **The census form at `627 : 364`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 627 : 364`. -/
theorem no_mss_627_364_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 364 ≠ |h + f| * 627 :=
  no_mss_627_364_abs_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- … nor `|b + d| : |h + f| = 364 : 627` (the square turned through 180°). -/
theorem no_mss_627_364_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 364 ≠ |b + d| * 627 :=
  no_mss_627_364_abs_weak (rot180 hs) (hf_hd_of_nodup hd).1 (hf_hd_of_nodup hd).2

/-- The other pairing of edges, `(d + h) : (f + b) = 991 : 263` (the square turned through 90°). -/
theorem no_mss_991_263_rot90_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hdh : d ^ 2 ≠ h ^ 2) : (d + h) * 263 ≠ (f + b) * 991 :=
  no_mss_991_263_weak (rot90 hs) hdh

/-- The other pairing of edges, `(d + h) : (f + b) = 627 : 364`. -/
theorem no_mss_627_364_rot90_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hdh : d ^ 2 ≠ h ^ 2) (hdb : d ^ 2 ≠ b ^ 2) : (d + h) * 364 ≠ (f + b) * 627 :=
  no_mss_627_364_weak (rot90 hs) hdh hdb

end LeanRank.NoMSS991Census

#print axioms LeanRank.NoMSS991Census.neg_hf
#print axioms LeanRank.NoMSS991Census.rot180
#print axioms LeanRank.NoMSS991Census.rot90
#print axioms LeanRank.NoMSS991Census.hf_hd_of_nodup
#print axioms LeanRank.NoMSS991Census.no_mss_991_263_weak
#print axioms LeanRank.NoMSS991Census.no_mss_627_364_weak
#print axioms LeanRank.NoMSS991Census.counted_991_of_weak
#print axioms LeanRank.NoMSS991Census.counted_627_of_weak
#print axioms LeanRank.NoMSS991Census.need_bd_991
#print axioms LeanRank.NoMSS991Census.need_bf_627
#print axioms LeanRank.NoMSS991Census.need_bd_627
#print axioms LeanRank.NoMSS991Census.no_mss_991_263_abs_weak
#print axioms LeanRank.NoMSS991Census.no_mss_627_364_abs_weak
#print axioms LeanRank.NoMSS991Census.no_mss_991_263_abs
#print axioms LeanRank.NoMSS991Census.no_mss_991_263_abs_rev
#print axioms LeanRank.NoMSS991Census.no_mss_627_364_abs
#print axioms LeanRank.NoMSS991Census.no_mss_627_364_abs_rev
#print axioms LeanRank.NoMSS991Census.no_mss_991_263_rot90_weak
#print axioms LeanRank.NoMSS991Census.no_mss_627_364_rot90_weak
