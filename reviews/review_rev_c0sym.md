> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report of rev_c0sym, the separate hostile AI review (23 December 2026, 03:32–04:10 UTC) of Theorem 108-sym (surface W) (the research report `c0sym`), copied from the research reports folder (`reports/rev_c0sym.md`; sha256 adb8d0b35a580b1d…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev_c0sym/](checks/rev_c0sym/README.md). Its MUST-1, MUST-2, SHOULD-1 and SHOULD-3 are applied word for word in `LEDGER.md` (section "The surface W, continued", row "Theorem 108-sym (surface W)"), where MUST-3, MUST-4, SHOULD-2 and SHOULD-4 are stated as applied; every replacement text also stands word for word in the integrator's note of `history/surface_w_2026-12-23/degenerate_sym/c0sym.md`; the research session applied MUST-1..4 and SHOULD-1..6 itself, in its own words, in its fixed report (`c0sym_report_v2.md` there, with `c0sym_fix.md`), MUST-3 in the code (`experiments/exceptional_locus/surface_w/degenerate_sym/largerho.py`); SHOULD-3 is also applied in `experiments/exceptional_locus/surface_w/degenerate_dm/harden/THEOREM_108.md`. Its "untested consequence" (the 108 classes outside the ρ-interval) was computed after the review (`c0sym_fix.md` §4) and is not reviewed. Tier D; not read by a person.

# rev_c0sym: hostile review of c0sym (Theorem 108-sym, surface W)

Written with Claude (an AI model). Hostile AI review, tier-D context; nothing here has been read by a person.
Times UTC, 23 December 2026 (03:32 to 04:10). Own code in `<workspace>/next/rev_c0sym/` (`python3 -I`,
python-flint 0.9.0 arb, cypari2 only for ranks and for re-running review_r3c's box). The author's scripts were run only
for comparison (`cmp_geval.py`, `tails.py`). Nothing sent or pushed.

## VERDICT (final, 04:10): HOLDS WITH GAPS

The mathematical core is right. I re-derived Lemma R_r, Lemma N, Lemma S0, Lemma K, Lemma T, Lemma T0, Lemma Z and
the elementary bounds of Lemma E by hand. I also re-certified the right side of (R) with my own certifier, which is
independent of c0sym's Lemmas E, G, SR, LR and of its code, on [1e-4, 1 - 1e-12]. No point of Y(C) beats the
bound, and review_r3c's K = 8 box re-runs exactly. The gaps:
- the scope and wording (MUST-1, MUST-2);
- one invalid enclosure in the code (MUST-3);
- Lemma N's sign and support are cited from the 108-fibre certificate when they should be proved for every rho
  (MUST-4);
- written tails and small wording points (SHOULD).
Nothing FATAL.

**For the end goal (no 3x3 magic square of squares):** Theorem 108-sym does its job. It removes the
*archimedean* obstruction uniformly in tau for **one class (the degenerate class e0) on the surface W**. The other
obstacles are still there, and none is touched here:
1. the per-fibre hypothesis E_n(Q(i)) = Z[i]G + E[2] (rank 1 plus the generator condition at every prime,
   1 + i included) is not known for infinitely many tau, and it fails for some (3+2i has rank 2, my PARI
   `ellrank` = [2, 2]);
2. at rank >= 2 there is no box at all;
3. the other classes d;
4. the squares that do not satisfy the corner law (the twisted surfaces W_k).
As a load-bearing step it is usable: no hidden numerics, no unproved sup, no circularity. But it is
**conditional on a hypothesis that cannot at present be checked for all tau.**

## Findings

**FATAL:** none.

**MUST-1 (scope of the statement).** "For every primitive tau" needs the definition of primitive and the status of the
hypotheses. Replace the statement in c0sym §3 and §8 by:
> *Theorem 108-sym (surface W).* Let tau = r + is with r > s > 0, gcd(r, s) = 1, r - s odd, and suppose
> E_n(Q(i)) = Z[i]G + E[2] (G the half triangle point). Then the degenerate class (the points R of E_n(Q(i)) whose
> partner is conj(R)) consists of exactly the 8 degenerate points {0, 1, i, 1+i}G + {O, (0,0)}. The hypothesis is
> per-fibre and implies rank E_n(Q) = 1; whether infinitely many tau satisfy it is not known, and it fails for
> some tau (3 + 2i has rank 2). The theorem concerns the class e0 on W only.

(Rank 1 is implied by the generator condition, because the -1 twist of E_n is E_n, so rank over Q(i) = 2 rank over
Q. Keeping it in the statement is harmless.)

**MUST-2 (overstated "no interval arithmetic").** §0 says "with no per-fibre or per-rho-interval interval
arithmetic in the archimedean bound", and the LEDGER text says "symbolic". That is not accurate. The bound is a
closed form in rho, but the step "bound < threshold" is a machine certificate on 1,300 rho-balls, and the K = 1
route uses Theorem 108's per-fibre certificate on 2+i. Replace with:
> "The 2-dimensional certified sup over Y(C) is replaced by a closed-form bound in rho (Lemma R_r and Lemmas SR, G, LR).
> Its comparison with the threshold is checked in ball arithmetic on 1,300 rho-balls, with two written tails
> (rho < 10^-4, 1 - rho < 10^-12)."

**MUST-3 (invalid tail enclosure in `largerho.Aser`, used by Lemmas G and LR).** The loop sums k = 0..K-1, but the
added tail x^(4K+5)/((4K+5)(1-x^4)) starts at k = K+1, so the k = K term is missing. The enclosure is valid only
when x^4 >= c_K (4K+5)/(4K+1) (for K = 40, x >= 0.55), and Lemma G calls it with x = r sqrt(rho) < 0.25. The
missing term is below 1e-44, so the results will not change, but as written the certificate is not a valid
enclosure. Replace the tail with `x**(4*K + 1)/((4*K + 1)*(1 - x**4))` and re-run `run_all.sh`.

**MUST-4 (Lemma N's sign and support must hold for every rho, not only on the 108 certified fibres).** Lemma N uses
"div F_c = 2 Z_c (repository)". In the repository that sign is certified by an m = 0 test on 108 fibres, and the
support statement is from heights C1 (checked on 3 fibres). For a theorem about all tau, add after "QED" of Lemma N:
> "Uniformity in rho: N_c = w - P_c is a function on H: w^2 = F8(t) (genus 3). From (w - P_c)(w + P_c) = -E_c(t),
> div_H N_i = 2 sum_{zeta^4=1} (zeta, ab zeta^2) - 4(inf+) - 4(inf-), and div_H N_1 = 4[(1, ab) + (-1, ab)] - 4(inf+) - 4(inf-)
> (P_1(+-1) = ab, and the leading coefficient of w - P_1 at infinity is +-iM + 2M^2/ab != 0). Y -> H is unramified
> (g(Y) = 5, g(H) = 3, Riemann-Hurwitz). At (t; e1, e2) = (1; +, +), Q_1 = O and N_c = (1 - rho^2) - (1 - rho^2) = 0
> exactly, for every rho and both c; with deg(Q_1^*(O) + Q_tau3^*(O)) = 8 this fixes the sign for every rho in (0, 1),
> without the 108-fibre certificate."
(I checked this numerically: F stays bounded near every point over t^4 = 1, resp. t^2 = 1, down to distance 1e-10, at
rho = 0.3 and 0.9, and is bounded near the poles of the other sign.)

**SHOULD-1 (2+i needs neither Theorem 108 nor the K = 8 box).** Lemma R_r on one circle closes it with T = 5/2. My
certifier, run at rho = 3/4 with r = 0.7 and 256 theta-balls, gives X_1 <= 7.30 and X_i <= 9.94, against
11.42. So the K = 1 route covers every tau, given that one-circle certificate. If you want it, add to §3(a): "2+i:
by (R) at r = 0.7, certified on 256 theta-balls (rev_c0sym `mycert.py point 3/4 0.7 256`), X <= 9.94 < 11.42."

**SHOULD-2 (tails).** I spot-checked both written tails with c0sym's own bound functions at 400 bits:
- E* <= 3.7098, decreasing to 3.7008 as rho goes down to 1e-80;
- B_i - 2 log(1/eps) <= 10.6401 and B_1 <= 10.8132, down to eps = 1e-100.

So the claims (3.72, 10.8, 16) hold. Two fixes:
- Write out the monotonicity term by term. For the SR tail every term is increasing in rho, including
  2 log(1+rho^2) - 4 log(1-rho^2) after the cancellation with sigma(0). For the LR tail use the bound at rho = 1
  for the increasing terms (w_max, Sab) and at 1 - 10^-12 for the decreasing ones.
- The last LR ball ends at the double nearest 1 - 10^-12 (a gap of up to 1.1e-16). State the tail for
  1 - rho <= 2 * 10^-12.

**SHOULD-3 (LEDGER constants).** THEOREM_108.md and the Theorem 108-rho row use "5.0711 log c_h - 4.9013". That is
3.2e-5 L - 9e-6 too generous (harmless for 11.42, since the exact value is 11.4218). Replace it with
"(5 sqrt2 - 2) log c_h - 5 sqrt2 log 2".

**SHOULD-4 (middle range).** "c_h > 315.4 <=> r^2 + s^2 >= 18" is correct. The first admissible value is in fact
25 (r^2 + s^2 is odd and a sum of two coprime squares), so c_h >= 625 for every tau other than 2+i, 3+2i and 4+i.
With 24.28 the margin is then >= 3.47, and with my certifier it is >= 10.86.

**SHOULD-5 (attribution of the weak points).** c0sym lists Lemma Z as "checked numerically only". I re-derived all
8 formulas by hand: the automorphism iota(X, V) = (1/X, iV/X^2) satisfies iota^* du = i du and has the fixed point
(1, 0), so u(iota P) = i u(P) + (1-i) varpi/2. They are right; you may cite this derivation instead.

**SHOULD-6 (`lattice_near`).** It takes float midpoints but scans 16 neighbours, and the balls are much smaller than
a cell, so it is harmless. Say so in §6(iii).

## What I checked (all own code unless marked)
| item | result | script |
|---|---|---|
| own evaluator (lemniscate-sine uniformisation, Carlson R_F, arb theta; no PARI) vs c0sym `geval` | max ||g| - |g|| = 2.8e-10 over 5 rho x 12 t x 2 c x 4 sheets, signs agree | `ev.py`, `cmp_geval.py` |
| lambda(T0) = log 2, lambda(T+-) = (3/2) log 2, min lambda_z = log 2 at the centre, K_W (grid) = -2e-5 | yes | `t_struct.py` |
| Lemma S0 formula, with W from my own derivation W(X(P)) = (1/2)[lam_u(P-T+) + lam_u(P-T-)] - (1/2) lam_u(T0) (residue of sl at its poles has modulus 1) | max deviation 1.3e-15 (4 rho x 6 t x 2 c x 4 sheets) | `t_struct.py` |
| j-symmetry f_1(1/conj t; e2, e1) = f_1(t; e1, e2); g = f - f o tau1 | 8.9e-16; 8.9e-16 | `t_struct.py` |
| Lemma N: F bounded near supp Z_c^+ | max abs(F) <= 2.34 down to distance 1e-10 | `t_struct.py` |
| counterexample hunt: sampled sup abs(g) over Y(C) (61 x 96 polar grid, all sheets, refined) vs (R) with true ingredients and K_W = 0, r in {1, .5, .25, .18, .1} | 15 rho from 1e-3 to 0.999: never exceeded; the maximum principle holds on the grid (plane max - circle max <= -1e-4) | `v1_bound.py`, `v1.log` |
| independent rigorous certificate of (R) (theta-balls on one circle; z by one combined series, which avoids the ball-dependency blow-up as rho -> 1; own K_W <= 0.4568) | [1e-4, 0.1] (r = sqrt(rho)/2): margin >= 5.28 (T = 5/2, every tau), >= 781.7 (T = 72.5); [0.1, 0.995] (r = 1/4): >= 498.0 (T = 72.5, c_h >= 25), >= 10.86 (T = 5/2, c_h >= 625); [0.995, 1 - 1e-12]: >= 30.85 (T = 5/2), >= 2127.9 (T = 72.5); 4+i: X <= 11.68 < 23.83; 2+i: X <= 9.94 < 11.42 | `mycert.py`, `mycert_*.log` |
| review_r3c's K = 8 box, re-run in a copy | identical summary (1,156 cases, 8 identically real, no rational root t > 1, max degree 580); `boxK8.log` sha256 c73ad9524a0d880b... = the repository's recorded hash | `r3c_copy/` |
| threshold X < (2T sqrt2 - 2) log c_h - 2T sqrt2 log 2 | re-derived from N(beta) h(G) <= C0* <= sqrt2 (X + 2 log c_h)/8, h(G) >= (1/2) log(c_h/2), abs(ab) < c_h; T = 72.5 <=> a, b in [-7, 8] (strict); T = 5/2 <=> N(beta) = 1/2 | by hand |
| small cases | 2+i: rho* = 3/4, c_h = 25, rank 1; 3+2i: rank 2; 4+i: rho* = 8/15, c_h = 289, rank 1 | PARI `ellrank` |
| written tails (c0sym's functions, run for comparison) | as in SHOULD-2 | `tails.py` |

## What remains assumed (unchanged by c0sym)
- R3c (tier D);
- Propositions NA-1..3 (tier D, given the tier-E theorems);
- Chan (2.3) (tier E);
- Lemma S (rho <-> 1/rho, tier D);
- the F_c identities (sympy), and the sign (now proved directly by MUST-4's text);
- the per-fibre hypothesis (PARI, plus the saturation argument at 1 + i);
- the K = 8 box (PARI exact arithmetic, reproduced);
- the standard facts: Neron functions, the product formula, the maximum principle.

Not circular: no input uses Theorem 108's archimedean certificates, except the K = 1 route on 2+i, which SHOULD-1
removes.

## Untested consequence (for the coordinator)
By Lemma AC-A, one constant C0* serves every class d. The LEDGER says 108 of the 575 rank-one classes (those with rho*
outside [0.06, 0.891125]) "remain closed modulo C0*". A certified bound for X valid for all rho* (c0sym's, or the
certificate here) should close them, provided their boxes contain the certified ones, as `allclass_U.py` checks for
the other 467. I did not run this.

## Tier and LEDGER wording I would accept (tier D)
"**Theorem 108-sym (surface W).**
- *Statement.* For every tau = r + is with r > s > 0, gcd(r, s) = 1, r - s odd and E_n(Q(i)) = Z[i]G + E[2] (which
  implies rank E_n(Q) = 1), the degenerate class consists of exactly the 8 degenerate points.
- *Archimedean input.* For every 0 < r <= 1, sup over Y(C) of abs(g_oo^(c)) <= 2 max over abs(t) = r of F^(c),
  minus sigma^(c)(0), plus 8 K_W + 4 log(1/r). This is Lemma R_r of `c0sym`: g = 2f - sigma with f subharmonic off
  two circles, the maximum principle, and the symmetry t -> 1/conj(t). The right side is bounded in closed form in
  rho* (Lemmas SR, G, LR).
- *Threshold comparison.* It is checked in ball arithmetic on 1,300 rho*-balls, with written tails at rho* < 10^-4
  and 1 - rho* < 10^-12. It was re-certified independently on [10^-4, 1 - 10^-12] by rev_c0sym.
- *Boxes.* With review_r3c's |a|, |b| <= 8 box (C0* < 72.5 h(G)) it covers every such tau. With the 16-candidate
  box it covers every such tau, 2+i by its own one-circle certificate.
- *Status of the hypothesis.* It is per-fibre and not known for infinitely many tau (3+2i has rank 2). The theorem
  concerns the class e0 on W only. It supersedes Theorem 108-rho's rho-intervals.

| D (AI-written proofs resting on quoted theorems, given those theorems; ball-arithmetic comparisons in AI-written
python-flint code, two independent implementations; PARI ranks and generators; PARI's exact K = 8 box) |
`c0sym/`; `rev_c0sym/` | the written proofs, read only by AI models; R3c, NA-1..3, Lemma S, Chan (2.3), the F_c
identities | rev_c0sym: holds with gaps (MUST-1..4 to apply) |"

## Scripts (`<workspace>/next/rev_c0sym/`)
- `ev.py`: evaluator.
- `cmp_geval.py`: comparison with c0sym.
- `t_struct.py`: Lemmas N, S0, T, K, j and tau1.
- `v1_bound.py`: counterexample hunt and the maximum principle (`v1.log`).
- `mycert.py`: independent certifier. Modes: `sr N`, `range lo hi N r ntheta`, `lr N`, `point rho r ntheta`.
  Logs in `mycert_*.log`. Note that `mycert_2pi_r085.log` failed by design: r = 0.85 is outside the series radius.
- `tails.py`: c0sym's tails, run for comparison.
- `r3c_copy/`: review_r3c's box, re-run.

## Log
- 03:32 start. 03:43 evaluator; structural lemmas. 03:55 counterexample hunt; K = 8 box re-run; tails.
- 04:01 own certifier on SR and the middle range. 04:06 combined series for rho -> 1; LR certified. 04:10 verdict.
