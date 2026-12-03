import LeanRank.NoMSS195Census
import LeanRank.NoMSS991Census
import LeanRank.NoMSS719Census
import LeanRank.NoMSS861Final
import LeanRank.NoMSS809Closed
import LeanRank.CensusRowsCensus
import MagicSquareOfSquares.CoverDescentTable

/-!
# The census capstone: the list `computationOnly192`, its checks, and the proof

Written by an AI model (k11, run 18; `bh_df`, `edge_sums_ne` and `capstone_needs_more_than_bd` by the review R18H,
brought in by i18), not read by a person. Read `Headline.lean` first: it states the capstone and the exclusions with
uniform names; this file holds the list, the checks on it, and the proofs.

The census lists 425 coprime pairs `1 ≤ n < m ≤ 1000` (`G1.exceptions1000`); every other coprime pair in that range
is excluded for a magic square of squares by `IsMSS.ratio_ne_of_le_1000` (main library). Of the 425:

* 119 (`CoverDescent.ratios`) are excluded by the main library's cover descent; the 306 others are
  `CoverDescent.exceptions` (`IsMSS.ratio_ne_of_le_1000_descent`);
* 114 of the 306 are in `leanClosed`, the pairs excluded by a Lean theorem of `lean_rank/`: the nine of the
  second-descent chains (`nineRatios`, `no_mss_nine`), the six of `CensusClosureMSS.no_mss_census`, and the 99 census
  pairs among the 144 of `CensusRows.ratiosAll` (`CensusRowsCensus.no_mss_rows_census`);
* the other 192 are `computationOnly192`: no Lean exclusion; the census closes them by computations outside Lean.

The checks, each by `decide +kernel` on the lists: `computationOnly192` has 192 pairs without repetition, all in the
census, none in `CoverDescent.ratios`, `nineRatios`, `CensusClosureMSS.censusClosureRatios` or
`CensusRows.ratiosAll` (`computationOnly192_disjoint`); every pair of `CoverDescent.exceptions` is in `leanClosed` or
in `computationOnly192` (`exceptions_cover`); 114 pairs of `CoverDescent.exceptions` are in `leanClosed`
(`exceptions_leanClosed_length`), so 119 + 114 = 233 census pairs have a Lean exclusion and 192 do not.
`scripts/check_counts.py` checks that the list is the set of closures "on computations only" of its data.

* `census_form_of_signed`: a signed exclusion `(b + d)·n ≠ (h + f)·m` for every square of distinct squares gives the
  census form `|b + d| : |h + f| ≠ m : n` in both orders (negate `h, f`; turn the square through 180°).
* `census_capstone_of_cover`: the capstone for any list `L` that covers `CoverDescent.exceptions` together with
  `leanClosed`; `census_capstone` is the case `L = computationOnly192`. The forge file
  `lean_rank/scripts/HeadlineForge.lean` checks that the cover fails, and so this proof, for the list with a pair
  removed. `census_capstone_ratio`: the same with the census ratio of the square computed (`|b + d|`, `|h + f|`
  divided by their gcd, the larger first); it needs no hypothesis `|b + d| ≠ |h + f|`, since `edge_sums_ne` proves it
  for nine distinct squares (the ratio `1 : 1` cannot occur).
* Control: `capstone_needs_distinct`, without distinctness the capstone is false (a square with repeated entries and
  edge ratio `45 : 28`, a pair closed in Lean and so not in the list); `capstone_ratio_needs_distinct`, the same for
  `census_capstone_ratio`; `capstone_needs_more_than_bd`, the capstone is false with `Nodup` weakened to `b² ≠ d²`,
  `h² ≠ f²` (the hypotheses of the main library's census theorems give no more than these).
-/

namespace LeanRank.HeadlineCensus

open MagicSquareOfSquares

/-! ### From the signed form to the census form -/

/-- Distinct entries give `b ≠ d`, `b + d ≠ 0` and `h + f ≠ 0`. -/
theorem facts_of_nodup {a b c d e f g h i : ℤ}
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    b ≠ d ∧ b + d ≠ 0 ∧ h + f ≠ 0 := by
  have hbd2 := (CensusClosureMSS.bd_bf_of_nodup hd).1
  have hhf2 := (NoMSS991Census.hf_hd_of_nodup hd).1
  refine ⟨fun h0 => hbd2 (by rw [h0]), fun h0 => hbd2 ?_, fun h0 => hhf2 ?_⟩
  · linear_combination (b - d) * h0
  · linear_combination (h - f) * h0

/-- In a magic square of squares, `b² + h² = d² + f²` (the middle column and the middle row). (Review R18H.) -/
theorem bh_df {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    b ^ 2 + h ^ 2 = d ^ 2 + f ^ 2 := by
  obtain ⟨-, r₂, -, -, c₂, -, -, -⟩ := CensusClosureMSS.lines hs
  linarith

/-- **The ratio `1 : 1` is impossible**: with nine distinct squares, `|b + d| ≠ |h + f|` (if `b + d = ±(h + f)`, then
`b² + h² = d² + f²` forces `b = ±f`). (Review R18H.) -/
theorem edge_sums_ne {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| ≠ |h + f| := by
  have key := bh_df hs
  have hbf2 := (CensusClosureMSS.bd_bf_of_nodup hd).2
  have hbd0 := (facts_of_nodup hd).2.1
  intro habs
  rcases abs_eq_abs.mp habs with h1 | h1
  · have h2 : (b + d) * ((b - f) * 2) = 0 := by linear_combination key + (b + d - f + h) * h1
    rcases mul_eq_zero.mp h2 with h3 | h3
    · exact hbd0 h3
    · have h4 : b = f := by omega
      exact hbf2 (by rw [h4])
  · have h2 : (b + d) * ((b + f) * 2) = 0 := by linear_combination key + (b + d + f - h) * h1
    rcases mul_eq_zero.mp h2 with h3 | h3
    · exact hbd0 h3
    · have h4 : b = -f := by omega
      exact hbf2 (by rw [h4, neg_sq])

/-- **A signed exclusion for every square of distinct squares gives the census form, in both orders.** -/
theorem census_form_of_signed {m n : ℤ}
    (H : ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
      [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup → (b + d) * n ≠ (h + f) * m) :
    ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
      [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
        |b + d| * n ≠ |h + f| * m ∧ |h + f| * n ≠ |b + d| * m := by
  have key : ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
      [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup → |b + d| * n ≠ |h + f| * m := by
    intro a b c d e f g h i T hs hd h1
    have hpos := H a b c d e f g h i T hs hd
    have hneg := H a b c d e (-f) g (-h) i T (CensusRowsCensus.isMSS_neg_hf hs)
      (CensusRowsCensus.nodup_neg_hf hd)
    rcases abs_cases (b + d) with ⟨e1, -⟩ | ⟨e1, -⟩ <;> rcases abs_cases (h + f) with ⟨e2, -⟩ | ⟨e2, -⟩ <;>
      rw [e1, e2] at h1
    · exact hpos h1
    · exact hneg (by linear_combination h1)
    · exact hneg (by linear_combination -h1)
    · exact hpos (by linear_combination -h1)
  intro a b c d e f g h i T hs hd
  exact ⟨key a b c d e f g h i T hs hd,
    key i h g f e d c b a T (CensusRowsCensus.isMSS_rot180 hs) (CensusRowsCensus.nodup_rot180 hd)⟩

/-- **The main library's census, in the census form**: for coprime `1 ≤ n < m ≤ 1000` outside the 306 pairs of
`CoverDescent.exceptions` (congruences outside the 425 census pairs, the cover descent for 119 of them:
`IsMSS.ratio_ne_of_le_1000_descent`, which assumes only `b ≠ d`, `h + f ≠ 0` and states the signed ratio). -/
theorem no_mss_coverDescent {m n : ℕ} (hn0 : 0 < n) (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hex : (m, n) ∉ CoverDescent.exceptions) :
    ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
      [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
        |b + d| * n ≠ |h + f| * m ∧ |h + f| * n ≠ |b + d| * m :=
  census_form_of_signed fun _ _ _ _ _ _ _ _ _ _ hs hd =>
    hs.ratio_ne_of_le_1000_descent hn0 hnm hm hcop hex (facts_of_nodup hd).2.2 (facts_of_nodup hd).1

/-! ### The Lean-closed pairs -/

/-- The nine pairs closed by the second-descent chains (`no_mss_195_28_abs`, …). -/
def nineRatios : List (ℤ × ℤ) :=
  [(195, 28), (223, 167), (991, 263), (627, 364), (719, 161), (440, 279), (861, 620), (609, 200), (809, 409)]

/-- **The nine, in the census form**, from the existing `…_abs` and `…_abs_rev` theorems. -/
theorem no_mss_nine : ∀ p ∈ nineRatios, ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * p.2 ≠ |h + f| * p.1 ∧ |h + f| * p.2 ≠ |b + d| * p.1 := by
  intro p hp a b c d e f g h i T hs hd
  simp only [nineRatios, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨NoMSS195Census.no_mss_195_28_abs hs hd, NoMSS195Census.no_mss_195_28_abs_rev hs hd⟩
  · exact ⟨NoMSS195Census.no_mss_223_167_abs hs hd, NoMSS195Census.no_mss_223_167_abs_rev hs hd⟩
  · exact ⟨NoMSS991Census.no_mss_991_263_abs hs hd, NoMSS991Census.no_mss_991_263_abs_rev hs hd⟩
  · exact ⟨NoMSS991Census.no_mss_627_364_abs hs hd, NoMSS991Census.no_mss_627_364_abs_rev hs hd⟩
  · exact ⟨NoMSS719Census.no_mss_719_161_abs hs hd, NoMSS719Census.no_mss_719_161_abs_rev hs hd⟩
  · exact ⟨NoMSS719Census.no_mss_440_279_abs hs hd, NoMSS719Census.no_mss_440_279_abs_rev hs hd⟩
  · exact ⟨NoMSS861Final.no_mss_861_620_abs hs hd, NoMSS861Final.no_mss_861_620_abs_rev hs hd⟩
  · exact ⟨NoMSS809Closed.no_mss_609_200_abs hs hd, NoMSS809Closed.no_mss_609_200_abs_rev hs hd⟩
  · exact ⟨NoMSS809Closed.no_mss_809_409_abs hs hd, NoMSS809Closed.no_mss_809_409_abs_rev hs hd⟩

/-- The pairs excluded by the Lean theorems of `lean_rank/` named here: the nine, the six of `CensusClosureMSS`, the 144 of
`CensusRows` (125 of them census pairs, 26 of these also in `CoverDescent.ratios`). -/
def leanClosed : List (ℤ × ℤ) := nineRatios ++ CensusClosureMSS.censusClosureRatios ++ CensusRows.ratiosAll

/-- **Every pair of `leanClosed` is excluded, in the census form.** -/
theorem no_mss_leanClosed : ∀ p ∈ leanClosed, ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * p.2 ≠ |h + f| * p.1 ∧ |h + f| * p.2 ≠ |b + d| * p.1 := by
  intro p hp
  simp only [leanClosed, List.mem_append] at hp
  rcases hp with (hp | hp) | hp
  · exact no_mss_nine p hp
  · exact census_form_of_signed (CensusClosureMSS.no_mss_census p hp)
  · exact CensusRowsCensus.no_mss_rows_census p hp

/-! ### The 192 census pairs closed by computation only, and the checks -/

/-- **The 192 census pairs without a Lean exclusion**: `CoverDescent.exceptions` without `leanClosed` (no other Lean
theorem of the repository names one of them: a search of the declarations, run 18 (R18H), rerun on 0.8.3 by REF21H
(run 21); the only declaration named with one of them is the forged certificate `c_15_8_forged` of
`lean_rank/scripts/RankZeroCensusForge.lean`, which must be refused). They are closed in the census
by computations outside Lean (`LEDGER.md`, tier B; one row each in `docs/CENSUS_TABLE.md`). -/
def computationOnly192 : List (ℕ × ℕ) := [
  (15, 8), (21, 20), (23, 7), (40, 9), (41, 1), (49, 31), (55, 48), (72, 65), (80, 39), (91, 60), (99, 20), (103, 7),
  (105, 88), (112, 15), (117, 44), (119, 41), (119, 79), (127, 97), (137, 7), (144, 17), (151, 31), (153, 104),
  (156, 133), (161, 73), (161, 127), (168, 95), (176, 57), (187, 84), (193, 17), (208, 105), (209, 120), (220, 21),
  (231, 160), (233, 119), (240, 161), (241, 199), (247, 96), (253, 204), (255, 32), (257, 49), (260, 69), (263, 73),
  (264, 23), (271, 103), (272, 225), (273, 136), (275, 252), (287, 223), (287, 241), (288, 175), (289, 23), (312, 25),
  (313, 103), (329, 89), (329, 191), (337, 287), (340, 189), (343, 151), (351, 280), (352, 135), (364, 27),
  (377, 336), (391, 71), (391, 120), (391, 337), (396, 203), (399, 40), (401, 79), (408, 145), (409, 137), (416, 87),
  (420, 341), (425, 168), (439, 359), (456, 217), (457, 49), (460, 429), (463, 113), (465, 368), (476, 93), (480, 31),
  (483, 44), (487, 217), (493, 276), (497, 47), (503, 329), (511, 271), (511, 449), (520, 231), (525, 92), (527, 23),
  (527, 336), (527, 439), (528, 455), (529, 151), (544, 33), (551, 240), (552, 385), (553, 263), (569, 383),
  (572, 315), (572, 555), (575, 48), (577, 511), (593, 257), (599, 193), (600, 481), (608, 105), (612, 35),
  (617, 433), (623, 527), (624, 407), (631, 71), (644, 333), (647, 577), (651, 260), (660, 259), (663, 616),
  (667, 156), (672, 185), (673, 239), (680, 111), (684, 37), (697, 696), (700, 429), (713, 41), (713, 216),
  (713, 503), (721, 647), (728, 615), (736, 273), (741, 580), (751, 289), (756, 533), (759, 280), (760, 39),
  (761, 79), (769, 217), (777, 464), (779, 660), (780, 451), (783, 56), (791, 311), (791, 569), (799, 721),
  (800, 369), (805, 348), (812, 645), (816, 287), (823, 511), (825, 232), (833, 97), (836, 123), (837, 116),
  (839, 727), (840, 41), (840, 559), (855, 832), (857, 487), (863, 191), (868, 765), (881, 799), (884, 387),
  (887, 257), (889, 31), (899, 60), (900, 301), (911, 391), (912, 215), (919, 401), (920, 129), (924, 43), (924, 893),
  (928, 585), (929, 497), (937, 167), (943, 576), (945, 248), (952, 495), (953, 721), (957, 124), (959, 713),
  (959, 839), (960, 799), (967, 881), (975, 448), (977, 311), (983, 73), (987, 884), (989, 660), (992, 705),
  (999, 320)]

theorem computationOnly192_length : computationOnly192.length = 192 := by decide +kernel

theorem computationOnly192_nodup : computationOnly192.Nodup := by decide +kernel

/-- Every pair of the list is a census pair (`G1.exceptions1000`). -/
theorem computationOnly192_census : ∀ x ∈ computationOnly192, x ∈ G1.exceptions1000 := by decide +kernel

/-- **The list is disjoint from every Lean-closed list.** -/
theorem computationOnly192_disjoint : ∀ x ∈ computationOnly192, x ∉ CoverDescent.ratios ∧
    ((x.1 : ℤ), (x.2 : ℤ)) ∉ nineRatios ∧ ((x.1 : ℤ), (x.2 : ℤ)) ∉ CensusClosureMSS.censusClosureRatios ∧
      ((x.1 : ℤ), (x.2 : ℤ)) ∉ CensusRows.ratiosAll := by decide +kernel

/-- None of them is in `leanClosed`. -/
theorem computationOnly192_not_leanClosed : ∀ x ∈ computationOnly192, ((x.1 : ℤ), (x.2 : ℤ)) ∉ leanClosed := by
  decide +kernel

/-- **Every pair of `CoverDescent.exceptions` is in `leanClosed` or in the list.** -/
theorem exceptions_cover : ∀ x ∈ CoverDescent.exceptions,
    ((x.1 : ℤ), (x.2 : ℤ)) ∈ leanClosed ∨ x ∈ computationOnly192 := by decide +kernel

/-- 114 pairs of `CoverDescent.exceptions` are in `leanClosed`: 119 + 114 = 233 census pairs with a Lean exclusion. -/
theorem exceptions_leanClosed_length :
    (CoverDescent.exceptions.filter fun x => decide (((x.1 : ℤ), (x.2 : ℤ)) ∈ leanClosed)).length = 114 := by
  decide +kernel

/-! ### The capstone -/

/-- One orientation: `|b + d|·n = |h + f|·m` with coprime `1 ≤ n < m ≤ 1000` puts `(m, n)` in
`CoverDescent.exceptions`. -/
theorem mem_exceptions {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    {m n : ℕ} (hn0 : 0 < n) (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m) : (m, n) ∈ CoverDescent.exceptions := by
  by_contra hex
  exact (no_mss_coverDescent hn0 hnm hm hcop hex a b c d e f g h i T hs hd).1 hr

/-- **The capstone for any list `L` that covers `CoverDescent.exceptions` together with `leanClosed`.** -/
theorem census_capstone_of_cover (L : List (ℕ × ℕ))
    (hL : ∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈ leanClosed ∨ x ∈ L)
    {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) : (m, n) ∈ L := by
  obtain ⟨-, hbd0, hhf0⟩ := facts_of_nodup hd
  -- `n ≠ 0`, since neither edge sum is `0`
  have hn0 : 0 < n := by
    refine Nat.pos_of_ne_zero fun h0 => ?_
    subst h0
    have hm0 : (m : ℤ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
    rcases hr with hr | hr
    · have h1 : |h + f| * (m : ℤ) = 0 := by rw [← hr]; simp
      rcases mul_eq_zero.mp h1 with h1 | h1
      · exact hhf0 (abs_eq_zero.mp h1)
      · exact hm0 h1
    · have h1 : |b + d| * (m : ℤ) = 0 := by rw [← hr]; simp
      rcases mul_eq_zero.mp h1 with h1 | h1
      · exact hbd0 (abs_eq_zero.mp h1)
      · exact hm0 h1
  -- the pair is one of the 306; the second orientation is the first for the square turned through 180°
  have hex : (m, n) ∈ CoverDescent.exceptions := by
    rcases hr with hr | hr
    · exact mem_exceptions hs hd hn0 hnm hm hcop hr
    · exact mem_exceptions (CensusRowsCensus.isMSS_rot180 hs) (CensusRowsCensus.nodup_rot180 hd) hn0 hnm hm
        hcop hr
  rcases hL (m, n) hex with h1 | h1
  · exfalso
    have H := no_mss_leanClosed _ h1 a b c d e f g h i T hs hd
    rcases hr with hr | hr
    · exact H.1 hr
    · exact H.2 hr
  · exact h1

/-- **The capstone**: a magic square of nine distinct squares whose edge ratio `|b + d| : |h + f|` is `m : n` or
`n : m`, with `m : n` in lowest terms and `n < m ≤ 1000`, has `(m, n)` in `computationOnly192`. -/
theorem census_capstone {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) : (m, n) ∈ computationOnly192 :=
  census_capstone_of_cover computationOnly192 exceptions_cover hs hd hnm hm hcop hr

/-- **The capstone with the ratio computed from the square.** Let `u = |b + d|` and `v = |h + f|` (natural numbers)
and `k = gcd(u, v)`. If `max(u, v) / k ≤ 1000`, then `(max(u, v) / k, min(u, v) / k)`, the census ratio of the square,
is in `computationOnly192`. (`u ≠ v` always holds here: `edge_sums_ne`; run 18, i18, after the review R18H, dropped
the hypothesis `u ≠ v` that K11's first version had.) -/
theorem census_capstone_ratio {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    (hm : max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000) :
    (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
      min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈ computationOnly192 := by
  have hne : (b + d).natAbs ≠ (h + f).natAbs := fun h0 => edge_sums_ne hs hd (by
    have e1 : (((b + d).natAbs : ℕ) : ℤ) = |b + d| := by simp
    have e2 : (((h + f).natAbs : ℕ) : ℤ) = |h + f| := by simp
    rw [← e1, ← e2, h0])
  obtain ⟨-, hbd0, -⟩ := facts_of_nodup hd
  have habs : ∀ x : ℤ, ((x.natAbs : ℕ) : ℤ) = |x| := fun x => by simp
  generalize hu : (b + d).natAbs = u at hne hm ⊢
  generalize hv : (h + f).natAbs = v at hne hm ⊢
  have hu0 : 0 < u := by
    rw [← hu]
    exact Int.natAbs_pos.mpr hbd0
  have hG : 0 < Nat.gcd u v := Nat.gcd_pos_of_pos_left (n := v) hu0
  obtain ⟨n', hn'⟩ := Nat.gcd_dvd_left u v
  obtain ⟨m', hm'⟩ := Nat.gcd_dvd_right u v
  have hcop := Nat.coprime_div_gcd_div_gcd hG
  generalize Nat.gcd u v = k at hn' hm' hcop hG hm ⊢
  subst hn' hm'
  rw [Nat.mul_div_cancel_left n' hG, Nat.mul_div_cancel_left m' hG] at hcop
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · -- `u < v`: the ratio is `m' : n'`, in the second orientation
    rw [max_eq_right hlt.le, Nat.mul_div_cancel_left m' hG] at hm
    rw [max_eq_right hlt.le, min_eq_left hlt.le, Nat.mul_div_cancel_left m' hG, Nat.mul_div_cancel_left n' hG]
    refine census_capstone hs hd (lt_of_mul_lt_mul_left hlt (Nat.zero_le k)) hm hcop.symm (Or.inr ?_)
    rw [← habs (b + d), ← habs (h + f), hu, hv]
    push_cast
    ring
  · -- `v < u`: the ratio is `n' : m'`, in the first orientation
    rw [max_eq_left hlt.le, Nat.mul_div_cancel_left n' hG] at hm
    rw [max_eq_left hlt.le, min_eq_right hlt.le, Nat.mul_div_cancel_left n' hG, Nat.mul_div_cancel_left m' hG]
    refine census_capstone hs hd (lt_of_mul_lt_mul_left hlt (Nat.zero_le k)) hm hcop (Or.inl ?_)
    rw [← habs (b + d), ← habs (h + f), hu, hv]
    push_cast
    ring

/-! ### Control -/

/-- **Without distinctness the capstone is false**: the square of roots `53 73 17 / 17 53 73 / 73 −17 53` (sum
8427, entries repeated) has `|b + d| : |h + f| = 90 : 56 = 45 : 28`, and `(45, 28)` is closed in Lean
(`CensusRows`), so it is not in the list. -/
theorem capstone_needs_distinct :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → ∀ m n : ℕ, n < m → m ≤ 1000 → Nat.Coprime m n →
      (|b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) → (m, n) ∈ computationOnly192 := by
  intro H
  have h1 := H 53 73 17 17 53 73 73 (-17) 53 8427 CensusRowsCensus.degenerate_45_28 45 28 (by norm_num)
    (by norm_num) (show Nat.gcd 45 28 = 1 by decide +kernel)
    (Or.inl (NoMSS195Census.abs_of_ratio (by norm_num) (by norm_num) (by norm_num)))
  exact absurd h1 (by decide +kernel)

/-- … and so is `census_capstone_ratio` (the same square: `u = 90`, `v = 56`, `gcd = 2`). -/
theorem capstone_ratio_needs_distinct :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
      max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000 →
      (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
        min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈ computationOnly192 := by
  intro H
  exact absurd (H 53 73 17 17 53 73 73 (-17) 53 8427 CensusRowsCensus.degenerate_45_28 (by decide +kernel))
    (by decide +kernel)

/-- **Weaker distinctness is not enough**: with `b² ≠ d²` and `h² ≠ f²` in place of `Nodup` (they give `b ≠ d`,
`b + d ≠ 0`, `h ≠ f`, `h + f ≠ 0`, more than the main library's census theorems assume) the capstone is false: the
same square `53 73 17 / 17 53 73 / 73 −17 53` (`b + d = 90`, `h + f = 56`, ratio `45 : 28`, closed in Lean). (Review
R18H.) -/
theorem capstone_needs_more_than_bd :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 → h ^ 2 ≠ f ^ 2 →
      ∀ m n : ℕ, n < m → m ≤ 1000 → Nat.Coprime m n →
      (|b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) → (m, n) ∈ computationOnly192 := by
  intro H
  have h1 := H 53 73 17 17 53 73 73 (-17) 53 8427 CensusRowsCensus.degenerate_45_28 (by norm_num) (by norm_num)
    45 28 (by norm_num) (by norm_num) (show Nat.gcd 45 28 = 1 by decide +kernel)
    (Or.inl (NoMSS195Census.abs_of_ratio (by norm_num) (by norm_num) (by norm_num)))
  exact absurd h1 (by decide +kernel)

end LeanRank.HeadlineCensus

#print axioms LeanRank.HeadlineCensus.facts_of_nodup
#print axioms LeanRank.HeadlineCensus.bh_df
#print axioms LeanRank.HeadlineCensus.edge_sums_ne
#print axioms LeanRank.HeadlineCensus.census_form_of_signed
#print axioms LeanRank.HeadlineCensus.no_mss_coverDescent
#print axioms LeanRank.HeadlineCensus.no_mss_nine
#print axioms LeanRank.HeadlineCensus.no_mss_leanClosed
#print axioms LeanRank.HeadlineCensus.computationOnly192_length
#print axioms LeanRank.HeadlineCensus.computationOnly192_nodup
#print axioms LeanRank.HeadlineCensus.computationOnly192_census
#print axioms LeanRank.HeadlineCensus.computationOnly192_disjoint
#print axioms LeanRank.HeadlineCensus.computationOnly192_not_leanClosed
#print axioms LeanRank.HeadlineCensus.exceptions_cover
#print axioms LeanRank.HeadlineCensus.exceptions_leanClosed_length
#print axioms LeanRank.HeadlineCensus.mem_exceptions
#print axioms LeanRank.HeadlineCensus.census_capstone_of_cover
#print axioms LeanRank.HeadlineCensus.census_capstone
#print axioms LeanRank.HeadlineCensus.census_capstone_ratio
#print axioms LeanRank.HeadlineCensus.capstone_needs_distinct
#print axioms LeanRank.HeadlineCensus.capstone_ratio_needs_distinct
#print axioms LeanRank.HeadlineCensus.capstone_needs_more_than_bd
