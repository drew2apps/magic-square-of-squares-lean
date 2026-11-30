> Integrator's note (I16a, run 16): scripts and outputs in `experiments/referee_z49/` (paths to `z49`, `x7`, `int16` changed to paths relative to the file; `z49_bookkeeping.py` writes its list to `$Z49_OUT` when set; the scratch `t_jac.py` is not committed). The Sage scripts need passagemath 10.8 and `sagestub.py`; they are not in CI. X7's folder is `experiments/research-pairing/x7_side_chabauty/`. Paths under `/home/claude/conductor/` are the reviewer's working copies. Written by an AI model, not read by a person.

# z49 report

Written by an AI model (z49), not read by a person.

Started: Sun Nov 29 14:02:41 UTC 2026 (hard stop 18:00 UTC).
Task: hostile review of X7's Chabauty closures of the seven-square side supports (twist ±3).

## Log
- 14:02 read briefs; reading x7 material.
- 14:08 Tools: passagemath (Sage 10.8 modules) is installed: `HyperellipticCurve.coleman_integrals_on_basis` (Balakrishnan–Bradshaw–Kedlaya,
  Monsky–Washnitzer Frobenius), independent of X7's code. Needs a stub for the missing `sage.misc.profiler`
  (`z49/sagestub.py`, timing only). Tested against PARI-independent Sage `padic_elliptic_logarithm` on y^2 = x^3 - 16x + 16
  (37a): agreement to O(p^20) at p = 3, 7, 11 and one pair at 5; fails (TypeError) for points in Weierstrass disks, as
  documented. Plan: Chabauty check at p = 5 (genus 5) via reduction of Ann (Stoll's per-disk bound), and a search for a
  usable prime for genus 6.
- 14:16 **(5,4) independent Chabauty (Sage, p = 5, 7, 11, 13; `z49_sage_chab54.py` / `.txt`, 5 min):** log P = (1/2)int_{(2,-6)}^{(2,6)}
  (cross-checked against int_W^P and int_oo^P, other code paths, to O(p^37)). At p = 5: C(F_5) = {oo, (3,0), (2,1), (2,4)} =
  reductions of the 4 known points; in each disk the reduction of Ann = (log P)^perp contains a differential not vanishing
  there (normal vectors e_4, (a^i)), so each disk has <= 1 rational point (Stoll's bound, p >= 3). Hence, GIVEN rank J(Q) = 1,
  C+(Q) = {oo, (-2,0), (2,+-6)}, independently of X7's p = 3 integration. (At p = 7, 11, 13 the same criterion holds in every
  disk, but those primes have disks without known points, so they give only #C+(Q) <= 6, 15, 17: consistent, not decisive.)
- 14:26 **Independent 2-descent** (`z49_descent.py`, own code; local square classes by Hilbert symbols (nfhilbert/hilbert)
  against a Gram-rank-selected basis, not idealstar/ideallog; degree-1 local points by exact integer tests; 2-torsion
  images by D_h ~ D_{f/h}; local divisors from random x0 in local fields, tested with nfislocalpower). Controls: 6
  elliptic curves agree with PARI ellrank's bound. Results (`z49_descent_54_s1.txt`, `z49_descent_65_s1.txt`, ~1 min each):
  (5,4): bnfcertify 1, h = 1, dim A(S,2) = 21, local images 7, 3, 4, 2 (targets reached, 60 extra samples inside each),
  dim Sel = 2 -> rank <= 1; delta(T), delta(P) in Sel but delta(P) = delta(T). (6,5): dim Sel = 3 -> rank <= 2;
  delta(T), delta(P), delta(D2) in Sel, span 2. Same numbers as X7.
  Bug caught on the way (mine): a sampler with non-integral u gave a fake local class; the dimension guard caught it.
- 14:31 Conductor message: `int16/t_jac.py` was mine (a backgrounded `cd ... &` left the next `cat >` in int16's cwd).
  Moved to `z49/t_jac.py`; `git status` in int16 clean, no other new files there. All commands now use absolute paths in z49.
- 14:40 p = 11 run for (6,5) (`z49_sage_chab65.py 11`): log D2 directly (D2's support is Q_11-rational); log P, log D2 independent
  (min 2x2 minor valuation 1) -> rank >= 2 independently of X7; known disks (oo, (2,+-6), (-2,0)) each <= 1 point. 8 extra
  non-Weierstrass disks: first criterion (unit constant term) failed (the int_oo^R have valuation 0 but lie in V-bar);
  refined criterion (omega in Ann vanishing at R-bar, v(int_oo^R omega) = 1) added; rerunning (12 min).
- 14:43 Bookkeeping (`z49_bookkeeping.py` / `.txt`): one-to-one: X7 changes exactly the 20 open side supports of round 12;
  X7-M8 closures = 7G-M-1a closures; 13b's 20 OPEN-side(mu = +3) supports = X7-C54/C65 closures; 13b closed 32 non-side.
  Combined: 34 supports (9 interior, 25 2b), 112 patterns, k + l in 7..12; k + l = 7 only (3,4),(3,-3),(2,-4) and
  (4,3),(4,-2),(3,-3). `z49/residual_k6_l6_combined_z49.txt`.
- 14:53 (Timestamps above corrected from file mtimes and `date -u`; earlier drafts ran ahead of the clock.)
  **(6,5) independent Chabauty at p = 11 holds** (`z49_sage_chab65.py 11` -> `z49_sage_chab65_p11.txt`, 632 s): C(F_11) has
  12 points; the 4 disks of known points have <= 1 rational point each; each of the 8 other (non-Weierstrass) disks: with
  R = lift_x(a), the values int_oo^R omega on a Z_11-basis of Ann have valuation exactly 1, and some omega in Ann vanishing
  at R-bar has v(int_oo^R omega) = 1 while every other coefficient of lambda_omega(R + 11t) has v >= 2: no zero, no rational
  point. So, GIVEN rank J(Q) = 2, C+(Q) = {oo, (-2,0), (2,+-6)} for (6,5), independently of X7's p = 3 computation.
- 14:55 **Test of X7's fixed pair integration against a known answer**: Sage's Coleman integral I0 = int_oo^{(0, sqrt 10)} x^i dx/2y
  at p = 3 on the (6,5) curve (`z49_sage_I0_p3.py`, 41 s; check (1/2)int_{iota Q0}^{Q0} = I0 to O(3^58)) equals X7's I0 from
  `integral2` on 512[Q0 - oo] (instrumented copy `z49_x7copy_chab65.py` reading X7's caches, 48 s; X7's own output lines
  reproduced) to O(3^58), all six coordinates (`z49_compare_I0.py`). X7's p = 3 run itself reproduces (same lines).
- 14:58 Prior art: uwe-schwarz (fresh shallow clone into `/home/claude/untrusted/z49/uwe`, head d35c18f, nothing run): "Chabauty"
  only as a future step for genus-78/105 curves of the p^2 qr scan (`research/coupled-p2qr-scan/coupled-curves.md`); nothing
  on these curves. One web search; Auel–Singer, arXiv:2609.09351 (Sep 2026; genus-5 hyperplane sections of the magic-square
  variety; per a page reader: no Chabauty, no Jacobian descent, not these curves). Nothing found.
- 15:00 Control for undercounting (`z49_undercount_control.py`): first version had a wrong control (points of
  y^2 = x^5 + x + 1 with f(-1) = -1 are not rational: my error, caught by the inconsistency); fixed with an assertion; rerunning.
- 15:21 Undercount control (`z49_undercount_control.py` / `.txt`, 19 s): y^2 = x^5 - 5x^3 + 4x + 1 (bound 3, logs give >= 2),
  x(x^2-1)(x^2-4)(x^2-9) + 1 (bound 7, >= 3 = g, the most logs can show), x^5 - x + 1 (bound 2, logs give >= 2: sharp). No
  undercount. (A genus-4 control timed out at 1100 s in the descent and was dropped.) Started (6,5) at a second prime, p = 19.
- 15:52 p = 19 run hit its 1500 s timeout after 5 of the 8 extra disks (partial output kept as
  `z49_sage_chab65_p19_TIMEOUT_partial.txt`: rank >= 2 again (minor valuation 2), known disks pass, extra disks (4,6), (4,13),
  (5,9), (5,10), (14,3) excluded). Rerun with the involution shortcut (disk (a,-b) = iota(disk (a,b))): `z49_sage_chab65.py 19 invol`.
- 15:53 Sha control (`z49_sha_control.py` / `.txt`, a few s): 571a1 (rank 0, Sha[2] = (Z/2)^2) in the model
  Y^2 = X^3 - 4X^2 - 14864X - 678064 (same j, conductor 571): z49 dim Sel = 2, PARI ellrank r = R = 0, s = 2: agrees. (The
  cubic field has class number 2; my code refuses even S-class number by an assertion, so S was enlarged by the good prime 3.)
  Saved the elliptic controls as `z49_descent_controls.txt` (7 curves, all agree with ellrank).
- 16:13 **(6,5) at p = 19 (`z49_sage_chab65.py 19 invol`, 1238 s): ALL DISKS OK**: 4 known disks pass; the extra disks (4,6),
  (5,9), (14,3), (15,1) are excluded by the base-point criterion (int_oo^R omega of valuation exactly 1 for an omega in Ann
  vanishing at R-bar); (4,13), (5,10), (14,16), (15,18) are their images under the involution. A second independent prime
  for (6,5). `z49_identities.py` timed: 10 s.

## Final

Written by an AI model (z49), not read by a person. Hostile review of X7 (`reports/x7.md`, `x7/X7_SIDE_MOD8.md`). Nothing in
x7 or int16 was edited (one stray scratch file I put in int16 by mistake was moved out, 14:31); nothing pushed or posted; no
census count changes; no priority claimed.

**Bottom line.** X7's closures hold (tier D), and I reproduced the decisive steps with my own code and with Sage's Coleman
integration, which shares no code with X7. Both 2-descents give the same Selmer dimensions (rank 1 for (5,4), rank 2 for
(6,5)). Both rational-point sets are recomputed by Chabauty at other primes than X7's 3 (given the ranks): p = 5 for (5,4)
(7, 11, 13 consistent, not decisive), p = 11 and 19 for (6,5). X7's repaired pair integration matches Sage to 3^58. Lemma X7-M8 is round 13's 7G-M-1,
so its 20 closures are not new in run 16. The new closures are the 20 patterns with e3 = +1. Residual: 86 -> 66; with
round 13b, 34 supports (9 interior, 25 of shape 2b), 112 patterns, none with k + l <= 6.

### Verdicts

1. **Lemma X7-M8** (X, Y Gaussian integers of odd norm, mu in Z, U(X) = mu Y^{4L}, 0 < m < K: mu = 1 + e1 + e3 mod 8):
   **holds.** I checked every line of the proof: (A) u^4 = 1 mod (1+i)^7; (B) X^2 - Xbar^2 divides U - (1+e1+e3)Xbar^{4K};
   (C) X^2 - Xbar^2 = 4ixy with xy even. My exhaustive check (`z49_identities.py` (1)): 8448 residue cases, K <= 12, all signs,
   0 failures. It is the same statement as 7G-M-1, where the middle term is handled as p^{2(K-m)}X^{4m} = 1 mod 8; both proofs
   are valid. Corollary M8a (e3 = -1 is impossible; e3 = +1 forces mu = +3) **holds given** HgSide(b),(d) (mu = +-3^j, j odd)
   and HgT (j = 1), both tier C after z38 and not re-proved here. The 20 closures are the same patterns as 7G-M-1a, checked
   one-to-one (`z49_bookkeeping.txt`). Replacement text for X7 §0 and the bottom line: "closed by a 2-adic congruence
   (Lemma X7-M8 = round 13's 7G-M-1a, which closed the same 20 patterns first; X7-M8 is a second proof)".
2. **The map** (any configuration of the family e1 = e3 = +1, any mu, any L, goes to (x_C, 2A|mu|q^{2L}/p^{2K+1}) in C+(Q)):
   **holds.** I re-derived it: U = Xbar^{4K}P(w), w = (X/Xbar)^2, and |P(w)|^2 = 3 + V_{2K} + V_{K+m} + V_{K-m} = Dt(x_C), so
   U Ubar = p^{4K} Dt(x_C) and p^2(x_C + 2) = 4A^2. (I1) and (I2) were checked by sympy for both families, and Dt agrees with
   X7's polynomials. x_C is defined for every configuration (p != 0). x_C = 2 only if xy = 0 and x_C = -2 only if x = +-y,
   so neither happens when p is an odd prime. U(iX) = U(X). The trivial configurations X = 1 and X = 1 + i give exactly
   (2, +-6) and (-2, 0); oo comes from no configuration. Note: for e3 = +1 the closure needs neither HgSide nor HgT, only
   Lemma X's identity and an X of odd prime norm. **Gap:** outside the k, l <= 6 list, X7's claim "every support (5,+-l),
   (4,+-l), ... for all k, l" depends on the round-10 assignment of sign patterns to (K, m, e1, e3), and on round 10's e1 = -1
   closures, for all l. Neither was checked here; X7's check (E) covers only the round-12 list. Replacement: "(all k, l >= 1)"
   -> "(for the supports of residual_k6_l6_round12.txt; for larger l subject to the round-10 sign-pattern assignment)".
3. **Rational points** C+(Q) = {oo, (-2,0), (2,+-6)} for both curves: **holds (tier D), independently reproduced.**
   (a) 2-descent (`z49_descent.py`, my own code). Local square classes are given coordinates by Hilbert symbols against a
   basis chosen by a Gram-rank test, not by idealstar/ideallog. bnfcertify = 1 and h = 1 for both fields, so no GRH.
   - (5,4): dim A(S,2) = 21; local images 7, 3, 4, 2 at 2, 29, 4127, 80317 (the theoretical dimensions, with 60 further
     samples inside each); dim Sel = 2, so rank <= 1.
   - (6,5): dim Sel = 3, so rank <= 2.
   - Same results with seeds 1 and 2. delta(T), delta(P) and delta(D2) lie in Sel.
   - New: for (5,4) too, delta(P) = delta(T), so P is in T + 2J(Q).
   - Rank lower bounds, independently of X7: the 5-adic log P is nonzero, so P has infinite order; at p = 11, log P and
     log D2 are independent (minor of valuation 1).
   - Controls: 7 elliptic curves agree with PARI's ellrank bound (one of them is labelled "571a ?" in the script, a wrong
     guess at a model; it is a rank-2 curve); 571a1 with Sha[2] = (Z/2)^2 gives dim Sel = 2 at rank 0, as it should;
     y^2 = x^5 - x + 1 is sharp (bound 2, logs give >= 2).
   (b) Chabauty at other primes than 3, using Sage's Monsky–Washnitzer Coleman integrals and Stoll's bound "<= 1 rational
   point in a disk where some omega in Ann has nonvanishing reduction" (valid for p >= 3).
   - (5,4), p = 5: C(F_5) consists of exactly the 4 reductions of the known points, and every disk passes. At 7, 11 and 13
     every disk also passes, but there the bound only gives #C+(Q) <= 6, 15, 17 (disks without known points were not
     excluded): consistent, not decisive.
   - (6,5), p = 11: the 4 disks of known points pass. In each of the 8 other disks, an omega in Ann that vanishes at the
     residue point has int_oo^R omega of valuation exactly 1 while all other coefficients have valuation >= 2, so the disk
     has no rational point. p = 19 (`z49_sage_chab65_p19.txt`, 1238 s): the same, with 8 extra disks; the disk (a, -b)
     is the image of (a, b) under the involution; minor of the logs of valuation 2, so rank >= 2 again.
   On X7's own p = 3 argument: 3 is good for both curves (3 does not divide either discriminant); C(F_3) has 3 and 5 points
   (recounted here); X7's Strassmann tables are consistent; no disk is missed.
   (c) Integration: X7's repaired `integral2` gives I0 = int_oo^{(0, sqrt 10)} equal to Sage's to O(3^58) in all six
   coordinates, which tests the repaired routine against a known answer. Not re-checked: X7's 3-adic log P, log D2 (their
   supports lie in Weierstrass disks or over Q_9 at 3, which Sage cannot handle); the conclusions no longer depend on them.
   **Gaps (what must be trusted):**
   - PARI's bnfinit, bnfcertify, bnfsunit, nfhilbert, nfislocalpower, factorpadic. Both descents share PARI's bnf and
     S-unit code: a common-mode risk, reduced by bnfcertify.
   - Sage's precision tracking in Kedlaya's algorithm.
   - The theory: Schaefer/Stoll descent, Coleman integration, Stoll's bound.
   - No written proof with every step in exact arithmetic, so this does not meet "proved"; tier D, a candidate for tier C
     if the conductor accepts p-adic arithmetic with tracked precision.
4. **Bookkeeping: holds.**
   - X7 changes exactly the 20 open side supports of round 12, so 86 -> 66 (27 interior, 39 of shape 2b), one-to-one.
   - Round 13b's 54 = 20 side + 34 others. Its 32 closures are all non-side.
   - Combined: **34 supports (9 interior, 25 of shape 2b), 112 open sign patterns, k + l from 7 to 12**. With k + l = 7 only
     (3,4),(3,-3),(2,-4) and (4,3),(4,-2),(3,-3). List: `z49/residual_k6_l6_combined_z49.txt`.
   - Conditional on z47 for round 13b.
5. **Prior art: none found** (bounded search):
   - uwe-schwarz at head d35c18f: "Chabauty" appears only as a future step for other curves.
   - Auel–Singer, arXiv:2609.09351: genus-5 sections of the magic-square variety, no Chabauty, not these curves.
   - One web search.
   - Not searched: Voronsbekher's PDF, MagicNumbers, MathPages, MathSciNet.

### LEDGER rows (proposed; tier D, not released)

| Statement | Where | Checks |
|---|---|---|
| **Seven squares, the side families with twist ±3: (K, m) = (5, 4) and (6, 5) with e₁ = e₃ = +1 have no configuration, for every p, q, μ and exponent L (Theorems X7-C54, X7-C65).** Every configuration gives a rational point (x_C, ·) with x_C ≠ ±2 on C₊: y² = (x + 2)D̃(x) (genus 5, resp. 6; D̃ = V_K² + V_K V_m + 1), and C₊(ℚ) = {∞, (−2, 0), (2, ±6)}: 2-descent gives rank J(ℚ) = 1, resp. 2 (class groups and units certified by bnfcertify, no GRH; lower bounds from p-adic logarithms), and Chabauty–Coleman was run at 3 by X7 and, with separate code, at 5 (resp. 11 and 19) by z49. With 7G-M-1a (round 13; X7's Lemma X7-M8 is the same statement), all 20 side supports of the round-12 list (k, l ≤ 6) are closed: residual 86 → 66 (run 16, 29 November 2026; not released; agent X7; reviewed by a separate hostile AI agent, z49: holds, tier D; gaps: PARI and Sage must be trusted; the all-l extension rests on the round-10 sign-pattern assignment) | `x7/` (note `X7_SIDE_MOD8.md`), `z49/`; `reports/z49.md` | X7: `x7_descent_run.py` (10 s), `x7_chabauty.py` (20 s), `x7_chabauty65.py` (5 min with caches); z49: `z49_descent_run.py 54|65 1|2` (40–60 s each), `z49_sage_chab54.py` (5 min), `z49_sage_chab65.py 11` (11 min), `z49_sage_chab65.py 19 invol` (21 min), `z49_sage_I0_p3.py` + `z49_x7copy_chab65.py` + `z49_compare_I0.py` (1.5 min) |
| **Seven squares, residual after run 16 (k, l ≤ 6; if X7-C54, X7-C65 and round 13b all hold): 34 supports (9 interior, 25 of shape 2b), 112 sign patterns, none with k + l ≤ 6; for k + l = 7 only (3,4),(3,−3),(2,−4) and (4,3),(4,−2),(3,−3). No side support is left. The seven-square two-prime case stays open** (computed, tier D; z49, from `x7/residual_k6_l6_x7.txt` and round 13b's list, one-to-one) | `z49/residual_k6_l6_combined_z49.txt` | `z49_bookkeeping.py` (< 1 s) |

### CI lines (from `/home/claude/conductor/z49/`, `nice -n 10`, times measured here)

    python3 -I z49_identities.py > z49_identities.txt                   # mod-8 lemma (8448 cases), (I1), (I2); sympy; 10 s
    python3 -I z49_descent_run.py controls 1 > z49_descent_controls.txt # 7 elliptic controls vs ellrank; 1 s
    python3 -I z49_sha_control.py > z49_sha_control.txt                 # 571a1, Sha[2] = (Z/2)^2: dim Sel 2; 3 s
    python3 -I z49_descent_run.py 54 1 > z49_descent_54_s1.txt          # rank <= 1; 40 s (seed 2: z49_descent_54_s2.txt, ~40 s)
    python3 -I z49_descent_run.py 65 1 > z49_descent_65_s1.txt          # rank <= 2; 56 s (seed 2: z49_descent_65_s2.txt)
    python3 -I -u z49_undercount_control.py > z49_undercount_control.txt # 19 s
    python3 -I z49_sage_chab54.py > z49_sage_chab54.txt                 # (5,4) Chabauty at 5, 7, 11, 13; 286 s
    python3 -I z49_sage_scan65.py > z49_sage_scan65.txt                 # #C(F_p), p < 400; ~60 s
    python3 -I -u z49_sage_chab65.py 11 > z49_sage_chab65_p11.txt       # (6,5) Chabauty at 11; 632 s
    python3 -I -u z49_sage_chab65.py 19 invol > z49_sage_chab65_p19.txt       # (6,5) Chabauty at 19; add argument 'invol'; 1238 s
    python3 -I z49_sage_I0_p3.py > z49_sage_I0_p3.txt                   # Sage I0 at 3; 41 s
    python3 -I z49_x7copy_chab65.py > z49_x7copy_chab65.txt             # X7's script, instrumented copy, X7's caches; 48 s
    python3 -I z49_compare_I0.py                                        # < 1 s: valuations [58]*6
    python3 -I z49_bookkeeping.py > z49_bookkeeping.txt                 # < 1 s

The Sage scripts need passagemath 10.8 (installed here) and `sagestub.py`, which supplies the missing
`sage.misc.profiler` module (timing only). CI does not have this stack today: run these as recorded outputs, not as CI
jobs, unless passagemath is added. `z49_sage_chab65_p7_OBSOLETE_search_version.txt` is a negative run: at p = 7 no small
combination aD2 + bP + cT has its support over Q_7, so p = 7 was replaced by 11 and 19.

### Lean plan

- **Ring identities and decide; Lean-ready, no hypothesis beyond the statement:**
  - X7-M8 / 7G-M-1. `odd_norm_pow_four` decides over the 32 residue pairs mod 8. sub_dvd_pow_sub_pow gives the 4K-th
    powers. The middle term: prove p^{2(K-m)}X^{4m} = 1 mod 8 (7G-M-1's route; easier in Lean than X7's divisibility
    argument), state it for symbolic K, m with n = K + m, h = K - m. Corollary: from mu = +-3 (or +-3^j, j odd) by
    `decide` mod 8.
  - (I1) p^{4K+2}(x_C + 2)Dt(x_C) = 4A^2 U Ubar and (I2), as polynomial identities in x, y for the two fixed families
    (`ring` after clearing p^2; degree 26 is large but fine for `ring`), or via |P(w)|^2 = 3 + V_{2K} + V_{K+m} + V_{K-m}
    with Chebyshev V_n. Then the deduction "configuration -> u, v in Q with v^2 = (u+2)Dt(u), u != +-2": `field_simp`,
    plus `Int.Prime` facts (p odd prime, so xy != 0 and x^2 != y^2).
- **Named hypotheses (not provable with current Lean or Mathlib infrastructure):**
  - `CPlusPoints54 : ∀ u v : ℚ, v^2 = (u+2)*Dt5 u → u = -2 ∨ u = 2`, and `CPlusPoints65` likewise; tier D, two
    independent computations. A certificate route needs (i) a Selmer-group checker for hyperelliptic Jacobians (S-units of
    a degree-10/12 field, local square classes at 2): large; (ii) Coleman integrals with error bounds: no p-adic analysis
    of this kind in Mathlib; (iii) the rank lower bound could be done by "4P != 0 plus point counts" (finite, decidable).
    Recommend stating X7-C54/C65 with these named hypotheses, as `LemmaD` was in `lean_rank`.
  - For M8a: HgSide(b),(d) and HgT (tier C).
  - Lemma X's side identity (X), unless it is already in `SevenSquares`/`NineTwoPrimesEndgame` (Lemma X(ii) of T2 is
    kernel-checked; whether the seven-square side form with mu is there was not checked by z49).

### Files

`/home/claude/conductor/z49/`: the scripts above with `.txt` outputs; `residual_k6_l6_combined_z49.txt`;
`z49_sage_chab65_p11_data.txt`, `z49_sage_chab65_p19_data.txt` (the p-adic logs and base integrals);
`z49_sage_chab65_p19_TIMEOUT_partial.txt` (first p = 19 run, cut off by its timeout); `t_jac.py` (scratch). Untrusted clone:
`/home/claude/untrusted/z49/uwe` (read only, nothing run).
