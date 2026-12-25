# THEOREM_108: the degenerate class on the 108 rank-1 fibres r <= 40

Written with Claude (an AI model). Tier D: unrefereed; nobody has read this. "Proved" = written argument (here or in
the cited file), modulo the standard facts S1-S4 of `NONARCH_PROOFS.md`; "certified" = ball arithmetic; "computed" =
other machine output (PARI). No novelty claimed (no literature search was made for this specific statement).
8 December 2026 (UTC).

## Statement
**Theorem 108.** Let tau = r + is run over the 108 primitive tau with r <= 40 (r > s > 0, gcd(r, s) = 1, r - s odd)
for which E_n, n = n(tau), has Q-rank 1 (the list in `next/push3/cm1/step1_r40.json`, ranks by PARI `ellrank`).
On each such fibre, the degenerate class (class e0: the points R = alpha G + T of S(Q(i)) whose partner is
conj(R), i.e. the "real" points of heights.md C2'/cm1 R3c(b)) consists of exactly the 8 degenerate points
{0, 1, i, 1+i} G + {O, (0,0)}.

## Proof skeleton
1. *(Generator.)* S(Q(i)) = Z[i] G + E[2] on each of the 108 fibres, so every R in S(Q(i)) is alpha G + T with alpha in
   Z[i], T in E[2]. [computed: cm1 `step1_r40.json`; saturation argument for all p >= 3 via Chan (2.9) and for 1 + i
   via the non-square criterion: review_r3c finding 4.]
2. *(R3c reduction.)* At a real point, (Psi_1, Psi_i) = +-(Im beta^2, -Re beta^2) h(G), beta = alpha - (1+i)/2, so
   N(beta) h(G) = sqrt(Psi_1^2 + Psi_i^2) <= C0* := sqrt(C0(1)^2 + C0(i)^2), C0(c) := sup over Y(Qbar) of |Psi_c|.
   [proved: cm1 R3c(b), heights.md C2', review_r3c finding 7 (sign) and check table.]
3. *(Local decomposition.)* 8 Psi_c(y) = sum_v (n_v/[K:Q]) g_v(y) for y in Y(K), with g_v = sum chi lambda_v(Q_tau)
   + log|F_c|_v, div F_c = 2 sum chi Q_tau^*(O). Hence 8 C0(c) <= sum over places p <= oo of sup over Y(C_p) of |g_p|.
   [rev010_A SHOULD-1, added by INT010:] for y outside the 16 points of supp Z_c (degenerate pairs over t^4 = 1, all over
   Q(i)); a non-degenerate real point is never one of them, so steps 2-7 are unaffected.
   [identities proved symbolically: heights.md P2, `heights/Fc_identities.py`, review `r_identities.py`; the sign of
   div F_c certified (m = 0 test at t^4 = 1 on all 108 fibres, push3_certify sec. 2); decomposition: standard Neron
   theory S1.]
4. *(Non-archimedean places.)* sum_p sup|g_p^(1)| = 2 log c_h and sum_p sup|g_p^(i)| = 2 log|ab|; in particular
   g_2 = 0 and g_p = 0 for p | s1 s2. [proved here: `NONARCH_PROOFS.md` Theorems 1-3.]
5. *(Archimedean place.)* sup over Y(C) of |g_oo^(c)| <= X_c(tau), certified per fibre: X_1 in [0.9992, 1.3461],
   X_i in [1.1035, 15.4772]. [certified: push3_certify, `next/push3/certify/certified_table_m1.0.md`.]
6. *(Numbers.)* Hence 8 C0(1) <= X_1 + 2 log c_h, 8 C0(i) <= X_i + 2 log|ab|, and push3_certify's table gives
   C0* <= 1.1523 * (1/2) log(c_h/2) on all 108 fibres (max at 2+i), with all arithmetic in arb. With
   h(G) >= (1/2) log(c_h/2) [proved: heights.md C3 from Chan (2.3), review_r3c (c)], C0* < 1.16 h(G) < (5/2) h(G).
   (PARI's h(G) gives the sharper C0*/h(G) <= 0.876; not needed.)
7. *(Box.)* By 2 and 6, N(beta) < 5/2. For alpha in Z[i], N(alpha - (1+i)/2) is in {1/2, 5/2, 9/2, ...}, so
   N(beta) = 1/2 and alpha in {0, 1, i, 1+i}. Of the 16 points alpha G + T with these alpha and T in E[2], exactly the
   8 with T in {O, (0,0)} are real, for every tau. [proved by exact algebra over Q(t), uniform in tau: review_r3c
   `r_box16.py` (|a|, |b| <= 1, all four T) and cm1; also inside the |a|, |b| <= 10 PARI box.] QED.

Independent consistency evidence (not used in the proof): the Mordell-Weil sieve (cm1, not reviewed) excludes every
non-degenerate real point with N(alpha) < 2.68e10 on these fibres; the exact searches find only the 8 points.

## Dependency table
| # | input | status | where |
|---|---|---|---|
| 1 | rank E_n(Q) = 1 on the 108 fibres | computed (PARI ellrank) | cm1 `step1_r40.json` |
| 2 | S(Q(i)) = Z[i] G + E[2] | computed (PARI) + written saturation argument | cm1 `step1_r40.json`; review_r3c finding 4 |
| 3 | 8 Psi_c = sum chi hhat(Q_tau) (psi-terms cancel) | proved (bilinearity) | heights.md D1; review_r3c check table |
| 4 | F_c identities, div F_c = 2 Z_c | proved symbolically (sympy) | heights P2, `heights/Fc_identities.py`; review `r_identities.py` |
| 5 | sign of div F_c (+2 Z_c) | certified (m = 0 at t^4 = 1, 108 fibres) | push3_certify sec. 2 |
| 6 | decomposition into Neron local terms | standard (S1: Silverman, Advanced Topics, Ch. VI) | heights E0/F6 |
| 7 | real-point formula, N(beta) h(G) <= C0* | proved | cm1 R3c(b); heights C2'; review finding 7 |
| 8 | non-archimedean sups, every p (incl. p = 2) | **proved here**, modulo S1-S4 | `NONARCH_PROOFS.md` |
| 9 | archimedean sups X_c per fibre | certified (arb); [rev010_A SHOULD-2, added by INT010:] the certifier is AI-written and reviewed only by AI cross-checks: an independent evaluator (agreement 1e-16 / 2.5e-14), containment 4000 checks / 0 misses, re-runs on other subdivisions (11 fibres; 46 rho-cuts incl. [0.85, 0.891125]) | push3_certify `certified_table_m1.0.md` |
| 10 | h(G) >= (1/2) log(c_h/2) | proved from Chan (2.3) (published) | heights C3; review_r3c (c) |
| 11 | 16-candidate step | proved (exact algebra, uniform in tau) | review_r3c `r_box16.py`; cm1 step 3 |
| 12 | arithmetic of step 6 (C0* <= 1.1523 (1/2) log(c_h/2)) | certified (arb, upward rounding) | push3_certify `combine.py`, table |
Consistency checks (not inputs): 10 informative algebraic points on 6 fibres (2+i, 4+i, 7+4i by review_r3c; 8+3i,
16+i, 4+3i here, `global2/cubic_*.log`): the non-archimedean part of 8 Psi_c is an exact combination of log p with
p | c_h (c = 1) resp. p | ab (c = i) only, inside the proved ranges, and never involves log 2 or p | s1 s2.

Standard facts S1-S4 (Neron local heights; Thuillier's potential theory on Berkovich curves; models, Shilov points and
local degrees; skeleta) are listed with references in `NONARCH_PROOFS.md`. [rev010_A MUST-1, applied by INT010; it
replaces "Theorem numbers there are partly from memory; see the CITATIONS note":] their citations are rev010_A's
replacement text, now in `NONARCH_PROOFS.md` (numbering checked through secondary sources, not the books).

## Uniform statement (status)
Theorem 108's argument is uniform in tau except for input 9 (and inputs 1, 2, which are hypotheses of the uniform
statement). With inputs 3-8, 10, 11 uniform, the uniform statement "for every primitive tau with rank 1 and
S(Q(i)) = Z[i] G + E[2], the degenerate class is the 8 degenerate points" follows from
    sup over Y(C) of |g_oo^(c)| <= 5 log c_h - 5   (c = 1, i)          (heights.md F9; c_h >= 25 always),
and g_oo depends on tau only through rho* = min(s1, s2)/max(s1, s2):
- through rho = s2/s1: push3_certify sec. 5 (F_c homogeneous of degree 0; over C all D are isomorphic by scalings,
  Neron functions change by constants that cancel in the chi-sum; checked numerically there and here: FibRho2(8/15)
  reproduces Fib(4,1) to 4e-16);
- rho <-> 1/rho: [rev010_A MUST-2, applied by INT010; it replaces the sketch "rho <-> 1/rho (proved here, sketch)"]
> *Lemma S.* (a) The origin may be either point over t = 1: changing it to the other one replaces every Q_tau by
> (1+c) kappa - Q_{tau3 tau}; since lambda is even, chi(tau3) = 1, and Q_tau3 = (1+c) kappa - Q_1, Q_tau1 + Q_tau2 =
> (1+c) kappa, both sum_chi lambda(Q_tau) and Z_c are unchanged, so g is unchanged. (b) Over C let
> phi: D' = D_(s2,s1) -> D = D_(s1,s2), (t, v) -> (1/t, i v/t^2) (y scaled by sqrt(e0)); it maps t-fibres to t-fibres,
> in particular the fibre over t = 1 to itself; take O' := phi^-1(O) (allowed by (a)). Then phi: (D', O') -> (D, O)
> is an isomorphism of elliptic curves, so it commutes with the normalised [i] and sends kappa' to kappa; Phi = phi x phi
> maps Y' = {t1 t2 = 1} onto Y and commutes with the deck group; Q_tau o Phi = phi o Q'_tau, lambda o phi = lambda' +
> const, Phi^* Z_c = Z'_c, so F_c o Phi = const * F'_c and g o Phi = g' + const; both sides are odd under tau1, so the
> constant is 0 and sup|g'| = sup|g|.
  (rev010_A checked it with its own evaluator: |g(t; rho)| = |g(t; 1/rho)| at 72 points, rho in {3/4, 0.07, 0.2, 0.45,
  0.6, 0.8, 0.89}, max difference 1.8e-15; the base-point independence (a) also holds numerically.)
Threshold actually needed (with c_h >= 25 for every primitive tau and |ab| < c_h): C0* < (5/2) h(G) follows from
    max(X_1, X_i) < [rev_c0sym SHOULD-3, applied by INT094 on 23 December 2026; it replaces "5.0711 log c_h - 4.9013",
    which is 3.2e-5 log c_h - 9e-6 too generous] (5 sqrt2 - 2) log c_h - 5 sqrt2 log 2, in particular from max(X_1, X_i) < 11.42 for every tau.
So a certified bound max(X_1, X_i) < 11.42 on a rho*-interval I proves: **for every primitive tau with rho*(tau) in I,
rank E_n(Q) = 1 and S(Q(i)) = Z[i] G + E[2], the degenerate class is exactly the 8 degenerate points**
([rev010_A MUST-3, applied by INT010; it replaces "(an infinite family when I has interior)"] Theorem 108-rho (surface W)
applies to every primitive tau with rho* in [0.06, 0.891125] (infinitely many tau) that satisfies the per-fibre
hypotheses rank E_n(Q) = 1 and S(Q(i)) = Z[i] G + E[2]; whether infinitely many tau satisfy them is not known.) Step C of push4_harden certifies this on a
rho*-range (see below); the ends rho* -> 0 and rho* -> 1 remain open.

## Theorem 108-rho (surface W) (called Theorem U in push4_harden; renamed in 0.10.0, rev010_A SHOULD-6) (uniform on a rho*-range; Tier D, same dependencies as Theorem 108 with input 9 replaced)
Let I = the union of the certified rho*-ranges listed in `rho/aggregate.log` under "ranges with every interval below
11.42" (final, 15:07 UTC: [0.06, 0.891125], sup|g_oo^(1)| <= 10.873, sup|g_oo^(i)| <= 6.700). For every primitive tau with rho*(tau) in I such that
rank E_n(Q) = 1 and S(Q(i)) = Z[i] G + E[2], the degenerate class is exactly the 8 degenerate points.
Proof: steps 2-7 of Theorem 108 with X_c replaced by the certified rho-interval bounds (`rho/rho2.py`, `rho/adapt*.jsonl`;
certified, 0 uncovered boxes, max(sup1, supi) < 11.42 on every interval of I; [rev010_A SHOULD-2, SHOULD-3, added by INT010:]
the certifier is AI-written and reviewed only by AI cross-checks, as in row 9 of the dependency table; the loosest interval,
[0.8795, 0.881], passes with the c = 1 bound 10.873 (margin 0.55), and on finer cuts its bound is 1.46 (rev010_A's re-run)),
the threshold 11.42 (above), and the
rho <-> 1/rho symmetry (above). Inputs 1-2 are hypotheses.
Open for the full uniform statement: rho* outside I. [23 December 2026, after 0.9.2: done at tier D by Theorem 108-sym, which bounds the archimedean term in closed form for every rho (LEDGER.md, section "The surface W, continued"; `surface_w/degenerate_sym/`); the targets below are kept as written.] Targets (sufficient): sup|g_oo| < (5 sqrt2 - 2) log c_h - 5 sqrt2 log 2 [rev_c0sym SHOULD-3] with
c_h >= (1 + rho*^2) max(rho*^-2, (1 - rho*)^-2, 25/(1 + rho*^2)); near rho* = 0 this allows ~10.1 log(1/rho*),
near rho* = 1 about 10.1 log(1/(1 - rho*)).

Remark (exact value at t = 0, conditional): at the points y0 over t = 0 (field Q(i, sqrt e0)), Theorems 1-3 give
g_p^(1)(y0) averaging to 0 over the two primes above each p | c_h (the sheet sign of w/(s1^2 - s2^2 t^4) = +-i s2/s1
flips between them) and g_p^(i)(y0) = +-2 v_p(ab) log p with sign + for p | s1 - s2 and - for p | s1 + s2 (or the
reverse), the same at every place above p. With 8 Psi_c(y0) = 0 (PARI exact heights, heights.md F5) the global
identity then gives g_oo^(1)(y0) = 0 and |g_oo^(i)(y0)| = 2 log((s1 + s2)/|s1 - s2|) exactly, explaining push3_certify's
certified-on-108 identity. (A lower bound for X_i, not used.)
