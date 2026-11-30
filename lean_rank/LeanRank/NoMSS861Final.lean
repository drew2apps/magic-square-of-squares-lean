import LeanRank.NoMSS861Census
import LeanRank.Descent861

/-!
# `861 : 620`, unconditionally

Written by an AI model (k10, run 17), not read by a person. Since the third decision of run 17 the census counts
`(861,620)` as closed on the census forms here, `no_mss_861_620_abs`, `no_mss_861_620_abs_rev`
(`docs/DECISIONS.md` §3; separate Lean reviews r17m, r17n: hold).

The theorems of `NoMSS861.lean` and `NoMSS861Census.lean` with their hypothesis `hrank` (rank 0 of
`E0 = E1Rank.Wc 2289517201409088004 1384466520307932706250913766056326404`) discharged by builder K8's
`LeanRank.Descent861.finrank_E861` (run 17, branch `run17_k8` a10ab35, `Descent861.lean` with `GaussDescent.lean`; a full
2-descent over `ℚ × ℚ(i)`, certificates checked by the kernel; GitHub run 46345617266). One
Lean environment, standard axioms only. No hypotheses: M. Stoll's Mordell–Weil theorem, used by the rank-0 step and by
the torsion step (`CensusClosure.isOfFinAddOrder_of_finrank`), is a theorem of the library `EllipticCurves`.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS861Final

/-- **The rational points of `E0`**: `O` and `(0, 0)`. -/
theorem points_861 (P : LeanRank.SecondDescent861.E0.Point) : P = 0 ∨ P = LeanRank.SecondDescent861.T0 :=
  SecondDescent861.points_861 Descent861.finrank_E861 P

/-- **A rational solution `t` of the five-form system at `861 : 620` is `1` or `−1`.** -/
theorem fullSquares_861_620 {t : ℚ} (h : G1.FullSquares 861 620 t) : t = 1 ∨ t = -1 :=
  NoMSS861.fullSquares_861_620 Descent861.finrank_E861 h

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 861 : 620`.** -/
theorem no_mss_861_620 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 620 ≠ (h + f) * 861 :=
  NoMSS861.no_mss_861_620 Descent861.finrank_E861 hs hd

/-- **The census form**: no magic square of nine distinct squares has `|b + d| : |h + f| = 861 : 620`. -/
theorem no_mss_861_620_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 620 ≠ |h + f| * 861 :=
  NoMSS861Census.no_mss_861_620_abs Descent861.finrank_E861 hs hd

/-- … nor `|b + d| : |h + f| = 620 : 861`. -/
theorem no_mss_861_620_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 620 ≠ |b + d| * 861 :=
  NoMSS861Census.no_mss_861_620_abs_rev Descent861.finrank_E861 hs hd

/-- The weak form, unconditionally: only `b² ≠ d²` and `b² ≠ f²` are used. -/
theorem no_mss_861_620_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hbd2 : b ^ 2 ≠ d ^ 2) (hbf2 : b ^ 2 ≠ f ^ 2) : (b + d) * 620 ≠ (h + f) * 861 :=
  NoMSS861Census.no_mss_861_620_weak Descent861.finrank_E861 hs hbd2 hbf2

/-- The other pairing of edges, `(d + h) : (f + b) = 861 : 620` (the square turned through 90°). -/
theorem no_mss_861_620_rot90_weak {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hdh : d ^ 2 ≠ h ^ 2) (hdb : d ^ 2 ≠ b ^ 2) : (d + h) * 620 ≠ (f + b) * 861 :=
  NoMSS861Census.no_mss_861_620_rot90_weak Descent861.finrank_E861 hs hdh hdb

end LeanRank.NoMSS861Final

#print axioms LeanRank.NoMSS861Final.points_861
#print axioms LeanRank.NoMSS861Final.fullSquares_861_620
#print axioms LeanRank.NoMSS861Final.no_mss_861_620
#print axioms LeanRank.NoMSS861Final.no_mss_861_620_abs
#print axioms LeanRank.NoMSS861Final.no_mss_861_620_abs_rev
#print axioms LeanRank.NoMSS861Final.no_mss_861_620_weak
#print axioms LeanRank.NoMSS861Final.no_mss_861_620_rot90_weak
