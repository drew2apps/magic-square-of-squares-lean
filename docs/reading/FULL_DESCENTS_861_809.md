Written with Claude (an AI model) for this project. A draft cover page, a stub (run 17, 30 November 2026); nothing
has been sent to anyone. No new mathematics: it points to the existing proofs.

# Reader packet (f): the full 2-descents of run 17, and the exclusions at 861:620, 809:409, 609:200

## The statements

Tier A (kernel-checked), run 17, not in a release. The counted theorems (`lean_rank/LeanRank/NoMSS861Final.lean`,
`lean_rank/LeanRank/NoMSS809Closed.lean`), each with the hypotheses of packet (a)
(`hs : IsMSS a b c d e f g h i T`, `hd : [a ^ 2, …, i ^ 2].Nodup`, integers of any sign):

```lean
theorem no_mss_861_620_abs … : |b + d| * 620 ≠ |h + f| * 861    -- and …_abs_rev: |h + f| * 620 ≠ |b + d| * 861
theorem no_mss_809_409_abs … : |b + d| * 409 ≠ |h + f| * 809    -- and …_abs_rev
theorem no_mss_609_200_abs … : |b + d| * 200 ≠ |h + f| * 609    -- and …_abs_rev
```

They rest on two rank-0 theorems with no hypothesis, proved by a full 2-descent (`Wc a b` is `y² = x³ + ax² + bx`):

```lean
theorem Descent861.finrank_E861 :   -- over ℚ × ℚ(i)
    Module.finrank ℤ (Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Point = 0
theorem Descent809.finrank_E809 :   -- over ℚ × ℚ(√2)
    Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0
```

The census counts the three ratios as closed on the theorems above, by the owner's third decision of 30 November 2026
(`docs/DECISIONS.md` §3): 425 listed, 425 closed, 0 open.

## What the kernel did, and what is left to the reader

As in packets (a) and (e): the kernel checked the whole argument in one environment (`lean_rank/`), standard axioms
only; the descent tables and the certificates were found by programs (build agents K8, K9) and checked by the kernel.
Left to the reader: that the statements say what the census means; the trusted base (`docs/DECISIONS.md` §3, "What
must be trusted": Lean v4.36.0, Mathlib v4.36.0, M. Stoll's `EllipticCurves` 2164fb5 with its Mordell–Weil theorem and
`card_range_μ`); that the build is the one checked (CI's job `rank`, `REPRODUCE.md`).

## Files to read, in order (a first list; times not estimated)

| # | File | What |
|---|---|---|
| 1 | `docs/DECISIONS.md` §3 | What is counted, the grounds, the parts that carry most weight |
| 2 | `lean_rank/LeanRank/GaussDescent.lean`, `Descent861.lean` | The descent over `ℚ × ℚ(i)`: the map `Ψ`, stage 1 (`stage1`, `check1_ok`), stage 2 (`stage2`, `check2_ok`), `#im μ ≤ 3`, `finrank_E861` |
| 3 | `lean_rank/LeanRank/Sqrt2Descent.lean`, `Descent809.lean` | The same over `ℚ × ℚ(√2)` (`pyth2`, the real places, the squares modulo 64), `finrank_E809` |
| 4 | `lean_rank/LeanRank/SecondDescent861.lean` (`points_861`, `core_861`), `NoMSS861.lean`, `NoMSS861Census.lean`, `NoMSS861Final.lean` | The chain at 861:620 (local step: `CensusCertificates.class_861_620`, packet (a)) |
| 5 | `MagicSquareOfSquares/CensusLocalStep5At809.lean`; `lean_rank/LeanRank/SecondDescent809.lean` (`points_809`, `core_809`), `NoMSS809.lean`, `NoMSS809Final.lean`, `NoMSS809Closed.lean` | The chain at 809:409 and its partner 609:200 (the checker: packet (e)) |
| 6 | `reviews/review_r17n.md`, `reviews/review_r17m.md` | The separate Lean reviews (R17N: the descents, with its own exact Selmer groups; R17M: verdicts K10-0 to K10-6, K9-0 to K9-6) |

## Known gaps

From `LEDGER.md` and reviews R17M, R17N: nothing here has been peer-reviewed; R17N's gaps were wording only (fixed in
run 17); the stub has no reading-time estimates and was not tested on a reader.
