> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push3_certify.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 b1d23bad08d514ad…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. This report's item 3 ("conditional on the non-archimedean bounds", "only a sketch at p = 2") is superseded by Propositions NA-1..3 (`../harden/NONARCH_PROOFS.md`, rev010_A: hold).

# push3_certify: certified archimedean bound for g_oo^(c) (ball arithmetic)

Written with Claude (an AI model). Tier D: nothing here has been read by a person. "Certified" means: every
inequality comes from arb/acb ball arithmetic (python-flint 0.9.0, 128-bit balls) or from a proved estimate written
out here. The code has not been reviewed by anyone. No novelty claim. Nothing sent or pushed.

## VERDICT (07:20 UTC, final)
1. **Archimedean place: CERTIFIED on all 108 rank-1 fibres** (ball arithmetic over a complete cover of P^1_t; 0
   uncovered boxes, 0 errors; the cancellation of the log singularities at t = +-1, +-i certified on every fibre).
   Per fibre, sup over Y(C) of |g_oo^(1)| <= X_1 in [0.9992, 1.3461] and |g_oo^(i)| <= X_i in [1.1035, 15.4772]
   (table: `next/push3/certify/certified_table_m1.0.md`). Examples: 2+i: X_1 = 1.2070, X_i = 4.8874; 12+5i:
   X_1 = 1.0059, X_i = 11.9524. The batch stops refining at "sampled value + 1" (a stopping rule; the bound is what
   the balls give); tighter runs: 2+i: X_1 = 0.3081, X_i = 3.9748; 12+5i: X_1 = 0.1076, X_i = 11.0218 (sampled
   0.2081, 3.8918; 0.0076, 10.9529). Certified LOWER bound for c = i on all 108: |g_oo^(i)| at t = 0 and t = oo
   equals 2 log((s1+s2)/|s1-s2|) to 1e-15 (`t0_check.log`), so the helper's c = i sup is right to within the gap
   (<= 0.083 on 2+i and <= 0.069 on 12+5i in the tight runs). Also g_oo^(1) = 0 at t = 0, oo.
2. **C0* < 2.5 h(G) on all 108 fibres**: max C0*/h(G) = 0.8759 (at 2+i; range 0.730 to 0.876), and also with the
   PROVED lower bound h(G) >= (1/2) log(c_h/2) instead of PARI's h(G): max ratio 1.1523 (at 2+i). The review's
   weaker sufficient condition C0* < 110 h(G) holds with a factor > 100 to spare.
3. **Hence, on each of the 108 fibres: "the degenerate class has only the 8 degenerate points"**, CONDITIONAL on the
   non-archimedean bounds. It rests on: (a) Theorem R3c (proved modulo standard height theory; exact identities
   over Q(i)(t); unrefereed); (b) the generator check E_n(Q(i)) = Z[i]G + E[2] (PARI, cm1 `step1_r40.json`); (c) the
   certified archimedean sup (this report); (d) the non-archimedean bounds of heights.md F8 (8 C0(1) <= X_1 + 2 log c_h,
   8 C0(i) <= X_i + 2 log|ab|): **a proof sketch for odd p (Berkovich potential theory, not written out in full), and
   only a SKETCH at p = 2 (g_2 = 0 is assumed, not proved; the numerics on 14 fibres agree)**; (e) the decomposition
   8 Psi_c = sum_v g_v (standard Neron theory, heights.md E0/F6). The Mordell-Weil sieve is not needed once
   C0* < 2.5 h(G), but it makes the conclusion robust: it excludes N(alpha) < 2.68e10 on these fibres, so the
   conclusion survives an error in sum_p sup|g_p| of up to about 1e11 h(G). An explicit (however crude) bound for
   sup|g_2| would therefore remove the p = 2 caveat; I did not derive one.
4. **Uniformity (task 4): not certified.** Reduction found and checked: g_oo depends only on rho = s2/s1
   (`scaling_check.log`), and over C the whole family is the FIXED lemniscatic curve V^2 = 1 - X^4 (X = sqrt(rho) x)
   with the correspondence X1 X2 = rho and moving origin O_rho = (sqrt(rho), sqrt(1 - rho^2)). A rho-ball evaluator
   on the fixed curve works and passes its containment self-test (`rho_fixed.py`), but certifying a rho-INTERVAL
   failed near t = +-1 (the rho-uncertainty swamps the small u_tau there); the fix is known (section 5), not done.
   On the 108 fibres rho ranges over [0.026, 0.9986]; only the c = i sup grows, like 2 log((1+rho)/(1-rho)) as rho -> 1.

## 1. The function g_oo^(c) (as heights.md D3/E0 and heights/ginf.py define it)
Y = {(R1, R2) in E x E : x(R1) x(R2) = 1}, E = S: y^2 = x^3 + A x over Q(i) (heights/step1_copy.build), t = x(R1)
(the V/U coordinate of D: e0 y^2 = s1^2 - s2^2 x^4), x(R2) = 1/t, v_j = e0 y_j, w = e0 y1 y2 t^2 = v1 v2 t^2/e0.
Deck group of Y -> P^1_t: tau1 (R2 -> kappa - R2, i.e. v2 -> -v2), tau2 (R1 -> kappa - R1), tau3 = both;
chi = (+1, -1, -1, +1) on (1, tau1, tau2, tau3); kappa = image of (t, v) = (1, -q) (sum of any fibre of x).
    g_oo^(c)(y) = sum_tau chi(tau) lam(Q_tau(y)) + log|F_c(y)|,   Q_tau = R1^tau + [c] R2^tau,
    F_1 = (w - P)/(w + P), P = (c_h^2 t^2 - 2M^2(1 + t^4))/ab;   F_i = (w - ab t^2)/(w + ab t^2),
lam = archimedean Neron function in PARI's normalisation (twice Silverman's; ginf.py: lam(z) = -2 log|sigma(z)| +
Re(z eta(z))); additive constants cancel because sum chi = 0. [i](x, y) = (-x, i y) <-> z -> i z.
Readings fixed where the files leave a choice; all reproduce heights/ginf.py to 5e-15 at 36 random points on 2+i,
12+5i, 5+4i in both charts (`compare_ginf.log`), and the reviewer's independent sigma/eta code gives the same sups
(review_r3c/ginf_12_5.log: 0.007601 and 10.952927; my certified values at t = 0, oo: 10.9529271039):
(a) sign +log|F_c| (the helper chose it by boundedness; here it is CERTIFIED at t = +-1, +-i by the m = 0 test, sec. 2);
(b) lam via theta functions: Lambda = omega Z[i], u = z/omega, lam(u) = 2[-log|theta1(u, i)| + pi (Im u)^2] (+ const):
exactly Z[i]-periodic, singularity -2 log|u| at 0, constant Laplacian, so it is the Neron function up to a constant;
(c) omega^4 = -g2(Z[i])/(4A) (any 4th root gives the same lattice omega Z[i]). No real ambiguity was found; the
heights.md checks (sup at t = +-1 for c = 1, at t -> 0, oo for c = i) are reproduced.

Exact facts used:
- **Invariant differential**: (toS)^*(dX/(2Y)) = -(1/2) dx/v on D, generic in s1, s2, e0, q (symbolic identity,
  `kappa0_check.py`). So dz1/dt = -1/(2 v1), dz2/dt = +1/(2 t^2 v2).
- **|g| depends on t only**: Q_tau(tau' y) = Q_{tau tau'}(y), chi is a character and F_c o tau' = F_c^{chi(tau')}
  (w -> -w under tau1, tau2), so g o tau' = chi(tau') g. Hence sup over Y(C) = sup over t in P^1(C), and each box may
  use any of the 4 sheets: no elliptic logarithm is ever continued around a branch point.
- **Factored F_c**: (W - Pc)(W + Pc) = kap_c E_c(p), kap_1 = -(M c_h/ab)^2, E_1 = (p^2 - 1)^4, kap_i = -M^2,
  E_i = (p^4 - 1)^2 (heights.md P2, `heights/Fc_identities.py`), in both charts (W := S1 S2/e0 is the same octic in
  p = t and p = 1/t). So log|F_c| = log|kap| + log|E| - 2 log|W + Pc| = 2 log|W - Pc| - log|kap| - log|E|; the
  evaluator divides by whichever factor is bounded away from 0, which removes the cancellation near t^4 = 1.
- **t = 0 and t = oo are ordinary points** (the reviewer's point (2)): in chart T, S1(0) = sqrt(e0) s1, S2(0) =
  sqrt(-e0) s2, dz_j/dp, W, P_c and E_c are finite and non-zero at p = 0 (E_c(0) = 1), and chart S is the same at
  t = oo. They are covered by ordinary boxes; the c = i maximum sits there and is certified from both sides.

## 2. Certification method (`cert.py`, `driver.py`)
Cover of P^1_t by closed sets:
- chart T: p = t, |p| <= 1; chart S: p = 1/t, |p| <= 1. Chart T: S1 = sqrt(e0(s1^2 - s2^2 p^4)) = v1,
  S2 = sqrt(e0(s1^2 p^4 - s2^2)) = t^2 v2, dz1/dp = -1/(2 S1), dz2/dp = +1/(2 S2); chart S symmetric (signs swapped).
- 4 branch discs per chart, D(b, rhoB) around b = rho_b i^k, rho_b = sqrt(min(s1,s2)/max(s1,s2)), in the coordinate
  sig with p = b + sig^2: S_a = sig * sqrt(lead (p^3 + b p^2 + b^2 p + b^3)), dz_a/dsig = -+1/Shat_a, all analytic in sig.
- 4 max-principle discs Delta = D_T(t0, rhoD), t0 in {1, -1, i, -i}: the only points where single terms are singular
  (F_c has zeros/poles only on t^4 = 1 by the identity above; Q_tau = O only over t^4 = 1 by heights.md C1's
  support statement; elsewhere every box evaluation itself certifies theta1(u_tau) != 0).
  rhoD = min((1 - rho_b)/3, 0.2), rhoB = min((1 - rho_b)/3, rho_b/4).
- Skip tests (a box is skipped only if it lies inside a special disc or outside the unit disc of its chart) carry
  safety margins of 1e-9 against float rounding; float box centres are exact dyadics, children are inflated by 1e-13.
Box evaluation (square box B, reference point p_c = its centre):
- S_j on B: S_j(p_c) exp(log(q_j(B)/q_j(p_c))/2), only if Re(q_j(B)/q_j(p_c)) > 0 on the whole ball (so it is the
  analytic continuation from p_c). (acb sqrt is very lossy on balls straddling the real axis; exp(log/2) is not.)
- u_j(p_c) = z_j(p_c)/omega: approximate by acb.elliptic_inv_p, then a Krawczyk test for wp(u) = omega^2 X on a
  disc of radius 2^-64 (wp' = -sigma(2u)/sigma(u)^4), then the sign by excluding wp'(U) = -2 omega^3 Y: a rigorous ball.
- u_tau on B: u_tau(p_c) + (B - p_c) D_tau(B), D_tau = (+-dz1/dp +- c dz2/dp)/omega on B (mean value theorem on the
  segment; the derivatives are combined before multiplying, which keeps u1 + u2 = O((t-1)^2) near t = 1).
- theta1 and theta1' by their series (7 terms) with explicit tails (4 e^{-pi((N+1/2)^2 - (2N+1))} etc.) for
  |Im u| < 1 after reducing u mod Z[i]; log|z| from endpoint bounds of |Re z|, |Im z|.
- Centred form: g(B) in g(p_c) + 2 Re((B - p_c) G(B)), G = dg/dp (Wirtinger derivative) on B:
    d lam(u(p))/dp = -u'(p)[theta1'(u)/theta1(u) + 2 pi i Im u],
    d log|F_c|/dp = (1/2)[E'/E - 2(W' + Pc')/(W + Pc)]  or  (1/2)[2(W' - Pc')/(W - Pc) - E'/E],  E'/E = sum m_k/(p - r_k),
  with W +- Pc on B again in mean-value form. Any failure (a ball that may contain 0, Re ratio not > 0, Krawczyk
  failure) only causes subdivision. Self-test: 4380 random points in random boxes of every chart type (T, S, branch
  charts, boxes on circles of radius rhoD, 1e-3 rhoD, 1e-6 rhoD around t0) on 2+i, 12+5i, 5+4i, 39+38i:
  0 misses (up to the sheet sign) (`containment_test.log`).
- Subdivision: 16 x 16 squares per chart, then quadtree until the certified upper bound for |g| is below the stopping
  threshold T_c (or the enclosure is narrower than 0.02). The certified bound X_c is the max of the upper bounds over
  all accepted boxes and discs. T_1 = |4h(G) - 2 log c_h| + 1, T_i = 2 log((s1+s2)/|s1-s2|) + 1.
Max-principle discs (log singularities handled without expansions):
- On Delta (no branch point: lower bounds for |S_j^2| on 16 x 16 sub-squares) choose holomorphic lifts u_tau. Then
  g = H_a + P_a, H_a = sum chi(-2 log|theta1(u_tau)|) + log|F_c| + 2 pi sum chi(2 a_tau Im u_tau - a_tau^2) harmonic on
  Delta minus {t0}, P_a = 2 pi sum chi (Im u_tau - a_tau)^2, a_tau = Im u_tau(t0). If H_a has no log term at t0 (m = 0),
  it is harmonic on Delta, and the maximum principle gives
      sup_Delta |g| <= max_{|t - t0| = rhoD} |g| + 2 sup_Delta |P_a|,   sup |P_a| <= 4 pi (rhoD L)^2,
  L >= sup_Delta (|dz1/dt| + |dz2/dt|)/|omega| (independent of the lift). The circle is covered by squares on it.
- m = 0 is CERTIFIED: H_a = m log|t - t0| + (harmonic), so circle means at radii rhoD and rhoD/K give
  |m| log K <= M_out + M_in + 2 sup|P_a|; the code takes log K > M_out + M_in + 2 sup|P_a| (about 10.7), so m = 0.
  (This is also the certified sign check of +log|F_c|, on every sheet, since |g| is sheet-independent.)

## 3. Certified numbers
Full table: `next/push3/certify/certified_table_m1.0.md` (summary in `combine_m1.0.log`) (per fibre: X_1, X_i, C0(1), C0(i), C0*, h(G), (1/2)log(c_h/2),
both ratios, boxes, seconds). C0(1) = (X_1 + 2 log c_h)/8, C0(i) = (X_i + 2 log|ab|)/8 (heights.md F8), C0* = sqrt(C0(1)^2 + C0(i)^2),
all in arb with upward rounding.
Batch (version 2, 108 fibres, threshold "sampled + 1"): all 108 certified; 1.70e6 boxes, 1302 s on 2 cores;
min margin in the m = 0 test (log K - M_out - M_in - 2 sup|P_a|) = 9.30 > 0 over all 432 discs; sup|P_a| <= 3.9e-4.
X_1 in [0.9992, 1.3461], X_i in [1.1035, 15.4772], C0*/h(G) in [0.730, 0.876], C0*/((1/2)log(c_h/2)) in [0.764, 1.153].
Certified X minus sampled value: c = 1 in [0.989, 1.000], c = i in [0.945, 1.000] (the stopping rule).
Selected rows (upper bounds rounded up, the proved lower bound rounded down):

| tau | X_1 | X_i | C0(1) | C0(i) | C0* | h(G) PARI | (1/2)log(c_h/2) | C0*/h(G) | C0*/((1/2)log(c_h/2)) |
|---|---|---|---|---|---|---|---|---|---|
| 2+1i | 1.2070 | 4.8874 | 0.9556 | 1.0974 | 1.4552 | 1.6615 | 1.2628 | 0.8759 | 1.1523 |
| 12+5i | 1.0059 | 11.9524 | 2.6907 | 2.8632 | 3.9291 | 5.1318 | 4.7833 | 0.7657 | 0.8215 |
| 19+8i | 1.0192 | 9.8922 | 3.1535 | 3.3227 | 4.5809 | 6.0573 | 5.7055 | 0.7563 | 0.8029 |
| 29+12i | 0.9992 | 15.4772 | 3.5713 | 3.7445 | 5.1745 | 6.8930 | 6.5460 | 0.7507 | 0.7905 |
| 39+38i | 1.0457 | 1.1035 | 4.1281 | 4.1350 | 5.8428 | 8.0061 | 7.6480 | 0.7298 | 0.7640 |

Tight runs (threshold "sampled + 0.1", `run_2_1_m0.1.log`, `run_12_5_m0.1.log`): 2+i: X_1 = 0.30807, X_i = 3.97477
(41515 boxes, 31 s); 12+5i: X_1 = 0.10759, X_i = 11.02177 (94655 boxes, 68 s).

## 4. What is and is not proved, per fibre
Proved here (modulo trusting arb and my code): the archimedean sup bounds X_c, including the cancellation of the log
singularities at t^4 = 1 (m = 0) and the sign of log|F_c|. Used as given: R3c and its exact identities (cm1, heights
P1-P2), heights C1's support statement for Q_tau = O, the identity (W-P)(W+P) = kap E, the generator check (PARI).
Sketch only: the non-archimedean sups (F8; odd p: proof sketch via Berkovich potential theory; **p = 2: sketch**).
Numerical only: PARI's h(G) (but the check also passes with the proved lower bound (1/2)log(c_h/2), which is from
Chan (2.3) as quoted in heights.md B1/C3).

## 5. Uniformity in tau (task 4): reduction, a working rho-family evaluator, no uniform certificate
- g_oo^(c) depends on (s1, s2) only through rho = s2/s1 (F_1, F_i are homogeneous of degree 0; over C all D, S are
  isomorphic by scalings and the Neron functions change by constants that cancel). Checked: identical |g| (to double
  precision) for (s1, s2) and (2s1, 2s2), (3s1, 3s2) on 4 pairs (`scaling_check.log`).
- With s1 = 1, X = sqrt(rho) x: D is the FIXED curve V^2 = 1 - X^4, Y_rho = {X1 X2 = rho}, origin
  O_rho = (sqrt(rho), sqrt(1 - rho^2)). Degenerations: rho -> 0 (r/s -> 1 or oo) and rho -> 1 (r/s -> 1 + sqrt 2;
  O_rho tends to a branch point and the branch points of Y_rho tend to t^4 = 1), the reviewer's list. On the 108
  fibres rho ranges over [0.026, 0.9986].
- `rho.py`: rho as a ball through the Weierstrass model: fails (width amplification ~100x in the model change).
- `rho_fixed.py`: evaluator on the fixed curve (all points mapped to the 2+i model, u = u_ref(P) - u_ref(O_rho),
  kappa_rho = kappa_ref - 2 u_ref(O_rho), rho-dependence by a mean-value form in rho). Thin rho = 8/15 reproduces
  Fib(4,1) to 4e-16; rho-balls of width 0.005 to 0.02: 108 containment checks against thin evaluations, 0 misses;
  box widths ~1.1 to 1.8 at h = 1/128 for rho-width 0.02.
- `rho_cert.py` (cover + discs for a rho-interval): NOT successful in the time left. Near t0 = +-1 the rho-uncertainty
  of the separately enclosed u1, u2, u_kappa swamps |u_tau| ~ |t - t0|^k (the same cancellation problem that the
  combined derivative D_tau solves in t), so boxes near Delta fail (test on rho in [0.5, 0.504]: 36 uncovered boxes,
  one garbage bound ~4e5). Fix: enclose d u_tau/d rho as one combined ball per term (as for d/dt), and take m = 0 from
  the per-fibre certificates plus constancy of the integer m in rho (in `rho_cert.py`: inner circle skipped, cited).
  Then a rho-range [rho0, 1 - eps] by intervals, and the two ends by asymptotics (for c = i the t = 0 identity
  |g^(i)(0)| = 2 log((1+rho)/(1-rho)) is certified on the 108 fibres and is presumably exact).

## Files (all under `next/push3/certify/`, each "Written with Claude (an AI model)")
- `fibre.py` (fibre data, copy of heights' build); `kappa0_check.py`/`.log` (dz = -(1/2) dx/v, symbolic).
- `cert.py` (ball evaluator: `eval_box` first order, `eval_cf` centred form); `driver.py` (cover, subdivision, branch
  charts, max-principle discs, m = 0 test); `batch.py` -> `batch_results.jsonl` (version 2 = final; `batch_results_v1.jsonl`
  is an earlier run without the float safety margins in the skip tests, same numbers); `combine.py` ->
  `certified_table_m1.0.md`.
- Checks: `compare_ginf.py`/`.log` (vs heights/ginf.py), `containment_test.py`/`.log` (and `_postrefactor.log`, rerun
  after a behaviour-preserving refactor of `eval_cf`; `run_2_1_postrefactor.log` reproduces the batch numbers for 2+i
  exactly), `t0_check.py`/`.log`/`.json`, `scaling_check.py`/`.log`; tight runs `run_2_1_m0.1.log`, `run_12_5_m0.1.log`.
- Task 4: `rho.py` (failed route), `rho_fixed.py` (fixed-curve evaluator, `python3 -I rho_fixed.py ball` self-test),
  `rho_cert.py` (incomplete).
- How to rerun one fibre: `cd next/push3/certify; python3 -I driver.py 2 1 1.0` (r, s, threshold margin); all fibres:
  `python3 -I batch.py 0 2 1.0` and `... 1 2 1.0` in parallel, then `python3 -I combine.py 1.0`.
