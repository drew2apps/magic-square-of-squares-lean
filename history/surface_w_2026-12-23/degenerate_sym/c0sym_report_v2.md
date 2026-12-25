> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the fixed report of `c0sym` (version 2, after rev_c0sym), from the research session's work folder (`c0sym/v2/c0sym_report_v2.md`; sha256 5b8de5982b9ef3f0…), machine paths written `<workspace>/`; the programs it names are in `experiments/exceptional_locus/surface_w/degenerate_sym/`. The review's texts are in `c0sym.md` (this folder), word for word. Tier D; not read by a person.

# c0sym (v2): a closed-form bound for the archimedean constant of Theorem 108 / 108-rho (surface W)

Written with Claude (an AI model). Tier D: AI-written lemmas resting on quoted theorems; nothing here has been read by a
person or reviewed. Times UTC, 23 December 2026. Own code in `<workspace>/next/c0sym/` (`python3 -I`, PARI
2.x via cypari2, python-flint arb); the repository `<workspace>/r092_int` was only read. Nothing sent or pushed.

## VERDICT (v2, 04:34 UTC; rev_c0sym MUST-1..4 and SHOULD-1..6 applied; v1 kept as `c0sym_report_v1_copy.md`)

**Theorem 108-sym (surface W).** Let tau = r + is with r > s > 0, gcd(r, s) = 1, r - s odd, and suppose
E_n(Q(i)) = Z[i]G + E[2] (G the half triangle point). Then the degenerate class (the points R of E_n(Q(i)) whose partner is
conj(R)) consists of exactly the 8 degenerate points {0, 1, i, 1+i}G + {O, (0,0)}. The hypothesis is per-fibre (checked fibre
by fibre with PARI and the saturation argument at 1 + i) and implies rank E_n(Q) = 1; whether infinitely many tau satisfy it
is not known, and it fails for some tau (3 + 2i has rank 2). The theorem concerns the class e0 on W only.

**How the archimedean input is obtained.** The 2-dimensional certified sup over Y(C) is replaced by a closed-form bound in rho
(Lemma R_r and Lemmas SR, G, LR). Its comparison with the threshold is checked in ball arithmetic on 1,300 rho-balls, with two
written tails (rho < 10^-4, 1 - rho <= 2·10^-12).
1. *Lemma R_r* (no novelty claimed). For every 0 < r <= 1,
   `X(rho) := max_c sup_{Y(C)} |g_oo^(c)| <= 2 max_{|t|=r} F^(c) - sigma^(c)(0) + 8 K_W + 4 log(1/r)`, from g = 2f - sigma with f
   subharmonic off two circles (maximum principle) and the symmetry t -> 1/conj(t); K_W <= 0.45137.
2. *Closed-form bounds.* SR (rho <= 0.1, unit circle): X <= 2 log(1/rho) + 3.71 for rho <= 1e-4, X <= 15.67 at rho = 0.1;
   G (0.1 <= rho <= 0.891125): X <= 24.28; LR (rho >= 0.891125, r = 1/4): X <= 17.04 at rho = 0.891125,
   X <= 2 log(1/(1 - rho)) + 10.82 (c = i) and <= 10.82 (c = 1) for 1 - rho <= 2·10^-12.
3. *Threshold* (exact): C0* < T h(G) follows from X < (2T sqrt2 - 2) log c_h - 2T sqrt2 log 2; for T = 5/2 this is
   (5 sqrt2 - 2) log c_h - 5 sqrt2 log 2 (it replaces the rounded 5.0711 log c_h - 4.9013).
4. *Boxes.* With review_r3c's |a|, |b| <= 8 box (C0* < 72.5 h(G); PARI exact arithmetic over Q(t), reproduced by rev_c0sym) the
   bound covers every such tau (margin >= 487). With the 16-candidate box (C0* < (5/2) h(G), sympy) it covers every such tau:
   rho* <= 0.1 or >= 0.891125 for every tau; the middle range once c_h >= 625, i.e. for every tau except 2+i, 3+2i, 4+i
   (r^2 + s^2 is odd and a sum of two coprime squares, so after 5, 13, 17 the next value is 25; margin >= 3.47); 4+i by its
   own rho* = 8/15 (22.951 < 23.834); 2+i by its own one-circle certificate of (R) at r = 0.7 (rev_c0sym `mycert.py point 3/4
   0.7 256`, re-run here: X_1 <= 7.298, X_i <= 9.937 < 11.4218); 3+2i is outside the hypothesis.
5. *Machine-checked steps that remain:* the ball-arithmetic comparison (python-flint, two independent implementations: this one
   and rev_c0sym's), the F_c identities (sympy), the PARI hypothesis per fibre, and for the K = 8 route PARI's box. The sign
   and support of div F_c are now proved for every rho (Lemma N below); the 108-fibre certificate is not used. The certified
   rho-intervals of Theorem 108-rho are not used.

## 1. The quantity and the inequality needed (Task 1)

- g_oo^(c)(y) = sum_tau chi(tau) lambda(Q_tau(y)) + log|F_c(y)| on Y = {(R1,R2): x(R1) x(R2) = 1}, Q_tau = R1^tau + c R2^tau,
  chi = (+,-,-,+) on (1, tau1, tau2, tau3), F_c = (w - P_c)/(w + P_c), P_1 = (c_h^2 t^2 - 2M^2(1+t^4))/ab, P_i = ab t^2
  (repository definitions, `docs/SURFACE_W.md`, `heights.md` D3). It depends only on rho = rho* = min(s1,s2)/max(s1,s2)
  (push3_certify sec. 5 and Lemma S of `harden/THEOREM_108.md`). Over C every D_rho is C: V^2 = 1 - X^4 with X = sqrt(rho) t,
  origin O_rho = (sqrt rho, sqrt(1-rho^2)); my model W: y^2 = x^3 + 4x, x = 2(1+V)/X^2, y = 4(1+V)/X^3 (origin B = (0,1),
  dx/2y = -(1/2) dX/V, sympy); lattice Lambda = omega0 Z[i], omega0 = varpi(1-i)/2, |omega0| = varpi/sqrt 2 = 1.85407;
  lambda(z) = -2 log|sigma(z)| + Re(z eta(z)), normalised by lambda(z) + 2 log|z| -> 0. X depends on c_h, n only through rho.
- Inequality. With NA-1..3 (8 C0(1) <= X_1 + 2 log c_h, 8 C0(i) <= X_i + 2 log|ab|), |ab| < c_h, h(G) >= (1/2) log(c_h/2)
  (Chan) and R3c (N(beta) h(G) <= C0*): a box of size T needs C0* < T h(G), which follows from
  `X < (2T sqrt2 - 2) L - 2T sqrt2 log 2`, L = log c_h >= log max(25, (1+rho^2)/rho^2, (1+rho^2)/(1-rho)^2).
  T = 5/2: X < 5.07107 L - 4.90129 (the LEDGER's rounded 5.0711 L - 4.9013 is 3e-5 L too generous; I use the exact form);
  T = 72.5: X < 203.06 L - 142.14; T = 110.5: X < 310.5 L - 216.6.
- Reconciliation of 5/2 and 110: they are two boxes for the same reduction. 5/2 is the 16-candidate step (|a|, |b| <= 1;
  N(beta) in {1/2, 5/2, ...}), proved by exact sympy algebra over Q(t) (review_r3c `r_box16.py`), as in Theorem 108 step 7.
  "C0* < 110 h(G)" is review_r3c's box |a|, |b| <= 10 (PARI, 1,764 cases over Q(t), no rational root t > 1); exactly, any
  T <= 110.5 works with it. Only the |a|, |b| <= 8 run is committed (`boxK8_summary.json`, 1,156 cases), which gives
  T = 72.5 (N(beta) < 72.5 forces a, b in [-7, 8]). Both are uniform in tau; the larger boxes rest on PARI's exact
  polynomial arithmetic.

## 2. Lemmas and proofs (Task 2)

Standard facts used: lambda is smooth on E(C) minus O, even, invariant under [i] and complex conjugation (real model), with
dd^c lambda = 2 mu - 2 delta_O (mu = Haar probability measure); the product formula
lambda(z) = -2 log(|omega0|/pi) + 2 pi (Im u)^2 - 2 log|sin pi u| - 2 sum_n log|P_n(u)|, u = z/omega0, q = e^{-pi},
P_n(u) = (1 - q^{2n} e^{2 pi i u})(1 - q^{2n} e^{-2 pi i u})/(1 - q^{2n})^2 (Silverman, ATAEC I.6 / VI.3; checked to 2e-15
against PARI, `check_sr.py` (a)); the csc^2 series of wp (checked to 6e-16, (b)); the maximum principle for continuous
subharmonic functions on a Riemann surface.

**Lemma N (divisor of N_c, every rho in (0, 1)).** N_c := w - P_c is regular on pi^{-1}(C), N_c o tau1 = -w - P_c,
F_c = -N_c/(N_c o tau1), N_c (N_c o tau1) = E_c(t) with E_i = M^2 (t^4 - 1)^2, E_1 = (M c_h/ab)^2 (t^2 - 1)^4 (heights P2,
sympy), and
    div_Y(N_c) = 2(Q_1^*(O) + Q_tau3^*(O)) - 4(the 4 points over t = inf).
*Proof (uniform in rho; replaces the appeal to the 108-fibre sign certificate).* (a) On H: w^2 = F8(t) (genus 3), N_c is a
function with (w - P_c)(w + P_c) = -E_c(t). N_i vanishes only over t^4 = 1, at (zeta, ab zeta^2) (there w + ab t^2 = 2ab zeta^2 != 0
and t - zeta is a local coordinate, F8(zeta) = a^2b^2 != 0), with order 2; N_1 vanishes only at (+-1, ab) (P_1(+-1) = ab), with
order 4; at the two points over infinity N_c ~ (+-iM + 2M^2/ab) t^4 resp. +-iM t^4, pole order 4. So
div_H N_i = 2 sum_{zeta^4=1} (zeta, ab zeta^2) - 4(inf+) - 4(inf-), div_H N_1 = 4[(1, ab) + (-1, ab)] - 4(inf+) - 4(inf-).
(b) Y -> H = Y/tau3 is unramified (a fixed point needs v1 = v2 = 0, i.e. t^4 = 1/rho^2 = rho^2, impossible for rho < 1; or
Riemann-Hurwitz 5 = 2·3 - 1), so div_Y N_c is the pull-back. In the model of §1 the points of Y over (zeta, ab zeta^2) are the
(t; e1, e2) = (i^k; e1, e2) with e1 e2 = +1 (w = e1 e2 (1 - rho^2) t^2), where e_j is the sign of v_j relative to the principal
branch.
(c) Q_1^*(O) exactly. Over t = i^k: zB(R1) = i^k zO (e1 = +) or t0 - i^k zO (e1 = -), zB(R2) = i^-k zO or t0 - i^-k zO
(zB(X, +V) = -A(X)/2, A(iX) = iA(X), the flip is P -> T0 - P), so z_1 = a zO + b t0 with explicit a, b in Z[i]. a = 0 and
b t0 in Lambda (2 t0, (1+i) t0 in Lambda) hold identically in rho at: c = i: (1; +,+), (i; +,+), (-1; -,-), (-i; -,-); c = 1:
(1; +,+), (-1; -,-). For c = i these are 4 distinct points and deg Q_1 = 4 (Q_tau^* mu = R1^* mu + R2^* mu + a tau1-odd cross
term, deg R_j = 2), so Q_1^*(O) is exactly these 4 simple points. For c = 1 each of the 2 points has multiplicity >= 2
(dz_1/dt = -1/(2 v1) + 1/(2 t^2 v2) = 0 at t = +-1, e1 = e2), so Q_1^*(O) = 2(1; +,+) + 2(-1; -,-). Q_tau3 = Q_1 o tau3 gives
Q_tau3^*(O) (signs reversed). In both cases Q_1^*(O) + Q_tau3^*(O) is supported exactly on the points with e1 e2 = +1 over
t^4 = 1 (c = i) resp. t = +-1 (c = 1), with multiplicity 1 resp. 2, so 2(Q_1^*(O) + Q_tau3^*(O)) equals the zero part of
div_Y N_c in (a)-(b). QED
In particular div F_c = 2 Z_c with the + sign for every rho; at (1; +, +), Q_1 = O and N_c = (1 - rho^2) - (1 - rho^2) = 0.
(Check `v2/check_lemmaN.py`: the zO-coefficients exactly (sympy); and at rho in {0.013, 0.3, 0.5, 0.75, 0.9, 0.999}, both c,
all 16 points: "Q_1 = O or Q_tau3 = O" <=> "N_c = 0" <=> "e1 e2 = +1 [and t = +-1 for c = 1]", 0 mismatches.)

**Lemma R_r (reduction).** Fix 0 < r <= 1, phi_r(t) = 2 log max(r,|t|) + 2 log max(1/r,|t|) (phi_1 = 4 log+|t|),
F := lambda(Q_1) + lambda(Q_tau3) + log|N_c| and f_r := F - phi_r(t). Then (a) f_r is continuous on Y; (b) g = f_r - f_r o tau1;
(c) dd^c f_r = 2 Q_1^* mu + 2 Q_tau3^* mu - 2 pi^*(m_r + m_{1/r}) (m_a = arc measure on |t| = a); so f_r is subharmonic off
pi^{-1}{|t| = r, 1/r} and sup_Y f_r = max there; (d) f_r o j = f_r for the antiholomorphic involution
j(R1, R2) = (conj R2, conj R1) (t -> 1/conj t), so the max is attained on |t| = r, where f_r = F; (e) sigma_r := f_r + f_r o tau1
= sigma + 8 log+|t| - 2 phi_r with sigma := sum_tau lambda(Q_tau) + log|E_c| - 8 log+|t| deck-invariant, a function of t;
(f) by Lemmas S0 and K below, min sigma_r >= sigma(0) - 8 K_W - 4 log(1/r). Hence, since g = 2 f_r - sigma_r and g o tau1 = -g,
    sup_Y |g| <= 2 max_{|t|=r} F - sigma(0) + 8 K_W + 4 log(1/r).                                              (R)
*Proof.* (a) at Q_1^*(O): lambda(Q_1) = -2m log|zeta| + smooth, log|N_c| = 2m log|zeta| + smooth (Lemma N); at infinity N_c/t^4 is
a unit. (b) Q_1 o tau1 = Q_tau1, Q_tau3 o tau1 = Q_tau2 and |N_c/N_c o tau1| = |F_c|. (c) the delta terms cancel by Lemma N;
dd^c phi_r = 2 m_r + 2 m_{1/r} - 4 delta_inf and pi is unramified over infinity. (d) lambda(Q_1 o j) = lambda(conj(cbar Q_1)) =
lambda(Q_1), likewise Q_tau3 (kappa is real); w o j = conj(w)/conj(t)^4 and P_c(1/t) = P_c(t)/t^4 (real coefficients), so
log|N_c o j| = log|N_c| - 4 log|t|, and phi_r(1/conj t) = phi_r(t) - 4 log|t| (checked case by case). (e) Q_tau o tau' =
Q_{tau tau'}. (f) 8 log+|t| - 2 phi_r >= -4 log(1/r), minimum at |t| = 1. QED
(Numerical checks: the plane maximum of f_r never exceeds its maximum on |t| = r: `explore1.py` (r = 1), `check_lr.py` (r = 1/4).)

**Lemma S0 (sigma is universal).** sigma(t) = sigma(0) + 4[W(sqrt(rho) t) + W(t/sqrt(rho)) - 2 log+|t|], where
W(X) := int_C log|X - X(P)| dmu(P) does not depend on rho; W(0) = 0, W(1/X) = W(X) - log|X|, and
W(X(P)) = (1/2)[lambda(P - T+) + lambda(P - T-)] - (3/2) log 2.
*Proof.* sum_tau Q_tau^* mu = 4(R1^* mu + R2^* mu) (cross terms cancel in the chi-free sum); R_j^* mu is deck-invariant, so
dd^c sigma = 4 x_* mu + 4 x'_* mu - 8 m_1 on P^1 (x = X/sqrt rho for R1, t = sqrt(rho)/X(R2) for R2). The difference with
4[U^{x_* mu} + U^{x'_* mu}] - 8 log+|t| is bounded and harmonic on C, hence constant (Liouville). X_* mu is invariant under
X -> 1/X (the automorphism (X,V) -> (1/X, iV/X^2) preserves mu), which gives (1/x')_* mu = (sqrt(rho) X)_* mu, W(0) = 0 and
W(1/X) = W(X) - log|X|. The lambda-formula: both sides have the same Laplacian and singularities; constants from W(0) = 0 and
Lemma T. QED (Checked: `lemma_s_check.py`, to 6e-5 with sigma(0) taken at t = 1e-5.)

**Lemma K.** K_W := sup_X (log+|X| - W(X)) <= (3/2) log 2 - min lambda <= (3/2) log 2 - 0.58836 = 0.45137, hence
min_t sigma >= sigma(0) - 8 K_W. *Proof.* For |X| <= 1 use the lambda-formula of S0; for |X| >= 1, log|X| - W(X) = -W(1/X).
min lambda >= -2 log(|omega0|/pi) + min_{0<=b<=1/2}(2 pi b^2 - 2 log cosh(pi b)) - 4 sum_n log(1 + q^{2n-1}) + 4 sum log(1 - q^{2n})
on the fundamental square (|sin pi u| <= cosh(pi Im u)); the b-minimum by a 2001-point grid with |h'| <= 2 pi. QED
(Numerically K_W = 0 and min lambda = log 2 at the centre; neither is used.)

**Lemma T (2-torsion).** For T in E[2] - {O} with x(T) = e_T: lambda(P + T) = lambda(P) - log|x(P) - e_T| + lambda(T), and
lambda(T) = (1/2) log|wp''(z_T)/2|. On W (g2 = -16, g3 = 0): lambda(T0) = log 2, lambda(T+-) = (3/2) log 2 (e = +-2i).
*Proof.* The difference of the two sides is harmonic off {O, T}, bounded, hence constant; let P -> O, then P -> T. QED
(Numerically exact to 1e-12.)

**Lemma T0 (value at t = 0).** At the points over t = 0, P1 in {B, T0}, P2 in {T+, T-}, so Q_tau = T_tau - (1+c)O_rho with
the multiset {T_tau} = {T+, T+, T-, T-} for both c, and sigma(0) = 2[lambda(t+ + (1+c)A(sqrt rho)/2) + lambda(t- + (1+c)A(sqrt rho)/2)]
+ log|E_c(0)|, log|E_i(0)| = 2 log rho, log|E_1(0)| = 2 log(rho(1+rho^2)/(1-rho^2)). (Checked against the evaluator to 1e-10.)

**Lemma E (elementary bounds, u = z/omega0, |u| <= s < 1/2).**
E_up(s) := 2 pi s^2 - 2 log(sin(pi s)/(pi s)) + 4 q^2 e^{2 pi s}/((1-q^2)(1-q^2 e^{2 pi s})) >= lambda(z) + 2 log|z|;
E_dn(s) := 2 log(sinh(pi s)/(pi s)) + 4 q^2 e^{2 pi s}/(1-q^2) + 4 q^2/(1-q^2)^2 >= -(lambda(z) + 2 log|z|);
eps_wp(s) := [x^2/sin^2 x - 1 - x^2/3]_{x = pi s} + 2 (pi s)^2 sum_{m>=1} [sinh^-2(pi(m-s)) + sinh^-2(pi m)] >= |z^2 wp(z) - 1|;
globally lambda(z) <= -2 log d(z, Lambda) + C_glob, C_glob = 2 log(pi/2) + pi/2 + 4 q^2 e^pi/((1-q^2)(1-q^2 e^pi)) = 2.65496.
*Proof.* Product formula; |1 - u^2/k^2| between 1 -+ s^2/k^2; |q^{2n} e^{+-2 pi i u}| <= q^{2n} e^{2 pi s}; x^2/sin^2 x has positive
Taylor coefficients; |sin(pi(u + m i))| >= sinh(pi(|m| - s)); |sin pi u| >= 2|u| on the fundamental square. QED

**Lemma SR (rho <= 0.1, r = 1).** On |t| = 1 put X = sqrt(rho) e^{i theta}; the two H-points over t are A: (P1, P2) = (P, conj P)
and B = tau1 A. Exactly: z_1 = -(1/2) sum_k a_k rho^{2k+1/2} phi_k(theta), z_tau3 = (1/2) sum_k a_k rho^{2k+1/2} psi_k(theta) (mod Lambda),
a_k = binom(2k,k)/(4^k (4k+1)), phi_k = e^{i n theta} + c e^{-i n theta} - (1+c), psi_k = same with +(1+c), n = 4k+1
(zB(X, +V) = -A(X)/2, the V-flip is P -> T0 - P, (1+c)t0 in Lambda); on sheet B both arguments are t0 + delta, |delta| <= 2A(sqrt rho).
Chebyshev: |phi_k| <= n^2 |phi_0|, |psi_k| <= n^2 |psi_0| (sin(n x)/sin x and cos(n x)/cos x bounds after writing
cos x + sin x -+ 1 = 2 sqrt2 sin(x/2) cos(x/2 + pi/4), resp. 2 sqrt2 cos(x/2) sin(x/2 + pi/4)), hence
|z_1 z_tau3| >= (rho/4)|phi_0 psi_0| (1 - e)^2, e = sum_{k>=1} (4k+1) rho^{2k}, with |phi_0 psi_0| = 2|sin 2theta| (c = i),
4 sin^2 theta (c = 1). Exactly on sheet A (D = |1 - rho^2 e^{4 i theta}|): |N_i| = D - (1 - rho^2) <= 2 rho^2 sin^2 2theta/(1-rho^2);
|N_1| = 16 rho^2 (1+rho^2)^2 sin^4 theta/((1-rho^2)(a + D(1-rho^2))) <= 8 rho^2 (1+rho^2)^2 sin^4 theta/(1-rho^2)^3,
a = (1+rho^2)^2 - 4 rho^2 cos 2theta (sympy: a^2 - D^2(1-rho^2)^2 = 16 rho^2 (1+rho^2)^2 sin^4 theta). The zeros cancel:
f_A <= 3 log 2 + 2 E_up(s_A) - 4 log(1-e) - log(1-rho^2) [+ 2 log(1+rho^2) - 2 log(1-rho^2) for c = 1], s_A = 2A(sqrt rho)/|omega0|;
f_B <= 3 log 2 + 2 E_up(s_A) - 2 log(1 - eps_wp(s_A)) [log of the N_1^B bound for c = 1] (Lemma T with T0);
sigma(0) >= 6 log 2 - 4[E_dn(s_O) + log(1 + eps_wp(s_O) + 2 A(sqrt rho)^2)] + log|E_c(0)| (Lemmas T, T0).
So X(rho) <= 2 log(1/rho) + E*(rho) with E* increasing, E*(1e-4) = 3.72, X(0.1) <= 15.67. QED
(Checks: `check_sr.py`: the closed forms of z_1 agree with PARI to 9e-16; the actual maxima of f_A, f_B on the circle and
sigma(0) lie inside the bounds at rho = 1e-3, 0.03, 0.06, 0.1.)

**Lemma Z (closed forms on |t| = r < 1).** With alpha = A(sqrt(rho) t), beta = A(t/sqrt(rho)), delta_a = varpi/2 - A(sqrt rho),
using zB(P2) = i zB(P2*) + t+ (P2* = (t/sqrt rho, -i V2 t^2/rho); the automorphism iota(X, V) = (1/X, iV/X^2) satisfies
iota^* du = i du, so zB(iota P) = i zB(P) + zB(iota B), and iota B is the point at infinity T+), the four z(e1, e2) are, mod Lambda,
c = i: (beta - alpha)/2 + C, (alpha - beta)/2 + C, t0 -+ (alpha + beta)/2 + C, C = -(1+i) delta_a/2;
c = 1: t- - delta_a -+ (alpha + i beta)/2, t+ - delta_a +- (i beta - alpha)/2.
(Derived by hand, re-derived independently by rev_c0sym (SHOULD-5); checked against PARI to 2e-11, `check_zform.py`.)

**Lemma G (any rho with r/sqrt(rho) < 0.9).** Insert Lemma Z into (R): the two lambda-arguments of each H-point lie in a disc of
radius D_ab = (A(r/sqrt rho) - A(r sqrt rho))/2 or S_ab = (A(r/sqrt rho) + A(r sqrt rho))/2 around an explicit centre; bound lambda
on the disc by the least of Lemma E (near 0), Lemma T + E (near a half-period) and C_glob (direction-aware distance to Lambda);
|N_c| <= |w| + |P_c| with |w| <= r^2 sqrt((1 + rho^2 r^4)(1 + rho^2/r^4)); sigma(0) from Lemma T0 with lower bounds of the same
three kinds. Result (`general.py`, `envelope.py`): X <= 24.28 on [0.1, 0.891125] (best of r in {0.08, 0.1, 0.13, 0.18, 0.25}).

**Lemma LR (rho >= 0.891125, r = 1/4).** As G, with delta_a in [sqrt(1 - sqrt rho), 2 sqrt(1 - sqrt rho)/sqrt((1 + sqrt rho)(1 + rho))]
(integrand bounds on [sqrt rho, 1]). For c = i the points z(+,+), z(-,-) approach Lambda: d1 >= delta_a/sqrt2 - D_ab, and sigma(0)
contains lambda(-(1+i) delta_a/2) >= -2 log(delta_a/sqrt2) - E_dn; the net growth is -4 log delta_a ~ 2 log(1/(1-rho)).
The certificate covers rho-balls up to the double nearest 1 - 10^-12; the tail is stated for eps = 1 - rho <= 2·10^-12.
*LR tail, term by term* (`v2/tails_v2.py`, arb): write B_i = [-8 log d1 + 4 log(delta_a,up/sqrt2)] + R_i. Since
1 - sqrt rho = eps/(1 + sqrt rho): d1 >= sqrt(eps)/2 - D_ab with D_ab <= 0.126 eps, and delta_a,up/sqrt2 <= (sqrt(eps)/2)(1 + 2 eps),
so the bracket is <= 2 log(1/eps) + 4 log 2 + 2.2 sqrt(eps) + 8 eps. R_i = 4 E_up(s1) + 2 log N_max - 2 lambda_lb(t0 - (1+i)delta_a/2)
+ 2 E_dn(s_O) - 2 log rho + 8 K_W + 4 log 4: E_up, E_dn are increasing in s and s1, s_O <= 1e-6 (evaluated there); w_max is
increasing in rho (evaluated at rho = 1); -2 log rho is decreasing (evaluated at 1 - 2·10^-12); lambda_lb >= min lambda. Total:
B_i <= 2 log(1/eps) + 10.8197. The other branch (near t0) is <= 1.794, smaller. For c = 1: B_1 <= 4 lambda_e,up - 4 lambda_e,lo
+ 2 log((w_max(1 - rho^2) + (1+rho^2)^2 r^2 + 2(1 + r^4))/(rho(1 + rho^2))) + 8 K_W + 4 log 4 <= 10.8132, with S_ab at rho = 1
and delta_a,up at 1 - 2·10^-12. Threshold: >= (5 sqrt2 - 2)(2 log(1/eps) + log 1.99) - 5 sqrt2 log 2 >= 10.142 log(1/eps) - 1.41;
margin >= 207. (rev_c0sym's 400-bit spot checks: 10.6401 and 10.8132 down to eps = 1e-100.)
*SR tail* (rho <= 1e-4): B = 2 log(1/rho) + E*(rho) with E* increasing in rho term by term (A_up, e_up, E_up, E_dn, eps_wp
increasing in s or rho; -log(1 - rho^2) and log(1 + rho^2) increasing; for c = 1 the extra -2 log((1 + rho^2)/(1 - rho^2)) from
-sigma(0) is <= 0 and dropped), E*(1e-4) <= 3.7098 (both c); threshold >= 10.142 log(1/rho) - 4.902; margin >= 66.

## 3. Constants (arb upper/lower ends; `smallrho.py`, `largerho.py`)
varpi = Gamma(1/4)^2/(2 sqrt(2 pi)) = 2.6220575543; |omega0| = 1.8540746773; q = e^{-pi}; C_glob = 2.6549625675;
min lambda >= 0.5883605869 (true: log 2 = 0.6931471806); K_W <= 0.4513601840; lambda(T0) = log 2; lambda(T+-) = (3/2) log 2.

## 4. Comparison (Tasks 3, 4)
Threshold margins (thr - bound, lower ends, both c): SR on [1e-4, 0.1], 400 balls: >= 2.507 (T = 5/2), >= 779.0 (T = 72.5);
LR on [0.891125, 1 - 1e-12], 600 balls: >= 2.640 (5/2), >= 859.2 (72.5); G on [0.1, 0.995], 300 balls: T = 72.5: >= 487.4;
T = 5/2 fails there only because c_h >= 25 is all that rho gives (with the fibre's own c_h it holds once c_h > 315.4).
Numerical reduced bound B0 = 2 max_{|t|=1} f - sigma(0) (Lemma R, K_W = 0; `btable_hp.jsonl`), versus the sampled sup
(a lower bound) and the K = 1 threshold:

| rho | B0 (c=1) | B0 (c=i) | sampled sup c=1 / c=i | thr (5/2) |
|---|---|---|---|---|
| 1e-4 | 18.43 | 18.42 | 0.002 / 0.0004 | 88.5 |
| 0.01 | 9.25 | 9.25 | 0.018 / 0.040 | 41.8 |
| 0.06 | 5.83 | 5.86 | 0.100 / 0.240 | 23.7 |
| 0.3 | 3.23 | 3.79 | 0.324 / 1.238 | 11.42 |
| 0.5 | 2.53 | 4.01 | 0.336 / 2.197 | 11.42 |
| 0.7 | 2.20 | 4.98 | 0.242 / 3.469 | 11.42 |
| 0.891125 | 2.09 | 7.11 | 0.096 / 5.710 | 20.6 |
| 0.99 | 2.08 | 11.97 | 0.009 / 10.59 | 45.3 |
| 1 - 1e-5 | 2.08 | 25.80 | 0.000 / 24.41 | 115.4 |

(B0^(1) -> 3 log 2 and B0^(i) - 2 log((1+rho)/(1-rho)) -> 2 log 2 as rho -> 1; B0 ~ 2 log(1/rho) as rho -> 0.)
On the 108 fibres (`logs/fibres108_sym.log`): the closed-form bound is >= the sampled sup on all 108 (0 violations); with the
fibre's own c_h it is below the T = 5/2 threshold on 107 of 108 (not 2+i: 21.06 > 11.42) and below T = 72.5 on all 108 (min
margin 490.4). Examples: 39+38i (rho 0.026): closed-form bound 12.66, certified X 1.10, sampled 0.10; 4+i (rho 8/15): 22.95 < 23.83;
29+12i (rho 0.9986): closed-form bound (LR) 11.14 / 23.82 against certified 0.999 / 15.48 and threshold 65.0; 4+i with exact rho = 8/15: 22.951 < 23.834 (`logs/small_tau.log`); 2+i: 21.06 > 11.42 with Lemma G, but 9.94 < 11.42 with its own one-circle certificate (SHOULD-1). My evaluator (`geval.py`, `geval_hp.py`) equals
the repository's `heights/ginf.py` to 2e-13 (144 values, `xcheck_repo.py`).

### 4b. The 575 rank-one classes (c0sym_fix task 2; `classes/allclass_sym.py`)
Same test as `reviews/checks/rev010a/allclass_U.py`: by Lemma AC-A one C0* serves every class; a class is closed when the box
that was tested exactly, radius R_test = max(bounds), contains N(gamma) hhat(B) <= 2 C0*_sym, with
C0*_sym = sqrt(((X_1 + 2 log c_h)/8)^2 + ((X_i + 2 log|ab|)/8)^2) and X_c the closed-form bounds (SR / G / LR by rho*, 2+i by its
one-circle certificate). Result: 575 of 575 closed (574 boxed + the hunted class (1047+644i, 17), whose box is empty:
hhat(B) = 67.31 > 2 C0*_sym = 27.03). The 108 with rho* outside [0.06, 0.891125] (63 by Lemma SR, 45 by Lemma LR, rho* from
0.00123 to 0.99857): all closed, minimum R_test - 2 C0*_sym = 12.03. Over all 575, minimum R_test/2 C0*_sym = 1.086; 286 boxes
contain no gamma != 0. Without the one-circle certificate, 2+i (d = 7) would fail with Lemma G's 21.06 (2 C0*_sym = 8.45 >
R_test = 6.18); it was already closed by Theorem 108's per-fibre certificate.

## 5. Prior art (Task 5)
Silverman 1990 (Math. Comp. 55, 723-743), Cremona-Prickett-Siksek 2006 (J. Number Theory 116, 42-68), Bruin 2013 (Acta Arith.
160, 385-397, arXiv:1212.6515: an algorithm for inf and sup of h - hhat on one curve over Qbar; statement confirmed from the
arXiv/WRAP abstracts in this session), Mueller-Stumpe (arXiv:1807.04153, archimedean local height differences), Uchida and
Thongjunthug (from memory, not re-read) bound lambda - log+|x| on a fixed curve. None of them is used: the only height facts
used are the product formula and Laplacian of lambda (Silverman, ATAEC; tier-E row already in the LEDGER), and the
constants here are for the single lemniscatic lattice. I found nothing on sup-bounds of chi-sums of local heights over a
correspondence; no novelty is claimed (no systematic search).

## 6. What rests on what; caveats
Uses, unchanged: R3c (tier D), Propositions NA-1..3 (tier D, given Silverman/Thuillier/BPR/ABBR, tier E), Chan (2.3), (2.9)
(tier E), Lemma S and the rho-only dependence (tier D), the F_c identities (sympy), the box (16 candidates, sympy; or K = 8,
PARI), the per-fibre hypothesis E_n(Q(i)) = Z[i]G + E[2] (PARI and the saturation argument at 1 + i). The sign and support of
div F_c are no longer taken from the repository's 108-fibre certificate (Lemma N above).
New here, AI-written: Lemmas N, R_r, S0, K, T, T0, E, SR, Z, G, LR and the scripts; reviewed by rev_c0sym (holds with gaps,
MUST-1..4 now applied). Remaining weak points: (i) python-flint comparisons on balls (.max/.min and lower/upper ends);
`lattice_near` takes float midpoints of the balls but scans 16 neighbours, and every ball is much smaller than a lattice cell,
so the distances are right (SHOULD-6); (ii) the two tails are written arguments with constants computed term by term in arb
(`v2/tails_v2.py`). Fixed in v2: `largerho.Aser` now adds the tail from k = K, x^(4K+1)/((4K+1)(1 - x^4)) (MUST-3; v1 omitted the
k = K term, below 1e-44; no printed margin changed). Not done: sharper constants; the exact sups (sup|g^(1)| at t^4 = 1,
sup|g^(i)| = 2 log((1+rho)/(1-rho)) at t = 0) remain conjectural.

Untested ideas: (1) the special values are symmetric under rho <-> (1-rho)/(1+rho) (g^(1) at t^4 = 1 equal to 1e-5 at
rho = 0.1, 0.2, 0.3; g^(i)(0) swaps 2 log(1/rho') and 2 log(1/rho)), i.e. under tau^2 -> (1-i)tau^2; (2) K_W = 0 via the
2-isogenous curve; (3) Lemma R_r with an optimised normaliser measure.

## 7. Scripts
v1 (kept unchanged): `<workspace>/next/c0sym/*.py`, `run_all.sh`, `logs/`. v2 (this version):
`<workspace>/next/c0sym/v2/` — copies of the v1 scripts with paths pointing to v2, `largerho.py` with the MUST-3 fix,
`check_lemmaN.py` (MUST-4), `tails_v2.py` (SHOULD-2), `run_all.sh` (rerun 04:39, logs in `v2/logs/`),
`logs/two_plus_i_onecircle.log` (SHOULD-1, rev_c0sym's `mycert.py`, sha256 30620f0c…); class closure in
`<workspace>/next/c0sym/classes/` (`allclass_sym.py`, `allclass_sym_out.txt`, `allclass_sym_rows.json`, input copies
`box_known.jsonl` (from the repository's `.xz` by `xz -dc`), `box_other.jsonl`, `box_hunted.jsonl`, `inputs.sha256`).

## 8. Proposed LEDGER wording (tier D)
"**Theorem 108-sym (surface W).** *Statement.* For every tau = r + is with r > s > 0, gcd(r, s) = 1, r - s odd and
E_n(Q(i)) = Z[i]G + E[2] (which implies rank E_n(Q) = 1), the degenerate class consists of exactly the 8 degenerate points.
*Archimedean input.* For every 0 < r <= 1, sup over Y(C) of |g_oo^(c)| <= 2 max over |t| = r of F^(c) - sigma^(c)(0) + 8 K_W
+ 4 log(1/r) (Lemma R_r of `c0sym`: g = 2f - sigma with f subharmonic off two circles, the maximum principle, the symmetry
t -> 1/conj(t)); the right side is bounded in closed form in rho* (Lemmas SR, G, LR). Lemma N (div F_c = 2 Z_c with the + sign)
is proved for every rho, without the 108-fibre certificate. *Threshold comparison.* Checked in ball arithmetic on 1,300
rho*-balls, with written tails at rho* < 10^-4 and 1 - rho* <= 2·10^-12, against (2T sqrt2 - 2) log c_h - 2T sqrt2 log 2;
re-certified independently on [10^-4, 1 - 10^-12] by rev_c0sym. *Boxes.* With review_r3c's |a|, |b| <= 8 box (C0* < 72.5 h(G))
it covers every such tau; with the 16-candidate box it covers every such tau, 2+i by its own one-circle certificate
(X <= 9.94 < 11.42). *Status of the hypothesis.* Per-fibre, not known for infinitely many tau (3+2i has rank 2). Concerns the
class e0 on W only. Supersedes Theorem 108-rho's rho-intervals. *Classes.* With Lemmas AC-A..AC-C (one C0* for every class),
all 575 rank-one classes of push4_allclass (574 boxed + the hunted class (1047+644i, 17)) are closed: for each, the exactly
tested box contains the box N(gamma) hhat(B) <= 2 C0*_sym (the 108 formerly 'closed modulo C0*' included; minimum ratio 1.086);
the closures still rest on each class's PARI generator, rank [1,1] and BST index bound. The 1,098 generator-less rank-one
both-odd classes and all rank >= 2 classes remain open.
| D (AI-written proofs resting on quoted theorems, given those theorems; ball-arithmetic comparisons in AI-written python-flint
code, two independent implementations; PARI ranks and generators; PARI's exact K = 8 box; PARI's exact class boxes) |
`c0sym/` (`v2/`, `classes/`); `rev_c0sym/` | the written proofs, read only by AI models; R3c, NA-1..3, Lemma S, Chan (2.3),
the F_c identities | rev_c0sym: holds with gaps; MUST-1..4 applied in c0sym v2 |"
Also in THEOREM_108.md and the Theorem 108-rho row: replace "5.0711 log c_h - 4.9013" by "(5 sqrt2 - 2) log c_h - 5 sqrt2 log 2"
(SHOULD-3), and "the other 108 remain closed modulo C0*" by "the other 108 are closed by Theorem 108-sym's bound".

## Log
- 02:32 start; 02:47 own evaluator agrees with `ginf.py` (2e-13); 03:05 Lemma R found and checked; 03:12 Lemma SR certified;
  03:16 Lemma R_r, LR; 03:20 Lemma G; 03:22 108-fibre comparison; 03:24 run_all.sh reproduces everything; 03:28 this verdict.

- v2 (c0sym_fix, 04:25-04:34): rev_c0sym MUST-1..4 and SHOULD-1..6 applied; class closure added (`c0sym_fix.md`).
