import LeanRank.CensusRows
import MagicSquareOfSquares.G1Census1000
import MagicSquareOfSquares.CoverDescentTable

/-!
# K7's census closures (`CensusRows.no_mss_rows`) in the census's form `|b + d| : |h + f|`

Written by an AI model (i17g, run 17), not read by a person. The statements and proofs are those of the run-17
separate Lean review r17o (an AI agent; its controls file, not in the repository; GitHub run 46349438654), moved here
with the namespace `LeanRank.CensusRowsCensus`; `no_mss_rows_census` (both orientations together) is added, and the
unused second branch of `nodup_rot180` is removed. No census count changes with this file (the 125 census pairs of
the list are already counted closed).

`CensusRows.no_mss_rows` states the *signed* ratio of the labelled square, roots of any sign:
`(b + d)·n ≠ (h + f)·m` for every pair `(m, n)` of the list `CensusRows.ratiosAll` (144 pairs). The census's ratio is
`|b + d| : |h + f|` in lowest terms, in either order (`docs/OVERVIEW.md`, "Conditions on the edge roots"). This file
states that form; the statements of `CensusRows.lean` are unchanged.

* `no_mss_rows_neg`, `no_mss_rows_abs`, `no_mss_rows_abs_rev`, `no_mss_rows_census`: the census forms. They follow
  from `no_mss_rows` by negating `h, f` (the squares do not change) and by turning the square through 180°
  (`i h g / f e d / c b a`) for the other orientation.
* `ratiosAll_coprime`, `ratiosAll_census`, `ratiosAll_le_1000_length`, `ratiosAll_partners`, `ratiosAll_not_left`,
  `ratiosAll_coverDescent`: the list against the census, in Lean: the 125 entries with `m ≤ 1000` are pairs of
  `G1.exceptions1000`; each of the 19 entries with `m > 1000` has its partner `(m + n) : (m − n)` (lowest terms) in
  the list with `m ≤ 1000`; none of the 157 pairs that the census leaves after rank 0
  (`scripts/g1_full/open_pairs_1000.txt`, copied here as `leftByRank0`, the same 157 pairs in the same order) is in
  the list; 26 entries are already in the main library's cover-descent table `CoverDescent.ratios`
  (`IsMSS.ratio_ne_of_coverDescent`).
* Non-vacuity: `nodup_needed`, without distinctness the statement of `no_mss_rows` is false (the degenerate square
  `degenerate_45_28` at 45:28).

Forged variants, each of which must fail: `lean_rank/scripts/CensusRowsCensusForge.lean` (review r17o's X1–X15).
-/

namespace LeanRank.CensusRowsCensus

open MagicSquareOfSquares LeanRank.CensusRows

theorem isMSS_neg_hf {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS a b c d e (-f) g (-h) i T := by
  unfold IsMSS at *
  rw [neg_sq, neg_sq]
  exact hs

theorem nodup_neg_hf {a b c d e f g h i : ℤ}
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, (-f) ^ 2, g ^ 2, (-h) ^ 2, i ^ 2].Nodup := by
  rw [neg_sq, neg_sq]
  exact hd

theorem isMSS_rot180 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    IsMSS i h g f e d c b a T := by
  unfold IsMSS at *
  obtain ⟨r₁, r₂, r₃, c₁, c₂, c₃, dg, ad⟩ := hs
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith, by linarith,
    by linarith⟩

theorem nodup_rot180 {a b c d e f g h i : ℤ}
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    [i ^ 2, h ^ 2, g ^ 2, f ^ 2, e ^ 2, d ^ 2, c ^ 2, b ^ 2, a ^ 2].Nodup := by
  exact List.nodup_reverse.mpr hd

/-- `no_mss_rows` for the square with `h, f` negated: `(b + d)·n ≠ −(h + f)·m`. -/
theorem no_mss_rows_neg : ∀ p ∈ ratiosAll, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ -(h + f) * p.1 := by
  intro p hp a b c d e f g h i T hs hd
  have := no_mss_rows p hp a b c d e (-f) g (-h) i T (isMSS_neg_hf hs) (nodup_neg_hf hd)
  intro h1
  apply this
  linear_combination h1

/-- **The census form**: `|b + d| : |h + f|` is not a ratio of the list. -/
theorem no_mss_rows_abs : ∀ p ∈ ratiosAll, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * p.2 ≠ |h + f| * p.1 := by
  intro p hp a b c d e f g h i T hs hd h1
  have hpos := no_mss_rows p hp a b c d e f g h i T hs hd
  have hneg := no_mss_rows_neg p hp a b c d e f g h i T hs hd
  rcases abs_cases (b + d) with ⟨e1, -⟩ | ⟨e1, -⟩ <;> rcases abs_cases (h + f) with ⟨e2, -⟩ | ⟨e2, -⟩ <;>
    rw [e1, e2] at h1
  · exact hpos h1
  · exact hneg h1
  · exact hneg (by linear_combination -h1)
  · exact hpos (by linear_combination -h1)

/-- **The other orientation** (`|h + f| : |b + d|`), by the square turned through 180°. -/
theorem no_mss_rows_abs_rev : ∀ p ∈ ratiosAll, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |h + f| * p.2 ≠ |b + d| * p.1 := by
  intro p hp a b c d e f g h i T hs hd
  exact no_mss_rows_abs p hp i h g f e d c b a T (isMSS_rot180 hs) (nodup_rot180 hd)

/-- **Both orientations of the census form** together. -/
theorem no_mss_rows_census : ∀ p ∈ ratiosAll, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * p.2 ≠ |h + f| * p.1 ∧ |h + f| * p.2 ≠ |b + d| * p.1 :=
  fun p hp a b c d e f g h i T hs hd =>
    ⟨no_mss_rows_abs p hp a b c d e f g h i T hs hd, no_mss_rows_abs_rev p hp a b c d e f g h i T hs hd⟩

/-! ### The list against the census -/

/-- The partner `(m + n) : (m − n)` in lowest terms. -/
def partner (p : ℤ × ℤ) : ℤ × ℤ :=
  ((p.1 + p.2) / ((p.1 + p.2).gcd (p.1 - p.2) : ℤ), (p.1 - p.2) / ((p.1 + p.2).gcd (p.1 - p.2) : ℤ))

theorem ratiosAll_coprime : ratiosAll.all (fun p => decide (0 < p.2 ∧ p.2 < p.1 ∧ p.1.gcd p.2 = 1)) = true := by
  decide +kernel

theorem ratiosAll_census : (ratiosAll.filter (fun p => decide (p.1 ≤ 1000))).all
    (fun p => decide ((p.1.toNat, p.2.toNat) ∈ G1.exceptions1000)) = true := by
  decide +kernel

theorem ratiosAll_le_1000_length : (ratiosAll.filter (fun p => decide (p.1 ≤ 1000))).length = 125 := by
  decide +kernel

theorem ratiosAll_partners : (ratiosAll.filter (fun p => decide (1000 < p.1))).all
    (fun p => decide (partner p ∈ ratiosAll ∧ (partner p).1 ≤ 1000)) = true := by
  decide +kernel

/-- The 157 pairs left by congruences and rank-0 quotients (`scripts/g1_full/open_pairs_1000.txt`). -/
def leftByRank0 : List (ℤ × ℤ) := [(320, 289), (388, 287), (423, 332), (427, 320), (540, 239), (541, 476),
  (560, 33), (593, 527), (609, 31), (664, 301), (675, 101), (724, 325), (724, 665), (740, 539), (747, 107),
  (755, 91), (773, 192), (779, 301), (784, 391), (788, 487), (820, 799), (828, 173), (836, 745), (840, 83),
  (864, 151), (889, 320), (899, 724), (920, 371), (923, 757), (935, 416), (964, 541), (965, 363), (965, 581),
  (988, 27), (15, 8), (21, 20), (23, 7), (41, 1), (72, 65), (91, 60), (99, 20), (117, 44), (119, 79), (137, 7),
  (151, 31), (156, 133), (161, 73), (176, 57), (187, 84), (195, 28), (209, 120), (220, 21), (223, 167),
  (233, 119), (241, 199), (247, 96), (253, 204), (255, 32), (264, 23), (271, 103), (273, 136), (287, 223),
  (287, 241), (289, 23), (329, 89), (340, 189), (343, 151), (351, 280), (377, 336), (396, 203), (399, 40),
  (408, 145), (409, 137), (416, 87), (420, 341), (425, 168), (439, 359), (440, 279), (457, 49), (460, 429),
  (465, 368), (476, 93), (483, 44), (493, 276), (503, 329), (520, 231), (527, 439), (529, 151), (552, 385),
  (553, 263), (569, 383), (572, 315), (572, 555), (593, 257), (599, 193), (608, 105), (609, 200), (612, 35),
  (627, 364), (631, 71), (644, 333), (647, 577), (660, 259), (667, 156), (672, 185), (680, 111), (684, 37),
  (700, 429), (713, 41), (713, 503), (719, 161), (721, 647), (736, 273), (741, 580), (751, 289), (759, 280),
  (760, 39), (761, 79), (769, 217), (777, 464), (779, 660), (780, 451), (783, 56), (791, 569), (799, 721),
  (809, 409), (812, 645), (823, 511), (833, 97), (836, 123), (839, 727), (840, 559), (857, 487), (861, 620),
  (868, 765), (884, 387), (887, 257), (889, 31), (899, 60), (900, 301), (912, 215), (919, 401), (920, 129),
  (924, 893), (928, 585), (937, 167), (945, 248), (957, 124), (959, 713), (959, 839), (960, 799), (975, 448),
  (977, 311), (987, 884), (989, 660), (991, 263), (992, 705)]

theorem leftByRank0_length : leftByRank0.length = 157 := by decide +kernel

theorem ratiosAll_not_left : ratiosAll.all (fun p => decide (p ∉ leftByRank0)) = true := by
  decide +kernel

/-- 26 entries of the list are already excluded in the main library by the cover-descent table. -/
theorem ratiosAll_coverDescent :
    (ratiosAll.filter (fun p => decide ((p.1.toNat, p.2.toNat) ∈ CoverDescent.ratios))).length = 26 := by
  decide +kernel

/-! ### Non-vacuity -/

/-- The degenerate square `53 73 17 / 17 53 73 / 73 −17 53` (sum `8427`, the trivial point of `45 : 28`). -/
theorem degenerate_45_28 : IsMSS 53 73 17 17 53 73 73 (-17) 53 8427 := by
  unfold IsMSS
  constructor <;> norm_num

/-- Without distinctness the statement of `no_mss_rows` is false. -/
theorem nodup_needed :
    ¬ ∀ p ∈ ratiosAll, ∀ a b c d e f g h i T : ℤ,
      IsMSS a b c d e f g h i T → (b + d) * p.2 ≠ (h + f) * p.1 := by
  intro H
  exact H (45, 28) (by decide +kernel) 53 73 17 17 53 73 73 (-17) 53 8427 degenerate_45_28 (by norm_num)

end LeanRank.CensusRowsCensus

#print axioms LeanRank.CensusRowsCensus.isMSS_neg_hf
#print axioms LeanRank.CensusRowsCensus.nodup_neg_hf
#print axioms LeanRank.CensusRowsCensus.isMSS_rot180
#print axioms LeanRank.CensusRowsCensus.nodup_rot180
#print axioms LeanRank.CensusRowsCensus.no_mss_rows_neg
#print axioms LeanRank.CensusRowsCensus.no_mss_rows_abs
#print axioms LeanRank.CensusRowsCensus.no_mss_rows_abs_rev
#print axioms LeanRank.CensusRowsCensus.no_mss_rows_census
#print axioms LeanRank.CensusRowsCensus.ratiosAll_coprime
#print axioms LeanRank.CensusRowsCensus.ratiosAll_census
#print axioms LeanRank.CensusRowsCensus.ratiosAll_le_1000_length
#print axioms LeanRank.CensusRowsCensus.ratiosAll_partners
#print axioms LeanRank.CensusRowsCensus.leftByRank0_length
#print axioms LeanRank.CensusRowsCensus.ratiosAll_not_left
#print axioms LeanRank.CensusRowsCensus.ratiosAll_coverDescent
#print axioms LeanRank.CensusRowsCensus.degenerate_45_28
#print axioms LeanRank.CensusRowsCensus.nodup_needed
