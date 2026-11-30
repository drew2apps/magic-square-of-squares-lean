Written by an AI model (i17f), not read by a person. A draft cover page, a stub (run 17, 30 November 2026); nothing
has been sent to anyone. No new mathematics: it points to the existing proofs.

# Reader packet (e): the five-class local step, and the exclusions at 991:263, 627:364, 719:161, 440:279

## The statements

Tier A (kernel-checked), run 17, not in a release. The counted theorems (`lean_rank/LeanRank/NoMSS991Census.lean`,
`lean_rank/LeanRank/NoMSS719Census.lean`), each with the hypotheses of packet (a)
(`hs : IsMSS a b c d e f g h i T`, `hd : [a ^ 2, …, i ^ 2].Nodup`, integers of any sign):

```lean
theorem no_mss_991_263_abs … : |b + d| * 263 ≠ |h + f| * 991    -- and …_abs_rev: |h + f| * 263 ≠ |b + d| * 991
theorem no_mss_627_364_abs … : |b + d| * 364 ≠ |h + f| * 627    -- and …_abs_rev
theorem no_mss_719_161_abs … : |b + d| * 161 ≠ |h + f| * 719    -- and …_abs_rev
theorem no_mss_440_279_abs … : |b + d| * 279 ≠ |h + f| * 440    -- and …_abs_rev
```

The step they need beyond packet (a), `MagicSquareOfSquares/CensusLocalStep5.lean`, `cls_of_entryCls5`: for a
certificate `e` with `entryCls5 masks e rules roots = true`, and coprime `u, v` at which the five norms of the chain are
squares, there are positive classes `d0, d8, d4, dL, dU` (`d4 ∈ {1, 2}`, the class of `γ4 = u + iv`) making the five
forms Gaussian squares, and every rule of the certificate whose `c4` is `d4` holds for them. The census counts the four
ratios as closed on the theorems above, by the owner's decision of 30 November 2026 (`docs/DECISIONS.md` §2); since
a third decision the same day (§3; packet (f)) the census is 425 listed, 425 closed, 0 open. The same checker, with
K9's certificate `CensusLocalStep5At809.class5_809_409`, is the local step at 809:409 (packet (f)).

## What the kernel did, and what is left to the reader

As in packet (a): the kernel checked the whole argument in one environment (`lean_rank/`), standard axioms only; the
certificates were found by programs (`scripts/census_local_step5/gen_cert5.py`, K1's generators of run 16) and checked
by the kernel. Left to the reader: that the statements say what the census means; the trusted base (`docs/DECISIONS.md`
§2, "What must be trusted"); that the build is the one checked (CI's job `rank`, `REPRODUCE.md`).

## Files to read, in order (a first list; times not estimated)

| # | File | What |
|---|---|---|
| 1 | `docs/DECISIONS.md` §2 | What is counted, the grounds, the three parts that carry most weight |
| 2 | `experiments/research-pairing/nine_ratios_routes/NR_LEMMA.md` (finding F1); `experiments/research-pairing/x9_plain_descent_routes/LEANABLE_ROUTES.md` | Why a fifth class is needed; X9's case split `t = 0` / `t = ∞` |
| 3 | `MagicSquareOfSquares/CensusLocalStep5.lean` (`class4_cases`, `exists_rec5`, `rules_of_boxesCls5`, `cls_of_entryCls5`) | The checker and its soundness |
| 4 | `MagicSquareOfSquares/CensusLocalStep5At991.lean`, `CensusLocalStep5At719.lean`; `scripts/census_local_step5/gen_cert5.txt` | The two certificates; the generator's record of the boxes left and of the forged variants |
| 5 | `lean_rank/LeanRank/NoMSS991.lean` (the swap `five_swap`, `not_both_odd`), `SecondDescent991.lean` (`points_991`, `core_991`), `NoMSS991Final.lean` | 991:263 and its partner 627:364 |
| 6 | `lean_rank/LeanRank/SecondDescent719.lean` (`zero_of_VQ0`, `zero_of_VQinf`), `NoMSS719.lean` | 719:161 and its partner 440:279 |
| 7 | `lean_rank/LeanRank/RankZero991.lean` (`finrank_C991`), `RankZero719.lean` (`Einv719_finite`, `Einf719_finite`) | Rank 0 (K1, run 16) |
| 8 | `reviews/review_r17m.md` | The separate Lean review (verdicts K6-1 to K6-11, K5-1 to K5-9) |

## Known gaps

From `LEDGER.md` and review R17M: no person has read anything here; no separate review has read K1's rank-0
certificate checkers line by line; the stub has no reading-time estimates and was not tested on a reader.
