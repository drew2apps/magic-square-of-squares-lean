-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Rows1
import LeanRank.QF78.Rows2
import LeanRank.QF78.Rows3
import LeanRank.QF78.Rows4
import LeanRank.QF78.Rows5
import LeanRank.QF78.Rows6
import LeanRank.QF78.Rows7
import LeanRank.QF78.Rows8
import LeanRank.QF78.Rows9
import LeanRank.QF78.Rows10
import LeanRank.QF78.Rows11
import LeanRank.HeadlineCensus

/-!
# The QF78 batches in the census's form, and the census capstone with 132 pairs

Written by an AI model (LR78); not read by a person. No count changes here: the census counts are the owner's
decision.

The eleven batches `Rows1`–`Rows11` exclude, for a magic square of nine distinct squares (`IsMSS` with
`[a², …, i²].Nodup`), the edge ratio `(b + d) : (h + f) = m : n` for the pairs of their lists `ratios` (`no_mss_batch`).
As `CensusRowsCensus` does for the batches of `CensusRows` (with its lemmas `isMSS_neg_hf`, `isMSS_rot180`), this
module gives the census's form, `|b + d| : |h + f|` in either order (`no_mss_qf78_census`), and checks the lists
against the census in Lean: the 60 pairs with `m ≤ 1000` are census pairs of `computationOnly192`
(`ratiosQF78_census`). Then the census capstone of `HeadlineCensus` (a magic square of nine distinct squares whose
census ratio is `m : n` with `n < m ≤ 1000` has `(m, n)` in `computationOnly192`) is sharpened to the 132 pairs of
`computationOnly192` that are not ratios of the batches (`census_capstone_qf78`).
-/

open MagicSquareOfSquares

namespace LeanRank.QF78.Census

/-- The ratios of the eleven batches (60 census pairs and 12 ratios with `m > 1000`, outside the census). -/
def ratiosQF78 : List (ℤ × ℤ) :=
  Rows1.ratios ++ (Rows2.ratios ++ (Rows3.ratios ++ (Rows4.ratios ++ (Rows5.ratios ++ (Rows6.ratios ++
    (Rows7.ratios ++ (Rows8.ratios ++ (Rows9.ratios ++ (Rows10.ratios ++ Rows11.ratios)))))))))

/-- **No `IsMSS` with nine distinct entries has edge ratio `(b + d) : (h + f)` in `ratiosQF78`.** -/
theorem no_mss_qf78 : ∀ p ∈ ratiosQF78, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 := by
  intro p hp
  simp only [ratiosQF78, List.mem_append] at hp
  rcases hp with hp | hp | hp | hp | hp | hp | hp | hp | hp | hp | hp
  · exact Rows1.no_mss_batch p hp
  · exact Rows2.no_mss_batch p hp
  · exact Rows3.no_mss_batch p hp
  · exact Rows4.no_mss_batch p hp
  · exact Rows5.no_mss_batch p hp
  · exact Rows6.no_mss_batch p hp
  · exact Rows7.no_mss_batch p hp
  · exact Rows8.no_mss_batch p hp
  · exact Rows9.no_mss_batch p hp
  · exact Rows10.no_mss_batch p hp
  · exact Rows11.no_mss_batch p hp

/-- `no_mss_qf78` for the square with `h, f` negated: `(b + d)·n ≠ −(h + f)·m`. -/
theorem no_mss_qf78_neg : ∀ p ∈ ratiosQF78, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ -(h + f) * p.1 := by
  intro p hp a b c d e f g h i T hs hd
  have := no_mss_qf78 p hp a b c d e (-f) g (-h) i T (CensusRowsCensus.isMSS_neg_hf hs)
    (CensusRowsCensus.nodup_neg_hf hd)
  intro h1
  apply this
  linear_combination h1

/-- **The census form**: `|b + d| : |h + f|` is not a ratio of the list. -/
theorem no_mss_qf78_abs : ∀ p ∈ ratiosQF78, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * p.2 ≠ |h + f| * p.1 := by
  intro p hp a b c d e f g h i T hs hd h1
  have hpos := no_mss_qf78 p hp a b c d e f g h i T hs hd
  have hneg := no_mss_qf78_neg p hp a b c d e f g h i T hs hd
  rcases abs_cases (b + d) with ⟨e1, -⟩ | ⟨e1, -⟩ <;> rcases abs_cases (h + f) with ⟨e2, -⟩ | ⟨e2, -⟩ <;>
    rw [e1, e2] at h1
  · exact hpos h1
  · exact hneg h1
  · exact hneg (by linear_combination -h1)
  · exact hpos (by linear_combination -h1)

/-- **The other orientation** (`|h + f| : |b + d|`), by the square turned through 180°. -/
theorem no_mss_qf78_abs_rev : ∀ p ∈ ratiosQF78, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |h + f| * p.2 ≠ |b + d| * p.1 := by
  intro p hp a b c d e f g h i T hs hd
  exact no_mss_qf78_abs p hp i h g f e d c b a T (CensusRowsCensus.isMSS_rot180 hs)
    (CensusRowsCensus.nodup_rot180 hd)

/-- **Both orientations of the census form** together. -/
theorem no_mss_qf78_census : ∀ p ∈ ratiosQF78, ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      |b + d| * p.2 ≠ |h + f| * p.1 ∧ |h + f| * p.2 ≠ |b + d| * p.1 :=
  fun p hp a b c d e f g h i T hs hd =>
    ⟨no_mss_qf78_abs p hp a b c d e f g h i T hs hd, no_mss_qf78_abs_rev p hp a b c d e f g h i T hs hd⟩

/-! ### The list against the census -/

/-- The ratios are coprime with `0 < n < m`, without repetition. -/
theorem ratiosQF78_coprime : ratiosQF78.all (fun p => decide (0 < p.2 ∧ p.2 < p.1 ∧ p.1.gcd p.2 = 1)) = true ∧
    ratiosQF78.Nodup := by
  decide +kernel

/-- **60 census pairs** (`m ≤ 1000`), each in `computationOnly192` (the pairs the census closed by computations
only), and 12 ratios with `m > 1000`. -/
theorem ratiosQF78_census :
    (ratiosQF78.filter (fun p => decide (p.1 ≤ 1000))).length = 60 ∧
    (ratiosQF78.filter (fun p => decide (p.1 ≤ 1000))).all
      (fun p => decide ((p.1.toNat, p.2.toNat) ∈ HeadlineCensus.computationOnly192)) = true ∧
    (ratiosQF78.filter (fun p => decide (1000 < p.1))).length = 12 := by
  decide +kernel

/-- The pairs of `computationOnly192` that are not ratios of the batches. -/
def computationOnly132 : List (ℕ × ℕ) :=
  HeadlineCensus.computationOnly192.filter (fun q => decide (((q.1 : ℤ), (q.2 : ℤ)) ∉ ratiosQF78))

theorem computationOnly132_length : computationOnly132.length = 132 := by decide +kernel

/-- **The census capstone with the 132 pairs.** If a 3×3 magic square of nine distinct squares has edge ratio
`|b + d| : |h + f|` equal to `m : n` or `n : m`, coprime, `n < m ≤ 1000`, then `(m, n)` is one of the 132 pairs of
`computationOnly132`. -/
theorem census_capstone_qf78 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
    {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) : (m, n) ∈ computationOnly132 := by
  have h192 := HeadlineCensus.census_capstone hs hd hnm hm hcop hr
  unfold computationOnly132
  rw [List.mem_filter]
  refine ⟨h192, ?_⟩
  simp only [decide_eq_true_eq]
  intro hq
  have hc := no_mss_qf78_census ((m : ℤ), (n : ℤ)) hq a b c d e f g h i T hs hd
  rcases hr with hr | hr
  · exact hc.1 hr
  · exact hc.2 hr

/-! Non-vacuity: `(49, 31)` is a ratio of the batches and is not in `computationOnly132`; `(127, 97)`, an L-value
row, is in it. -/

example : ((49 : ℤ), (31 : ℤ)) ∈ ratiosQF78 ∧ (49, 31) ∉ computationOnly132 ∧ (127, 97) ∈ computationOnly132 := by
  decide +kernel

end LeanRank.QF78.Census

#print axioms LeanRank.QF78.Census.no_mss_qf78
#print axioms LeanRank.QF78.Census.no_mss_qf78_neg
#print axioms LeanRank.QF78.Census.no_mss_qf78_abs
#print axioms LeanRank.QF78.Census.no_mss_qf78_abs_rev
#print axioms LeanRank.QF78.Census.no_mss_qf78_census
#print axioms LeanRank.QF78.Census.ratiosQF78_coprime
#print axioms LeanRank.QF78.Census.ratiosQF78_census
#print axioms LeanRank.QF78.Census.computationOnly132_length
#print axioms LeanRank.QF78.Census.census_capstone_qf78
