Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator R092 for release 0.9.2, from the research of 7–8 December 2026, its four separate AI reviews and the referee REF010. Not checked by a person.

# The surface W in one page (release 0.9.2; tier D)

If one edge ratio of a 3×3 magic square of squares obeys the corner law (`m² + n²` a square or twice a square), the
square is a rational point of the surface **W**: Gaussian integers `τ, σ` for which the four corner norms
`N(Z1), …, N(Z4)` are squares. Everything below is **tier D** and none of it is counted; each line names its row of
[LEDGER.md, section "The surface W"](../LEDGER.md#the-surface-w-research-of-78-december-2026-release-092-tier-d-not-counted),
which says what it rests on and what the reviews found. Status words: "computed", "given …", "under H"; never "proved".

## 1. Known without further hypotheses

- **The reduction to W** is the case `c = 1` of [G1_FULL_SYSTEM.md](G1_FULL_SYSTEM.md), already in Lean (tier A:
  `IsMSS.primitive_factorization`, `IsMSS.two_mul_norms_isSquare`); the Gaussian form of W and the identification of
  each fibre `F_τ` with the census five-form system are new to this repository (tier D). Row "The surface W and its fibres".
- **The corner law is one condition** (`(2e + z2 + z8)(2e + z4 + z6)` a square or twice a square), and it holds for every magic square of squares exactly when no admissible
  twisted surface `W_k` has a rational point; Lemma L1 and Lemma P are AI-written proofs (tier D). Row "The corner law,
  the twisted surfaces `W_k` and Lemma P".
- **Conjecture J is false**: an explicit pair passes all 30 symbols. Row "Negative results".

## 2. Under Schinzel's Hypothesis H

- The hypothesis (3′) of the **Fermat closure** is false, and law A fails on the fake 2-Selmer set of infinitely many
  fibres (round 16's M4-H, given its unreviewed inputs); so the closure is a remark, not a route. Row "Negative results".
- The same mechanism is expected to give non-empty fake Selmer sets on some fibres of `W_k`; not computed. Row
  "The corner law, the twisted surfaces `W_k` and Lemma P".

## 3. Given ranks or quoted theorems

- **Theorem 1(d) and 1(d)^k**: if `core(dm)` (resp. `core(dmk)`) is not a congruent number, the class `e = d` occurs at
  no non-degenerate point of `F_τ` (resp. of `W_k`); given Najman's torsion theorem (tier E). Row "Theorem 1(d) and 1(d)^k".
- **Theorem 108**: on each of the 108 rank-1 fibres with `r ≤ 40` the degenerate class is the 8 degenerate points;
  **Theorem 108-ρ**: the same for every primitive `τ` with `ρ*` in [0.06, 0.891125] that satisfies two per-fibre rank
  hypotheses (whether infinitely many do is not known); 467 of the 575 rank-one classes likewise (466 of the 574 boxed classes plus the hunted class `(1047+644i, 17)`), the other 108 modulo
  the estimate `C0*` (an estimate by sampling and a sketch, not proved). Given the quoted theorems of tier E (Silverman, Thuillier, Baker–Payne–Rabinoff, ABBR, Chan) and
  certified ball arithmetic. Row "Theorem 108 and Theorem 108-ρ".
- **Theorem E1234** (rank 0 of two twists) is blind on the class (1, 1). Row "Negative results".
- Theorem T and Corollary F are special cases of X8's step C, weaker than the route XF-8 + R3 (with "either twist" Corollary F would close 431 of the 737 fibres with `r ≤ 60` instead of 78; row "X8, step C uniform";
  [NOVELTY.md](NOVELTY.md) §2.19).

## 4. Computed only

| What | Range | Row |
|---|---|---|
| fibres with only the points `t1t2 = 0` | the 37 fibres `0 < s < r ≤ 13`, `r − s` odd (23 by a quotient of rank 0; 13 by Demjanenko–Manin and `13 + 10i` by rank 0 of `E12`; these 14 are census ratios already closed) | The surface W and its fibres |
| laws A, B on the fake 2-Selmer set | 202,861 fibres, `r ≤ 1000` (not uniform) | Round 14, XF-8 (pointer); Negative results |
| `W_k`: fake 2-Selmer set empty | 62,513 fibres (`k = 5233`, `r ≤ 300`; 2753, `r ≤ 200`; 3761, 12377, `r ≤ 100`; 1513, `r ≤ 60`); not evidence for a uniform law | The corner law, … `W_k` … |
| no non-degenerate point of W | `r, p ≤ 300` (2,065,702,500 pairs) and Census A, `max(r, p) ≤ 1600`: inside L2′'s box, re-checks | Searches and censuses of W |
| no point along Mordell–Weil lattices | Censuses B, C: 1,085 fibre-class boxes; the degenerate class on 108 + 62 fibres | Searches and censuses of W |
| level-2 (quartic) descent on `V_T`: no obstruction, so the level-2 law is not forced | `p = 5233, 3761, 12377, 27409` | Negative results |
| rank two, assuming `C0*` | 49 fibres to `\|γ2\| < 2^334` or `2^101`; 147 classes to `2^61`; no finiteness statement | Searches and censuses of W |

## What this is not

No new Lean, no census count change (425 listed, 425 closed, 0 open; 293 with Lean, 132 on computations only), no
change to an earlier statement. As far as is known it is **not a route to a proof**: the Fermat closure's hypothesis is
false under Hypothesis H, the `W_k` census is not evidence for a uniform law, and at rank two there is no archimedean
box. Much of it was already in this repository under other names ([NOVELTY.md](NOVELTY.md) §2.19).

**More:** the programs and what to rerun, [experiments/exceptional_locus/surface_w/](../experiments/exceptional_locus/surface_w/README.md);
the research record, [history/surface_w_2026-12-08/](../history/surface_w_2026-12-08/README.md); the reviews,
[reviews/](../reviews/README.md) (review_closure, review_r3c, rev010_A, rev010_B, REF010); labels,
[RESULTS_INDEX.md](RESULTS_INDEX.md) (R-092-SW-…); outputs not committed, [OUTPUTS.md](OUTPUTS.md).
