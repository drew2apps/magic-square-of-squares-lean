# heights.md: explicit height constants for the uniform DM box (helper for push3_cm1)

Written with Claude (an AI model). Tier D: nothing here has been read by a person. Started 05:00 UTC, 8 Dec 2026.

## TOP SUMMARY (06:06 UTC, final for this session; newest first; details in sections F, E, D, C below)
[review_r3c finding 1 (MUST), applied by INT010: the first sentence of this summary is replaced by the following; the
original sentence is kept below, struck through in meaning: its "<= 0.93 for every tau" is an estimate, not a bound]

> **Estimate, not a theorem:** sampling gives sup|g_oo^(1)| = |4h(G) - 2 log c_h| (at t^4 = 1) and
> sup|g_oo^(i)| = 2 log((s1+s2)/|s1-s2|) (as t -> 0, oo) on all fibres sampled, and a proof SKETCH gives
> g_p = 0 unless p | c_h (c = 1) or p | ab (c = i), with |g_p| <= 2 v_p log p. IF these hold, C0(1) = h(G)/2,
> C0(i) <= (1/2) log(s1 + s2), and C0*/h(G) <= 0.770 (maximum over all 737 primitive tau with r <= 60, any
> rank, attained at 2+i; independent review `reports/review_r3c.md`). None of the three local statements is proved.

(Later work, not reviewed by review_r3c: the non-archimedean statements are Propositions NA-1..3 (surface W) of
`../harden/NONARCH_PROOFS.md`, reviewed by rev010_A; the archimedean sups are certified per fibre in `../certify/` and on a
rho-interval in `../harden/rho/`. `reports/review_r3c.md` is `reviews/review_r3c.md` in this repository.)

**Answer to the coordinator's question, via the local decomposition instead of eta:**
**C0(1) = h(G)/2 and C0(i) <= (1/2) log(s1 + s2) (ESTIMATES, from exact-looking local sups), hence
C0*/h(G) <= 0.77 on all 108 rank-1 fibres (max at 2+i) and <= 0.93 for every tau. If proved, R3c gives
N(alpha - (1+i)/2) <= 0.77 < 5/2, so only the 8 degenerate points are real: H1 on every rank-1 fibre where G
generates E_n(Q(i)) mod torsion, uniformly, with no condition on core(n).** (Lower bound C0(1) >= h(G)/2 is PROVED:
the degenerate points have |Psi_1| = h(G)/2.)
PROVED or exact (unrefereed):
  P1. 8 Psi_c(y) = sum_tau chi(tau) h(R1^tau + c R2^tau): the psi1, psi2 terms cancel identically in the chi-sum.
  P2. Explicit functions on Y with div F_c = 2 sum_tau chi(tau) tau^* phi_c^*(O) (= 2 Z_c), w = e0 y1 y2 t^2,
      M = s1 s2, ab = s1^2 - s2^2, c_h = s1^2 + s2^2:
        F_i = (w - ab t^2)/(w + ab t^2),   F_1 = (w - P)/(w + P),   P = (c_h^2 t^2 - 2 M^2 (1 + t^4))/ab,
      from the identities w^2 - ab^2 t^4 = -M^2 (t^4 - 1)^2 and P^2 - w^2 = (M c_h/ab)^2 (t^2 - 1)^4 on H
      (`Fc_identities.py`, symbolic in s1, s2, t; sign of the divisor checked numerically at infinity).
      So the report's N is 2 and 8 Psi_c = sum_v g_v, g_v := sum chi lambda_v(Q_tau) + log|F_c|_v, bounded,
      odd under tau1, and g_v = 0 at every place of good reduction of E, Y, F_c (standard argument, sketched in
      E0/F1; also seen numerically: exactly 0 at p = 13, 17 on 2+i).
  P3. h(G) >= (1/2) log(c_h/2) = log(r^2+s^2) - (1/2) log 2 and h(G) >= (1/4) log n (Chan (2.3) on P_tri = -2G).
  P4. B_c^H torsion, uniformly (C1), independently of cm1's exact computation.
  P5. Non-arch reduction to finitely many values (F1, standard Berkovich potential theory): Delta g_p =
      2 sum chi Q_tau^*(mu_E) with mu_E a Dirac mass (E has potentially good reduction everywhere), so
      sup |g_p| = max of |g_p| over the genus >= 1 vertices of the stable reduction of Y that map onto E mod p.
      For p | c_h: the stable reduction is two genus-1 components C+- (y2 = +-y1/t^2) and the vertex values are
      log||F_1||_{x+} = -2 v_p(c_h) log p, log||F_i||_{x+} = 0; mod-p check (`F2_check.py`, p = 41, 73): for c = i
      no Q_tau is constant on C+-, so g_p^(i) = 0 identically at p | c_h (proved modulo P5's standard facts); for c = 1,
      Q_1 and Q_tau3 are constant = O on C+, so g_p(x+) = 2 lambda(Q_1(x+)) - 2 v_p(c_h) log p, and the sampled value
      +2 v_p(c_h) log p needs lambda(Q_1(x+)) = 2 v_p(c_h) log p (a Gauss-norm computation, not written out).
ESTIMATED (sampling; all values are exact-looking and globally consistent):
  E-oo: sup|g_oo^(1)| = |4 h(G) - 2 log c_h| (at t = +-1; Chan (2.3) puts this in [0, 2 log 2]) and
        sup|g_oo^(i)| = 2 log((s1+s2)/|s1-s2|) (at t -> 0, oo); both to 5e-5 on all 108 fibres, and a dense
        120 x 90 grid in |t| in [1e-3, 1e3] on 2+i and 12+5i finds nothing larger.
  E-p:  p | c_h: sup|g_p^(1)| = 2 v_p(c_h) log p; p | ab: sup|g_p^(i)| = 2 v_p(ab) log p (seen only at points over
        ramified fields); every other (p, c), including p = 2 and p | s1 s2: g_p = 0 at all sampled points. Checked on
        14 fibres (2+i, 4+i, 5+4i, 8+3i, 10+i, 12+5i, 13+6i, 17+8i, 19+6i, 22+19i, 25+6i, 30+29i, 31+10i, 37+10i;
        incl. m = 170 and m = 966), 100 (fibre, prime) pairs (bad primes <= 200, <= 400 on the last four fibres), no violation, over Q_p, Q_p(i), Q_p(sqrt p),
        Q_p(i, sqrt p), Q_p(p^(1/4)), Q_p(p^(1/6)), Q_2(i), Q_2(zeta_8).
  Sum: 8 C0(1) <= |4h(G) - 2 log c_h| + 2 log c_h = 4 h(G) (attained at the degenerate points), 8 C0(i) <= 4 log(s1+s2).
UPDATE 06:16 (F8, F9): the non-archimedean sups are now derived (proof sketch, standard Berkovich potential theory)
for EVERY prime: g_p = 0 unless p | c_h (c = 1) or p | ab (c = i), where |g_p| <= 2 v_p(c_h) log p resp.
2 v_p(ab) log p; the mechanism is a chi-weighted degree count at the genus-1 vertices (F7, F8(d)); p = 2 is a sketch.
So 8 C0(1) <= sup|g_oo^(1)| + 2 log c_h and 8 C0(i) <= sup|g_oo^(i)| + 2 log|ab|, and **the ONLY remaining gap for
H1 (uniform, rank 1, G generating) is an explicit archimedean bound: sup over Y(C) of |g_oo^(c)| <= 5 log c_h - 5
suffices (sampled: <= 0.35 for c = 1 and <= 1.21 log c_h for c = i).** No maximum principle at infinity (the Laplacian
2 sum chi Q_tau^* mu_E is a smooth SIGNED form), so this needs interval arithmetic on Y(C) or Arakelov-Green bounds.
Per fibre, any certified archimedean sup closes the 108 fibres with a huge margin (sieve bound 2.68e10).
Note: eta (the coordinator's quantity) is not needed on this route; the per-place g_v replace it.

## A. Normalisation (computed)
PARI 2.17.4 `ellheight(E,P)` = lim h(x(2^k P))/4^k with h(x) = log max(|num|, |den|) (checked on E_n, n = 5, 6, 7,
21, 34, 41, 84: ellheight vs h(x(32 G))/1024 agree to 3e-4, the expected O(4^-5) error). So PARI's height is
TWICE Silverman's ĥ (Silverman: ĥ = (1/2) lim h(x(nP))/n^2). Below, ĥ = PARI's normalisation unless said.
Note: E_n and E_D (D = core n, n = m^2 D) are isomorphic over Q by (x, y) -> (x/m^2, y/m^3), so everything about
ĥ depends on D only; only the explicit maps (quartic D_tau, function V/U) see m.

## B. Literature, exact statements (verified sources)
B1. S. Chan, "Integral points on the congruent number curve", arXiv:2004.03331, Section 2. Normalisation: h(P) :=
  h(x(P)), ĥ(P) := lim h(nP)/n^2 (= PARI's; footnote 1 says it is sometimes defined with an extra 1/2). Curve
  E_D: y^2 = x^3 - D^2 x, D squarefree.
  * Lemma 2.2, (2.1): for P != O, (0,0) with x = r/s in lowest terms and x >= D:
    -log gcd(r,D) - 2 log 2 <= ĥ(P) - h(P) <= -log gcd(r,D) + (2/3) log 2.
    (2.2): same shape for -D <= x < 0 with log|D/gcd(r,D)| - log^+|x| in place of -log gcd(r,D).
  * (2.3): for non-torsion P: -2 log 2 <= ĥ(2P) - h(2P) <= (2/3) log 2   (Lemma 2.1: gcd(num x(2P), D) = 1).
  * Lemma 2.3: for ANY algebraic point P: |ĥ(P) - h(P)| < log D + 4.6 (from Silverman 1990, eq. (3), with
    Δ_D = (2D)^6, j = 1728).
  * (2.8)-(2.9): for non-torsion P in E_D(Q): ĥ(2P) = h(2P) - 2 log 2 >= log D - 2 log 2, hence
    **ĥ(P) >= (1/4) log D - (1/2) log 2**. Chan says the explicit constant 1/4 was "first given in [8, (11)]",
    [8] = Bremner-Silverman-Tzanakis, J. Number Theory 80 (2000) 187-208. So the report's quote of BST is right
    IN PARI'S NORMALISATION, for points of E_D(Q) (rational points; over Q(i) see C below). I did not see BST's
    own text; the attribution is Chan's.
B2. J. H. Silverman, "The difference between the Weil height and the canonical height on elliptic curves", Math.
  Comp. 55 (1990) 723-743, Theorem 1.1 (as restated for Q in arXiv:2001.07332, Thm 3.1, Silverman normalisation
  ĥ_S = (1/2) lim h(x(nP))/n^2):
    -(1/8) h(j) - (1/12) h(Δ) - 0.973 <= ĥ_S(P) - (1/2) h(x(P)) <= (1/12) h(j) + (1/12) h(Δ) + 1.07
  (original: number field K, upper constant mu(E) + 1.07 with mu(E) = (1/12)h(Δ) + (1/12)h_inf(j)
  + (1/2)h_inf(b2/12) + (1/2)log 2*, 2* = 1 if b2 = 0; the OCR of the original is garbled, so I quote the
  restatement). For E_D (j = 1728, Δ = 64 D^6, b2 = 0), in PARI normalisation (x2):
    -4.504 - log D <= ĥ(P) - h(x(P)) <= 4.076 + log D,
  consistent with Chan's Lemma 2.3 (|.| < log D + 4.6).
B3. Cremona-Prickett-Siksek, "Height difference bounds for elliptic curves over number fields", J. Number Theory
  116 (2006) 42-68 (preprint on Siksek's page, cps7.pdf): sharper, curve-specific bounds via local heights; not
  needed here because Chan's (2.1)/(2.3) are already sharp for E_D. Uchida (Proc. Japan Acad. 82 (2006)) improves
  CPS. Not used below.

## C. RESULTS (05:45 UTC), most important first

### C1. B_c^H is TORSION (c = 1, i): the Jac(H) term of R3b drops out. (Proof sketch + exact check.)
Setting of R3b: Y = {(R1,R2) in E x E : x(R1) x(R2) = 1}, x = V/U, kappa = sum of a fibre of x,
B_c = phi_c^*(O) - psi1^*(O) - psi2^*(O). Write Y as the (Z/2)^2-cover of P^1 (t = x(R1)) with quotients D, D'' (genus 1)
and H = Y/(iota1 x iota2), H: w^2 = (s1^2 - s2^2 t^4)(s1^2 t^4 - s2^2) = g(t^4), g(z) = -M^2 z^2 + (s1^4+s2^4) z - M^2,
M = s1 s2, with pi: Y -> H, (R1,R2) -> (t, w) = (x(R1), e0 y1 y2 t^2) (D: e0 y^2 = s1^2 U^4 - s2^2 V^4, U = 1).
* Support (exact): on Y, phi_1^*(O) = 2(O,O) + 2((0,0),(0,0)) (zeros of the even function Z -> x(-Z)x(Z) - 1, which has
  4 poles; zeros at the 2-torsion points O, (0,0) have even order), and phi_i^*(O) = 4 simple points, all degenerate
  pairs. psi1^*(O) = (O,O) + (O,kappa), psi2^*(O) = (O,O) + (kappa,O). Checked over Q(i) on fibres 2+i, 4+i, 5+4i
  (`heights/BH_check.py`: all pairs of degenerate points with P1 + cP2 = O on S).
* Push to H: pi_*(B_1) = 2(-1, ab) - 2(1, -ab); pi_*(B_i) = (-1,ab) + (i,-ab) + (-i,-ab) - (1,ab) - 2(1,-ab).
* Jac(H) ~ E_A x E_B x E_C (Kani-Rosen twice): E_A = H/(t -> -t): w^2 = g(u^2) (u = t^2);
  C2 = H/(t -> -t, w -> -w): v^2 = u g(u^2) (genus 2, v = wt); E_B, E_C = C2/(u -> 1/u, v -> +-v/u^3):
  Y^2 = (s +- 2)(c^2 - M^2 s^2), s = u + 1/u, Y = v(u +- 1)/u^2, c = s1^2 + s2^2.
  Images: on E_B and E_C both pi_*(B_c) are 0 by formal cancellation (points (2, +-2ab), (2,0), (-2,0), (-2, +-2abi));
  on E_A the images are 2[(1,ab) - (1,-ab)] and 2[(-1,-ab) - (1,-ab)]. The involution sigma: (u,w) -> (1/u, w/u^2) of
  E_A has the 4 fixed points (+-1, +-ab), so it is R -> T0 - R and differences of its fixed points are 2-torsion; hence
  both E_A-images are 0. So pi_*(B_c) is in the (finite) kernel of Jac(H) -> E_A x E_B x E_C: **B_c^H is torsion,
  uniformly in tau** (given R1's identification of the degenerate points, which the report checked over Q(t)).
  PARI confirms on 12 fibres (`EA_torsion.py`: both E_A-differences have order exactly 2) and the full push-forward
  sums are O on E_A, E_B, E_C on 2+i, 4+i, 5+4i (`BH_check.py`).
* Consequence (height machine; Kani-Rosen isogeny Jac Y ~ E x E x Jac H): with <P,Q> := (ĥ(P+Q) - ĥ(P) - ĥ(Q))/2
  (ĥ = PARI's height over Q, absolute), the function
      Delta_c(y) := <R1, cR2> - (1/2)<R1, c kappa> - (1/2)<R2, conj(c) kappa>
  is BOUNDED on Y(Qbar): |Delta_c(y)| <= C0(tau). (pr_{1*}B_c = -c kappa, pr_{2*}B_c = -conj(c) kappa as in R3b;
  heights of degree-0 pullbacks: h_{(Q)-(O)}(P) = -<P,Q> + O(1), h_{(O)} = ĥ/2 + O(1).) Delta_c is invariant under the
  deck involution (R1,R2) -> (kappa - R1, kappa - R2) (checked by expansion). No sqrt term, no h(B^H) term.
* Caution on PARI: `ellheight` over nfinit(w^2+1) returns [K:Q] = 2 times the absolute height (checked: ratio 2.0000
  on 4 fibres). All numbers here are converted to absolute.

### C2. Exact value at real points and the box as a function of C0
At a real point y = (R, R*), R = alpha G + T: Delta_c is an explicit quadratic polynomial in alpha, invariant under
alpha -> k - alpha (kappa = kG + T, N(k) = 2), so with beta = alpha - k/2:
    Delta_c(y)/ĥ(G) = Re(conj(c) gamma' beta^2) + e_c,   gamma' a unit, |e_c| <= 3/2,
where e_c is fixed by the degenerate points (computed: at all 8 degenerate real points Delta_1/ĥ(G) = 0 when ab > 0
and = -1 when ab < 0, and Delta_i = 0; fibres 2+i, 4+i, 5+4i, 8+3i, `delta_real.py`). Since
max_c |Re(conj(c) gamma' beta^2)| >= N(beta)/sqrt 2:
    **N(beta) <= sqrt2 (C0/ĥ(G) + 3/2),   N(alpha) <= ( sqrt(N(beta)) + 1/sqrt2 )^2.**
### C3. Uniform lower bound for ĥ(G) (proved from Chan (2.3) / BST): no condition on core(n) needed
G is the half triangle point (P_tri = -2G). On E_D (D = core n, n = m^2 D), x(P_tri) = c^2/(4m^2), c = s1^2 + s2^2 =
(r^2+s^2)^2, and gcd(c, 2n) = 1 (gcd(s1,s2) = 1, s1 odd), so this fraction is in lowest terms and h(P_tri) = 2 log c
(c^2 >= 4n >= 4m^2). Chan (2.3) gives -2log2 <= ĥ(P_tri) - 2 log c <= (2/3)log2, hence
    **(1/2) log(c/2) <= ĥ(G) <= (1/2) log c + (1/6) log 2,   in particular ĥ(G) >= (1/4) log n**
(c >= 2 sqrt n). Checked on all 108 fibres (`ghat.py`, `ghat.json`): ĥ(G)/log c in [0.500, 0.516]. This replaces
BST's (1/4)log D - (1/2)log 2, which is much weaker when m is large (e.g. 37+10i: m = 966, BST gives 3.12, true 7.37).
So: **the box is uniform as soon as C0(tau) = O(log c)**; the proviso "log n / log core n bounded" is not needed.

### C2' (05:35 UTC, CORRECTS C2): exact form at real points
(Note: Delta_c here = cm1's Psi_c - (1/4)<kappa, c kappa>, i.e. Delta_1 = Psi_1 - h(G)/2 and Delta_i = Psi_i;
use cm1's Psi_c and R3c(b)/(c) for the box; C2/C2' are kept for the record.)
Derived by hand in both cases (q real, ab > 0: partner map (alpha G)* = i conj(alpha) G; q imaginary, ab < 0:
(alpha G)* = (-i conj(alpha) + k) G, the base point's conjugate being on the kappa-sheet), with k = 1 + i (N(k) = 2):
    Delta_1(y)/ĥ(G) = +-Im(beta^2) - 1/2,   Delta_i(y)/ĥ(G) = -+Re(beta^2),   beta = alpha - k/2.
Checked with PARI at all 8 degenerate real points on 2+i, 4+i, 5+4i, 8+3i (`delta_real.py`; an earlier version had a
conjugation bug, fixed): Delta_1/ĥ(G) in {0, -1} (4 points each), Delta_i = 0, as the formula predicts
(degenerate beta^2 = +-i/2). Hence, with C0 := max_c sup over REAL points y of |Delta_c(y)|:
    **N(beta) <= sqrt2 C0/ĥ(G) + 1/2,    N(alpha) <= ( sqrt(sqrt2 C0/ĥ(G) + 1/2) + 1/sqrt2 )^2.**
Thresholds: the proved symbolic disc N(alpha) <= 36 suffices iff C0/ĥ(G) <= 19.45; the disc N <= 64 iff C0/ĥ(G) <= 37.3.
With C3: C0 <= 9.7 log(c/2) suffices for N <= 36 (c = (r^2+s^2)^2).

## D. (05:40 UTC) Work on the coordinator's single target: an explicit bound for C0 / eta. First structural facts.
D1. **The psi-terms cancel exactly in the chi-sum** (no estimate): since psi1 o tau1 = psi1 and chi(1) + chi(tau1) = 0,
    sum_tau chi(tau) h(psi_j(tau y)) = 0 identically. Hence
       8 Psi_c(y) = h(R1 + cR2) - h(R1 + c(kappa - R2)) - h(kappa - R1 + cR2) + h(kappa - R1 + c(kappa - R2)),
    four canonical heights, and only the divisor Z_c := sum_tau chi(tau) tau^* phi_c^*(O) matters.
D2. **Psi_c is odd under tau1** (Psi_c(tau1 y) = -Psi_c(y), as cm1 notes), so a ONE-SIDED bound Psi_c <= U on Y(Qbar)
    already gives |Psi_c| <= U.
D3. **Explicit functions with div = 2 Z_c (proved by hand, to be checked numerically below).** Writing sheets
    (t; e1, e2) for the points of Y over t (e_j = sign of y_j at the degenerate points), Z_c = sum over t in
    {1,-1} (c = 1, with weight 2 at t = -1 and t = 1) resp. t in {1,-1,i,-i} (c = i) of
    (t;+,+) + (t;-,-) - (t;+,-) - (t;-,+) = pi^*[(t, ab t^2) - (t, -ab t^2)] on H. On H: w^2 = F8(t) =
    -M^2 t^8 + (s1^4+s2^4) t^4 - M^2 (M = s1 s2, ab = s1^2 - s2^2, c_h = s1^2 + s2^2):
      * c = i: (w - ab t^2)(w + ab t^2) = -M^2 (t^4 - 1)^2, so phi_i := (w - ab t^2)/(w + ab t^2) has divisor
        2 sum_{zeta^4=1} [(zeta, ab zeta^2) - (zeta, -ab zeta^2)]  (poles at infinity cancel).
      * c = 1: with P(t) := (c_h^2 t^2 - 2 M^2 (1 + t^4))/ab one has P^2 - F8 = (M^2 c_h^2/ab^2)(t^2 - 1)^4 (identity,
        solved for the coefficients by hand), P(+-1) = ab, so phi_1 := (w - P(t))/(w + P(t)) has divisor
        4[(1,ab) + (-1,ab) - (1,-ab) - (-1,-ab)].
    Pulled back to Y (w = e0 y1 y2 t^2): div(F_c) = 2 Z_c (up to the sign convention, checked numerically next),
    F_c := phi_c o pi_H. So the N of the report is 2, and the local decomposition is
       8 Psi_c(y) = sum_v n_v g_v(y),  g_v(y) := sum_tau chi(tau) lambda_v(Q_tau(y)) + log|F_c(y)|_v   (bounded),
    lambda_v = Neron local height on S for the divisor 2(O) (PARI normalisation), Q_tau = R1^tau + c R2^tau.

## E. (05:47 UTC) LOCAL ANALYSIS OF C0 -- headline (estimates by sampling; the framework is exact)
E0. Exact framework (standard Neron theory + D1/D3): for y in Y(Kbar), 8 Psi_c(y) = sum over places v of g_v(y),
    g_v(y) = sum_tau chi(tau) lambda_v(Q_tau(y)) + log|F_c(y)|_v,  Q_tau = R1^tau + c R2^tau,  F_c = phi_c o pi_H,
    each g_v continuous and bounded on Y(C_v), g_v odd under tau1, and g_v = 0 at almost all v. Hence
    **|Psi_c| <= (1/8) sum_v sup_{Y(C_v)} |g_v|** (absolute normalisation: one term per rational place p <= oo).
    Sign check of div F_c = 2 Z_c done numerically at oo: g_oo stays bounded near all 16 degenerate pairs with
    +log|F_c| (max |g| 0.21 resp. 0.004 on 2+i at distance 1e-9) and blows up with -log|F_c| (`ginf.py`).
E1. Archimedean place (`ginf_sample.py`, ~470 values of t in C x 4 sheets per fibre, incl. points near the
    branch points, the degenerate points, 0 and oo; ESTIMATE of the sup): on 103 of the 108 fibres
    sup|g_oo| <= 0.35 for c = 1 and <= 14.5 for c = i; sup|g_oo(c=i)| / log c_h <= 1.21 (max at 2+i).
    The large c = i values occur when s1/s2 is close to 1 (e.g. 12+5i: s1 = 119, s2 = 120, value 10.95).
E2. Non-archimedean places (`gp_padic.py`: points over Q_p or Q_p(i); `gp_ram.py`: points over the ramified
    fields Q_p(sqrt p) (p = 1 mod 4), Q_p(i, sqrt p) (p = 3 mod 4), Q_2(zeta_8); lambda_p by Tate's duplication
    series in division-free Jacobian coordinates, so no minimal model is needed; constants cancel since sum chi = 0).
    Fibre 2+i (s1 = 3, s2 = 4, ab = -7, c_h = 25), every sample, both kinds of fields:
      * good primes 13, 17: g_p = 0 exactly (validates normalisation of F_c and of the series);
      * p = 5 | c_h: g_5 = +-4 log 5 = +-2 log c_h for c = 1, and 0 for c = i;
      * p = 7 | ab: g_7 = 0 for c = 1, and in {0, +-2 log 7} = {0, +-2 log|ab|} for c = i (only at ramified points);
      * p = 3 | s1 and p = 2: g = 0 at all sampled points.
    Global consistency check: at the degenerate points 8 Psi_1 = +-4 h(G) = +-6.6458, and g_5 + g_oo = 6.4378 + 0.2081
    = 6.6459. So the decomposition is consistent to 1e-4 and g_2 = g_3 = g_7 = 0 there.
E3. Consequence IF the pattern of E2 holds on all fibres (being checked now on more fibres and primes):
      |8 Psi_1| <= 2 log c_h + sup|g_oo^(1)|,   |8 Psi_i| <= 2 log|ab| + sup|g_oo^(i)|,
    so C0(1) ~ (1/4) log c_h and C0(i) <~ (1/4) log c_h + 1.8, against h(G) >= (1/2) log(c_h/2):
    **C0*/h(G) ~ 0.7 to 1, far below the 5/2 that already gives H1 (report R3c(c)).** Not proved: the sups are
    sampled, and the non-arch sampling uses quadratic/quartic local fields only.

E4. (05:55 UTC) All 108 fibres (`box_estimate.py`, `box_estimate.json`, `ginf_special.py`): the sampled archimedean
    sups equal |4h(G) - 2 log c_h| (c = 1) and 2 log((s1+s2)/|s1-s2|) (c = i) to within 5e-5 (local maximisation
    with Nelder-Mead from the best samples, `ginf_opt.py`, lands on t = +-1 resp. t -> 0, oo). Non-arch pattern
    confirmed on 2+i, 4+i, 5+4i, 8+3i, 10+i, 12+5i, 17+8i (all bad primes <= 200; e.g. 12+5i, p = 13, v_13(c_h) = 4:
    g in {+-8 log 13}; 5+4i, p = 7, v_7(ab) = 2: g^(i) in {0, +-4 log 7}). With h(G) from PARI:
    C0(1)/h(G) = 0.5000000 (to 2e-6) on all 108; C0*/h(G) in [0.708, 0.770]; max at 2+i.

## F. (06:00 UTC) Toward a PROOF of the local sups (status: sketch; one case essentially complete)
F1. Potential theory (standard: Thuillier, Baker-Rumely; Chinburg-Rumely capacity theory). On Y^an over C_p,
    Delta g_p = 2 sum_tau chi(tau) Q_tau^*(mu_E): the Dirac parts cancel because div F_c = 2 sum chi Q_tau^*(O).
    E = S has potentially good reduction at every p (j = 1728), so mu_E = delta at one type-II point zeta' (the Gauss
    point of a good model over an extension). Hence g_p is harmonic off the finite set
    V0 = {x in Y^an : Q_tau(x) = zeta' for some tau}, which consists of type-II points whose residue curves map onto a
    genus-1 curve, i.e. genus >= 1 vertices of the stable reduction of Y (genus 5, so at most 5 of them).
    Max principle on the skeleton: **sup |g_p| = max over x in V0 of |g_p(x)|**, and g_p(x) is computed from Gauss
    norms: g_p(x) = sum chi lambda_p(Q_tau(x)) + log ||F_c||_x.
F2. p | c_h (then p = 1 mod 4 and p does not divide 2n): s2^2 = -s1^2 mod p, the two double covers D, D'' of the
    t-line have the same branch locus mod p (t^4 = -1), so the stable reduction of Y is two genus-1 components
    C+-: y2 = +-y1/t^2 (copies of D mod p), meeting in 4 points; V0 is contained in {x+, x-} (no other vertex has
    genus >= 1), and tau1 swaps x+ and x-. On C+: w = e0 y1^2 = s1^2(1 + t^4) and P = s1^2(1 + t^4) mod p, so
    |w + P| = 1 and, from (w - P)(w + P) = -(M c_h/ab)^2 (t^2-1)^4, ||w - P||_{x+} = |c_h|_p^2: log||F_1||_{x+} =
    -2 v_p(c_h) log p, while w -+ ab t^2 = s1^2 (t^2 -+ 1)^2 gives log||F_i||_{x+} = 0. The lambda-terms at x+
    vanish in the chi-sum (seen numerically at every generic sample: g_p(x+) is exactly +-2 v_p(c_h) log p resp. 0;
    an exact proof needs the reduction of R1 -> R2 on C+, an automorphism R -> eps R + b of E mod p, to decide which
    Q_tau are constant on C+). **So sup|g_p^(1)| = 2 v_p(c_h) log p and g_p^(i) = 0 for p | c_h, modulo that check.**
F3. p | 2 s1 s2 ab (E additive): the same F1 argument applies, but the genus-1 vertices sit over ramified
    extensions (the cluster picture of the 8 branch points: p | s1 or s2: clusters of 4 at 0 and oo; p | ab:
    4 clusters of 2 at the 4th roots of unity; p = 2: mixed). Not done; numerics say 0 (p | 2 s1 s2) and
    2 v_p(ab) log p (p | ab, c = i only).
F4. Archimedean place: no max principle (the Laplacian 2 sum chi Q_tau^* mu_E is a smooth SIGNED form), so the
    sup of g_oo needs a separate rigorous method (interval arithmetic on Y(C), or explicit Arakelov-Green bounds).
    The sampled sups are attained at the special points t = +-1 (c = 1, value |4h(G) - 2 log c_h|, which Chan's
    (2.3) bounds by 2 log 2 in absolute value) and t -> 0, oo (c = i, value 2 log((s1+s2)/|s1-s2|)).
F5. Global cross-checks of the decomposition 8 Psi = sum_v g_v: (a) degenerate points (c = 1): 4 h(G) = g_oo +
    g_{p | c_h} to 1e-4 (2+i); (b) the points over t = 0, oo (field Q(i, sqrt e0), `delta_t0.py`, exact PARI global
    heights): Psi_1 = Psi_i = 0 there, although g_oo^(i) = +-2 log((s1+s2)/|s1-s2|) there, so the p | ab terms must
    cancel it; consistent with the sampled values in {0, +-2 v_p(ab) log p}. So the sum of local sups for c = i is
    probably not attained and the true C0(i) may be smaller than (1/2) log(s1+s2).

F6. (06:09 UTC) Normalisation detail and one more global check. For y in Y(L) the contribution of a rational place
    p is the AVERAGE of g_p over the [L:Q] embeddings L -> C_p (absolute heights), so |8 Psi_c| <= sum_p sup|g_p| is
    right, but single local values need not sum to 8 Psi. Example: at the points y0 over t = 0 (field Q(i, sqrt e0))
    one finds w(y0) = +-i s1 s2 and F_1(y0) = ((s1 -+ i s2)/(s1 +- i s2))^2, so at a prime p | c_h (split in Q(i)) the
    two primes above p give g = +-2 v_p(c_h) log p with OPPOSITE signs and average 0; together with g_oo^(1)(y0) ~ 0
    this matches PARI's global value Psi_1(y0) = 0. For c = i: g_oo^(i)(y0) = +-2 log((s1+s2)/|s1-s2|) and, on 2+i,
    g_7^(i) = -+2 log 7 near t = 0 (7 is inert in Q(i) and ramifies in Q(i, sqrt 7): one place), matching
    Psi_i(y0) = 0 (PARI, `delta_t0.py`). So the decomposition is consistent at a point where the local terms are
    non-zero for c = i as well.

F7. (06:10 UTC) A cleaner route to the vertex values (sketch, constants not fully checked). On the skeleton Gamma of
    Y^an the Laplacian of g_p is the chi-weighted degree measure 2 sum chi(tau) deg(Q_tau | C) delta_{x_C} over the
    genus-1 vertices C. For p | c_h: on C+ the reduction of R1 -> R2 is R -> eps R + b, and F2_check shows Q_1 is
    constant there, so eps = -1. Then Q_tau = (1 -+ c eps) R1 + const on C+:
      c = i: all four Q_tau have degree N(1 +- i) = 2, the chi-weights cancel (1 - 1 - 1 + 1 = 0), so g_p^(i) is
             harmonic on all of Y^an, hence constant, hence 0 by oddness. **This proves g_p^(i) = 0 for p | c_h**
             (given the stable reduction of F2 and P5's potential theory).
      c = 1: Q_1, Q_tau3 constant, Q_tau1, Q_tau2 of degree N(2) = 4: masses -16 at x+ and +16 at x-, so g is linear
             on the 4 edges and g(x+) = -g(x-) = (slope x edge length)/2. With edge length v_p(c_h) (log p units)
             this gives 2 v_p(c_h) log p, the sampled value; I did not verify the edge length (v_p(c_h) vs v_p(c_h)/2
             depends on how Y -> H ramifies along the 4 annuli). This avoids any Gauss-norm computation.
    The same degree bookkeeping at p | ab (after the ramified base change that gives E good reduction) should
    explain why only c = i is non-zero there; not done.

F8. (06:15 UTC) **The non-archimedean part for every ODD prime, by the degree bookkeeping of F7** (proof sketch;
    uses standard Berkovich potential theory (Thuillier's maximum principle; Delta lambda_p = 2(delta_zeta - delta_O)
    for good reduction), the stable-reduction descriptions below, and the identification of eps). After a base
    change that gives E good reduction (needed only when v_p(n) is odd: F = Q_p(sqrt p)), the genus-1 vertices of
    Y^an are the only possible support of Delta g_p, and the mass there is 2 sum_tau chi(tau) deg(Q_tau|C).
    (a) p | c_h (v = v_p(c_h)): two genus-1 components C+- (y2 = +-y1/t^2 mod p), joined by 4 edges of length v
        (each = two annuli of modulus v/2: the D- and D''-branch points at the 4 nodes t^4 = -1 are at distance
        p^-v, and y1 is ramified over each annulus). On C+, R2 = sigma(R1) with sigma: (x,y) -> (1/x, y/x^2), an
        automorphism of D mod p with the 4 fixed points (+-1, +-y0), hence sigma = -1 + b (eps = -1).
        c = 1: Q_1, Q_tau3 constant, Q_tau1 = 2R1 + const, Q_tau2 = -2R1 + const (degree 4): mass -16 at x+, +16 at
        x-, slope 4 on each of the 4 edges, so g(x+) - g(x-) = 4v and by oddness g(x+-) = +-2v (log p units).
        c = i: Q_tau = (1 +- i)R1 + const, all of degree 2; chi-weights cancel; g harmonic everywhere, so g = 0.
    (b) p | ab (v = v_p(ab); E good over Q_p if v even, over Q_p(sqrt p) if v odd): D and D'' again share the
        branch locus mod p (t^4 = 1); R2 = sigma(R1), sigma: (x,y) -> (1/x, i y/x^2), of order 4 with the 2 fixed
        points (+-1, 0), hence sigma = [+-i] + b. c = 1: Q_tau = (1 +- i)R1 + const, weights cancel, g = 0.
        c = i: one of 1 +- i*eps is 0, the other 2, so exactly the c = 1 picture of (a): g in [-2v, 2v] log p,
        extremes at the two main vertices (reached only after the ramified base change when v is odd: this is why
        the sampler saw them only over ramified fields).
    (c) p odd, p | s1 s2: the 4 branch points of D cluster at 0 (or oo) and those of D'' at oo (or 0); the genus-1
        vertices sit inside those clusters, where the other coordinate (R2 resp. R1) is constant, so each Q_tau
        has degree 1 there and the chi-weights cancel: g harmonic everywhere, g = 0.
    (d) Unified criterion behind (a)-(c): let xi in P^{1,an}_t be the image under t = x(R1) of the canonical point
        zeta of E^an. Then psi1^{-1}(zeta) lies over xi and psi2^{-1}(zeta) over 1/xi. If xi != 1/xi, no vertex has
        both R1 and R2 non-constant, every Q_tau has degree N(1) = N(c) = 1 at every genus-1 vertex, the chi-weights
        cancel, and g_p = 0. xi = 1/xi forces |s1|_p = |s2|_p and s1^4 = s2^4 mod p, i.e. p | ab or p | c_h.
        p = 2: s1 odd, 2 | s2, so xi has radius 2^{v_2(s2)/2} > 1 around 0 up to wild corrections of smaller size,
        hence xi != 1/xi and g_2 = 0 (sketch; the wild double covers in residue characteristic 2 are not analysed in
        detail; numerics give 0 on all 14 fibres).
    These give exactly the sampled values of E2-E4 (all 100 (fibre, prime) pairs), which is a strong consistency
    check of (a)-(d). So, [review_r3c finding 3 (MUST), applied by INT010; it replaces "modulo the standard theory (and the p = 2
    sketch)"] modulo a sketch at every bad prime, and nothing at p = 2 (both later replaced by Propositions NA-1..3 (surface W),
    `../harden/NONARCH_PROOFS.md`, reviewed by rev010_A):
        8 C0(1) <= sup|g_oo^(1)| + 2 log c_h,   8 C0(i) <= sup|g_oo^(i)| + 2 log|ab|.
F9. **Remaining target for a full proof of H1 (uniform): an explicit archimedean bound.** With h(G) >= (1/2)log(c_h/2)
    and |ab| < c_h, R3c(c) needs C0* < (5/2) h(G); this holds if sup|g_oo^(c)| + sup|g_2^(c)| <= 5 log c_h - 5 for
    c = 1, i (sampled: <= 0.35 and <= 1.21 log c_h). [review_r3c finding 2 (MUST), applied by INT010; it replaces "A per-fibre
    version (any explicit sup) closes the 108 fibres."] A per-fibre certified sup (interval arithmetic, with local
    expansions at the 16 degenerate pairs, at t = 0, oo where the c = i sup sits, and at the 16 branch points) closes
    the 108 fibres; the uniform theorem needs an analytic bound for g_oo uniform in the real parameter r/s, which
    nobody has.
