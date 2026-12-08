> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push3_cm1.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 a8db66c515aaa5e0…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. review_r3c's MUSTs 1–3 (C0* an estimate here; uniformity needs a parametric archimedean bound; the non-archimedean sups a sketch here) apply to this report as written; the later work in `../certify/` and `../harden/` (Propositions NA-1..3, reviewed by rev010_A) replaces the estimates for the 108 fibres and the ρ-interval.

# push3_cm1: degenerate class by CM Demjanenko-Manin over Q(i), with the triangle point

Written with Claude (an AI model). Tier D: nothing here has been read by a person. "Proved" below means: a proof
or an exact (polynomial-identity) computation is written out here, unrefereed; "computed" means PARI output.

## VERDICT (final, 05:18 UTC; earlier verdict text is kept below under "Superseded")
**H1 holds on every fibre tested (108 rank-1 fibres, r <= 40); that is a computation, not a proof. H2 is reduced,
uniformly in tau, to ONE explicit constant C0*(tau) (Theorem R3c, proved modulo standard height theory). A
uniform theorem now needs only an explicit upper bound for C0*. That bound is NOT done, and generic height constants
alone do not give it.**
1. *Structure (proved; identities over Q(i)(t), t = r/s).* D ~ S: y^2 = x^3 + 4n^2 x over Q(i), and S ~ E_n by
   lam = 1+i. G := image of the degenerate point sigma in (1+i)Q. Then P_tri = -2G, so G is the half triangle point,
   and conj(G) = iG. The 8 degenerate points are {0, 1, i, 1+i}G + {O, (0,0)}. kappa := (1+i)G + T is the sum of
   any fibre of x = V/U.
2. *Theorem R3c (proved modulo standard height theory, uniform in tau, any rank).* For c in {1, i} the function
   Psi_c(y) = <R1 - kappa/2, c(R2 - kappa/2)> is bounded on Y(Qbar) = {(R1, R2): x(R1) x(R2) = 1}: |Psi_c| <= C0(c).
   The reason: sum_tau chi(tau) F_c(tau y) = 8 Psi_c (exact identity), and the corresponding divisor class
   2 pi_H^* pi_H*(B_c) is torsion. I checked this by an exact computation over Q(i)(t): pi_H*(B_c) maps to O in
   E_a, E_b, E_c, and Jac(H) ~ E_a x E_b x E_c. A helper agent reached the same conclusion independently with a
   formal argument (`next/push3/shared/heights.md`, C1). At a real point, alpha G + T, Psi_1 = Im(beta^2) h(G)
   and Psi_i = -Re(beta^2) h(G), with beta = alpha - (1+i)/2. Hence
       **every real point (= every sigma with class e0) has N(alpha - (1+i)/2) <= C0*(tau)/h(G),
         C0* = sqrt(C0(1)^2 + C0(i)^2).**
   The degenerate points are the 4 Gaussian integers nearest to (1+i)/2 (N(beta) = 1/2, so C0* >= h(G)/2).
3. *Uniform small box (proved by exact factorisation over Q(t)):* for |a|, |b| <= 8 and T in E[2], alpha G + T is
   real for some tau only if it is degenerate (1156 cases). Combined with item 2: **on every rank-1 fibre where G
   generates E_n(Q(i)) mod torsion, H1 follows as soon as C0*(tau) <= 56 h(G).** The disc N(beta) <= 56.25 lies
   inside |a|, |b| <= 8. Also h(G) >= log(r^2 + s^2) - (1/2) log 2 (helper, C3, from Chan (2.3) applied to P_tri;
   it is sharper than BST's (1/4) log D - (1/2) log 2, which I checked separately). So a sufficient uniform
   condition is C0*(tau) <= 56 log(r^2 + s^2) - 20.
4. *How far generic constants go.* 4|Psi_c| <= 2(log D + 4.6) + eta_c, where eta_c = sup over Y(Qbar) of
   |h(x(P+)) - h(x(P-))| (x-coordinates on the model E_D), and P+- = (R1 - kappa/2) +- c(R2 - kappa/2). The first term is at most
   ~2.9 log(r^2+s^2) + 3.3, far inside the threshold. So the uniform theorem reduces to an explicit bound
   eta <= ~150 log(r^2 + s^2). eta is finite by item 2, but I have no explicit bound for it. It needs the local
   analysis: Neron local heights at the bad places and infinity against a function F_c with div F_c = N times the
   torsion class.
4b. *Per-fibre proofs need ANY explicit C0.* The Mordell-Weil sieve already excludes every non-degenerate real point
   with N(alpha) < 2.68e10 on each of the 108 fibres. So on those fibres H1 follows from ANY explicit bound
   C0*(tau) < ~2.6e10 h(G), astronomically weaker than the uniform target 56 h(G). One explicit, however crude,
   bound for eta (or C0) turns all 108 fibres into theorems.
5. *Computed evidence.* (a) H1 on all 108 rank-1 fibres, r <= 40: real points in |a|, |b| <= 200 (r <= 22) or
   <= 100 = exactly the 8 degenerate ones. An independent exact check (no sieve) on 2+i (|a|,|b| <= 40) and 22+19i
   (<= 30) agrees. (b) The Mordell-Weil sieve leaves no real point with N(alpha) < 2.68e10 on any of the 108.
   (c) E_n(Q(i)) = Z[i]G + E[2] and P_tri index 2 on all 108. (d) Y_K(Q(i)) in |a|, |b| <= 12 on 6 fibres =
   the 16 degenerate pairs. (e) Psi at all 16 Q(i)-points of Y is (+-h(G)/2, 0). Every other test point I could
   reach is forced to Psi = 0 by Galois, so none of them is informative about C0.
6. *What is proved, exactly:* items 1, 3 (exact algebra over Q(i)(t)), and the reduction in item 2 (standard
   height theory plus the exact torsion computation). *What rests on estimates or is open:* the value of C0*
   (the whole remaining gap), and the BST/Chan lower bound, which I took from Chan's quotation.
   No real point beyond the degenerate ones is proved impossible on any fibre yet.

### Superseded verdict text (kept for the record)
**UPDATE 05:15 UTC (supersedes the H2 sentence below): R3c reduces H2 to ONE explicit constant. For every tau,
every real point satisfies N(alpha - (1+i)/2) <= C0*(tau)/h(G). The 8 degenerate points are the 4 Gaussian
integers closest to (1+i)/2 (N = 1/2); the next ring has N = 5/2. So C0*(tau) < 2.5 h(G) would PROVE H1 on that
fibre, and C0* = O(log n) with a small constant would give the uniform theorem. C0* is finite (a proved reduction:
standard height theory plus an exact identity over Q(i)(t)), but it is NOT computed yet.**
**H1: holds on every fibre tested (108 rank-1 fibres, r <= 40), as a computation, not a proof. H2: OPEN. The
general explicit CM Manin-Demjanenko theorem (Veneziano-Viada) gives only a huge box (about 1e8..1e9 in N(alpha),
my estimate). A sharper DM argument for this particular Y (R3b: the cross pairing is quadratic in alpha at real
points but linear plus O(1) on the curve) predicts a SMALL uniform box, pending three explicit constants. No uniform
theorem and no per-fibre proof: without an explicit upper bound, the search, the Mordell-Weil sieve and the symbolic
check do not add up to a proof.**
1. *Structure (proved, uniform in tau, by an identity over Q(i)(t), t = r/s).* With base point (U:V) = (1:1), D is
   isomorphic over Q(i) to S: y^2 = x^3 + 4 ab^2 m^2 x, isomorphic to E_n by (x, y) -> ((1+i)^2 x, (1+i)^3 y). Let
   G = the image of the degenerate point sigma in (1+i)Q (V/U = i). Then **P_tri = -2G identically**, so G is the
   half triangle point (up to sign and E[2]), and P_tri is never a generator (it lies in 2E_n(Q): x and x -+ n are
   squares). The 8 degenerate points are exactly {0, 1, i, 1+i} G + {O, (0,0)}: a set of representatives of
   Z[i]/2 (each twice).
2. *Computed: G generates.* On all 108 rank-1 fibres with r <= 40 (`step1_r40.json`): E_n(Q(i)) = Z[i] G + E[2].
   Q_tri is saturated in E_n(Q) (`ellsaturation` to 200, h(P_tri)/h(G) = 4, so the index of P_tri is 2 on all 108),
   G + T is not (1+i)-divisible for any T, and the torsion over Q(i) is Z/2 x Z/2. The degenerate images follow the
   {0, 1, i, 1+i}-pattern (4 sign variants) on all 108.
3. *H1, computed on all 108 rank-1 fibres with r <= 40* (rank-1 means `ellrank` gave rank exactly 1): among
   alpha G + T with |a|, |b| <= 200 (r <= 22) or <= 100 (23 <= r <= 40), T in E[2], the points with V/U of norm 1
   are exactly the 8 degenerate ones. A Mordell-Weil sieve (split primes p < 2000 with 13-smooth group exponent,
   both embeddings of Q(i)) shows on every one of the 108 fibres that **any further real point has N(alpha) >=
   2.68e10** (min over fibres; per-fibre values in `next/push3/cm1/table_rank1.md`, up to 2.7e16). So no point of
   F_tau with e = e0 and canonical height < 2.68e10 h(G) exists on these fibres. Nothing was found to lift to C3,
   C4, Wt, so the kill test was not triggered.
4. *Uniform small box (proved by exact polynomial factorisation over Q(t), all primitive tau of any rank):* for
   alpha = a + bi with |a|, |b| <= 6 and T in E[2], alpha G + T is real for some tau = r + is (r > s > 0) only if it
   is one of the 8 degenerate points, which are real identically; this covers every alpha with N(alpha) <= 36. (676 cases. For each non-degenerate one, the
   numerator of N(x) - 1 in Q[t] (degree 4..340) is nonzero and has no rational root t > 1.)
5. *H2 (updated 04:45, see R3b): open, and plausible in the STRONG form.* A sharper DM argument than VV's general
   theorem, specific to this Y, reduces H2 to three explicit constants: at a real point the cross pairing
   <psi_1, [c] psi_2> equals Im(alpha^2) h(G) or -Re(alpha^2) h(G), so its size is about N(alpha) h(G), quadratic
   in alpha. Geometrically it is <j(y), B_c> + O(1), with B_c in Pic^0(Y) of degree 0 (the maps are orthogonal),
   and its Res-part is LINEAR in alpha. So N(alpha) <= c1 + c2 (h(B_c^H) + C0)/h(G): a box of absolute size if
   C0 and the H-part height h(B_c^H) are O(log n). I computed none of c1, c2, C0, h(B_c^H). The VV route below
   gives only a huge box.
   *VV route (superseded estimate).* The two maps psi_1, psi_2: Y -> E (Y = {(P1, P2) in D x D : x(P1) x(P2) = 1}, genus 5, transverse in E^2)
   are orthogonal: the correspondence pr2_* pr1^* is 0 on Jac(D), because the fibres of x are linearly equivalent.
   So deg([b1]psi_1 + [b2]psi_2) = 2N(b1) + 2N(b2), the best case for DM. At a real point the arithmetic form is
   degenerate: (psi_1, psi_2) = (alpha G + T, i conj(alpha) G + T'), so the point has rank 1 over End = Z[i] in
   E^2. The explicit CM Manin-Demjanenko theorem of Veneziano-Viada (2021, below) then gives
   h(psi_1) + h(psi_2) <= 6145*12*h2(Y) + 6144*144*(4C(E) + 9 log 2) + 3C(E) + 1, with deg Y = 12,
   C(E_D) = 7 log D + 13.75 and D = core n. Bremner-Silverman-Tzanakis give h(G) >= (1/4) log D - (1/2) log 2. So
   N(alpha) <= O(log n)/O(log D): bounded uniformly where log n << log core n, PROVIDED h2(Y) = O(log n), which I did
   not compute. The box is about 1e8 to 1e9 in N(alpha). That figure is my estimate (normalisations not matched), far
   beyond any symbolic check (here the whole disc N(alpha) <= 36). Per fibre it is roughly 100 times below the sieve bound 2.68e10,
   so "VV bound + MW sieve" is a credible route to per-fibre proofs on all 108 fibres once h2(Y) and the height
   normalisations are fixed. **Not done.**
6. *What is proved, exactly:* items 1 and 4 (uniform, exact algebra, modulo PARI's correctness), and the elementary
   facts in R1. Items 2 and 3 are computations. H1 is NOT proved on any fibre: the sieve excludes only N(alpha) <
   2.68e10, and no upper bound is proved.

## Log
- 04:08 UTC start (HARD_STOP 06:10 UTC).
- 04:21 UTC **Step 1 done (37 of 37 rank-1 fibres, r <= 22).** Files: `next/push3/cm1/step1.py` (model, maps),
  `step1_run.py`, `step1_r22.json`, `wash_check.py` (symbolic check of the quartic -> Weierstrass map: residue 0).
  * Model. D: e0 y^2 = s1^2 U^4 - s2^2 V^4, e0 = core|ab|, |ab| = e0 k^2, eps = sign(ab). With x = V/U, u = x - 1,
    v = e0 y (U = 1): v^2 = A u^4 + B u^3 + C u^2 + D u + q^2 with A = -e0 s2^2, B = D = 4A, C = 6A, q^2 = e0 ab, so
    q = e0 k (ab > 0) or q = i e0 k (ab < 0). Base point (u, v) = (0, q), i.e. (U:V) = (1:1) (sigma real).
    Washington's map (Thm 2.17 of his book; re-derived and checked symbolically): X = (2q(v+q) + D u)/u^2,
    Y = (4q^2(v+q) + 2q(D u + C u^2) - D^2 u^2/(2q))/u^3 onto E_W: a1 = D/q, a2 = C - D^2/(4q^2), a3 = 2qB,
    a4 = -4q^2 A, a6 = a2 a4; inverse u = (2q(X + C) - D^2/(2q))/Y (when that is 0/0, i.e. X = -a2, Y = 0:
    u = (XD/(2q^2) + B)/(X^2/(4q^2) - A)). The point (0, -q) goes to (-a2, a1 a2 - a3). Completing the square gives
    S: y^2 = x^3 + 4 e0^2 m^2 x (m = s1 s2), and E_n -> S over Q(i) is (x, y) -> (lam^2 x, lam^3 y) with
    lam^4 = -4/k^4, lam = (1+i)/k up to a unit. [i] on S is (x, y) -> (-x, i y).
  * P_tri = 2 Q_tri + T on all 37 (index 2, never 1). This is forced for every tau: x(P_tri) = c^2/4 and
    x -+ n = (a -+ b)^2/4 are all squares (c = hypotenuse, a, b legs), the 2-descent criterion for P_tri in 2E_n(Q).
    So the generator candidate is the HALF triangle point Q_tri; on all 37, Q_tri generates E_n(Q) mod torsion
    (`ellsaturation` to 200 plus the height ratio h(P_tri)/h(G) = 4). [review_r3c finding 4 (SHOULD), applied by INT010; it
    replaces the justification in this parenthesis:] "E_n(Q) = Z Q' + E[2] (Q' = half triangle point): p-saturation for p <= 200 by `ellsaturation`;
    for every p >= 3 by Chan (2.9) = BST: an index k has k^2 <= hhat(Q')/((1/4) log D - (1/2) log 2) <= 4.01 on the 108
    fibres. Over Q(i): p-saturation in E_n(Q) implies pi-saturation in E_n(Q(i)) for every odd Gaussian prime pi | p
    (if Q' in pi L then Q' in pi L cap conj(pi) L = pL, and 2Q' in pE_n(Q)); pi = 1 + i by `ellisdivisible` (equivalently:
    x(G+T) is not a square in Q(i) for all T in E[2], the 2-isogeny criterion; checked on 11 fibres in review_r3c)."
  * E_n(Q(i)) = Z[i] G + E[2] on all 37 (G = generator of E_n(Q); torsion of S over Q(i) is Z/2 x Z/2; G + T is
    not (1+i)-divisible for any T, checked by `ellisdivisible`; by the conjugation argument the index of Z[i]G in
    E(Q(i))/tors is 1 or 2, so 1).
  * The 8 degenerate points of D ((U:V) = (1:+-1), (1:+-i), two y each) map to alpha G + T with alpha in
    {0, 1, i', 1 + i'} (i' = +-i, signs depend on the choice of G and lam), each alpha twice with two different T:
    a full set of representatives of Z[i]/2Z[i]. In particular G itself (= Q_tri up to sign and torsion) is the
    image of a degenerate point with sigma in (1+i)Q. Same pattern on all 37 (4 sign variants).
- 04:27 UTC **Step 2 (search) results.** `step2_sieve.py` (sieve by split primes p = 1 mod 4 at both embeddings
  i -> rho, -rho, then exact check in PARI of every survivor). Output `step2_K200_r2_22.log` / `.json`,
  `step2_K100_r23_40.log`.
  * r <= 22, all 37 rank-1 fibres, |a|, |b| <= 200 (161,604 alpha x 4 torsion translates each): exactly 8 real
    points (V/U of norm 1) on every fibre, and they are the 8 degenerate points. H1 holds in this box. One extra
    sieve survivor per fibre (alpha = +-1 +- i with one T): the point where the inverse map is 0/0 (X = -a2, Y = 0);
    its exact x is rational and not +-1 (tau = 2+i: x = 877/177), so it is not real.
  * 23 <= r <= 40 (rank-1 fibres, |a|, |b| <= 100): partial at 04:27, 71 fibres done, all exactly the 8 degenerate.
  * So no actual W-point with e = e0 was found (nothing to lift to C3, C4, Wt).
- 04:31 UTC **Step 4 (Mordell-Weil sieve), 108 fibres** (`step4_mwsieve.py`; logs `step4_mwsieve_r2_22.log`,
  `step4_mwsieve_r23_40.log`). Method: for split p = 1 mod 4 (good, p < 2000, exponent of S(F_p) 13-smooth), tabulate
  x(V/U) on S(F_p) at both embeddings i -> rho, -rho (the norm condition is x(rho-reduction) * x(-rho-reduction) = 1
  in P^1(F_p)), get discrete logs of G, [i]G, T, keep the residues (a, b, T) mod M = lcm of the exponents that pass
  every prime (survivor lists are lifted only when the growth fits a budget). Two bugs were found and fixed on the
  way. (i) PARI's `ellgroup` generators are not always a basis of orders (d1, d2): checked now, with an own basis as
  fallback. (ii) The 0/0 case of the inverse map: decided only when a1 a2 - a3 is nonzero mod p, otherwise left
  undetermined (counts as a pass). Positive control: all 8 degenerate points survive every prime on all 108 fibres.
  Result: survivors = the 8 known plus classes whose smallest representative has N(alpha) >= 2.68e10 (fibre 31+10i;
  most fibres 1e12..1e16).
- 04:33 UTC **Step 3 (symbolic), uniform small box**: `step3_symbolic.py` (r = t, s = 1, model ab*y^2 = s1^2 U^4 - s2^2
  V^4, which is isomorphic over Q(i) to D with the same x = V/U; then q = ab and every map is over Q(t)). K = 1, 4, 6
  (`step3_symbolic_K*.json`). The 8 identically real (a, b, T) = (0,0,O), (0,0,(0,0)), (0,1,*), (1,0,*), (1,1,*);
  all other 668 have F != 0 and no rational root t > 1. `step1_symbolic_ptri.py`: P_tri = -2G identically
  (A_S / (-n^2) = -4 = (1+i)^4).

## R1. Explicit map, degenerate points, triangle point (uniform statements)
- D: e0 y^2 = s1^2 U^4 - s2^2 V^4. Over Q(i) the twist by e0 can be replaced by the twist by ab (they differ by the
  square k^2, up to sign, and -1 is a square in Q(i)): ab y^2 = s1^2 U^4 - s2^2 V^4, same x = V/U. With u = x - 1,
  v = ab y: v^2 = A u^4 + 4A u^3 + 6A u^2 + 4A u + q^2, A = -ab s2^2, q = ab. Washington's map (R0 in the log, checked
  symbolically) sends (u, v) = (0, q), i.e. sigma real with the + sign, to O, and gives E_W over Q(t). Completing
  the square gives S: y^2 = x^3 + 4 n^2 x (n = s1 s2 ab). Over Q(i), E_n -> S: (x, y) -> (2i x, (2i - 2) y)
  (lam = 1 + i). [i](x, y) = (-x, i y). Torsion of S over Q(i): E[2] = {O, (0,0), (+-2i ab m, 0)}.
  The per-fibre code (`step1.py`) uses e0 and q = e0 k or i e0 k. It gives the same x-coordinates.
- Degenerate points (uniform): x = 1 (+) -> O; x = 1 (-) and x = -1 (+) -> (1+i)G + {O or (0,0)}; x = -1 (-) ->
  (0,0); x = i (+) -> G; x = -i (+) -> iG; x = i (-), x = -i (-) -> the same plus (0,0). So the degenerate set
  is {0, 1, i, 1+i} G + {O, (0,0)}.
- P_tri = -2G (identity in Q(i)(t)). Elementary reason that P_tri is in 2E_n(Q): x(P_tri) = c^2/4 and
  x -+ n = (a -+ b)^2/4 (legs a, b, hypotenuse c), all squares. So the "triangle point" of the brief is twice
  the natural generator, and that generator is a degenerate point of D.
- Conjugation: with the rational base point, conj(G) = iG (the degenerate points x = i and x = -i are conjugate),
  so conj(alpha G + T) = i conj(alpha) G + T'. A real point gives the pair (alpha G + T, i conj(alpha) G + T') on
  Y in E^2, a point of End-rank 1.

## R2. Table (108 rank-1 fibres, r <= 40)
Full table: `next/push3/cm1/table_rank1.md` (tau, P_tri index, search box, real points found, all degenerate,
sieve modulus, min N(alpha) left open). Summary: 108 of 108 have exactly 8 real points in the box, all degenerate;
P_tri index 2 and E_n(Q(i)) = Z[i]G + E[2] on all 108 (`step1_r40.json`); the sieve leaves no class with N(alpha) < 2.68e10.

## R3. Demjanenko-Manin: what is explicit and what is not
- Y_K = {(P1, P2) in D x D : x(P1) x(P2) = 1} = D x_{P^1} D'' (D'' the curve with s1, s2 exchanged). It is
  irreducible (the branch loci x^4 = s1^2/s2^2 and x^4 = s2^2/s1^2 are disjoint since ab != 0) and has genus 5
  (= 1 + 1 + 3; the third quotient is the genus-3 curve w^2 = (s1^2 - s2^2 x^4)(s1^2 x^4 - s2^2), whose Q-form is
  y^2 = C1 C2 in (p:q), a double cover of E12). Real points of D(Q(i)) = Y(Q) via P -> (P, conj P).
  Jac(Y) ~ Res_{Q(i)/Q} E_n x Jac(H), with H the genus-3 curve.
- In E^2 (Segre in P^8 via Weierstrass models) Y has class 2F1 + 2F2. Y.Y = 8 confirms genus 5, and deg Y =
  (H1 + H2).(2F1 + 2F2) = 12. The NS form of [b1]psi_1 + [b2]psi_2 is 2N(b1) + 2N(b2) (cross term 0, see verdict 5).
  The arithmetic form at a real point is |b1 alpha + b2 i conj(alpha)|^2 h(G). It vanishes on (b1, b2) =
  (i conj(alpha), -alpha), so it is degenerate.
- DM inequality (classical form): for each fixed (b1, b2), |h([b1]psi_1(y) + [b2]psi_2(y)) - deg * h_Y(y)| <=
  c1 sqrt(h_Y(y)) + c2. Using three pairs (1,0), (0,1), (1,1) and det(arith form) = 0 < det(NS form) gives
  h_Y(y) <= O(c1^2 + c2), hence N(alpha) <= O((c1^2 + c2)/h(G)). The sqrt term comes from the degree-0 class
  pr1^*(2P0) - (fibre), which is non-torsion (it involves iota(P0') = (1+i)G + T). So c1^2 ~ h(G) and the
  c1-part of the box is O(1). c2 is O(log n) for explicit maps, and h(G) >= (1/4) log D - (1/2) log 2 (BST 2000).
  **So the box is bounded when log n / log core(n) is bounded.** That is the shape of H2. I did not make c2
  explicit; this is the open step.
- Explicit version from the literature: Veneziano-Viada, Theorem 1.2 (CM case), N = 2: c(2) = 384 (from their
  formula, my evaluation), D1 = 384*16 + 1 = 6145, D2 = 6144 (4C(E) + 9 log 2), D3 = 3C(E) + 1, |D_K| = 4, f = 1.
  Applies because Y is transverse (genus 5 is not in a translate of an elliptic curve) and E(Q(i)) has Z-rank 2 <
  2N = 4 (their Cor. 1.4). Missing: h2(Y) (a Philippon height of a curve in P^8; expected O(log n), not computed);
  matching their normalisation of h (they normalise it as 1/3 of the usual one) with PARI's. Indicative box:
  1e8..1e9 in N(alpha).
- Consequence for the brief's plan: the "fixed finite box, then polynomial identities in (r, s)" step works only
  up to N(alpha) <= 36 (verdict 4: the square |a|, |b| <= 6 contains the whole disc N <= 36). It cannot reach a box of size 1e8, so **H2 via VV's general constants is dead.**
  R3b gives a sharper route that may give a small box.

## R3b. A sharper DM argument for this Y (04:45 UTC; an argument sketch, not checked by anyone)
Notation: Y = {(R1, R2) in E x E : x(R1) x(R2) = 1}, x = (V/U) o iota^{-1}, a degree-2 function on E with x(O) = 1.
kappa := sum in E of any fibre of x. All fibres are linearly equivalent, so kappa is constant: from the fibre over
x = 1, kappa = O + ((1+i)G + T) (by R1), which is NOT torsion. y0 = (O, O) is in Y. psi_j = pr_j, and
phi_c = psi_1 + [c] psi_2 (c in {1, i}).
1. (exact) h(phi_c(y)) - h(psi_1(y)) - N(c) h(psi_2(y)) = 2 <psi_1(y), [c] psi_2(y)>.
2. (exact, real points) y = (alpha G + T, i conj(alpha) G + T'), since conj G = iG (checked over Q(i)(t),
   `check_conjG.py`). Then <R1, cR2> = Re(-i conj(c) alpha^2) h(G), which is 2ab h(G) for c = 1 and
   (b^2 - a^2) h(G) for c = i. So max_c |<R1, cR2>| >= N(alpha) h(G)/sqrt 2.
3. (geometry) B_c := phi_c^*(O) - psi_1^*(O) - psi_2^*([c]^*O) has degree 0 (orthogonality). So
   <psi_1(y), [c] psi_2(y)> = (1/2) <j(y), B_c>_{Jac Y} + O_c(1), uniformly on Y(Qbar) (Weil height machine plus
   Neron-Tate on Pic^0). Push-forwards, computed with [Y] = pr1^*Pi + pr2^*Pi (Pi = polar divisor of x):
   pr1_*(B_c) = -c kappa and pr2_*(B_c) = -conj(c) kappa (mod torsion). So B_c is not torsion, and its component
   in psi_1^* Pic^0 + psi_2^* Pic^0 is (b1, b2) = (-c kappa/2, -conj(c) kappa/2). Pairing with a real point gives
   <R1, b1> + <R2, b2> = O(|alpha| h(G)): LINEAR in alpha. The rest is the component B_c^H in the Jac(H) part
   (H the genus-3 quotient), bounded by Cauchy-Schwarz: |<j(y)_H, B_c^H>| <= sqrt(k N(alpha) h(G) h(B_c^H)).
4. Together: N(alpha)/sqrt 2 <= k1 |alpha| + sqrt(k N(alpha) h(B_c^H)/h(G)) + C0/h(G), so
   N(alpha) <= c1 + c2 (h(B_c^H) + C0)/h(G). With h(G) >= (1/4) log D - (1/2) log 2 (BST), the box is uniform
   if C0 and h(B_c^H) are O(log n). If those constants are moderate, the box is small enough for the symbolic
   check (verdict 4: the disc N(alpha) <= 36 done; |a|, |b| <= 8, i.e. N <= 64, running).
5. Open in this sketch: (i) whether B_c^H is torsion. I showed that the H-component of B_c equals
   2(phi_c^*(O) - phi_{-c}^*(O)) modulo the Res part (using the deck involutions (R1,R2) -> (R1, kappa - R2) etc.),
   but did not decide whether that is torsion in Jac(H). (ii) The explicit O(1) constant C0 (local Neron functions
   at the bad places and at infinity, for the two explicit maps phi_1, phi_i). (iii) The normalisation constants
   k, k1. Each is a finite computation per fibre and plausibly uniform in (r, s).

## R3c. The sharp DM reduction (05:15 UTC). Uniform in tau; H2 is reduced to ONE explicit constant
Notation as in R3b; kappa = kappa0 = image of the degenerate point (U:V) = (1:1), y < 0, so kappa = (1+i)G + T.
For c in {1, i} and y = (R1, R2) in Y(Qbar) put
    Psi_c(y) := < R1 - kappa/2 , c (R2 - kappa/2) >     (canonical height pairing on E, extended to E tensor Q).
**Theorem R3c (proof below; it uses standard height theory and exact computations, and nobody has checked it).**
(a) For each tau and c, Psi_c is bounded on Y(Qbar): |Psi_c(y)| <= C0(c; tau) < infinity.
(b) If sigma in Q(i)^* gives a real point P = (sigma : conj sigma : gamma) of D (i.e. Z1 Z2 in e0 Q(i)^{*2}) and
    iota(P) = alpha G + T with alpha in Q(i) (always possible on a rank-1 fibre), then with beta := alpha - (1+i)/2:
        Psi_1 = Im(beta^2) h(G),   Psi_i = -Re(beta^2) h(G),   hence   N(beta) <= C0*(tau)/h(G),
    where C0* := sqrt(C0(1)^2 + C0(i)^2).
(c) The 8 degenerate points are exactly the alpha in Z[i] with N(alpha - (1+i)/2) = 1/2, the minimum. The next
    values of N(alpha - (1+i)/2) over Z[i] are 5/2, 9/2, ... So: **on a rank-1 fibre with E_n(Q(i)) = Z[i]G + E[2],
    if C0*(tau) < (5/2) h(G), then F_tau has no non-degenerate point of class e0.** (The remaining (alpha, T) with
    alpha in {0, 1, i, 1+i} are 16 explicit points, and step 2 shows that exactly 8 are real.) Since the
    degenerate points attain N(beta) = 1/2, necessarily C0* >= h(G)/2.
(d) With h(G) >= (1/4) log D - (1/2) log 2 (BST, checked), a sufficient uniform condition is
    C0*(tau) < (5/8) log D - (5/4) log 2.
[review_r3c finding 5 (SHOULD), applied by INT010, for the bound C0(1) = h(G)/2 of heights.md:] "C0(1) <= h(G)/2 + max(0, -delta)/4, delta = 4h(G) - 2 log c_h in [-2 log 2, (2/3) log 2]; delta > 0 on all 737 tau with r <= 60."

*Proof of (a).* F_c(y) := 2<R1, cR2> = h(R1 + cR2) - h(R1) - h(R2) (c a unit). A direct expansion over the deck
group {1, tau1, tau2, tau3} of Y -> P^1 (tau1: R2 -> kappa - R2, tau2: R1 -> kappa - R1, tau3 both), with the
character chi = (+1, -1, -1, +1), gives the exact identity
    sum_tau chi(tau) F_c(tau y) = 8 Psi_c(y).
For any morphism f: Y -> E, h(f(y)) is a Weil height for f^*(2O) up to O(1). So the left side is a Weil height for
the divisor 2 sum_tau chi(tau) tau^* B_c, up to O(1). Here B_c = phi_c^*(O) - psi_1^*(O) - psi_2^*(O) (degree 0,
since the two maps are orthogonal). That divisor class is chi-isotypic, so it equals 4 pi_H^*(pi_H*(B_c)) up to
torsion (pi_H: Y -> H = Y/tau3; tau1 induces the hyperelliptic involution of H, which is -1 on Jac(H)). Jac(H) is
isogenous to E_a x E_b x E_c by the push-forwards q_a*, q_b*, q_c* (Klein-group quotients; checked by
characteristic polynomials). **The images of pi_H*(B_c) in E_a, E_b and E_c are O identically in t = r/s**
(`hside_symbolic.py`: an exact computation over Q(i)(t), c = 1 and c = i; also exact on 8 numerical fibres,
`hside_B.py`). So pi_H*(B_c) is torsion, the divisor class is torsion, and a torsion class has bounded height.
Hence 8 Psi_c = O(1). QED (a).
[review_r3c finding 6 (SHOULD), applied by INT010: a simpler proof of (a), which replaces the one above:] "By D1, 8 Psi_c(y) = sum_tau chi(tau) hhat(Q_tau(y)), a Weil height for 2 Z_c up to O(1); 2 Z_c = div(F_c) with F_c explicit (D3), so 8 Psi_c = sum_v g_v with each g_v continuous on the compact Y^an_v and g_v = 0 for almost all v. The torsion of pi_H*(B_c) in Jac(H) (C1) is then a consistency check."
*Proof of (b).* conj(G) = iG (identity over Q(i)(t)), so R2 = iconj(alpha)G + T' and R2 - kappa/2 = i conj(beta) G
(mod torsion). Hence <beta G, c i conj(beta) G> = Re(beta conj(c i conj beta)) h(G) = Re(-i conj(c) beta^2) h(G).
[review_r3c finding 7 (SHOULD), added by INT010:] use y = (R1, conj R1) in the ab-model; for ab < 0 the e0-model partner kappa - conj R1 only flips the signs.
*(c)* is arithmetic in Z[i].

**Answers to the coordinator's three items (05:20 UTC).**
(1) B_c^H precisely: B_c = phi_c^*(O) - psi_1^*(O) - psi_2^*(O) is an explicit divisor on the 16 degenerate
    pairs (c = 1: 2(O,O) + 2(Z1) - ..., c = i: four simple points; see `hside_B.py`). Its H-part is
    (1/2) pi_H^* pi_H*(B_c), and **pi_H*(B_c) is torsion: h(B_c^H) = 0** (identity over Q(i)(t)). After recentering
    at kappa/2, the linear (Res) part disappears too. So the inequality of R3b becomes
        N(alpha - (1+i)/2) <= C0*(tau)/h(G),   C0* = sqrt(C0(1)^2 + C0(i)^2),   C0(c) = sup_{Y(Qbar)} |Psi_c|,
    i.e. c1 = 0, c2 = 1, h(B^H) = 0 in the earlier notation. Everything is defined; only C0 is not computed.
(2) The symbolic part is done (identities over Q(i)(t)). C0 needs the explicit O(1) of the height machine.
(3) The lower bound is checked (05:05 entry).

**How far generic constants go (estimate).** Write 4 Psi_c = h(P+) - h(P-) with P+- = S1 +- c S2
(S_j = R_j - kappa/2). Using |h - h_naive| <= mu := log D + 4.6 on E_D (Chan, Lemma 2.3, via Silverman 1990):
4|Psi_c| <= 2mu + eta_c, with eta_c := sup over Y(Qbar) of |h(x(P+)) - h(x(P-))|. So
C0* <= 0.707(log D + 4.6) + 0.354 eta, eta = max(eta_1, eta_i). The target is C0* < (5/2) h(G), and (5/2) h(G)
lies in [0.70, 1.65] log D on the 108 fibres. So generic constants alone cannot close the fibres where
h(G)/log D is near the bottom of that range (about 0.28 to 0.3), even with eta = 0. On fibres with h(G)/log D
near 0.66 they could, provided eta < ~2.6 log D - 9. eta has no generic bound: it is finite only because of R3c
itself. So a proof needs the real local analysis. Psi_c = (1/8) sum over the bad places v (and infinity) of bounded functions g_v on Y(C_v) (Neron local
heights minus log|F_c|_v, where div F_c = N sum chi(tau) tau^* B_c), with g_v = 0 at the places of good reduction of
E, Y and the maps, and cancellation between the 12 terms. This is a finite, explicit, per-place computation (bad
places: 2, infinity, and the primes of n ab s1 s2). Not done here.

**What remains for a uniform theorem: an explicit upper bound for C0(c; tau)**, i.e. for
|sum_tau chi(tau)[h(phi_c(tau y)) - h(psi_1(tau y)) - h(psi_2(tau y))]|/8 on Y(Qbar). It splits into
(i) 12 differences |h - h_naive| on E, i.e. 12 mu(E)/8 = 1.5 mu(E) with mu(E) an explicit bound for
|h(P) - h(x(P))| on y^2 = x^3 + 4n^2 x (the helper's heights.md); and (ii) the naive combination
(1/8) sum chi(tau)[h(x(phi_c(tau y))) - h(x(psi_1(tau y))) - h(x(psi_2(tau y)))]. Its divisor is torsion, so it is
bounded, but the bound must come from an explicit function F_c on Y with div(F_c) = N times that combination, plus
local estimates. Not done. Equivalently, 16 Psi_c(y) = h(mu_+(y)) - h(mu_-(y)) with
mu_+- = 2psi_1 +- 2c psi_2 - (1 +- c) kappa: two maps Y -> E of the same degree 16 whose pull-backs of O are
linearly equivalent up to torsion. So C0 = (2 mu(E) + sup|h(x o mu_+) - h(x o mu_-)|)/16.
Rough target: on the fibres of the table, (5/2) h(G) ranges over about 4..35 (PARI normalisation).

## R4. Prior art (searches run 04:34 UTC)
- F. Veneziano, E. Viada, "Explicit height bounds for K-rational points on transverse curves in powers of elliptic
  curves", Pacific J. Math. 315 (2021) 477-503, arXiv 2006.02538. Explicit Manin-Demjanenko in the CM case, for
  K-points of rank < N on transverse curves in E^N. This is the tool for H2. Also E. Viada, "An explicit
  Manin-Dem'janenko theorem in elliptic curves", Canad. J. Math. 70 (2018), arXiv 1609.04615.
- A. Bremner, J. H. Silverman, N. Tzanakis, "Integral points in arithmetic progression on y^2 = x(x^2 - n^2)",
  J. Number Theory 80 (2000): h(P) >= (1/4) log D - (1/2) log 2 for non-torsion P on E_D (as quoted in S. Chan,
  arXiv 2004.03331, eq. (2.9), normalisation lim h(nP)/n^2).
- F. Najman, "The Diophantine equation x^4 +- y^4 = iz^2 in Gaussian integers", Amer. Math. Monthly 117 (2010),
  arXiv 1005.1528. Same method as round 2's Theorem 1 (rank of the Jacobian over Q(i) is 0). Not DM.
- M. Stoll, "Rational points on curves" (arXiv 1008.1905, section 5.4): DM is of limited use because the two images
  are usually independent. Our case is the exception: the CM forces dependence over Z[i].
- Kulesz-Matera-Schost family y^2 = x^6 + ax^4 + ax^2 + 1, with two maps x -> x^2 and x -> x^-2 to one E of rank 1
  over the base. It is DM-solvable, and Balakrishnan-Dogra (Quadratic Chabauty II, arXiv 1705.00401) treat rank 2
  over real fields. Its structure (maps through x and 1/x) is the same shape as our Y (x(P1) x(P2) = 1).
- "Finite Weil restriction of curves" (arXiv 1210.4407): curves C_h whose K-points parametrise L-points with image in
  a K-form. Y is such a curve (the image lies in the conic N(x) = 1). It suggests per-fibre Chabauty on an abelian
  subvariety of Jac(Y). That needs rank Jac(H)(Q) <= 2 (total rank <= 4 < 5). I did not test this.
- No hit for this specific use: magic squares of squares, or the class e0 on F_tau, through DM over Q(i). Novelty is
  not claimed; the search was short.

## R5'. Next steps after R3c (05:18 UTC; these supersede R5 items 1-2)
1. **Bound C0* explicitly**, via the local decomposition of the 12-term combination (or of
   16 Psi_c = h(mu_+) - h(mu_-)): construct F_c with div F_c = N sum_tau chi(tau) tau^* B_c (supported on the 16
   degenerate pairs and the fibres over them), then bound the local discrepancies at the bad places (2, infinity, and
   the primes of n ab s1 s2). Target: C0*(tau) <= 56 h(G), about 56 log(r^2 + s^2). That is generous, so even crude
   local bounds of size O(log p) per bad prime may suffice.
2. Extending the uniform symbolic box (|a|, |b| <= 8 now; 10 takes about 1 h) raises the threshold quadratically.
3. The generator hypothesis: the uniform statement needs E_n(Q(i)) = Z[i]G + E[2] (G = half triangle point).
   E[2] is all the torsion for every tau (same argument as round 2's Theorem 1: 1 and 2 are not congruent). The
   saturation of Q_tri is a per-fibre check (true on all 108). Without it, real points have alpha in (1/g)Z[i] and
   the symbolic box must be redone for that lattice.

## R5. Open, and suggested next steps
1. Per-fibre proofs (most promising): compute h2(Y) for Y in E_D^2 (Philippon height via the Chow form; or use VV's
   Theorem 4.2 constants), fix the normalisation, and check VV bound < sieve bound (2.68e10) on the 108 fibres.
   If it holds, H1 becomes a theorem fibre by fibre ("no point of F_tau has class e0 except the degenerate ones").
2. (The real test of H2.) Make R3b explicit: decide whether B_c^H is torsion in Jac(H) and compute C0 (local
   Neron functions for phi_1, phi_i, psi_1, psi_2 at the bad places and at infinity). If the box comes out at
   N(alpha) <= ~100, then extending verdict 4 (disc N <= 36 done, N <= 64 running) to that disc would close the
   class e0 uniformly on every rank-1 fibre where G (= the half triangle point) generates E_n(Q(i)) mod torsion.
   If G does not generate, the symbolic check needs the true generator; the boundedness of the box is unaffected.
3. Chabauty on Y over Q (genus 5) where rank E12(Q) + rank Prym(Q) <= 2: an independent per-fibre route.

## Files (all under next/push3/cm1/, all "Written with Claude (an AI model)")
wash_check.py (symbolic check of the quartic map) | step1.py, step1_run.py, step1_r22.json/log (model, generator,
degenerate images, (1+i)-divisibility) | step1_symbolic_ptri.py (P_tri = -2G) | step2_sieve.py, step2_K20_r22.*,
step2_K200_r2_22.*, step2_K100_r23_40.* (box search) | step3_symbolic.py, step3_symbolic_K1/K4/K6.json (uniform
small box) | step4_mwsieve.py, step4_mwsieve_r2_22.*, step4_mwsieve_r23_40.* (MW sieve) | table_rank1.md.
- 04:45 UTC: R3b (sharper DM sketch) added; verdict item 5 updated (H2 open, plausible in strong form). `check_conjG.py`:
  conj(G) = iG identically. Symbolic box |a|, |b| <= 8 running (`step3_symbolic_K8.log`).
- 04:43 UTC **Q(i)-points of Y_K** (`step5_YK_points.py`, `step5_YK_K12.log`). Y_K = {(P1, P2) in D(Q(i))^2 :
  x(P1) x(P2) = 1} contains the real points as P2 = conj(P1), but also every other pair. All its Q(i)-points have
  End-rank 1, so R3b would bound them too. Search on 6 fibres (2+i, 4+i, 5+4i, 8+3i, 10+i, 13+6i), both coordinates
  alpha_j G + T_j with |a|, |b| <= 12 (2,500 x 2,500 pairs; sieve by 8 split primes, both embeddings, then exact
  check): exactly 16 points on each, the 16 pairs of degenerate points (x in {+-1, +-i}, two choices of P2 per
  P1). So there are no "twisted" pairs to calibrate C0, and also no unexpected Q(i)-points of Y_K. Side remark (not
  tested): Y_K has genus 5 over Q(i), and rank J_Y(Q(i)) = 4 + rank Jac(H)(Q(i)). Siksek's Chabauty over number
  fields needs rank <= [K:Q](g - 1) = 8, so it applies when rank Jac(H)(Q(i)) <= 4. That is a third per-fibre route.
- 04:45 UTC `step1_run.py 40` -> `step1_r40.json`: index of P_tri = 2, no (1+i)-divisibility, torsion Z/2 x Z/2 and
  the degenerate pattern on all 108 rank-1 fibres with r <= 40. Verdict item 2 updated.
- 04:55 UTC **Check of R3b step 3 mod p** (`check_pushforward.py`, fibres 2+i and 8+3i, 6 primes each): over F_p I
  enumerated the points (R1, R2) = (-cZ, Z) of phi_c^*(O) on Y and summed R1. For c = 1 there are 2 distinct
  solutions, each counted twice (the double zero at Z = O is forced, since x(-Z) x(Z) - 1 vanishes to order 2
  there); for c = i there are 4 distinct solutions. In both cases the sum equals (N(c) - c) kappa mod E[2], as
  derived by hand. So pr1_*(B_c) = -c kappa (mod torsion) is confirmed. Observation: these solutions are
  F_p-rational at every prime tried, i.e. phi_1^*(O) and phi_i^*(O) are supported on the 16 degenerate pairs of
  Y_K. So **B_c is a Q(i)-rational divisor supported on degenerate points**, and its Jac(H)-component B_c^H is an
  explicit point of Jac(H)(Q(i)) built from degenerate points. Its height (the h(B_c^H) in R3b) is therefore
  computable and plausibly O(log n). This leaves C0 as the main unknown constant of the sharper DM argument.
- 04:56 UTC **Independent exact check of the search** (`check_exact_box.py`: plain PARI arithmetic over Q(i) for
  every alpha G + T, no sieve). On tau = 2+i with |a|, |b| <= 40 (26,244 points, 398 s): exactly the 8 degenerate
  points have V/U of norm 1, the same as the sieve found, so the sieve pipeline had no false negatives there.
  22+19i with |a|, |b| <= 30 is running.
- 05:05 UTC **Coordinator redirect: make R3b explicit (hard stop moved to 07:00 UTC).** Item (3), the lower bound,
  is checked (`check_bst.py`, `check_bst.json`). PARI's `ellheight` is normalised as lim h(x(nP))/n^2: on 37a1,
  P = (0,0) gives 0.051111408, and h(x(2^k P))/4^k -> 0.051110... So it is twice Silverman's book normalisation,
  and it is the same normalisation as Bremner-Silverman-Tzanakis 2000 eq. (11) as quoted by Chan (arXiv 2004.03331,
  eq. (2.9): h(P) >= (1/4) log D - (1/2) log 2 for non-torsion P on y^2 = x^3 - D^2 x, D squarefree, with
  h = lim h(nP)/n^2, h(P) = h(x(P))). I have not read the BST paper itself, only Chan's quotation of it. On all 108
  rank-1 fibres, h_PARI(G) / [(1/4) log D - (1/2) log 2] lies in [1.18, 4.01] (D = core n; G = generator of
  E_D(Q)), consistent with the bound, and h(G)/log D is in [0.28, 0.66].
- 05:09 UTC **Key finding for R3b (computed, 8 fibres): the H-part of B_c is torsion.** `hside.py`, `hside_test.py`,
  `hside_B.py`, `hside_B.json`. Jac(H) is isogenous over Q(i) to E_a x E_b x E_c, with E_a: W^2 = (s1^2 - s2^2 X^2)
  (s1^2 X^2 - s2^2) (X = x^2), and E_b, E_c: V^2 = (ab^2 - m^2 u^2)(u -+ 2i) (u = X - 1/X; quotients of the genus-2
  curve y^2 = X g(X) by (X, y) -> (-1/X, i y/X^3)). This is checked by characteristic polynomials at 5 primes. The
  divisor B_c (c = 1, i) is supported on the 16 degenerate pairs. Its push-forwards to E are -c kappa and
  -conj(c) kappa (mod E[2]), confirmed exactly. Its images in E_a, E_b, E_c are all exactly O, on all 8 fibres
  tested (2+i, 4+i, 5+4i, 8+3i, 10+i, 13+6i, 22+19i, 31+10i). So B_c^H is torsion, and R3b simplifies drastically
  (see R3c).
- 05:14 UTC **Checks of R3c.** `hside_symbolic.py`: pi_H*(B_c) maps to O in E_a, E_b, E_c identically over
  Q(i)(t), for c = 1 and c = i (uniform in tau). `check_r3c_identity.py` (tau = 8+3i, exact PARI heights): the
  identity sum_tau chi(tau) F_c(tau y) = 8 Psi_c(y) holds to 5e-15 at all 16 Q(i)-points of Y, both c. At the 8 real
  ones, Psi_1 = Im(beta^2) h(G) and Psi_i = -Re(beta^2) h(G) exactly (beta = alpha - (1+i)/2). At all 16,
  (Psi_1, Psi_i) = (+-h(G)/2, 0), so C0* >= h(G)/2. Test points over quadratic extensions (`r3c_test.py`,
  `psi_x0.py`) all give Psi = 0. This is forced by Galois: if some automorphism acts on y as tau1 or tau2, then
  Psi(y) = -Psi(y). So those points say nothing about C0. Generic test points (fibres of phi_c over Q(i)-points;
  `psi_fibre.py`) live over degree-7 extensions of Q(i), too big for `nfinit` in the time left.
- 05:14 UTC symbolic small box extended: |a|, |b| <= 8 (1156 cases, `step3_symbolic_K8.json`): only the 8 degenerate
  points are real for any tau (degF up to 580, no rational root t > 1). This covers the whole disc N(alpha) <= 64,
  i.e. N(alpha - (1+i)/2) <= ~50. Exact box 22+19i, |a|, |b| <= 30 (14,884 points): exactly the 8 degenerate.
- 05:18 UTC Final verdict written (top). Search for extra Q(i)-points of H (`search_HK.py`, |coefficients| <= 3,
  4 fibres) found none beyond x^4 in {0, 1, oo}, so there are no cheap informative test points for C0. Handing back.
  All files are under next/push3/cm1/. Background jobs: none needed (all finished: K8 symbolic, exact boxes).
