# r12e: Fisher's pairings on the three 2-isogenies of the curve of (440,279) and (719,161) (run 13, 28 November 2026, UTC)

Written by an AI model (the conductor's integrator, I13); not read by a person. `NOTES_R12E.md`, `e_theta.py`,
`explore_common.py`, the hints and `explore/` are the long-running AI session's round 12b, priority E (checkpoint 2),
committed unchanged apart from the banner line of `NOTES_R12E.md` and, since run 15, a note there on PARI versions. Reviewed by a separate hostile AI agent (z18;
`reviews/review_z18.md`, its checks in `../../../reviews/checks/z18/`; also z20, part 3), not by a person. **Experiment, not
counted; tier C.** Nothing here changes the census: (440,279) and (719,161) stay open.

**The claim.** For `E1: y² = x(x + 161²)(x − 719²)`, Fisher's `Θ₄` is non-zero for both 2-isogenies to the curves with
torsion ℤ/4 (`φ2`, kernel `(0,0)`: `Θ₄(719, 521) = 1/2`; `φ1`, kernel `(−161², 0)`: `Θ₄(521, ∓719) = 1/2`), so `rank
E1(ℚ) ≤ dim S₅ + dim S′₅ − 2 = 0` without `L(E,1)` and without Magma; the third 2-isogeny stays at 2 (it needs `Θ₅`).

**Verdict (z18): holds with gaps.** Status: computed (exact), conditional on Fisher 2017 (Theorem 2.1, Theorem 3.1,
the §2 rank identity, the §3 pairing formula, Lemma 7.1 and Theorems 7.3–7.4, as the repository implements them) and
on written arguments read by no person; tier C, beside (not instead of) the `L`-value route of
`SECOND_DESCENT_CHAIN.md` step 7. Reproduced under PARI 2.17.4 (`e_theta.py` 48 s, `--negative` 3 s: 7 of 7 refused).
It is the same code as `../theta4_440_279/` (both on `scripts/census/g1_full/`, this one through
`../../census_extended/fisher_pairings_rank_one_rows/t11_lib.py`) in the other orientation of each isogeny; the two agree, as theory requires (see that
folder's note). "By `φ1` and by `φ2` independently" means "separately: two isogenies, the same code".

**A gap the session's notes do not state, closed by the review.** Here `C4` is a torsor under `E1`, which has full
rational 2-torsion, and the working curve's `b` is a square, so the repository's step "`[B] ∈ E′(ℚ)[2] = {0, T′}` (`b`
is not a square)" does not apply; the check (I4) shows only `[B] ≠ 0`. That `[B]` is the generator of the kernel of
`Jac C4 → Jac C3` follows from (I1): the norm of `g0` to `C3′` is a constant times `(δ3/δ1)²`, so `π_*[B] = 0` (a
written argument of reviewer z18, not read by a person; it is Fisher's Theorem 7.4 for this `g0`). A computed local
test (`../../../reviews/checks/z18/check_B_class.py`) also excludes the one wrong kernel point whose Selmer group contains the
class. The same remark belongs in the docstring of `scripts/census/g1_full/rank_fisher_theta4.py` (not changed in this run).
The review adds a vanishing control in this orientation (`../../../reviews/checks/z18/ctrl_B_orient.py`: the rank-2 curve `y² = x(x
+ 17)(x − 9)`, 13 level-4 curves, all 0).

**Corrections to `NOTES_R12E.md`** (not applied to the session's file). "There, the torsors are those of E, with full
2-torsion, and (19) holds" is half wrong: the level-3 curves are torsors under `E_T` (one rational point of order 2;
the repository's step (4) holds, the two cone pairs lie over different quadratic fields), and the level-4 curves are
torsors under `E`, which has full rational 2-torsion. "Hypothesis (19) fails on the E side": it is `rank_fisher5`'s
step (4) that refuses those (a split case that Fisher's (19) allows and the repository does not treat). "Lemma 2.2
gives 1 + 1 − 2" holds with `n = 3` and `S′₆ ⊂ S′₅`, or from the §2 identity and the filtrations. The status sentence
should read: conditional on Fisher's Theorem 2.1, Theorem 3.1, the §3 pairing formula, Lemma 7.1 and Theorems 7.3–7.4
as the repository implements them, on the written arguments of `rank_fisher_theta4.py` (evenness of `div g0`, good
reduction outside the place set) and, in this orientation, on `[B]` being the kernel point (z18's norm argument).

**Gaps.** Fisher's paper read through a fetch tool (v1 only); one implementation, run twice; the written arguments
above; no rank-0 control with a predicted 0.
