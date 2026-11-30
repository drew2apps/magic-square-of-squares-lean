import LeanRank.NoMSS195Final

/-!
# `195 : 28` and `223 : 167` in the census's form `|b + d| : |h + f|`

Written by an AI model (i17d, run 17), not read by a person. The proofs are those of the run-17 separate Lean
review r17l (an AI agent; its controls file, GitHub runs 46332927958, 46335618650, 46336414605,
`reviews/review_r17l.md`), moved here with new names; the controls `need_bf_abs`, `need_bd_abs`,
`need_nodup_abs`, `need_nodup_abs_rev`, `need_bd_223_abs`, `need_nodup_abs_rev_223` are added.

`NoMSS195Final.no_mss_195_28` and `no_mss_223_167`, on which the census counts `(195,28)` and `(223,167)` as
closed since run 16 (`docs/DECISIONS.md`), state the *signed* ratio of the labelled square, roots of any sign:
`(b + d)·28 ≠ (h + f)·195`, resp. `(b + d)·167 ≠ (h + f)·223`. The census's ratio is `|b + d| : |h + f|` in
lowest terms, in either order (`docs/OVERVIEW.md`, "Conditions on the edge roots"). This file states that form;
the statements of `NoMSS195Final.lean` are unchanged.

* `no_mss_195_28_abs`: `|b + d|·28 ≠ |h + f|·195`; `no_mss_195_28_abs_rev`: `|h + f|·28 ≠ |b + d|·195`
  (the ratio `28 : 195`); `no_mss_195_28_census`: both.
* `no_mss_223_167_abs`, `no_mss_223_167_abs_rev`, `no_mss_223_167_census`: the same at `223 : 167`.

Each is the signed theorem's proof applied to the square with `h, f` negated (`neg_hf`) or turned through 180°
(`rot180`). The weak forms (`no_mss_195_28_weak`, `no_mss_195_28_abs_weak`, `no_mss_223_167_weak`,
`no_mss_223_167_abs_weak`) show what of the distinctness is used: only `b² ≠ d²` and `b² ≠ f²` (at `223 : 167`
only `b² ≠ d²`).

Non-vacuity controls: neither inequality can be dropped, and without distinctness every form here is false
(`need_bf`, `need_bd`, `need_bd_223` for the signed forms; `need_bf_abs`, `need_bd_abs`, `need_nodup_abs`,
`need_nodup_abs_rev`, `need_bd_223_abs`, `need_nodup_abs_rev_223` for the census forms), by explicit squares with
repeated entries: K2's `NoMSS195.control_195_28` (`t = 1`), `NoMSS195.control_223_167` (`t = 0`), the square
`7 1 5 / (−1) 5 (−7) / 5 7 1`, and their half-turns. Forged variants, each of which must fail:
`lean_rank/scripts/NoMSS195CensusForge.lean`.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS195Census

/-! ### Symmetries of the square -/

/-- Negating the roots `h`, `f` gives a magic square of squares (the entries are unchanged). -/
theorem neg_hf {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS a b c d e (-f) g (-h) i T := by
  unfold IsMSS at *
  simpa only [neg_sq] using hs

/-- The square turned through 180°. -/
theorem rot180 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS i h g f e d c b a T := by
  unfold IsMSS at *
  obtain ⟨r1, r2, r3, c1, c2, c3, dg, ad⟩ := hs
  constructor <;> linarith

/-- Distinct entries give `h² ≠ f²`, `h² ≠ d²` (the two inequalities of the half-turned square). -/
theorem hf_hd_of_nodup {a b c d e f g h i : ℤ}
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    h ^ 2 ≠ f ^ 2 ∧ h ^ 2 ≠ d ^ 2 := by
  have hr : [i ^ 2, h ^ 2, g ^ 2, f ^ 2, e ^ 2, d ^ 2, c ^ 2, b ^ 2, a ^ 2].Nodup :=
    (List.reverse_perm _).nodup_iff.mpr hd
  exact CensusClosureMSS.bd_bf_of_nodup hr

/-- A signed ratio `x·n = y·m` with `m, n ≥ 0` gives `|x|·n = |y|·m` (used by the controls). -/
theorem abs_of_ratio {x y m n : ℤ} (hm : 0 ≤ m) (hn : 0 ≤ n) (h : x * n = y * m) :
    |x| * n = |y| * m := by
  have h' := congrArg (fun z : ℤ => |z|) h
  simp only [abs_mul, abs_of_nonneg hm, abs_of_nonneg hn] at h'
  exact h'

/-! ### The signed forms, with the two inequalities the proof uses -/

theorem no_mss_195_28_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : (b + d) * 28 ≠ (h + f) * 195 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 195) (n := 28) (by norm_num) (by exact_mod_cast hmn) hne hbd
  exact NoMSS195.step11 hs hbd hne hbf2 (NoMSS195Final.fullSquares_195_28 hfs)

theorem no_mss_223_167_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : (b + d) * 167 ≠ (h + f) * 223 := by
  intro hmn
  have hbd : b ≠ d := fun h0 => hbd2 (by rw [h0])
  have hne : h + f ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hmn
    have hb : b = -d := by omega
    exact hbd2 (by rw [hb, neg_sq])
  have hfs := hs.fullSquares (m := 223) (n := 167) (by norm_num) (by exact_mod_cast hmn) hne hbd
  have ht := NoMSS195Final.fullSquares_223_167 hfs
  rw [div_eq_zero_iff] at ht
  rcases ht with ht | ht
  · exact hne (by exact_mod_cast ht)
  · exact (sub_ne_zero.mpr (by exact_mod_cast hbd : (b : ℚ) ≠ d)) ht

/-- The counted theorems follow from the weak forms (a check of the reading). -/
theorem counted_195_of_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 28 ≠ (h + f) * 195 :=
  no_mss_195_28_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

theorem counted_223_of_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 167 ≠ (h + f) * 223 :=
  no_mss_223_167_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1

/-! ### The census's `|b + d| : |h + f|`, in both orders -/

theorem no_mss_195_28_abs_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : |b + d| * 28 ≠ |h + f| * 195 := by
  intro habs
  have hbf2' : b ^ 2 ≠ (-f) ^ 2 := by rwa [neg_sq]
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_195_28_weak hs hbd2 hbf2 (by linear_combination habs - 28 * h1 + 195 * h2)
  · exact no_mss_195_28_weak (neg_hf hs) hbd2 hbf2' (by linear_combination habs - 28 * h1 + 195 * h2)
  · exact no_mss_195_28_weak (neg_hf hs) hbd2 hbf2' (by linear_combination -habs + 28 * h1 - 195 * h2)
  · exact no_mss_195_28_weak hs hbd2 hbf2 (by linear_combination -habs + 28 * h1 - 195 * h2)

theorem no_mss_223_167_abs_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) : |b + d| * 167 ≠ |h + f| * 223 := by
  intro habs
  rcases abs_cases (b + d) with ⟨h1, -⟩ | ⟨h1, -⟩ <;>
    rcases abs_cases (h + f) with ⟨h2, -⟩ | ⟨h2, -⟩
  · exact no_mss_223_167_weak hs hbd2 (by linear_combination habs - 167 * h1 + 223 * h2)
  · exact no_mss_223_167_weak (neg_hf hs) hbd2 (by linear_combination habs - 167 * h1 + 223 * h2)
  · exact no_mss_223_167_weak (neg_hf hs) hbd2 (by linear_combination -habs + 167 * h1 - 223 * h2)
  · exact no_mss_223_167_weak hs hbd2 (by linear_combination -habs + 167 * h1 - 223 * h2)

/-- **The census form at `195 : 28`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 195 : 28`. -/
theorem no_mss_195_28_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 28 ≠ |h + f| * 195 :=
  no_mss_195_28_abs_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1 (CensusClosureMSS.bd_bf_of_nodup hd).2

/-- **… nor `|b + d| : |h + f| = 28 : 195`** (the square turned through 180°). -/
theorem no_mss_195_28_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 28 ≠ |b + d| * 195 :=
  no_mss_195_28_abs_weak (rot180 hs) (hf_hd_of_nodup hd).1 (hf_hd_of_nodup hd).2

/-- **The census form at `195 : 28`, both orders**: in a magic square of nine distinct squares the ratio
`|b + d| : |h + f|` is neither `195 : 28` nor `28 : 195`. -/
theorem no_mss_195_28_census {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 28 ≠ |h + f| * 195 ∧ |h + f| * 28 ≠ |b + d| * 195 :=
  ⟨no_mss_195_28_abs hs hd, no_mss_195_28_abs_rev hs hd⟩

/-- **The census form at `223 : 167`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 223 : 167`. -/
theorem no_mss_223_167_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 167 ≠ |h + f| * 223 :=
  no_mss_223_167_abs_weak hs (CensusClosureMSS.bd_bf_of_nodup hd).1

/-- **… nor `|b + d| : |h + f| = 167 : 223`** (the square turned through 180°). -/
theorem no_mss_223_167_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 167 ≠ |b + d| * 223 :=
  no_mss_223_167_abs_weak (rot180 hs) (hf_hd_of_nodup hd).1

/-- **The census form at `223 : 167`, both orders.** -/
theorem no_mss_223_167_census {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 167 ≠ |h + f| * 223 ∧ |h + f| * 167 ≠ |b + d| * 223 :=
  ⟨no_mss_223_167_abs hs hd, no_mss_223_167_abs_rev hs hd⟩

/-! ### Non-vacuity controls: no hypothesis can be dropped -/

/-- `b² ≠ f²` cannot be dropped from the signed weak form: K2's control square (`t = 1`,
`197 223 167 / 167 197 223 / 223 (−167) 197`) has `b² ≠ d²` and `(b + d)·28 = (h + f)·195`. -/
theorem need_bf : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 →
    (b + d) * 28 ≠ (h + f) * 195 := by
  intro H
  exact H 197 223 167 167 197 223 223 (-167) 197 116427 NoMSS195.control_195_28.1 (by norm_num)
    NoMSS195.control_195_28.2

/-- `b² ≠ d²` cannot be dropped from the signed weak form: the square `7 1 5 / (−1) 5 (−7) / 5 7 1`
(entries `49 1 25 / 1 25 49 / 25 49 1`, sum 75) has `b + d = h + f = 0` and `b² ≠ f²`. -/
theorem need_bd : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ f ^ 2 →
    (b + d) * 28 ≠ (h + f) * 195 := by
  intro H
  refine H 7 1 5 (-1) 5 (-7) 5 7 1 75 ?_ (by norm_num) (by norm_num)
  unfold IsMSS
  constructor <;> norm_num

/-- At `223 : 167` nothing can be dropped: K2's control square (`t = 0`). -/
theorem need_bd_223 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    (b + d) * 167 ≠ (h + f) * 223 :=
  NoMSS195.control_223_167_not_vacuous

/-- The census form at `195 : 28` with only `b² ≠ d²` is false (K2's control square). -/
theorem need_bf_abs : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 →
    |b + d| * 28 ≠ |h + f| * 195 := by
  intro H
  exact H 197 223 167 167 197 223 223 (-167) 197 116427 NoMSS195.control_195_28.1 (by norm_num)
    (abs_of_ratio (by norm_num) (by norm_num) NoMSS195.control_195_28.2)

/-- The census form at `195 : 28` with only `b² ≠ f²` is false (the square `7 1 5 / (−1) 5 (−7) / 5 7 1`). -/
theorem need_bd_abs : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ f ^ 2 →
    |b + d| * 28 ≠ |h + f| * 195 := by
  intro H
  refine H 7 1 5 (-1) 5 (-7) 5 7 1 75 ?_ (by norm_num)
    (abs_of_ratio (by norm_num) (by norm_num) (by norm_num))
  unfold IsMSS
  constructor <;> norm_num

/-- The census form at `195 : 28` without distinctness is false. -/
theorem need_nodup_abs : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    |b + d| * 28 ≠ |h + f| * 195 :=
  fun H => need_bf_abs fun a b c d e f g h i T hs _ => H a b c d e f g h i T hs

/-- The reversed census form at `195 : 28` without distinctness is false (K2's control square turned through
180°: `197 (−167) 223 / 223 197 167 / 167 223 197`). -/
theorem need_nodup_abs_rev : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    |h + f| * 28 ≠ |b + d| * 195 := by
  intro H
  exact H 197 (-167) 223 223 197 167 167 223 197 116427 (rot180 NoMSS195.control_195_28.1)
    (abs_of_ratio (by norm_num) (by norm_num) NoMSS195.control_195_28.2)

/-- The census form at `223 : 167` without `b² ≠ d²` is false (K2's control square, `t = 0`). -/
theorem need_bd_223_abs : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    |b + d| * 167 ≠ |h + f| * 223 := by
  intro H
  exact H 223 167 197 (-167) 197 223 197 (-223) 167 116427 NoMSS195.control_223_167.1
    (abs_of_ratio (by norm_num) (by norm_num) NoMSS195.control_223_167.2)

/-- The reversed census form at `223 : 167` without distinctness is false (that square turned through 180°). -/
theorem need_nodup_abs_rev_223 : ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    |h + f| * 167 ≠ |b + d| * 223 := by
  intro H
  exact H 167 (-223) 197 223 197 (-167) 197 167 223 116427 (rot180 NoMSS195.control_223_167.1)
    (abs_of_ratio (by norm_num) (by norm_num) NoMSS195.control_223_167.2)

end LeanRank.NoMSS195Census

#print axioms LeanRank.NoMSS195Census.neg_hf
#print axioms LeanRank.NoMSS195Census.rot180
#print axioms LeanRank.NoMSS195Census.hf_hd_of_nodup
#print axioms LeanRank.NoMSS195Census.abs_of_ratio
#print axioms LeanRank.NoMSS195Census.no_mss_195_28_weak
#print axioms LeanRank.NoMSS195Census.no_mss_223_167_weak
#print axioms LeanRank.NoMSS195Census.counted_195_of_weak
#print axioms LeanRank.NoMSS195Census.counted_223_of_weak
#print axioms LeanRank.NoMSS195Census.no_mss_195_28_abs_weak
#print axioms LeanRank.NoMSS195Census.no_mss_223_167_abs_weak
#print axioms LeanRank.NoMSS195Census.no_mss_195_28_abs
#print axioms LeanRank.NoMSS195Census.no_mss_195_28_abs_rev
#print axioms LeanRank.NoMSS195Census.no_mss_195_28_census
#print axioms LeanRank.NoMSS195Census.no_mss_223_167_abs
#print axioms LeanRank.NoMSS195Census.no_mss_223_167_abs_rev
#print axioms LeanRank.NoMSS195Census.no_mss_223_167_census
#print axioms LeanRank.NoMSS195Census.need_bf
#print axioms LeanRank.NoMSS195Census.need_bd
#print axioms LeanRank.NoMSS195Census.need_bd_223
#print axioms LeanRank.NoMSS195Census.need_bf_abs
#print axioms LeanRank.NoMSS195Census.need_bd_abs
#print axioms LeanRank.NoMSS195Census.need_nodup_abs
#print axioms LeanRank.NoMSS195Census.need_nodup_abs_rev
#print axioms LeanRank.NoMSS195Census.need_bd_223_abs
#print axioms LeanRank.NoMSS195Census.need_nodup_abs_rev_223
