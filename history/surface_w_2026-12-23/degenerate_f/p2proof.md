> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report `p2proof.md` of the research of 22–23 December 2026 on the surface W, copied from the research reports folder (sha256 0f5002f5033fb4a1…) with only the machine paths of the workspace written `<workspace>/`. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W, continued") differ, `LEDGER.md` is right. The separate AI review rev_108f ([reviews/review_rev_108f.md](../../../reviews/review_rev_108f.md)): Theorem P2 holds; no FATAL, no MUST. Its replacement texts follow word for word, each marked with its finding; each replaces the passage of this report that the review names there, and the report below them is otherwise as delivered.
>
> [rev_108f SHOULD-1a, applied by INT094:]
> g_2^(1) = 2 eps G0 o pi, with one sign eps in {+1, -1} independent of the point: eps = -1 if
> pi(y+) = zeta_{S(c), 2^-v} and eps = +1 if pi(y+) = zeta_{-S(c), 2^-v}. The proof does not decide which; the
> global identity decides it: eps = +1 (rev_108f, 19 points, sign of s computed at each 2-adic place).
>
> [rev_108f SHOULD-1b, applied by INT094:]
> pi(y+) = k_eps in {k+, k-}, so Delta(G0 o pi) = -eps 8 (delta_{y+} - delta_{y-}) and g = 2 eps G0 o pi.
>
> [rev_108f SHOULD-2, applied by INT094:]
> Let K be complete, and let L1, L2 be extensions of degree n with the value group of K and with K-isomorphic
> separable residue extensions of degree n. Write the residue field of L1 as k(theta~), with theta~ a simple root of
> an irreducible g~ of degree n, and lift g~ to a monic g over O_K. By Hensel's lemma g has a root theta_j in each
> L_j over theta~. Then [K(theta_j) : K] = n = [L_j : K], so L_j = K(theta_j) = K[x]/(g).
>
> [rev_108f SHOULD-3, applied by INT094:]
> *Direct proof of (a).* On D': y^2 = 1 + x'^4, put
> - x' = x0 + (1+i)z with x0^4 = 3 + 2i;
> - A0^2 = 4 + 2i = 1 + x0^4;
> - A(z) = A0 + 2(1+i)(x0^3/A0) z + 2i u z^2, with u = x0^2 (7 - i)/(5 A0);
> - y = A(z) + 2 A0 w.
>
> Then the coefficients of 1, z, z^2 in f(x0 + (1+i)z) - A^2 vanish identically. The equation becomes
> w^2 + (A/A0) w = b3 z^3 + b4 z^4, with b3 = 2i(1+i) x0 (-7 + i)/(50 A0^2) and b4 = (u^2 - 1)/(4 + 2i). Here
> u^2 = (199 - 32i)/125. So v_2(b3) = 1 + 1/2 + 1/2 - 1 - 1 = 0 and v_2(b4) = 1 - 1 = 0, and A/A0 = 1 mod m.
> The reduction w^2 + w = b3~ z^3 + (square) has genus 1. So zeta_{x0, 2^-1/2} is the genus-1 point of D', and
> xi_X = zeta_{3+2i, 1/4}, which contains X' = lambda^2 X (|lambda^2 - 1| = 2^-v).
>
> [rev_108f SHOULD-4, applied by INT094:]
> "margin > 340"
>
> SHOULD-2's fact (i) and (ii) of S6 (Berkovich's description of non-rigid points; Neukirch, *Algebraic Number Theory*, Ch. II, (8.3) and (9.1)) and its note on "unramified" are given in the review without a replacement text: they replace the pointer for S6 in this report's Lemma P2-4(b).

# p2proof: Hypothesis P2 of Theorem 108-f (surface W), the p = 2 term

Written with Claude (an AI model). Research agent p2proof, 23 December 2026 (UTC). Tier D throughout; nothing here has
been read by a person or reviewed. Work folder `<workspace>/next/p2proof/` (own code, `python3 -I`, PARI via
cypari2); B1's and c0sym's code only read or imported. Nothing sent or pushed. Status words: "proved" = written argument
below, resting on the quoted facts S1-S6 and on named PARI computations; "computed" = program output; "measured" =
exact-looking numerical identity at finitely many points.

## VERDICT (06:56 UTC)
1. **P2 is proved (tier D), with the exact local sups, and B1's conjectured constant is false by one log 2.**
   With v := v_2(b^2 - a^2) = 3 + v_2(rs) (f-side labels c = 1, i; in the transported labels of Theorem 108-sym, c' = i, 1):
   - **sup over Y_f(C_2) of |g_2^(1)| = (2v - 2) log 2 = (2 v_2(rs) + 4) log 2**, attained exactly at the points whose
     conic coordinate lies in two discs over X = x^4 in D(c, 1/4), c an explicit 2-adic number (degree-8 field) with
     v_2(c - 1) = 3/2, v_2(c + 1) = 1; e.g. at X = 3 + 2i mod 4. B1's conjectured sup (2v - 3) log 2 is exceeded there
     (measured 6, 8, 6, 10, 8, 10, 12 log 2 at v = 4, 5, 4, 6, 5, 6, 7). (2v - 3) log 2 is only the sup over points with X in Q_2 (or
     Q_2(i) minus the disc), which is why B1's rational-X probes never saw more.
   - **g_2^(i) = 0 identically** (B1's guess "about 2 log 2" by analogy with NA-3 is not right: the c = i masses cancel
     because the reduction of [i] has trace 0). Now tested at points with Psi^f_i != 0.
   - Exact pointwise formula (Lemma P2-5): for y in Y_f(C_2) with X = x^4(y),
     |g_2^(1)(y)| = 2 min(v - 1, max(0, v_2(X - c) + v - 2 - v_2(X - beta2))) log 2, beta2 = -a^2/b^2.
     It reproduces B1's whole measured profile (d <= 0: 2v - 4; X in Q_2, d = 1: 2v - 3; d >= 2: max(0, 2(v - d) - 2))
     and predicts the values off Q_2 (half-integer d, the irrational centre, non-integer multiples of log 2 such as
     (11/2) log 2 at v_2(X - c) = 7/4), all confirmed at 40 new points (section 3).
   - Allowance: (2 v_2(rs) + 4) log 2 <= log c_h + 2 log 2 for every primitive tau (c_h >= (4^w + 1)^2 > 2^(2w+2),
     w = v_2(rs) >= 1), so P2's allowance log c_h + log 2 + 341 holds with room. (The sharper "<= log c_h + log 2" that
     B1 quoted for its conjectured value fails only at tau = 2 + i, by 0.25; irrelevant given the 341.)
2. **NA-3 at p = 3 confirmed** for the f-side (and in general): the only use of p >= 5 in NA-3's proof is
   "Aut(E~, O) = mu_4"; at p = 3 (j = 1728 = 0 mod 3, Aut of order 12) the linear part alpha of sigma still lies in mu_4,
   because sigma conjugates the CM automorphism t -> it to h o (t -> -it) (exact identity), so alpha commutes with [i]
   (Lemma P2-7). Measured: the log 3 coefficient is +-2 v_3(s1 s2) (NA-3's extreme) for c = 1 at all 37 Q(i) probes,
   1 at one Q(zeta8) probe (inside the bound), and 0 for c = i at every probe.
3. **Theorem 108-f is now unconditional on P2** (still tier D, still under the per-fibre generator hypothesis):
   statement and inputs in section 4. Recount (from B1's and cm1's data, with the exact p = 2 values): r <= 26: 91 of 143
   fibres closed for the degenerate points (E_n 48, E_e0 70, both 27, only E_e0 43); **r <= 40: 207 of 331** (E_n 108,
   E_e0 151, both 52, only E_e0 99); the per-fibre 16-candidate box still suffices on 150 of the 151 E_e0 fibres with
   B2 = (2 v_2(rs) + 4) log 2. Nothing new is excluded for the magic square (all fibres treated have r <= 40).

## 1. Setting
tau = r + is primitive, s1 = r^2 - s^2, s2 = 2rs, a = s1 + s2, b = s1 - s2, N = r^2 + s^2, c_h = N^2 = (a^2 + b^2)/2.
At 2: a, b odd, a - b = 4rs, so v_2(a - b) = v - 1, v_2(a + b) = 1, v_2(a^2 - b^2) = v := 3 + v_2(rs) >= 4,
v_2(a^2 + b^2) = 1. kappa := b/a, |kappa - 1| = 2^-(v-1).
f-side (B1 Lemma F1): D_f: 2v^2 = b^2 + a^2 x^4, O_f = (1, N), Jac = E_ab (j = 1728, CM by Z[i]); Y_f = {(P1, P2): x1 x2 = 1}
in D_f x D_f, coordinates (x, v1, v2) with x = x1, x2 = 1/x; R_j = [P_j - O_f]; Q_tau = e1 R1 + c e2 R2 + K_tau,
chi = e1 e2; tau1 = (id, h), tau2 = (h, id), h(x, v) = (x, -v). Over C_2, g := g_2^(c) = sum chi lambda_2(Q_tau) + log|F_c|_2
on Y_f^an. As in NONARCH_PROOFS (F1)-(F3) (their proofs use only j = 1728 and potentially good reduction, valid at p = 2):
g o tau1 = -g; Delta g = -2 sum_tau chi(tau) Q_tau^* delta_zeta (zeta the genus-1 point of E^an); a tau1-odd harmonic
function on Y_f^an is 0. So **g is the unique tau1-odd continuous function with that Laplacian.**

**Lemma P2-0 (transport is harmless; proved).** With B1's Lemma F2 (Q'_tau o Phi = psi_*(Q^f_tau) + delta, delta independent
of tau, c' = -ic), g'^(c') o Phi = g^f(c) at every place: both sides are tau1-odd and have the same Laplacian, because
translation by delta fixes zeta. Hence sup|g'^(i)_2| = sup|g^f(1)_2| and sup|g'^(1)_2| = sup|g^f(i)_2| (g^(-i) = -g^(i)
by e2 -> -e2). Everything below is on the f-side.

## 2. Lemmas and proofs (p = 2)
**Lemma P2-3 (the genus-1 point; proved, resting on one PARI computation).** Let zeta_D be the genus-1 point of D_f^an over
C_2, xi its image in P^1,an_x and xi_X the image of xi under X = x^4. Then
(a) xi_X = zeta_{c, 1/4} with v_2(c - 1) = 3/2, v_2(c + 1) = 1 and v_2(c - (3 + 2i)) = 2;
(b) xi is the only point over xi_X; xi = zeta_{x0, 2^-1/2} for any x0 with x0^4 = c; iota(xi) = xi for iota(x) = 1/x;
(c) zeta_D is the only point of D_f^an over xi; H(zeta_D)/H(xi) has degree 2, equal value groups, and separable residue
extension of degree 2 (residue curve E~_xi of genus 1, a separable double cover of the residue line P~_xi).
*Proof.* (a) lambda := a/b, |lambda - 1| <= 2^-3, lambda^(1/2) by the binomial series. (x, v) -> (x', y) = (lambda^(1/2) x,
sqrt2 v/b) is an isomorphism D_f -> D': y^2 = 1 + x'^4 over C_2, with X' = lambda^2 X. D' -> E0: W^2 = U^3 - 4U,
U = 2(x'^2 + y), W = 4x'(x'^2 + y), is birational (inverse: x'^2 = (U^2 - 4)/(4U), y = U/2 - x'^2, x' = W/(2U); identities
(x'^2 + y)(y - x'^2) = 1 and W^2 = 8u(u^2 - 1) with u = U/2), hence an isomorphism; it maps genus-1 point to genus-1 point.
PARI (`goodmodel.py`, `goodmodel.log`): K = Q(theta), theta^8 - 4theta^7 - 2theta^6 + 20theta^5 + 4theta^4 - 40theta^3
- 26theta^2 + 32theta + 37 = 0 (the field of a 3-torsion point of E0, one prime P over 2, e = 8, f = 1); `elllocalred`
returns [u, r, s, t] with v_2(u) = v_2(r) = 1, and the model U = u^2 U' + r, W = u^3 W' + s u^2 U' + t has a-invariants of
2-adic valuations (1/2, 0, 0, 0, 1/8) and **unit discriminant** (a certificate anyone can re-check: an integral model
with unit discriminant). So this model is smooth over O_{C_2}, zeta_{E0} is its Shilov point, U' reduces to the
degree-2 map E~ -> P^1, and the image of zeta_{E0} in the U-line is zeta_{r, |u|^2} = zeta_{r, 1/4}. Next
q := x'^2 = U/4 - 1/U: for |w| <= 1/4, q(r + w) = q0 + c1 w + sum_{n>=2} (-1)^(n+1) r^-(n+1) w^n with q0 = (r^2 - 4)/(4r),
c1 = (r^2 + 4)/(4r^2); PARI: v_2(q0) = 0, v_2(r^2 + 4) = 7/2, so |c1|/4 = 2^-3/2, |r^-(n+1)| 4^-n = 2^(1-n): the maximum
1/2 is attained only at n = 2, and q(zeta_{r,1/4}) = zeta_{q0, 1/2}. Then X' = q^2, (q0 + z)^2 = q0^2 + 2q0 z + z^2,
gives zeta_{c, 1/4} with c := q0^2; PARI: v_2(c - 1) = 3/2, v_2(c + 1) = 1 (`goodmodel.log`), v_2(c - (3+2i)) = 2
(`center.py`, in the degree-32 compositum with Q(zeta8)). Finally X = lambda^-2 X' and |lambda^-2 c - c| = 2^-v < 1/4.
(b) A1(x, v) = (ix, v) is an automorphism of D_f, so it fixes zeta_D and x -> ix fixes xi. P^1_x -> P^1_X is Galois with
group mu_4 and its Berkovich fibres are orbits (S6), so the fibre over xi_X is {xi}. zeta_{x0, rho} (|x0| = 1) maps to
zeta_{c, R(rho)}, R(rho) = max(|4| rho, |6| rho^2, |4| rho^3, rho^4), and R(2^-1/2) = 1/4, so xi = zeta_{x0, 2^-1/2}.
iota maps the fibre over xi_X onto the fibre over zeta_{1/c, 1/4} = zeta_{c, 1/4} (|1/c - c| = |1 - c||1 + c| = 2^-5/2), so
iota(xi) = xi. (c) The fibre of D_f -> P^1_x over xi is an orbit of h, which fixes the unique genus-1 point. So the local
degree at zeta_D is 2; value groups of type-II points over C_2 are |C_2^*|, so the residue extension has degree 2
(S3(d)); it is separable, since a purely inseparable double cover of P~_xi has genus 0. QED.

**Lemma P2-4 (support and masses; proved).** (a) Delta g is supported on S := {y in Y_f^an : x(y) = xi}. (b) S = {y+, y-},
tau1 swaps them, and the residue curves C+- are isomorphic to E~ (the reduction of E_ab) by p1 (reduction of pr1), with
p2 = sigma+- o p1, sigma+- automorphisms of E~ with linear parts alpha+ = +1, alpha- = -1. (c) Delta g = m(delta_{y+} -
delta_{y-}) with **m = -16 for c = 1 and m = 0 for c = i**; in particular **g_2^(i) = 0 identically** (F3).
*Proof.* (a) As NA-1 (iii): Q_tau(y) = zeta needs y of type II with Q~_tau = e1 p1 + [c]~ e2 p2 + K~_tau dominant on C_y.
pr1(y) = zeta_D iff x(y) = xi (P2-3(c)); pr2(y) = zeta_D iff 1/x(y) = xi iff x(y) = xi (P2-3(b)). Off S both p_j are
non-dominant, hence constant, and so is Q~_tau. So every Q_tau^* delta_zeta, hence Delta g by (*), is supported on S.
(b) A(x, v) := (kappa/x, kappa v/x^2) is an automorphism of D_f (exact: 2(kappa v/x^2)^2 - b^2 - a^2 kappa^4/x^4 =
(kappa^2/x^4)(2v^2 - b^2 - a^2 x^4)), A^2 = id, A has fixed points (x^2 = kappa); every automorphism of the curve is
R -> eps R + beta (eps in mu_4) and a non-trivial translation has no fixed point, so A = [-1] + beta_A; likewise
h = [-1] + beta_h. Y_f = D_f x_{P^1} D'' where D'' -> P^1_x is the second factor (x -> 1/x(P2)), i.e. D_f pulled back by iota.
By P2-3, D'' has one point zeta'' over xi, and H(zeta'')/H(xi) is H(zeta_D)/H(xi) transported by iota^*: its residue
extension is that of zeta_D transported by iota~, the automorphism of P~_xi induced by iota. Write iota = mu o a_kappa,
a_kappa(x) = kappa/x, mu(x) = x/kappa: mu fixes xi = zeta_{x0, 2^-1/2} and induces the identity on P~_xi because
|1/kappa - 1| = 2^-(v-1) < 2^-1/2; so iota~ = a_kappa~, which is covered by A~ on E~_xi. Hence the residue extensions of
zeta'' and zeta_D over k(P~_xi) are isomorphic; both are separable, so H(zeta'') = H(zeta_D) as H(xi)-algebras (S5) and
H(zeta_D) (x)_{H(xi)} H(zeta'') = H(zeta_D) x H(zeta_D): by S6, S has exactly two points y+-, each with H(y+-) = H(zeta_D)
through pr1, so p1: C+- -> E~ is an isomorphism. sigma+- := p2 o p1^-1 satisfies x~ o sigma = iota~ o x~ (from x2 = 1/x),
so sigma+- is one of the two lifts A~, h~ A~ of iota~ through the separable double cover x~ (they differ by its deck
involution h~). tau1 = (id, h) replaces sigma by h~ sigma, so it has no fixed point in S and swaps y+-; thus
{sigma+, sigma-} = {h~ A~, A~}, with linear parts +1 and -1 (reduction of [-1] is [-1]).
(c) On C+-: Q~_tau = (e1 + e2 [c]~ alpha+-) p1 + const, of degree N(e1 + e2 [c]~ alpha+-) (N = degree = reduced norm on
End(E~); coefficient 0 gives a constant map, contributing 0). By S3(d) this is the mass of Q_tau^* delta_zeta at y+-.
With gamma := [c]~ alpha: sum_tau chi(tau) N(e1 + e2 gamma) = 2(N(1 + gamma) - N(1 - gamma)) = 4 trd(gamma), so
m(y+-) = -8 trd([c]~ alpha+-). c = 1: trd(+1) = 2, m(y+) = -16, m(y-) = +16. c = i: reduction End(E) -> End(E~) is an
injective ring map preserving degrees, hence norms and traces (trd z = 1 + N z - N(1 - z)), so trd(+-[i]~) = trd(i) = 0
and m = 0. QED.

**Lemma P2-5 (values of g_2^(1); proved).** H: eta^2 = (b^2 + a^2 X)(b^2 X + a^2)/4, pi: Y_f -> H, pi(x, v1, v2) =
(x^4, x^2 v1 v2) (degree 8: [C(Y_f) : C(X)] = 16), pi o tau1 = j o pi with j: eta -> -eta. beta1 = -b^2/a^2,
beta2 = -a^2/b^2 (v_2(beta_k + 1) = v, v_2(beta1 - beta2) = v + 1); s := 2 eta/(ab(X - beta2)) is a coordinate,
H = P^1_s, s^2 = (X - beta1)/(X - beta2). eps(X) := (beta2 - beta1)/(X - beta2), S(c) := (1 + eps(c))^(1/2) (binomial
series; |S(c)| = 1). Then
    g_2^(1) = -2 G0 o pi,   G0(s) := log( max(2^-v, |s + S(c)|) / max(2^-v, |s - S(c)|) )   (labelling y+ -> S(c)),
so **sup over Y_f^an of |g_2^(1)| = 2(v - 1) log 2**, attained exactly on pi^-1 of the closed discs |s -+ S(c)| <= 2^-v,
and for y in Y_f(C_2) with X = x^4(y) not in {beta1, beta2}:
    |g_2^(1)(y)| = 2 min(v - 1, max(0, v_2(X - c) + v - 2 - v_2(X - beta2))) log 2.
*Proof.* (i) On D(c, 1/4): |X - beta2| = 1/2 and |eps| <= 2^-v <= 1/16, so H splits there into s = +-S(X), S analytic.
eps(c + w) - eps(c) = sum_{n>=1} (beta2 - beta1)(-1)^n (c - beta2)^-(n+1) w^n, terms of size 2^-(v+n) at |w| = 1/4, so
eps(zeta_{c,1/4}) = zeta_{eps(c), 2^-(v+1)}; S(eps0 + e) - S(eps0) = sum binom(1/2, n)(1 + eps0)^(1/2-n) e^n, with
|binom(1/2, n)| <= 4^n: n = 1 gives 2^-v at |e| = 2^-(v+1), n >= 2 at most 2^(2-2v). So the points of H^an over xi_X are
k+- := zeta_{+-S(c), 2^-v}, distinct since |2 S(c)| = 1/2 > 2^-v. (ii) Every point of Y_f^an over xi_X lies over xi
(P2-3(b)), i.e. in S; the local degrees of pi over each k+- sum to 8 and |S| = 2, so each k+- has exactly one preimage,
of local degree 8; label k+ = pi(y+). (iii) Delta G0 = delta_{k+} - delta_{k-} (S2(c): Delta log max(rho, |s - a|) =
delta_oo - delta_{zeta_{a,rho}}), so Delta(G0 o pi) = pi^*(delta_{k+} - delta_{k-}) = 8(delta_{y+} - delta_{y-}) (S2(d));
G0(-s) = -G0(s) gives G0 o pi o tau1 = -G0 o pi. So g - (m/8) G0 o pi is harmonic and tau1-odd, hence 0 (F3); m/8 = -2.
(iv) Since |2S(c)| = 1/2, at most one of |s -+ S(c)| is < 1/2, and then the other is 1/2; so |G0(s)| =
log((1/2)/max(2^-v, mu)) with mu = min |s -+ S(c)| when mu < 1/2, and G0 = 0 otherwise; the sup is (v - 1) log 2.
For the pointwise formula: s^2 - S(c)^2 = (X - c)(beta1 - beta2)/((X - beta2)(c - beta2)), so
v_2(s - S(c)) + v_2(s + S(c)) = v_2(X - c) + v - v_2(X - beta2), and when the larger exceeds 1 the smaller is exactly 1.
QED.
*Remark (why the conic).* rho0(x, v1, v2) = (ix, v1, v2) satisfies Q_tau o rho0 = eps Q_(e1,-e2) + const, so
g o rho0 = -g; g is invariant exactly under the index-2 subgroup of <tau1, tau2, rho0> fixing eta = x^2 v1 v2, and
Y_f/that subgroup = H. The proof above does not need this: it verifies g = -2 G0 o pi directly.

**Theorem P2 (proved, tier D).** For every primitive tau: sup over Y_f(C_2) of |g_2^(1)| = (2 v_2(rs) + 4) log 2 and
g_2^(i) = 0; in Theorem 108-sym's transported labels, sup|g'^(i)_2| = (2 v_2(rs) + 4) log 2, g'^(1)_2 = 0. Both are
<= log c_h + 2 log 2 < log c_h + log 2 + 341 (Hypothesis P2). Consistency with B1's measurements: X = 1 (degenerate
points; v_2(X - c) = 3/2, v_2(X - beta2) = 1): 2v - 3; X = 0 (the points y0): 2v - 4; rational X with d = v_2(X + 1)
<= 0, = 1, >= 2: 2v - 4, 2v - 3, max(0, 2(v - d) - 2). All of B1's measured p = 2 values agree (`check_b1.py`, `check_b1b.py`: of the 19 informative points in
`p2probe3_*.log`, 14 by B1's own lindep and the 5 where B1's lindep failed by a refit with the predicted log 2
coefficient and NA-3-sized odd coefficients, error <= 5e-11; also B1's p2probe4 values 7, 6, 2 at d = 1, -2, 3 on 4+i).

**Lemma P2-7 (NA-3 at p = 3; proved).** NA-3 holds at p = 3 (in particular for the f-side, where 3 | s1 s2 = -(b^2 - a^2)/4
and 3 does not divide ab). Its proof uses p >= 5 only in (iii), "Aut(E~, O) = mu_4". At p = 3 (j = 1728 = 0 mod 3) that
group has order 12, but in the case p | (ab)' (the only one that occurs at 3: 3 does not divide c_h): sigma(t, y) =
(1/t, iy/t^2), rho(t, y) = (it, y) (an automorphism of D~ with a fixed point, linear part eps = +-[i]~, eps^2 = -1), and
the exact identity sigma rho sigma^-1 = h o rho^-1 ((t, y) -> (-it, -y)) shows that alpha eps alpha^-1 = eps (linear part
of h rho^-1 is -eps^-1 = eps). The centraliser of eps in End(E~) (x) Q is Q(eps), whose units of finite order are mu_4,
and sigma^2 = h gives alpha^2 = -1, so alpha = +-eps = +-[i]~, as for p >= 5; the rest (tame Kummer covers, good models
with 4 distinct unit roots) needs only p odd and p not dividing s1' s2'. For the p | c_h case alpha^2 = 1 and a fixed
point give alpha = -1 in any characteristic. QED. Measured: section 3.

**Standard facts added to S1-S4 (NONARCH_PROOFS).** S5: over a henselian valued field, finite unramified extensions
(e = 1, separable residue extension of the same degree) correspond bijectively to finite separable residue extensions
(e.g. Engler-Prestel, Valued Fields, Sec. 5.2; section pointer, not checked). S6: for a finite morphism of curves over
C_p and a point x, the points over x correspond to the factors of H(x) (x)_{C(X)} C(Y), with those completed residue
fields; for a Galois cover the fibre is one orbit (standard; cf. ABBR Sec. 2, Berkovich's book; not checked verbatim).
PARI: `elllocalred` over a degree-8 field (its output is certified by the unit discriminant of the changed model).

## 3. Checks (computed; every point constructed here, global heights over number fields, lindep)
Method (B1's global identity, `probe_qi.py` adapted from B1's `p2probe3.py`): points of Y_f over the conic H from lines
w = 2ab + mX through (0, 2ab) with **m in Q(i)** chosen (`findm2.py`) as m = -2ab(X0 + 2)/X0, which puts X = x^4 within
2^-4 or closer of a target X0; fields K = Q(i, X^(1/4), sqrt(2a^2 X + 2b^2)) of degree 16, containing i, so Psi^f_i is
not forced to vanish. remainder := 8 Psi^f_c (PARI heights over K) - transported archimedean average (c0sym evaluator)
= sum over p | 2 s1 s2 N of the local terms; lindep against log p.
`batch1.log`, `batch2.log` (fibres 2+i, 4+i, 3+2i, 8+i, 4+3i): **on every point the log 2 coefficient for c = 1 equals
-(predicted |g_2^(1)|) exactly, and for c = i it is 0, with Psi_i != 0**:
| fibre (v) | X0 (class) | v_2(X+1), v_2(X-c) | predicted | measured log 2 coeff (c = 1) | c = i | Psi_i |
|---|---|---|---|---|---|---|
| 2+i (4) | 3+2i, 7+2i | 1, 2 | 6 = 2v-2 | -6, -6 | 0, 0 | -0.035, -0.010 |
| 2+i | 1+2i, 1-6i | 3/2, 1 | 3 | -3, -3 | 0 | -0.082, 0.044 |
| 2+i | -5+4i | 5/2, 1 | 1 | -1 | 0 | -0.029 |
| 2+i | i | 1/2, 1/2 | 4 | -4 | 0 | -0.156 |
| 2+i | -1+8i | 6, 1 | 0 | 0 | 0 | -0.036 |
| 4+i (5) | 3+2i, 7+2i | 1, 2 | 8 | -8, -8 | 0 | 0.058, 0.017 |
| 4+i | 1+2i, 1-6i | 3/2, 1 | 5 | -5, -5 | 0 | 0.135, -0.076 |
| 4+i | -5+4i | 5/2, 1 | 3 | -3 | 0 | 0.052 |
| 4+i | i | 1/2, 1/2 | 6 | -6 | 0 | 0.254 |
| 4+i | -1+8i | 3, 1 | 2 | -2 | 0 | 0.062 |
| 3+2i (4) | 3+2i, 7+2i / 1+2i, 1-6i / -5+4i / i / -1+8i | as 2+i | 6, 6 / 3, 3 / 1 / 4 / 0 | same, all exact | 0 | -0.26 to 0.08 |
| 8+i (6) | 3+2i / 1+2i | 1, 2 / 3/2, 1 | 10 / 7 | -10 / -7 | 0 | 0.048 / 0.111 |
| 4+3i (5) | 3+2i / 1+2i / -5+4i / -1+8i / 7+8i | (1,2) (3/2,1) (5/2,1) (3,1) (7/2,1) | 8 / 5 / 3 / 2 / 1 | -8 / -5 / -3 / -2 / -1 | 0 | -0.03 to -0.12 |
| 8+3i (6) | 3+2i / 1+2i | (1,2) / (3/2,1) | 10 / 7 | -10 / -7 | 0 | 0.018 / 0.041 |
| 16+i (7) | 3+2i / -1+8i | (1,2) / (3,1) | 12 / 6 | -12 / -6 | 0 | 0.027 / 0.032 |  (`big.py`, `big.log`)
31 points in all (v = 4 to 7); lindep residuals <= 2e-14. X0 = -1 + 4i and -1 + 16i failed in PARI's tower construction (error 24) on every fibre and is omitted.
**Opposite sheet** (`sheet.py`, `sheet.log`; the conic point (X, -w), i.e. eta -> -eta): 2+i, 4+i, 3+2i at X0 = 3+2i, 1+2i
give +6, +3, +8, +5, +6, +3, the predicted values with the sign flipped (tau1-oddness); Psi_i flips sign; c = i: 0.
**Off Q_2(i)** (`probe_z8.py`, `z8.log`; X in Q(zeta8), fields of degree 32, fibre 2+i, v = 4), where Lemma P2-5 predicts
non-integer multiples of log 2:
| X0 | v_2(X - c), v_2(X + 1) | predicted | measured log 2 coeff (c = 1) | c = i | Psi_i |
|---|---|---|---|---|---|
| 1 - 2 zeta8 - 2 zeta8^3 | 7/4, 1 | 11/2 | -11/2 | 0 | 0 (forced: X in Q(sqrt-2)) |
| -1 - 2 zeta8 | 5/4, 1 | 9/2 | -9/2 | 0 | -0.032 |
| 1 - 2 zeta8 - 2 zeta8^2 - 2 zeta8^3 | 1, 7/4 | 5/2 | -5/2 | 0 | -0.011 |
These test the centre c itself (v_2(X - c) = 7/4 and 5/4 are distances to an irrational point) and the depth 7/4.
B1's own points (rational X): all agree with Lemma P2-5 (`check_b1.py`, `check_b1b.py`).
p = 3 (task 2): the log 3 coefficient for c = 1 is +-2 v_3(s1 s2) (NA-3's bound, attained) at all 37 Q(i) points and 1, 2, 2
at the Q(zeta8) points (within the bound), and 0 for c = i at every point, as NA-3 (with Lemma P2-7) predicts.

## 4. Theorem 108-f (surface W), final form (tier D)
**Theorem 108-f.** Let tau = r + is be primitive (r > s > 0, gcd(r, s) = 1, r - s odd) with E_e0(Q(i)) = Z[i] G_f + E[2]
(G_f the image of (i, N) on D_f: 2v^2 = b^2 + a^2 x^4; this implies rank E_e0(Q) = 1). Then every sigma in Z[i] with
Z3(sigma) conj(Z4(sigma)) a square in Q(i) has conj(sigma)/sigma in {+-1, +-i}; in particular the f = 1 points of F_tau
(both degenerate classes included) are the 8 degenerate points.
*Inputs and what they rest on.* (1) Lemma F1 and the K = 8 exact box over Q(t) (PARI exact algebra, 1,156 cases; B1).
(2) Lemmas F2-F4 (transport to Theorem 108-sym's functions for (b, a) at rho_f = |b|/a with c = 1, i exchanged, no
additive constant, real-point formula N(beta) h(G_f) <= C0*_f; B1, AI-written) and Lemma P2-0. (3) Archimedean: c0sym's
closed-form bounds X_c(rho) for all rho in (0, 1) (ball arithmetic in AI-written code, python-flint). (4) Odd p:
NA-1..3 for (b, a) (NONARCH_PROOFS, reviewed rev010_A), p = 3 by Lemma P2-7. (5) p = 2: Theorem P2 (Lemmas P2-3..P2-5;
quoted facts S1-S6; PARI `elllocalred` over a degree-8 field, certified by a unit discriminant). (6) h(G_f) >=
(1/2) log c_h - log 2 (Lemma F5, Chan (2.1)). (7) Proposition F6: C0*_f < 72.5 h(G_f) for all rho_f in (0, 1), ball
arithmetic with margin >= 341 beyond B2 = log c_h + log 2 (B1, `cert_f.py`), which covers the p = 2 values of (5).
It is uniform in tau given the generator hypothesis; that hypothesis is not known for infinitely many tau.
*Per fibre:* the hypothesis holds on all 151 rank-1 E_e0 fibres with r <= 40 (PARI ranks [1,1], saturation, torsion;
B1), all satisfy the K = 8 inequality (allowance >= 588 vs (2 v_2(rs) + 4) log 2 <= 14 log 2); union with Theorem
108-sym's 108 rank-1 E_n fibres: **207 of 331 (99 only through E_e0)**; r <= 26: 91 of 143 (43 only through E_e0).

## 5. Proposed LEDGER wording (tier D)
"**Theorem 108-f (surface W).** For every primitive tau with E_e0(Q(i)) = Z[i]G_f + E[2] (G_f the image of (i, N) on
D_f: 2v^2 = b^2 + a^2 x^4, the quartic of Z3*conj(Z4); implies rank E_e0(Q) = 1), every sigma with Z3 conj(Z4) a square in
Q(i) is degenerate. Inputs: the K = 8 box over Q(t) (PARI exact algebra); transport to Theorem 108-sym's functions for
(s1, s2) -> (b, a) with c = 1, i exchanged and no additive constant (Lemmas F2-F4); c0sym's archimedean bounds; NA-1..3 at
odd p (p = 3 included, Lemma P2-7: the linear part of sigma commutes with [i]); **Theorem P2** (p = 2): sup over Y(C_2)
of |g_2^(1)| = (2 v_2(rs) + 4) log 2 and g_2^(i) = 0 (the genus-1 point of the f-side quartic over C_2 lies over
zeta_{c,1/4} in the X = x^4 line, c from a good model of W^2 = U^3 - 4U over a degree-8 field; two points over it with
masses -+16 resp. 0; descent to the conic eta = x^2 v1 v2, a P^1); hhat(G_f) >= (1/2) log c_h - log 2 (Chan (2.1)); ball-
arithmetic threshold (margin >= 341). Per fibre: 151 rank-1 E_e0 fibres with r <= 40, with Theorem 108-sym's 108 giving
207 of 331. Measured: 37 informative points over degree-16 fields with X = x^4 in Q(i) (Psi_i != 0) and 3 over degree-32
fields with X in Q(zeta8) (coefficients 11/2, 9/2, 5/2), every log 2 and log 3 coefficient as predicted, including (2v - 2) log 2 above B1's conjectured (2v - 3) log 2. | D (AI-written proofs
resting on quoted theorems: S1-S4 as for NA-1..3, plus S5 (unramified extensions of henselian fields), S6 (fibres of
finite morphisms of Berkovich curves); PARI exact algebra, ranks and a good-reduction model; ball arithmetic in
AI-written code) | `next/b1/`, `next/p2proof/` | not reviewed |"

## 6. What this leaves open (for the conductor)
- P2 is closed at tier D. Worth a hostile review: Lemma P2-3 (one could re-derive xi independently, e.g. by an explicit
  Artin-Schreier reduction of y^2 = 1 + x^4 at zeta_{x0, 2^-1/2}, or by `elllocalred` over a second field such as Q(E0[4])),
  the use of S5/S6 in Lemma P2-4(b), and the citation status of S5/S6 (section pointers only, not checked).
- Theorem 108-f still needs the per-fibre generator hypothesis E_e0(Q(i)) = Z[i]G_f + E[2]; at r <= 40, 124 of 331 fibres
  are closed by neither CM curve (both ranks >= 2 or undecided). The non-degenerate classes and the corner law are
  untouched here.

## 7. Files (`<workspace>/next/p2proof/`)
| file | what |
|---|---|
| `goodmodel.py`, `goodmodel.log` | good model of W^2 = U^3 - 4U over the degree-8 field; certificate; centre c of xi_X |
| `center.py`, `center8.py` | 2-adic distance from c to Q_2(i), Z[zeta8] classes |
| `probe_qi.py`, `findm2.py`, `batch.py`, `batch1.log`, `batch2.log`, `summ.py` | informative points with X in Q(i); predictions; summaries |
| `sheet.py`, `sheet.log` | the other sheet (X, -w): sign test |
| `probe_z8.py`, `z8.log` | points with X in Q(zeta8) (degree 32): non-integer log 2 coefficients |
| `big.py`, `big.log` | fibre 16+i (v = 7) |
| `check_b1.py`, `check_b1b.py` | B1's rational-X values against Lemma P2-5 |

## Log
- 06:02 start. Read b1_108f.md, NONARCH_PROOFS.md.
- 06:19 Structure found: g_2 descends to the conic H (eta = x^2 v1 v2), a P^1 over C_2; Delta G = M(delta_{h+} - delta_{h-}),
  |M| = 2 (c = 1), M = 0 (c = i). Genus-1 point located with PARI: its image in the X-line is zeta_{c, 1/4},
  v_2(c - 1) = 3/2, v_2(c + 1) = 1; 3 + 2i lies in that disc.
- 06:31 (after a server restart) `batch1.log`: 22 informative points on 2+i, 4+i, 3+2i, 8+i, all exactly as predicted,
  including (2v - 2) log 2 at X = 3 + 2i mod 4; c = i: 0 with Psi_i != 0; p = 3 as NA-3.
- 06:33 Proof fixed: P2-3 (good model), P2-4 (two points, masses via the involution A), P2-5 (explicit pull-back from
  the conic; no quotient or push-forward needed).
- 06:40 Report body written (verdict, lemmas, checks, Theorem 108-f, LEDGER wording). batch2 (4+3i, 8+3i) running.
- 06:43 batch2 done (7 more points, 4+3i and 8+3i, incl. v_2(X+1) = 7/2): all as predicted. B1's own 19 rational-X
  points re-checked against Lemma P2-5 (`check_b1.py`, `check_b1b.py`): all agree. `sheet.py` (opposite sheet) running.
- 06:44 `sheet.py`, `sheet.log`: the opposite sheet (X, -w) on 2+i, 4+i, 3+2i at X0 = 3+2i, 1+2i gives +6, +3, +8, +5, +6, +3
  (log 2, c = 1), the sign flip predicted by tau1-oddness (Psi_i flips too); c = i still 0. `probe_z8.py` (X in Q(zeta8),
  degree 32; predicted non-integer coefficients 11/2, 9/2, 5/2 on 2+i) launched.
- 06:49 `z8.log`, 2+i, X0 = 1 - 2 zeta8 - 2 zeta8^3 (v_2(X - c) = 7/4, v_2(X + 1) = 1; field of degree 32): c = 1 log 2
  coefficient **-11/2** = -(2v - 5/2), exactly Lemma P2-5's value, a non-integer multiple of log 2 (B1: "every p = 2 value is
  an integer multiple of log 2" holds only for X in Q_2(i)); c = i: 0 (Psi_i = 0 here, forced: X lies in Q(sqrt-2)).
- 06:54 `z8.log`: the other two Q(zeta8) points give -9/2 and -5/2 (predicted 9/2, 5/2), Psi_i != 0, c = i 0.
- 06:57 `big.log`: 16+i (v = 7): -12 = -(2v - 2) and -6 (d = 3), c = i 0. 40 new points, all as predicted. Final.
