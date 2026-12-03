import LeanRank.NoMSS991
import LeanRank.RankZero991
import MagicSquareOfSquares.CensusLocalStep5At991

/-!
# `991 : 263` and `627 : 364`, unconditionally

Written by an AI model (k6, run 17), not read by a person. Since run 17 the census counts
`(991,263)` and `(627,364)` as closed on `no_mss_991_263`, `no_mss_627_364` below, in their census form
(`NoMSS991Census.lean`), by the repository owner's decision (`docs/DECISIONS.md`; `LEDGER.md`: tier A, counted in the census);
separate Lean review R17M (run 17): holds (`reviews/review_r17m.md`).

The theorems of `NoMSS991.lean` with their two hypotheses discharged:
* `hrank` (rank 0 of `C991 : y² = x(x − 42978642333)(x + 43697445792)`) by K1's
  `LeanRank.RankZero991.finrank_C991` (a full 2-descent certificate, `RankZeroCert3`, checked by the kernel);
* `hcls : Step3Case0` (the five-class local step, case `t = 0`) by `step3Case0_991`: K5's generic five-class
  checker (`CensusLocalStep5.lean`) with the certificate `e991five_ok` (`CensusLocalStep5At991.lean`) gives the
  class `263` of `α8` when `u` is even, and `NoMSS991.step3Case0_of_alpha8` turns it into the class `263` of
  `v⁴·Q₀(−iu/v)`.
One Lean environment (lean_rank, Lean v4.36.0), standard axioms only.
-/

open MagicSquareOfSquares

namespace LeanRank.NoMSS991Final

/-- **The local step, case `t = 0`, at `991 : 263`** (kernel-checked certificate). -/
theorem step3Case0_991 : NoMSS991.Step3Case0 :=
  NoMSS991.step3Case0_of_alpha8 fun _ _ hcop _ _ hF hu =>
    CoverDescent.class5_991_263_int hcop hF.1 hF.2.1 hF.2.2.1 hF.2.2.2.1 hF.2.2.2.2 hu

/-- **A rational solution `t` of the five-form system at `991 : 263` is `0`.** -/
theorem fullSquares_991_263 {t : ℚ} (h : G1.FullSquares 991 263 t) : t = 0 :=
  NoMSS991.fullSquares_991_263 RankZero991.finrank_C991 step3Case0_991 h

/-- **A rational solution `t` of the five-form system at `627 : 364` is `1` or `−1`.** -/
theorem fullSquares_627_364 {t : ℚ} (h : G1.FullSquares 627 364 t) : t = 1 ∨ t = -1 :=
  NoMSS991.fullSquares_627_364 RankZero991.finrank_C991 step3Case0_991 h

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 991 : 263`.** -/
theorem no_mss_991_263 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 263 ≠ (h + f) * 991 :=
  NoMSS991.no_mss_991_263 RankZero991.finrank_C991 step3Case0_991 hs hd

/-- **No magic square of nine distinct squares has edge ratio `(b + d) : (h + f) = 627 : 364`.** -/
theorem no_mss_627_364 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 364 ≠ (h + f) * 627 :=
  NoMSS991.no_mss_627_364 RankZero991.finrank_C991 step3Case0_991 hs hd

/-- **The rational points of `y² = x(x − 42978642333)(x + 43697445792)`**: `O` and the three points of
order `2`. -/
theorem points_991 (P : (LeanRank.RankZeroGen.curve 42978642333 (-43697445792)).Point) :
    ∃ i, SecondDescent991.pts i = P :=
  SecondDescent991.points_991 RankZero991.finrank_C991 P

end LeanRank.NoMSS991Final

#print axioms LeanRank.NoMSS991Final.step3Case0_991
#print axioms LeanRank.NoMSS991Final.fullSquares_991_263
#print axioms LeanRank.NoMSS991Final.fullSquares_627_364
#print axioms LeanRank.NoMSS991Final.no_mss_991_263
#print axioms LeanRank.NoMSS991Final.no_mss_627_364
#print axioms LeanRank.NoMSS991Final.points_991
