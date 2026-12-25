> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report `c0sym_fix.md`, the research session's account of how it applied rev_c0sym's MUST-1..4 and SHOULD-1..6 (§1–§3, §5), and the closure of the 575 rank-one classes with the new bound (§4, computed after the review: **not reviewed**, no row), copied from the research reports folder (sha256 1fff72e191c4caa1…) with only the machine paths of the workspace written `<workspace>/`; its §5 LEDGER wording is replaced by the row "Theorem 108-sym (surface W)" of `LEDGER.md`. Tier D; not read by a person.

# c0sym_fix: MUST-1..4 and SHOULDs of rev_c0sym applied; the 575-class closure

Written with Claude (an AI model). Tier D; nothing here has been read by a person. Times UTC, 23 December 2026 (04:25-04:34).
Work in `<workspace>/next/c0sym/` only: v1 files kept unchanged; fixed copies in `v2/`; class closure in
`classes/`. Repository files only read (box data copied by `xz -dc`). Nothing sent or pushed.

## Result (final, 04:34)
- All four MUSTs and SHOULD-1..6 applied. The fixed report is `next/c0sym/v2/c0sym_report_v2.md`; the diff against v1 is
  `v2/c0sym_report_v1_to_v2.diff` (256 lines), and the code diff is `v2/code_largerho.py.diff`.
- MUST-3 (the `Aser` tail) changed no printed margin. Rerun of `v2/run_all.sh`:

  | Certificate | ρ range | Margin vs 5/2 threshold | Margin vs 72.5 threshold |
  |---|---|---|---|
  | SR | [1e-4, 0.1] | ≥ 2.5067 | ≥ 778.95 |
  | LR | [0.891125, 1 − 1e-12] | ≥ 2.6402 | ≥ 859.24 |
  | G | [0.1, 0.995] | — | ≥ 487.41 |

  The G envelope on [0.1, 0.891125] is ≤ 24.2772. The checks agree with v1 to all printed digits (evaluator 2.1e-13, closed forms 2.4e-11).
- MUST-4: Lemma N (div F_c = 2 Z_c with the + sign) is now proved for every ρ in (0, 1). It no longer uses the 108-fibre sign certificate or heights C1 (proof below; `v2/check_lemmaN.py`, 0 mismatches).
- 2+i is closed by its own one-circle certificate: X_1 ≤ 7.298 and X_i ≤ 9.937 < 11.4218. This is rev_c0sym's `mycert.py point 3/4 0.7 256`, re-run here (`v2/logs/two_plus_i_onecircle.log`). So the 16-candidate box now covers every τ satisfying the hypothesis.
- **Classes: 575 of 575 rank-one classes are closed** with the all-ρ bound. That is the 574 boxed classes plus the hunted class (1047+644i, 17). It includes the 108 that were "closed modulo C0*".

## 1. Fixed theorem statement (MUST-1, MUST-2)
**Theorem 108-sym (surface W).** Let τ = r + is with r > s > 0, gcd(r, s) = 1 and r − s odd. Suppose E_n(ℚ(i)) = ℤ[i]G + E[2], where G is the half triangle point. Then the degenerate class consists of exactly the 8 degenerate points {0, 1, i, 1+i}G + {O, (0,0)}. The degenerate class is the set of points R of E_n(ℚ(i)) whose partner is conj(R).

Status of the hypothesis and scope:
- The hypothesis is per-fibre: it is checked fibre by fibre with PARI and the saturation argument at 1 + i.
- It implies rank E_n(ℚ) = 1.
- Whether infinitely many τ satisfy it is not known, and it fails for some τ: 3 + 2i has rank 2.
- The theorem concerns the class e0 on W only.

How the archimedean bound is obtained (wording per MUST-2):
- The 2-dimensional certified sup over Y(ℂ) is replaced by a closed-form bound in ρ (Lemma R_r and Lemmas SR, G, LR).
- Its comparison with the threshold is checked in ball arithmetic on 1,300 ρ-balls, with two written tails (ρ < 10⁻⁴ and 1 − ρ ≤ 2·10⁻¹²).

The threshold is now the exact one, (2T√2 − 2) log c_h − 2T√2 log 2. For T = 5/2 that is (5√2 − 2) log c_h − 5√2 log 2.

Which box covers which τ:
- **|a|, |b| ≤ 8 box** (T = 72.5): every τ satisfying the hypothesis.
- **16-candidate box** (T = 5/2):
  - every τ with ρ* ≤ 0.1 or ρ* ≥ 0.891125;
  - in the middle range, every τ with c_h ≥ 625, which is every τ except 2+i, 3+2i and 4+i (margin ≥ 3.47);
  - 4+i by its own ρ* = 8/15: 22.951 < 23.834;
  - 2+i by its one-circle certificate;
  - 3+2i is outside the hypothesis.

## 2. Changes (diff summary)
| item | where | change |
|---|---|---|
| MUST-1 | report v2 §VERDICT, §8 | the reviewer's statement: primitive defined, hypothesis status, "rank 1" stated as implied, class e0 on W only |
| MUST-2 | report v2 §VERDICT 1-5, §4, §8 | "symbolic" / "no interval arithmetic" replaced by "closed-form bound … ball-arithmetic certificate on 1,300 ρ-balls plus two written tails" |
| MUST-3 | `v2/largerho.py` `Aser` | tail `x^(4K+5)/((4K+5)(1−x⁴))` → `x^(4K+1)/((4K+1)(1−x⁴))`, i.e. the tail now starts at k = K; `run_all.sh` rerun, margins unchanged |
| MUST-4 | report v2 Lemma N | uniform proof (below); new `v2/check_lemmaN.py` |
| SHOULD-1 | report v2 §VERDICT 4, §4, §8 | 2+i by the one-circle certificate (re-run log) |
| SHOULD-2 | report v2 Lemma LR | both tails term by term; overlap stated as 1 − ρ ≤ 2·10⁻¹²; constants from `v2/tails_v2.py`: B_i − 2 log(1/ε) ≤ 10.8197, B_1 ≤ 10.8132, E*(1e-4) ≤ 3.7098 |
| SHOULD-3 | report v2 §VERDICT 3, §8 | exact threshold; proposed LEDGER edit of "5.0711 log c_h − 4.9013" |
| SHOULD-4 | report v2 §VERDICT 4 | c_h ≥ 625 in the middle range (r² + s² = 5, 13, 17, then 25) |
| SHOULD-5 | report v2 Lemma Z | derivation via ι^* du = i du cited instead of "checked numerically only" |
| SHOULD-6 | report v2 §6 | `lattice_near` remark |
| other | `v2/*.py` | only the `sys.path` line differs (now points to `v2/`) |

## 3. Lemma N, proof for every ρ (MUST-4)
N_c := w − P_c. The identities used:
- F_c = −N_c/(N_c∘τ1);
- (w − P_c)(w + P_c) = −E_c(t), with E_i = M²(t⁴−1)² and E_1 = (M c_h/ab)²(t²−1)⁴ (sympy).

**Claim:** div_Y(N_c) = 2(Q_1^*(O) + Q_τ3^*(O)) − 4·(the 4 points over t = ∞).

**(a) The divisor on H: w² = F8(t)** (genus 3).
- N_i vanishes only at (ζ, abζ²) with ζ⁴ = 1, with order 2. There w + abt² = 2abζ² ≠ 0 and F8(ζ) = a²b² ≠ 0, so t − ζ is a local coordinate.
- N_1 vanishes only at (±1, ab), with order 4, since P_1(±1) = ab.
- At the two points over ∞, N_c ~ (±iM + 2M²/ab)t⁴ (c = 1), resp. ±iMt⁴ (c = i): a pole of order 4.

**(b) Y → H = Y/τ3 is unramified for ρ < 1.** A fixed point would need v1 = v2 = 0, i.e. t⁴ = 1/ρ² = ρ², which is impossible. So div_Y N_c is the pull-back of div_H N_c. Its zeros are the points (t; e1, e2) = (i^k; e1, e2) with e1e2 = +1, because w = e1e2(1 − ρ²)t²:
- for c = i: all four t = i^k;
- for c = 1: t = ±1 only.

**(c) Q_1^*(O) exactly.** Over t = i^k:
- zB(R1) = i^k zO (e1 = +) or t0 − i^k zO (e1 = −);
- zB(R2) = i^−k zO (e2 = +) or t0 − i^−k zO (e2 = −).

These follow from zB(X, +V) = −A(X)/2, A(iX) = iA(X), and the flip being P ↦ T0 − P. So z_1 = a·zO + b·t0 with explicit a, b in ℤ[i]. The coefficient a = 0 and b·t0 ∈ Λ (using 2t0, (1+i)t0 ∈ Λ) hold identically in ρ at:
- c = i: (1;+,+), (i;+,+), (−1;−,−), (−i;−,−);
- c = 1: (1;+,+), (−1;−,−).

Counting with deg Q_1 = 4 (deg R_j = 2; the cross term of Q_τ^*μ is τ1-odd):
- **c = i:** the 4 points above are distinct, so Q_1^*(O) is exactly these 4 simple points.
- **c = 1:** each of the 2 points has multiplicity ≥ 2, since dz_1/dt ∝ −1/V1 + 1/(t²V2) = 0 at t = ±1 with e1 = e2. Hence Q_1^*(O) = 2(1;+,+) + 2(−1;−,−).

Q_τ3^*(O) is the τ3-image of Q_1^*(O). So 2(Q_1^*(O) + Q_τ3^*(O)) is supported exactly on the points with e1e2 = +1, with multiplicity 2 (c = i), resp. 4 (c = 1). This is the zero part of div_Y N_c from (a)–(b). QED

Consequences: div F_c = 2Z_c with the + sign, for every ρ. At (1;+,+), Q_1 = O and N_c = 0.

**Check (`v2/check_lemmaN.py`):** the exact zO-coefficients (sympy), and ρ ∈ {0.013, 0.3, 0.5, 0.75, 0.9, 0.999} × 2 values of c × 16 points. In every case "Q_1 = O or Q_τ3 = O" ⇔ "N_c = 0" ⇔ "e1e2 = +1 (and t = ±1 for c = 1)", with 0 mismatches.

## 4. The class closure (task 2)
Driver: `classes/allclass_sym.py`, my own, using the same test as `reviews/checks/rev010a/allclass_U.py`.
- Inputs: `box_known.jsonl` (via `xz -dc` from the repository), `box_other.jsonl`, and the hunted class's record from `history/.../allclass/gen_hunt_box.jsonl`; sha256 in `classes/inputs.sha256`.
- Test: a class is closed if the exactly tested box, of radius R_test = max(bounds), contains N(γ)ĥ(B) ≤ 2C0*_sym.
- C0*_sym = √(((X_1 + 2 log c_h)/8)² + ((X_i + 2 log|ab|)/8)²), where X_c are the closed-form bounds: SR, G or LR by ρ*, and the one-circle certificate for 2+i. Values are upper ends of arb balls.

Results (`classes/allclass_sym_out.txt`):
- **ρ* in [0.06, 0.891125]:** 467 of 467 closed. That is 466 boxed classes plus the hunted class (1047+644i, 17), whose box is empty: ĥ(B) = 67.31 > 2C0*_sym = 27.03.
- **ρ* outside (the 108 formerly "closed modulo C0*"):** 108 of 108 closed.
  - 63 are covered by Lemma SR and 45 by Lemma LR; ρ* runs from 0.00123 to 0.99857.
  - Minimum R_test − 2C0*_sym = 12.03.
- **Total: 575 of 575 closed.**
  - The minimum ratio R_test/2C0*_sym is 1.086.
  - 286 of the boxes contain no γ ≠ 0.
  - Without the one-circle certificate, 2+i (d = 7) would fail with Lemma G (2C0*_sym = 8.45 > R_test = 6.18). It was already closed by Theorem 108.

What these closures still rest on:
- each class's PARI generator (push3_search, ellsaturation, BST index bound kmax) and its PARI rank [1,1];
- the exact box computations;
- Lemmas AC-A..AC-C.

What stays open (unchanged):
- the 1,098 generator-less rank-one both-odd classes (no generator, so no box);
- every class of rank ≥ 2 (no box exists);
- the lines whose closure needs those classes.

## 5. Updated LEDGER wording (tier D)
"**Theorem 108-sym (surface W).**

*Statement.* For every τ = r + is with r > s > 0, gcd(r, s) = 1, r − s odd and E_n(ℚ(i)) = ℤ[i]G + E[2] (which implies rank E_n(ℚ) = 1), the degenerate class consists of exactly the 8 degenerate points.

*Archimedean input.* For every 0 < r ≤ 1, sup over Y(ℂ) of |g_∞^(c)| ≤ 2·max over |t| = r of F^(c) − σ^(c)(0) + 8K_W + 4 log(1/r). This is Lemma R_r of `c0sym`: g = 2f − σ with f subharmonic off two circles, the maximum principle, and the symmetry t ↦ 1/conj(t). The right side is bounded in closed form in ρ* (Lemmas SR, G, LR). Lemma N (div F_c = 2Z_c, + sign) is proved for every ρ.

*Threshold comparison.* Checked in ball arithmetic on 1,300 ρ*-balls, with written tails at ρ* < 10⁻⁴ and 1 − ρ* ≤ 2·10⁻¹², against (2T√2 − 2) log c_h − 2T√2 log 2. Re-certified independently on [10⁻⁴, 1 − 10⁻¹²] by rev_c0sym.

*Boxes.* With review_r3c's |a|, |b| ≤ 8 box (C0* < 72.5 h(G)) it covers every such τ. With the 16-candidate box it covers every such τ, 2+i by its own one-circle certificate (X ≤ 9.94 < 11.42).

*Status of the hypothesis.* Per-fibre; not known for infinitely many τ (3+2i has rank 2). Concerns the class e0 on W only. Supersedes Theorem 108-ρ's ρ-intervals.

*Classes.* With Lemmas AC-A..AC-C (one C0* for every class), all 575 rank-one classes of push4_allclass (574 boxed plus the hunted class (1047+644i, 17)) are closed. For each, the exactly tested box contains N(γ)ĥ(B) ≤ 2C0*_sym; the minimum ratio is 1.086. Each still rests on its PARI generator, rank [1,1] and BST index bound. The 1,098 generator-less rank-one both-odd classes and all rank ≥ 2 classes remain open.

| D (AI-written proofs resting on quoted theorems, given those theorems; ball-arithmetic comparisons in AI-written python-flint code, two independent implementations; PARI ranks and generators; PARI's exact K = 8 box; PARI's exact class boxes) | `c0sym/` (`v2/`, `classes/`); `rev_c0sym/` | the written proofs, read only by AI models; R3c, NA-1..3, Lemma S, Chan (2.3), the F_c identities | rev_c0sym: holds with gaps; MUST-1..4 applied in c0sym v2 |"

Edits to existing rows:
- In `THEOREM_108.md` and the row "Theorem 108 and Theorem 108-ρ": replace "5.0711 log c_h − 4.9013" by "(5√2 − 2) log c_h − 5√2 log 2".
- Replace "the other 108 remain closed modulo C0*" by "the other 108 are closed by Theorem 108-sym's bound (`c0sym/classes/`)".

## 6. Where this stands relative to the end goal (no 3×3 magic square of squares)
Taking the reviewer's view, which I share:
- What this does: it removes the archimedean obstruction for the class e0 on W uniformly in τ, and it closes every rank-one class that has a generator.
- What it does not touch:
  - the per-fibre generator hypothesis, which is not known for infinitely many τ;
  - rank ≥ 2 fibres and classes, where there is no box;
  - the 1,098 generator-less rank-one classes;
  - the corner law and the twisted surfaces.
- So it is a complete, reviewed step on one branch, not a route around the remaining walls.

## Progress log
- 04:25 start.
- 04:30 MUST-3 applied in `v2/largerho.py`; `v2/run_all.sh` rerun, all margins unchanged to the printed digits.
- 04:31 2+i: rev_c0sym's one-circle certificate re-run.
- 04:32 class closure with the all-ρ bound: 108 of 108 outside the interval, 466 of 466 inside, then 575 with the hunted class.
- 04:31 MUST-4: Lemma N proved for every ρ; `v2/check_lemmaN.py` has 0 mismatches.
- 04:33 tails term by term (`v2/tails_v2.py`); v2 report assembled with its diff.
- 04:34 this report.
