import LeanRank.HeadlineCensus

/-!
# Headline: what the Lean code of this repository proves (start reading here)

Written by an AI model (k11, run 18; revised by i18 after the separate review R18H,
`reviews/review_r18h.md`), not read by a person.

**The problem.** Is there a 3 × 3 magic square whose nine entries are distinct perfect squares? It is open, and
nothing here answers it. Write the square as

```
a² b² c²
d² e² f²
g² h² i²
```

with integer roots `a, …, i` and magic sum `T`.

**The definition everything rests on.** `MagicSquareOfSquares.IsMSS a b c d e f g h i T` (main library,
`MagicSquareOfSquares/Defs.lean`) says that the three rows, the three columns and the two diagonals of this array
all sum to `T`; `isMSS_iff` states exactly that, line by line. The nine entries are distinct when
`[a ^ 2, b ^ 2, …, i ^ 2].Nodup` (`Distinct` below). `lean_rank/` compiles `Defs.lean` and the other main-library
modules it uses from the same source files (`srcDir = ".."` in `lean_rank/lakefile.toml`) with its own toolchain
(Lean v4.36.0, Mathlib v4.36.0; the main library is built with Lean v4.33.1), so every theorem below is about the
same definition `IsMSS`, compiled a second time, not a copy of it; no script or other program links the two
libraries.

**The edge ratio.** The census studies `|b + d| : |h + f|`, the two sums of the edge roots next to the corners `a`
and `i`, written in lowest terms `m : n` with `n < m` (in either order, since turning the square through 180°
swaps the two sums). For coprime `1 ≤ n < m ≤ 1000` (304,191 pairs) the main library excludes every pair but 425 by
congruences (`IsMSS.ratio_ne_of_le_1000`), and 119 of the 425 by a descent (`IsMSS.ratio_ne_of_coverDescent`).
Of the other 306, Lean theorems of `lean_rank/` exclude 114: the nine pairs of the second-descent chains (one name
each below), six by `CensusClosureMSS.no_mss_census` and 99 by `CensusRowsCensus.no_mss_rows_census`. The
remaining 192 (`HeadlineCensus.computationOnly192`) have no Lean exclusion; the census closes them by computations
outside Lean (PARI/GP, Sage with eclib, Magma, and derivations read by no person; `LEDGER.md`, tier B;
`docs/CENSUS_TABLE.md`, one row each).

**The capstone** (`census_capstone`): in a magic square of nine distinct squares whose edge ratio is `m : n` in
lowest terms with `n < m ≤ 1000`, the pair `(m, n)` is one of those 192 (`census_capstone_ratio`: the same with the
ratio computed from the square). So, in Lean, the ratios up to 1000 are reduced to the 192 pairs that only
computation closes; the census closes those by computations outside Lean (tier B), not here. Nothing is claimed for
ratios with `m > 1000`. The ratio `1 : 1` (`|b + d| = |h + f|`, not a census pair) cannot occur with nine distinct
squares (`edge_sums_ne`: with `b² + h² = d² + f²` and `b + d ≠ 0`, `|b + d| = |h + f|` forces `b = ±f`, so `b² = f²`), so
every magic square of nine distinct squares whose census ratio has `m ≤ 1000` is covered (`census_capstone_ratio`).

All the theorems of this file and of `HeadlineCensus.lean` use the standard axioms only (`propext`,
`Classical.choice`, `Quot.sound`; the `#print axioms` lines at the end). What must be trusted: the Lean v4.36.0
kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` at 2164fb5 (pinned in `lean_rank/lakefile.toml`). The kernel
checks proofs, not that a statement says what is meant: read `isMSS_iff`, `Distinct` and the statement of
`census_capstone` against the problem. M. Stoll's Mordell–Weil theorem (the
`EllipticCurves` library) is used in some proofs as a library theorem, not assumed. Forged variants that must fail:
`lean_rank/scripts/HeadlineForge.lean` (K11) and `lean_rank/scripts/R18hForge.lean` (the review R18H).
-/

namespace LeanRank.Headline

open MagicSquareOfSquares

/-- **The definition, written out**: `IsMSS` is the eight line sums. -/
theorem isMSS_iff {a b c d e f g h i T : ℤ} :
    IsMSS a b c d e f g h i T ↔
      a ^ 2 + b ^ 2 + c ^ 2 = T ∧ d ^ 2 + e ^ 2 + f ^ 2 = T ∧ g ^ 2 + h ^ 2 + i ^ 2 = T ∧
      a ^ 2 + d ^ 2 + g ^ 2 = T ∧ b ^ 2 + e ^ 2 + h ^ 2 = T ∧ c ^ 2 + f ^ 2 + i ^ 2 = T ∧
      a ^ 2 + e ^ 2 + i ^ 2 = T ∧ c ^ 2 + e ^ 2 + g ^ 2 = T := by
  constructor
  · exact CensusClosureMSS.lines
  · rintro ⟨r₁, r₂, r₃, c₁, c₂, c₃, dg, ad⟩
    unfold IsMSS
    exact ⟨r₁, r₂, r₃, c₁, c₂, c₃, dg, ad⟩

/-- The nine entries `a², …, i²` are pairwise distinct. -/
abbrev Distinct (a b c d e f g h i : ℤ) : Prop :=
  [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup

/-! ### The nine pairs of the second-descent chains, in the census form, one name each

`no_mss_ratio_m_n`: no magic square of nine distinct squares has `|b + d| : |h + f|` equal to `m : n` or to `n : m`.
Each is the pair of the existing theorems named in its proof (`…_abs`, `…_abs_rev`); nothing new is proved here. -/

theorem no_mss_ratio_195_28 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 28 ≠ |h + f| * 195 ∧ |h + f| * 28 ≠ |b + d| * 195 :=
  ⟨NoMSS195Census.no_mss_195_28_abs hs hd, NoMSS195Census.no_mss_195_28_abs_rev hs hd⟩

theorem no_mss_ratio_223_167 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 167 ≠ |h + f| * 223 ∧ |h + f| * 167 ≠ |b + d| * 223 :=
  ⟨NoMSS195Census.no_mss_223_167_abs hs hd, NoMSS195Census.no_mss_223_167_abs_rev hs hd⟩

theorem no_mss_ratio_991_263 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 263 ≠ |h + f| * 991 ∧ |h + f| * 263 ≠ |b + d| * 991 :=
  ⟨NoMSS991Census.no_mss_991_263_abs hs hd, NoMSS991Census.no_mss_991_263_abs_rev hs hd⟩

theorem no_mss_ratio_627_364 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 364 ≠ |h + f| * 627 ∧ |h + f| * 364 ≠ |b + d| * 627 :=
  ⟨NoMSS991Census.no_mss_627_364_abs hs hd, NoMSS991Census.no_mss_627_364_abs_rev hs hd⟩

theorem no_mss_ratio_719_161 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 161 ≠ |h + f| * 719 ∧ |h + f| * 161 ≠ |b + d| * 719 :=
  ⟨NoMSS719Census.no_mss_719_161_abs hs hd, NoMSS719Census.no_mss_719_161_abs_rev hs hd⟩

theorem no_mss_ratio_440_279 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 279 ≠ |h + f| * 440 ∧ |h + f| * 279 ≠ |b + d| * 440 :=
  ⟨NoMSS719Census.no_mss_440_279_abs hs hd, NoMSS719Census.no_mss_440_279_abs_rev hs hd⟩

theorem no_mss_ratio_861_620 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 620 ≠ |h + f| * 861 ∧ |h + f| * 620 ≠ |b + d| * 861 :=
  ⟨NoMSS861Final.no_mss_861_620_abs hs hd, NoMSS861Final.no_mss_861_620_abs_rev hs hd⟩

theorem no_mss_ratio_609_200 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 200 ≠ |h + f| * 609 ∧ |h + f| * 200 ≠ |b + d| * 609 :=
  ⟨NoMSS809Closed.no_mss_609_200_abs hs hd, NoMSS809Closed.no_mss_609_200_abs_rev hs hd⟩

theorem no_mss_ratio_809_409 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * 409 ≠ |h + f| * 809 ∧ |h + f| * 409 ≠ |b + d| * 809 :=
  ⟨NoMSS809Closed.no_mss_809_409_abs hs hd, NoMSS809Closed.no_mss_809_409_abs_rev hs hd⟩

/-! ### The three families, in the census form -/

/-- **The main library's census, in the census form**: no ratio `m : n` (coprime, `1 ≤ n < m ≤ 1000`) outside the 306
pairs of `CoverDescent.exceptions`; by congruences (`IsMSS.ratio_ne_of_le_1000`) outside the 425 census pairs and by
the cover descent (`IsMSS.ratio_ne_of_coverDescent`) for 119 of them. Those main-library theorems assume only `b ≠ d`
and `h + f ≠ 0` and state the signed `(b + d)·n ≠ (h + f)·m`; this form assumes nine distinct squares. -/
theorem no_mss_coverDescent {m n : ℕ} (hn0 : 0 < n) (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hex : (m, n) ∉ CoverDescent.exceptions) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| * n ≠ |h + f| * m ∧ |h + f| * n ≠ |b + d| * m :=
  HeadlineCensus.no_mss_coverDescent hn0 hnm hm hcop hex a b c d e f g h i T hs hd

/-- The six pairs `(4,3), (7,1), (12,5), (24,7), (17,7), (31,17)` of `CensusClosure`. -/
theorem no_mss_censusClosure {p : ℤ × ℤ} (hp : p ∈ CensusClosureMSS.censusClosureRatios) {a b c d e f g h i T : ℤ}
    (hs : IsMSS a b c d e f g h i T) (hd : Distinct a b c d e f g h i) :
    |b + d| * p.2 ≠ |h + f| * p.1 ∧ |h + f| * p.2 ≠ |b + d| * p.1 :=
  HeadlineCensus.census_form_of_signed (CensusClosureMSS.no_mss_census p hp) a b c d e f g h i T hs hd

/-- The 144 pairs of `CensusRows` (rank 0 of an elliptic curve, in Lean; 125 of them have `m ≤ 1000`). -/
theorem no_mss_censusRows {p : ℤ × ℤ} (hp : p ∈ CensusRows.ratiosAll) {a b c d e f g h i T : ℤ}
    (hs : IsMSS a b c d e f g h i T) (hd : Distinct a b c d e f g h i) :
    |b + d| * p.2 ≠ |h + f| * p.1 ∧ |h + f| * p.2 ≠ |b + d| * p.1 :=
  CensusRowsCensus.no_mss_rows_census p hp a b c d e f g h i T hs hd

/-! ### The capstone -/

/-- **The ratio `1 : 1` does not occur**: with nine distinct squares, `|b + d| ≠ |h + f|` (review R18H). -/
theorem edge_sums_ne {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) : |b + d| ≠ |h + f| :=
  HeadlineCensus.edge_sums_ne hs hd

/-- **The census, reduced in Lean to 192 pairs.** A magic square of nine distinct squares whose edge ratio `|b + d| : |h + f|` is `m : n` or
`n : m`, with `m, n` coprime and `n < m ≤ 1000`, has `(m, n)` among the 192 pairs of `computationOnly192`. -/
theorem census_capstone {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i) {m n : ℕ} (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
    (hr : |b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) :
    (m, n) ∈ HeadlineCensus.computationOnly192 :=
  HeadlineCensus.census_capstone hs hd hnm hm hcop hr

/-- **The same, with the ratio computed from the square**: `u = |b + d|`, `v = |h + f|`, `k = gcd(u, v)`; if
`max(u, v) / k ≤ 1000`, the pair `(max(u, v) / k, min(u, v) / k)` is among the 192 (`u ≠ v` always: `edge_sums_ne`). -/
theorem census_capstone_ratio {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : Distinct a b c d e f g h i)
    (hm : max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000) :
    (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
      min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈
      HeadlineCensus.computationOnly192 :=
  HeadlineCensus.census_capstone_ratio hs hd hm

/-- **The list**: 192 distinct census pairs, none in `CoverDescent.ratios` or in `leanClosed` (the pairs a Lean theorem
of `lean_rank/` excludes), and with `leanClosed` they cover the 306 pairs of `CoverDescent.exceptions` (`decide +kernel`
in `HeadlineCensus`; `scripts/check_counts.py` compares the list with the census data). -/
theorem computationOnly192_facts : HeadlineCensus.computationOnly192.length = 192 ∧
    HeadlineCensus.computationOnly192.Nodup ∧
    (∀ x ∈ HeadlineCensus.computationOnly192, x ∈ G1.exceptions1000 ∧ x ∉ CoverDescent.ratios ∧
      ((x.1 : ℤ), (x.2 : ℤ)) ∉ HeadlineCensus.leanClosed) ∧
    (∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈ HeadlineCensus.leanClosed ∨
      x ∈ HeadlineCensus.computationOnly192) :=
  ⟨HeadlineCensus.computationOnly192_length, HeadlineCensus.computationOnly192_nodup,
    fun x hx => ⟨HeadlineCensus.computationOnly192_census x hx, (HeadlineCensus.computationOnly192_disjoint x hx).1,
      HeadlineCensus.computationOnly192_not_leanClosed x hx⟩, HeadlineCensus.exceptions_cover⟩

/-- **Control**: without distinctness the capstone is false (`HeadlineCensus.capstone_needs_distinct`). -/
theorem census_capstone_needs_distinct :
    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → ∀ m n : ℕ, n < m → m ≤ 1000 → Nat.Coprime m n →
      (|b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) → (m, n) ∈ HeadlineCensus.computationOnly192 :=
  HeadlineCensus.capstone_needs_distinct

end LeanRank.Headline

#print axioms LeanRank.Headline.isMSS_iff
#print axioms LeanRank.Headline.no_mss_ratio_195_28
#print axioms LeanRank.Headline.no_mss_ratio_223_167
#print axioms LeanRank.Headline.no_mss_ratio_991_263
#print axioms LeanRank.Headline.no_mss_ratio_627_364
#print axioms LeanRank.Headline.no_mss_ratio_719_161
#print axioms LeanRank.Headline.no_mss_ratio_440_279
#print axioms LeanRank.Headline.no_mss_ratio_861_620
#print axioms LeanRank.Headline.no_mss_ratio_609_200
#print axioms LeanRank.Headline.no_mss_ratio_809_409
#print axioms LeanRank.Headline.no_mss_coverDescent
#print axioms LeanRank.Headline.no_mss_censusClosure
#print axioms LeanRank.Headline.no_mss_censusRows
#print axioms LeanRank.Headline.edge_sums_ne
#print axioms LeanRank.Headline.census_capstone
#print axioms LeanRank.Headline.census_capstone_ratio
#print axioms LeanRank.Headline.computationOnly192_facts
#print axioms LeanRank.Headline.census_capstone_needs_distinct
