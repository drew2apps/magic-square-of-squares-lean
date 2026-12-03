import LeanRank.NoMSS195
import LeanRank.RankZero195

/-!
# `195 : 28` and `223 : 167`, unconditionally

Written by an AI model (k2, run 16), not read by a person. Since run 16 the census counts `(195,28)` and
`(223,167)` as closed on `no_mss_195_28`, `no_mss_223_167` below, by the repository owner's decision
(`docs/DECISIONS.md`; `LEDGER.md`: tier A, counted in the census).

The theorems of `NoMSS195.lean` with their hypothesis `hrank` (rank `0` of `y² = x(x − 77618)(x − 49729)`)
discharged by L4's `LeanRank.RankZero195.finrank_195_28` (a 2-descent through the `x − T` map, certificate checked by
the kernel). One Lean environment, standard axioms only. No hypotheses: M. Stoll's Mordell–Weil theorem, which the
rank-0 step uses, is a theorem of the library `EllipticCurves` (proved there, standard axioms), not a hypothesis here.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS195Final

/-- **A rational solution `t` of the five-form system at `195 : 28` is `0`, `1` or `−1`.** -/
theorem fullSquares_195_28 {t : ℚ} (h : G1.FullSquares 195 28 t) : t = 0 ∨ t = 1 ∨ t = -1 :=
  NoMSS195.fullSquares_195_28 RankZero195.finrank_195_28 h

/-- **A rational solution `t` of the five-form system at `223 : 167` is `0`.** -/
theorem fullSquares_223_167 {t : ℚ} (h : G1.FullSquares 223 167 t) : t = 0 :=
  NoMSS195.fullSquares_223_167_zero RankZero195.finrank_195_28 h

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 195 : 28`.** -/
theorem no_mss_195_28 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 28 ≠ (h + f) * 195 :=
  NoMSS195.no_mss_195_28 RankZero195.finrank_195_28 hs hd

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 223 : 167`.** -/
theorem no_mss_223_167 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 167 ≠ (h + f) * 223 :=
  NoMSS195.no_mss_223_167 RankZero195.finrank_195_28 hs hd

/-- **The rational points of `y² = x(x − 77618)(x − 49729)`**: `O` and the three points of order `2`. -/
theorem points_195 (P : (LeanRank.RankZeroGen.curve 77618 49729).Point) :
    ∃ i, SecondDescent195.pts i = P :=
  SecondDescent195.points_195 RankZero195.finrank_195_28 P

end LeanRank.NoMSS195Final

#print axioms LeanRank.NoMSS195Final.fullSquares_195_28
#print axioms LeanRank.NoMSS195Final.fullSquares_223_167
#print axioms LeanRank.NoMSS195Final.no_mss_195_28
#print axioms LeanRank.NoMSS195Final.no_mss_223_167
#print axioms LeanRank.NoMSS195Final.points_195
