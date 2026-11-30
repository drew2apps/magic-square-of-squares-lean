import LeanRank.NoMSS809Final
import LeanRank.Descent809

/-!
# `809 : 409` and `609 : 200`, unconditionally

Written by an AI model (k9, run 17), not read by a person. Since the third decision of run 17 the census counts
`(809,409)` and `(609,200)` as closed on the census forms here, `no_mss_809_409_abs`, `no_mss_809_409_abs_rev`,
`no_mss_609_200_abs`, `no_mss_609_200_abs_rev` (`docs/DECISIONS.md` §3; separate Lean reviews r17m, r17n: hold).

The theorems of `NoMSS809Final.lean` with their one hypothesis `hrank` (rank 0 of
`E′ : y² = x(x² + 3729952748x + 286616173619549764)`) discharged by K8's `LeanRank.Descent809.finrank_E809`
(a full 2-descent over `ℚ × ℚ(√2)`, kernel-checked; branch `run17_k8`, commit cf1081f, file
`lean_rank/LeanRank/Descent809.lean` with `Sqrt2Descent.lean`, `GaussDescent.lean`, copied unchanged). The local
step is the certificate of `MagicSquareOfSquares/CensusLocalStep5At809.lean` (already used by `NoMSS809Final`).
One Lean environment (lean_rank, Lean v4.36.0), standard axioms only, **no hypotheses**.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS809Closed

/-- **Rank 0 of `E′`** (K8's theorem), in the form of the chain's `hrank`. -/
theorem hrank_809 :
    Module.finrank ℤ (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Point = 0 :=
  LeanRank.Descent809.finrank_E809

/-- **A rational solution `t` of the five-form system at `809 : 409` is `0`.** -/
theorem fullSquares_809_409 {t : ℚ} (h : G1.FullSquares 809 409 t) : t = 0 :=
  NoMSS809Final.fullSquares_809_409 hrank_809 h

/-- **A rational solution `t` of the five-form system at `609 : 200` is `1` or `−1`.** -/
theorem fullSquares_609_200 {t : ℚ} (h : G1.FullSquares 609 200 t) : t = 1 ∨ t = -1 :=
  NoMSS809Final.fullSquares_609_200 hrank_809 h

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 809 : 409`.** -/
theorem no_mss_809_409 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 409 ≠ (h + f) * 809 :=
  NoMSS809Final.no_mss_809_409 hrank_809 hs hd

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 609 : 200`.** -/
theorem no_mss_609_200 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 200 ≠ (h + f) * 609 :=
  NoMSS809Final.no_mss_609_200 hrank_809 hs hd

/-- **The census form at `809 : 409`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 809 : 409`. -/
theorem no_mss_809_409_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 409 ≠ |h + f| * 809 :=
  NoMSS809Final.no_mss_809_409_abs hrank_809 hs hd

/-- … nor `|b + d| : |h + f| = 409 : 809`. -/
theorem no_mss_809_409_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 409 ≠ |b + d| * 809 :=
  NoMSS809Final.no_mss_809_409_abs_rev hrank_809 hs hd

/-- **The census form at `609 : 200`**: no magic square of nine distinct squares has
`|b + d| : |h + f| = 609 : 200`. -/
theorem no_mss_609_200_abs {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |b + d| * 200 ≠ |h + f| * 609 :=
  NoMSS809Final.no_mss_609_200_abs hrank_809 hs hd

/-- … nor `|b + d| : |h + f| = 200 : 609`. -/
theorem no_mss_609_200_abs_rev {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    |h + f| * 200 ≠ |b + d| * 609 :=
  NoMSS809Final.no_mss_609_200_abs_rev hrank_809 hs hd

/-- **The rational points of `y² = x(x − 4800683664)(x − 2659221832)`**: `O` and the three points of order `2`. -/
theorem points_809 (P : (LeanRank.RankZeroGen.curve 4800683664 2659221832).Point) :
    ∃ i, SecondDescent809.pts i = P :=
  NoMSS809Final.points_809 hrank_809 P

end LeanRank.NoMSS809Closed

#print axioms LeanRank.NoMSS809Closed.hrank_809
#print axioms LeanRank.NoMSS809Closed.fullSquares_809_409
#print axioms LeanRank.NoMSS809Closed.fullSquares_609_200
#print axioms LeanRank.NoMSS809Closed.no_mss_809_409
#print axioms LeanRank.NoMSS809Closed.no_mss_609_200
#print axioms LeanRank.NoMSS809Closed.no_mss_809_409_abs
#print axioms LeanRank.NoMSS809Closed.no_mss_809_409_abs_rev
#print axioms LeanRank.NoMSS809Closed.no_mss_609_200_abs
#print axioms LeanRank.NoMSS809Closed.no_mss_609_200_abs_rev
#print axioms LeanRank.NoMSS809Closed.points_809
