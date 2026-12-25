Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator R092 for release 0.9.2, from the research of 7–8 December 2026, its four separate AI reviews and the referee REF010; section 5 and the changes marked [rev_wildC] by INT094 (an AI model), 23 December 2026 (UTC), from the research of 22–23 December 2026 and its six separate AI reviews; the class censuses (three rows of section 4, the last paragraph of section 5) by INT095 (AI models), 24 December 2026 (UTC). Not checked by a person.

# The surface W in one page (release 0.9.2, and the research of 22–23 December 2026; tier D)

If one edge ratio of a 3×3 magic square of squares obeys the corner law (`m² + n²` a square or twice a square), the
square is a rational point of the surface **W**: Gaussian integers `τ, σ` for which the four corner norms
`N(Z1), …, N(Z4)` are squares. Everything below is **tier D** and none of it is counted; each line names its row of
[LEDGER.md, section "The surface W"](../LEDGER.md#the-surface-w-research-of-78-december-2026-release-092-tier-d-not-counted),
which says what it rests on and what the reviews found, and, for section 5, its rows in the section
["The surface W, continued"](../LEDGER.md#the-surface-w-continued-research-of-2223-december-2026-tier-d-not-counted).
Status words: "computed", "given …", "under H"; "proved" only in section 5, and there always "tier D: an AI-written
proof resting on quoted theorems", where a separate AI review found that it holds.

## 1. Known without further hypotheses

- **The reduction to W** is the case `c = 1` of [G1_FULL_SYSTEM.md](G1_FULL_SYSTEM.md), already in Lean (tier A:
  `IsMSS.primitive_factorization`, `IsMSS.two_mul_norms_isSquare`); the Gaussian form of W and the identification of
  each fibre `F_τ` with the census five-form system are new to this repository (tier D). Row "The surface W and its fibres".
- **The corner law is one condition** (`(2e + z2 + z8)(2e + z4 + z6)` a square or twice a square), and it holds for every magic square of squares exactly when no admissible
  twisted surface `W_k` has a rational point; Lemma L1 and Lemma P are AI-written proofs (tier D). Row "The corner law,
  the twisted surfaces `W_k` and Lemma P".
- **Conjecture J is false**: an explicit pair passes all 30 symbols. Row "Negative results".

## 2. Under Schinzel's Hypothesis H

- The hypothesis (3′) of the **Fermat closure** is false, and law A fails on the fake 2-Selmer set of infinitely
  many fibres (round 16's M4-H, given its unreviewed inputs). The closure needs only law B and A′ (hypothesis (3″)),
  which M4-H does not touch, but law B is expected to fail as well on infinitely many fibres `τ = 2qu + i` (a sketch
  with unchecked steps, computed on 17 fibres). So the closure is a remark, not a route. Row "Negative results".
  [rev_wildC, applied 23 December 2026]
- The same mechanism is expected to give non-empty fake Selmer sets on some fibres of `W_k`; not computed. Row
  "The corner law, the twisted surfaces `W_k` and Lemma P".

## 3. Given ranks or quoted theorems

- **Theorem 1(d) and 1(d)^k**: if `core(dm)` (resp. `core(dmk)`) is not a congruent number, the class `e = d` occurs at
  no non-degenerate point of `F_τ` (resp. of `W_k`); given Najman's torsion theorem (tier E). Row "Theorem 1(d) and 1(d)^k".
- **Theorem 108**: on each of the 108 rank-1 fibres with `r ≤ 40` the degenerate class is the 8 degenerate points;
  **Theorem 108-ρ**: the same for every primitive `τ` with `ρ*` in [0.06, 0.891125] that satisfies two per-fibre rank
  hypotheses (whether infinitely many do is not known); 467 of the 575 rank-one classes likewise (466 of the 574 boxed classes plus the hunted class `(1047+644i, 17)`), the other 108 modulo
  the estimate `C0*` (an estimate by sampling and a sketch, not proved; since 23 December 2026 Theorem 108-sym, section 5, bounds its archimedean part in closed form for every `ρ`, but the closure of these 108 classes with it is not reviewed). Given the quoted theorems of tier E (Silverman, Thuillier, Baker–Payne–Rabinoff, ABBR, Chan) and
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
| no class with `e = 1` (single-prime test, then the joint class test; also the `ρ` test alone) | 8,934 fibres with `r ≤ 10^7` that pass the 80 primes; 0 of 2,266,260 pairs | The class censuses of W |
| no mixed class (`e ≠ 1`, `f ≠ 1`) | 3,536,323,687 fibres, `13,001 ≤ r ≤ 118,000` and `125,001 ≤ r ≤ 139,000` (one program; 0.13 per cent re-run by a second), and 34,247,993 fibres with `r ≤ 13,000` (one run); 19 swap-class survivors, not mixed | The class censuses of W |
| no class on the twelve `W_k` of sign +1 | 480 chunks, `r` to 65,000 (617), 46,000 (2857), 39,000 (5233), 40,000 (the other nine chains), every `k` from `r = 1` (30 chunks of `r ≤ 10,000` for 617, 2857, 5233 run during the integration) | The class censuses of W |

## 5. Since 0.9.2: the degenerate classes (research of 22–23 December 2026)

Every item is **tier D**, and "proved" means: an AI-written proof resting on quoted theorems, which a separate AI
review (not peer review) found to hold. Rows of the section "The surface W, continued".

- **Theorem 108-sym** (proved, tier D; rev_c0sym: holds with gaps, fixes applied): for every primitive `τ` with
  `E_n(ℚ(i)) = ℤ[i]G + E[2]`, the degenerate class (through `E_n`) is exactly the 8 degenerate points. The archimedean
  bound is now a closed form in `ρ`, checked against the threshold on 1,300 `ρ`-balls with two written tails; it
  replaces the certified `ρ`-intervals of Theorem 108-ρ. The hypothesis is per fibre and not known for infinitely many `τ`.
- **Theorem 108-f and Theorem P2** (proved, tier D; rev_108f: Theorem P2 holds, Theorem 108-f holds under its per-fibre hypothesis): the same for the class `f = 1`, through
  `E_e0`, with the exact local sup at 2. On the 331 primitive fibres with `r ≤ 40`, the degenerate classes are closed on
  207 (108 through `E_n`, 151 through `E_e0`); 124 are closed by neither CM curve.
- **Theorems C4 and 108-f^k** on the twisted surfaces `W_k` (C4 proved, tier D; 108-f^k proved under a per-fibre hypothesis and the unreviewed reduction of the report `wildD`, with gaps; rev_c4k): a forced Cassels–Tate pair closes the class `e = 1`, and 108-f^k the class `f = 1`,
  on single fibres of `W_k` (with `r ≤ 40`, 193 to 378 of 662 fibres for each of six `k`). They do not prove the corner law.
- **The parity laws R6, R4, R5** (proved, tier D; rev_parity): for every `τ` the root numbers of the non-CM pieces
  `M4a^±`, `M6^±` of the class cover multiply to −1, the sign coming from the prime 2; so no fibre is parity-blocked on this quadruple provided `μ_ℚ(i)(M4a) + μ_ℚ(i)(M6)` is even (computed: 4 + 6; proved: only the lower bounds 4 and 4). This is about parity only and bounds no
  rank. A caveat on a tool: PARI 2.17.4's `ellrootno(E, 2)` gives wrong signs for some curves with `v2(c6) ≥ 66`.
- **The M4a lower bound and the M4a box** (rev_parity, rev_b3box): both twists of `M4a` have rank ≥ 1 for every `τ`; the
  box form of a "Theorem 108-M4a" holds in exact algebra, with the reviewer's own uniform results (2-primary torsion,
  2-saturation, the exceptional set closed for every `τ`); the constants `C(τ)` are not computed, so it closes no fibre.
- **The swap `τ ↔ σ`** (argued, tier D; rev_wildC): B2 follows from A″ on the `σ`-fibres, which have slack; there are
  still infinitely many fibres.

**Coverage, as computed** (`r ≤ 40`; per-fibre hypotheses from PARI): the degenerate classes are closed on 207 of 331 fibres; 124 are not. Of the 64 of these on which both CM root numbers are +1, 51 have a route available through a non-CM factor (some `M4a` or `M6` twist of proved rank `μ − 1`) and none is closed: only 7 lie in the scope of the written reduction (both `M4a` twists of rank 1); 27 need an unwritten one-twist variant and 17 an `O(√h)` input for `M6`; 13 have no proved rank hypothesis on `M4a` or `M6`. The other 60 (an odd CM root number, but no CM curve meeting its theorem's hypothesis) were not examined by that count. A further report, not reviewed (`fib13`), finds 21 of these 60 also without such a route, so 34 fibres with `r ≤ 40`, not 13, have no route through `E_n`, `E_e0`, `M4a` or `M6`. It finds a route available on every fibre with `r ≤ 80` through the other factors of the class cover (`M4b`–`M4e`, multiplicity-one twists), none closed by it, and the share without a route through `E_n`, `E_e0`, `M4a` or `M6` grows with `r` in its samples (10.3% at `r ≤ 40`, 17.5% for `161 ≤ r ≤ 400`).

**What remains** for the degenerate classes is the statement **(U)**: on every fibre some factor of the class cover has rank exactly its forced value `μ − 1`, with the matching saturation hypothesis; and closure theorems with computed constants for the non-CM factors that (U) may supply (for `M4a` only the box form above, for `M6` and the others none). (U) is a rank upper bound for every
member of a family with unbounded conductor; no method known here proves it. The other classes, the rank-two fibres and
the corner law are untouched. **Nothing new is excluded for the magic square**: these results close some classes on
single fibres, never a whole fibre, and the fibres treated have `r ≤ 40`.

**Class censuses (24 December 2026, integration INT095; tier D, computed).** Three censuses test the fine classes
fibre by fibre at the 80 primes `l ≡ 1 (mod 4)` below 1000 (`experiments/exceptional_locus/surface_w/class_census/`):
the class `e = 1` on every fibre with `r ≤ 10^7`, the mixed classes on `1 ≤ r ≤ 118,000` (`r ≤ 13,000` run during the
integration) and `125,001 … 139,000`, and the twelve sign +1 surfaces `W_k` from `r = 1` to `r = 39,000 … 65,000`. None
leaves a class. They use, besides the six corner and edge classes, the two diagonal classes `ρ1`, `ρ2` (C. D. Long's
`A, B`). They are evidence in finite ranges, not a proof; the mixed census rests on one program except for 0.13 per cent
of its fibres.

**The sign law (24 December 2026, integration INT095; tier D: one AI-written proof of Theorem R, shared, and two of the rest, resting on quoted theorems).** C. D.
Long's `notes/diagonal-sign.md` (headed 12 December 2026, committed 13 December 2026 UTC) states the one-diagonal form of the sign −1 theorem below, under weaker hypotheses, and proves it by a third, elementary argument; no novelty is claimed. For `k` squarefree with every prime
`≡ 1 (mod 8)`, every rational point of `W_k` has `∏_{p|k}(2e/p)₄ = ∏_{p|k}(2f/p)₄ = ∏_{p|k}(2/p)₄` (Theorem R and Law R_k),
and when this product is −1 the surface `W_k` has no rational point, even with only one diagonal's corners required to be
squares (`experiments/exceptional_locus/surface_w/twists_sign/`). So a magic square of squares has corner class `c = 1` or
`c` of sign +1; the `c` this adds are those with `(c/7) = (c/31) = (c/47) = 1`. There is one written proof of Theorem R, shared, and two written proofs of the rest: one goes through the trace to `E_core(d·t1t2·k)` and Cassels' local
constancy (C4_d), the other through an explicit Brauer class `Γ′_d` on the class covers, without Cassels' formula; so the
second is a second proof of the half that needs Cassels, not of Theorem R. At sign +1 the law excludes only the covers
with `(d/k)₄ = −1`, and on W there is no sign law. Row "The sign law for the twisted surfaces `W_k`".

## 6. What is open, stated exactly

The three statements about W and the twisted surfaces `W_k` that would exclude every 3×3 magic square of nine distinct
squares, given rows of `LEDGER.md` at tiers A and D, with what each rests on; and what the theorems claimed in December
2026 would give (finitely many squares, quoted at tier E; nothing on whether one exists):
[SURFACE_W_OPEN.md](SURFACE_W_OPEN.md). No method is known for any of the three statements; the page adds no result.

## What this is not

No new Lean, no census count change (425 listed, 425 closed, 0 open; 293 with Lean, 132 on computations only), no
change to an earlier statement (23 December 2026: section 5 adds rows; one sentence of the row "Negative results" is
replaced by rev_wildC's text, said there; 24 December 2026: three rows of section 4 and the last paragraph of section 5, the class censuses). As far as is known it is **not a route to a proof**: [rev_wildC:] the Fermat closure's hypothesis (3′) is false under Hypothesis H, and its weaker form (3″) is expected to be false
under H (a sketch), the `W_k` census is not evidence for a uniform law, and at rank two there is no archimedean
box. Much of it was already in this repository under other names ([NOVELTY.md](NOVELTY.md) §2.19).

**More:** the programs and what to rerun, [experiments/exceptional_locus/surface_w/](../experiments/exceptional_locus/surface_w/README.md);
the research record, [history/surface_w_2026-12-08/](../history/surface_w_2026-12-08/README.md); the reviews,
[reviews/](../reviews/README.md) (review_closure, review_r3c, rev010_A, rev010_B, REF010; since 23 December 2026 rev_c0sym, rev_108f, rev_parity, rev_b3box, rev_wildC, rev_c4k; since 24 December 2026 rev_fc, rev_census, rev_b9, rev_rho, rev_pi1, rev_mix2); the record of 22–23 December 2026, [history/surface_w_2026-12-23/](../history/surface_w_2026-12-23/README.md); labels,
[RESULTS_INDEX.md](RESULTS_INDEX.md) (R-092-SW-…); outputs not committed, [OUTPUTS.md](OUTPUTS.md).
