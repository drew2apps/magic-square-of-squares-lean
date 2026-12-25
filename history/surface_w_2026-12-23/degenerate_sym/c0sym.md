> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report `c0sym.md` of the research of 22–23 December 2026 on the surface W, copied from the research reports folder (sha256 cd7c184109887b01…) with only the machine paths of the workspace written `<workspace>/`. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W, continued") differ, `LEDGER.md` is right. The separate AI review rev_c0sym ([reviews/review_rev_c0sym.md](../../../reviews/review_rev_c0sym.md)): holds with gaps; no FATAL. Its replacement texts follow word for word, each marked with its finding; each replaces the passage of this report that the review names there, and the report below them is otherwise as delivered.
>
> [rev_c0sym MUST-1, applied by INT094:]
> *Theorem 108-sym (surface W).* Let tau = r + is with r > s > 0, gcd(r, s) = 1, r - s odd, and suppose
> E_n(Q(i)) = Z[i]G + E[2] (G the half triangle point). Then the degenerate class (the points R of E_n(Q(i)) whose
> partner is conj(R)) consists of exactly the 8 degenerate points {0, 1, i, 1+i}G + {O, (0,0)}. The hypothesis is
> per-fibre and implies rank E_n(Q) = 1; whether infinitely many tau satisfy it is not known, and it fails for
> some tau (3 + 2i has rank 2). The theorem concerns the class e0 on W only.
>
> [rev_c0sym MUST-2, applied by INT094:]
> "The 2-dimensional certified sup over Y(C) is replaced by a closed-form bound in rho (Lemma R_r and Lemmas SR, G, LR).
> Its comparison with the threshold is checked in ball arithmetic on 1,300 rho-balls, with two written tails
> (rho < 10^-4, 1 - rho < 10^-12)."
>
> [rev_c0sym MUST-3, applied by INT094:]
> "x**(4*K + 1)/((4*K + 1)*(1 - x**4))"
>
> [rev_c0sym MUST-4, applied by INT094:]
> "Uniformity in rho: N_c = w - P_c is a function on H: w^2 = F8(t) (genus 3). From (w - P_c)(w + P_c) = -E_c(t),
> div_H N_i = 2 sum_{zeta^4=1} (zeta, ab zeta^2) - 4(inf+) - 4(inf-), and div_H N_1 = 4[(1, ab) + (-1, ab)] - 4(inf+) - 4(inf-)
> (P_1(+-1) = ab, and the leading coefficient of w - P_1 at infinity is +-iM + 2M^2/ab != 0). Y -> H is unramified
> (g(Y) = 5, g(H) = 3, Riemann-Hurwitz). At (t; e1, e2) = (1; +, +), Q_1 = O and N_c = (1 - rho^2) - (1 - rho^2) = 0
> exactly, for every rho and both c; with deg(Q_1^*(O) + Q_tau3^*(O)) = 8 this fixes the sign for every rho in (0, 1),
> without the 108-fibre certificate."
>
> [rev_c0sym SHOULD-1, applied by INT094:]
> "2+i:
> by (R) at r = 0.7, certified on 256 theta-balls (rev_c0sym `mycert.py point 3/4 0.7 256`), X <= 9.94 < 11.42."
>
> [rev_c0sym SHOULD-3, applied by INT094:]
> "(5 sqrt2 - 2) log c_h - 5 sqrt2 log 2"
>
> SHOULD-2 (the tails term by term; the upper tail for 1 − ρ ≤ 2·10⁻¹²), SHOULD-4 (c_h ≥ 625 in the middle range), SHOULD-5 (Lemma Z by the derivation ι^* du = i du) and SHOULD-6 (`lattice_near`) are instructions without a replacement text: the research session carried them out in its fixed report `c0sym_report_v2.md` (this folder; `c0sym_fix.md` §2 lists each change), as it did MUST-1..4 in its own words; MUST-3 is applied in `experiments/exceptional_locus/surface_w/degenerate_sym/largerho.py`.

# c0sym: an explicit (symbolic) bound for the archimedean constant of Theorem 108 / 108-rho (surface W)

Written with Claude (an AI model). Tier D: AI-written lemmas resting on quoted theorems; nothing here has been read by a
person or reviewed. Times UTC, 23 December 2026. Own code in `<workspace>/next/c0sym/` (`python3 -I`, PARI
2.x via cypari2, python-flint arb); the repository `<workspace>/r092_int` was only read. Nothing sent or pushed.

## VERDICT (final, 03:28 UTC)

**Proved for all rho (in the tier-D sense of this project), with no per-fibre or per-rho-interval interval arithmetic in
the archimedean bound.** Writing X(rho) := max_c sup_{Y(C)} |g_oo^(c)| (it depends only on rho = rho*):

1. *Reduction (Lemma R_r, new to this project; no novelty claimed).* For every 0 < r <= 1,
   `X(rho) <= 2 max_{|t|=r} F^(c) - sigma^(c)(0) + 8 K_W + 4 log(1/r)`, where F = lambda(Q_1) + lambda(Q_tau3) + log|w - P_c| is
   explicit, sigma(0) is an explicit value at the 2-torsion translates of (1+c)O_rho, and K_W <= 0.45137 is a universal
   constant. It comes from writing g = 2f - sigma with f subharmonic off two circles (maximum principle). The 2-dimensional
   sup over Y(C) becomes a sup over one circle.
2. *Explicit bounds (Lemmas SR, G, LR).* On those circles every elliptic logarithm is a convergent power series
   (A(X) = int_0^X dX/sqrt(1-X^4)), so the circle term is bounded in closed form, with explicit constants (varpi, pi, q = e^-pi),
   for every rho in (0,1): Lemma SR (rho <= 0.1, unit circle): X <= 2 log(1/rho) + 3.72 (for rho <= 1e-4), and <= 15.67 at rho = 0.1;
   Lemma G (0.1 <= rho <= 0.891125, r in {0.08,...,0.25}): X <= 24.28; Lemma LR (rho >= 0.891125, r = 1/4): X <= 17.04
   at the left end, X <= 2 log(1/(1-rho)) + 10.8 as rho -> 1.
3. *Consequences.* (a) With the 16-candidate box of Theorem 108 (C0* < (5/2) h(G), exact sympy algebra): the bound suffices
   for **every primitive tau except 2+i** (rho* in (0, 0.1] or [0.891125, 1): every tau; rho* in the middle: every tau with
   r^2 + s^2 >= 18, plus 4+i by its own rho* = 8/15; 3+2i has rank 2). 2+i is a Theorem 108 fibre (certified). (b) With
   review_r3c's |a|, |b| <= 8 box (C0* < 72.5 h(G); `reviews/checks/r3c/boxK8_summary.json`, PARI over Q(t), uniform in tau):
   the bound suffices for **every** primitive tau, 2+i included, with a margin >= 487.
   Hence (given the inputs listed in section 6): **for every primitive tau with rank E_n(Q) = 1 and E_n(Q(i)) = Z[i]G + E[2], the
   degenerate class consists of exactly the 8 degenerate points**, with the archimedean input symbolic, either for all tau (box
   K = 8) or for all tau except 2+i, which Theorem 108 covers (box K = 1).
4. What is still machine-checked: (i) the comparison "explicit bound < threshold" is checked in arb on 400 + 300 + 600
   rho-balls (an inequality between explicit elementary functions of rho; the two tails rho < 1e-4 and 1 - rho < 1e-12 by
   written monotonicity/asymptotics); (ii) the identities of the repository (F_c, div F_c = 2 Z_c, its sign); (iii) PARI
   ranks and generators (hypotheses); (iv) the K = 8 box, if (b) is used. The certified per-rho intervals of Theorem 108-rho
   are no longer needed. The symbolic bound is much weaker than the certified per-fibre sups (e.g. 12.7 against 1.1 at
   rho = 0.026) but still far below the threshold.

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

**Lemma N (divisor of N_c).** N_c := w - P_c is regular on pi^{-1}(C), N_c o tau1 = -w - P_c, F_c = -N_c/(N_c o tau1), and
N_c (N_c o tau1) = E_c(t) with E_i = M^2 (t^4 - 1)^2, E_1 = (M c_h/ab)^2 (t^2 - 1)^4 (the identities of heights P2). With
div F_c = 2 Z_c (repository) and Z_c = sum chi(tau) Q_tau^*(O) supported on the 16 (c = i) resp. 8 (c = 1) points over
t^4 = 1 resp. t^2 = 1 with no cancellation (deg Z_c^+ = deg Q_1 + deg Q_tau3 = 8; deg Q_tau = 2 + 2 = 4 because the cross term
of Q_tau^* mu is tau1-odd), one gets div(N_c) = 2(Q_1^*(O) + Q_tau3^*(O)) - 4(points over infinity).
*Proof.* div N_c - tau1^* div N_c = div F_c = 2 Z_c and div N_c + tau1^* div N_c = div E_c = 2 sum_tau Q_tau^*(O) - 8(inf); add.
At t = inf, w ~ +- i rho t^4 and P_1 ~ -2 rho^2 t^4/(1 - rho^2), P_i = O(t^2), so the pole order is exactly 4. QED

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
using zB(P2) = i zB(P2*) + t+ (P2* = (t/sqrt rho, -i V2 t^2/rho), from the automorphism (X,V) -> (1/X, iV/X^2)), the four
z(e1, e2) (sheet signs of P1, P2*) are, mod Lambda,
c = i: (beta - alpha)/2 + C, (alpha - beta)/2 + C, t0 -+ (alpha + beta)/2 + C, C = -(1+i) delta_a/2;
c = 1: t- - delta_a -+ (alpha + i beta)/2, t+ - delta_a +- (i beta - alpha)/2.
(Checked against PARI to 2e-11 at 4 rho x 2 r x 4 theta x 2 c x 4 sheets, `check_zform.py`.)

**Lemma G (any rho with r/sqrt(rho) < 0.9).** Insert Lemma Z into (R): the two lambda-arguments of each H-point lie in a disc of
radius D_ab = (A(r/sqrt rho) - A(r sqrt rho))/2 or S_ab = (A(r/sqrt rho) + A(r sqrt rho))/2 around an explicit centre; bound lambda
on the disc by the least of Lemma E (near 0), Lemma T + E (near a half-period) and C_glob (direction-aware distance to Lambda);
|N_c| <= |w| + |P_c| with |w| <= r^2 sqrt((1 + rho^2 r^4)(1 + rho^2/r^4)); sigma(0) from Lemma T0 with lower bounds of the same
three kinds. Result (`general.py`, `envelope.py`): X <= 24.28 on [0.1, 0.891125] (best of r in {0.08, 0.1, 0.13, 0.18, 0.25}).

**Lemma LR (rho >= 0.891125, r = 1/4).** As G, with delta_a in [sqrt(1 - sqrt rho), 2 sqrt(1 - sqrt rho)/sqrt((1 + sqrt rho)(1 + rho))]
(integrand bounds on [sqrt rho, 1]). For c = i the points z(+,+), z(-,-) approach Lambda: d >= delta_a/sqrt2 - D_ab, and sigma(0)
contains lambda(-(1+i) delta_a/2) >= -2 log(delta_a/sqrt2) - E_dn; the net growth is -4 log delta_a ~ 2 log(1/(1-rho)).
Tail 1 - rho = eps <= 1e-12: d >= 0.49999 sqrt(eps), delta_a/sqrt2 <= 0.50001 sqrt(eps), the other terms are bounded by their
endpoint values, so X <= 2 log(1/eps) + 10.8 (c = i) and X <= 16 (c = 1), against a threshold >= 10.142 log(1/eps) - 1.4.
SR tail rho <= 1e-4: X <= 2 log(1/rho) + 3.72 against >= 10.142 log(1/rho) - 4.90.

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
On the 108 fibres (`logs/fibres108_sym.log`): the symbolic bound is >= the sampled sup on all 108 (0 violations); with the
fibre's own c_h it is below the T = 5/2 threshold on 107 of 108 (not 2+i: 21.06 > 11.42) and below T = 72.5 on all 108 (min
margin 490.4). Examples: 39+38i (rho 0.026): symbolic 12.66, certified X 1.10, sampled 0.10; 4+i (rho 8/15): 22.95 < 23.83;
29+12i (rho 0.9986): symbolic (LR) 11.14 / 23.82 against certified 0.999 / 15.48 and threshold 65.0; 4+i with exact rho = 8/15: 22.951 < 23.834 (`logs/small_tau.log`); 2+i: 21.06 > 11.42 (needs Theorem 108 or the K = 8 box). My evaluator (`geval.py`, `geval_hp.py`) equals
the repository's `heights/ginf.py` to 2e-13 (144 values, `xcheck_repo.py`).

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
(tier E), Lemma S and the rho-only dependence (tier D), the F_c identities and the certified sign of div F_c (repository),
the box (16 candidates, sympy; or K = 8, PARI), PARI ranks and generators (hypotheses: rank 1, E_n(Q(i)) = Z[i]G + E[2]).
New here, AI-written, unreviewed: Lemmas N, R_r, S0, K, T, T0, E, SR, Z, G, LR and the scripts. Weakest points for a reviewer:
(i) Lemma N's bookkeeping of Z_c (16/8 points, no cancellation); (ii) the sheet bookkeeping in Lemma Z (checked numerically
only); (iii) python-flint comparisons on balls (I used .max/.min and lower/upper ends; `lattice_near` takes floats of ball
midpoints, harmless for distances but worth a look); (iv) the two tails are written arguments with constants read off the
code. Not done: an independent re-implementation; sharper constants; the exact sups (sup|g^(1)| at t^4 = 1, sup|g^(i)| =
2 log((1+rho)/(1-rho)) at t = 0) remain conjectural.

Untested ideas: (1) the special values are symmetric under rho <-> (1-rho)/(1+rho) (g^(1) at t^4 = 1 equal to 1e-5 at
rho = 0.1, 0.2, 0.3; g^(i)(0) swaps 2 log(1/rho') and 2 log(1/rho)), i.e. under tau^2 -> (1-i)tau^2; a correspondence behind it
could give the exact sups; (2) K_W = 0 should follow from the 2-isogenous curve's Neron function having its minimum at its
centre (Lin-Wang type results on Green functions of rectangular tori; not checked); (3) Lemma R_r with an optimised normaliser
measure instead of circles.

## 7. Scripts (all in `<workspace>/next/c0sym/`, `sh run_all.sh` reruns everything in ~30 s, logs in `logs/`)
`geval.py`, `geval_hp.py` (evaluators), `xcheck_repo.py`, `explore1.py`, `explore2.py`, `btable*.py` (+ `.jsonl`),
`lemma_s_check.py`, `smallrho.py` (Lemma SR + certificate), `check_sr.py`, `largerho.py` (Lemma LR), `check_lr.py`,
`check_zform.py`, `general.py` (Lemma G), `envelope.py`, `br_table.py`, `fibres108.py`, `fibres108_sym.py` (+ outputs).

## 8. Proposed LEDGER wording (tier D)
"**Theorem 108-sym (surface W).** For every primitive tau with rank E_n(Q) = 1 and E_n(Q(i)) = Z[i]G + E[2], the degenerate class
consists of exactly the 8 degenerate points. The archimedean input is an explicit bound for sup|g_oo^(c)| in closed form in
rho* (Lemmas R_r, S0, K, T, SR, G, LR of `c0sym`: the maximum principle for g = 2f - sigma reduces the sup over Y(C) to one circle,
where the elliptic logarithms are power series), compared with the threshold on rho-balls in arb, with written tails. With the
16-candidate box this covers every tau except 2+i (a Theorem 108 fibre); with review_r3c's |a|, |b| <= 8 box (PARI) it covers
every tau. It supersedes the certified rho-intervals of Theorem 108-rho. | D (AI-written proofs resting on quoted theorems, given
those theorems; the comparison of two explicit functions on rho-balls in AI-written arb code; PARI ranks and generators; for the
K = 8 variant, PARI's exact box) | ... | the written proofs, not yet read by a reviewer; R3c, NA-1..3, Lemma S, Chan; ... | none"

## Log
- 02:32 start; 02:47 own evaluator agrees with `ginf.py` (2e-13); 03:05 Lemma R found and checked; 03:12 Lemma SR certified;
  03:16 Lemma R_r, LR; 03:20 Lemma G; 03:22 108-fibre comparison; 03:24 run_all.sh reproduces everything; 03:28 this verdict.
