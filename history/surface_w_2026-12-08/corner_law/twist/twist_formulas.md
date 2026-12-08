# The twisted surfaces W_k: parametrisation, sigma-model, filters (push4_twist)

Written with Claude (an AI model), 8 December 2026. Tier D: no person has read this. Each identity names the script
that checks it (all in this folder, run with `python3 -I`; outputs `*_out.txt`).

## 1. Every square as a pair (T, S)
Rows z1 z2 z3 / z4 z5 z6 / z7 z8 z9, alpha = z2 + i z8 = (1+i) alpha', beta = z4 + i z6 = (1+i) beta',
N(alpha') = N(beta') = e^2 (e = z5). With h = gcd(alpha', beta'), alpha' = h rho, beta' = h u conj(rho) (review_closure).
Put **T = h, S = rho**: every square (corner law or not) is
    alpha' = T S,   beta' = u T conj(S),   e^2 = N(T) N(S),
and (with s1 + i s2 = T, t1 + i t2 = S, a = s1 + s2, b = s1 - s2) its four corners are N(Z1), ..., N(Z4) with the
SAME formulas as on W:
    Z1 = s1 S + s2 conj(S) = a t1 + i b t2,      Z2 = s1 S - s2 conj(S) = b t1 + i a t2,
    Z3 = (b S + i a conj(S))/(1+i),              Z4 = (a S - i b conj(S))/(1-i);
equivalently corners = e^2 +- Im(T^2) Re(S^2), e^2 +- Re(T^2) Im(S^2).
*Check:* `step1_twist.py` (a): polynomial identity in s1, s2, t1, t2 (sympy), both forms. W is the case T = tau^2,
S = sigma^2.

## 2. The class of a violating square, and why it is one surface W_k per k
- **Lemma 0 (push3_cong) read as injectivity:** the norm N : Q(i)*/(Q* Q(i)*^2) -> Q*/Q*^2 is injective
  (N(z) in Q*^2 => z in Q* Q(i)*^2). Its image is the squarefree positive n all of whose odd primes are 1 mod 4.
  Units are trivial in the source (i = (1+i)^2/2, -1 = i^2), and so is the choice between pi and conj(pi):
  conj(pi) = N(pi) pi^{-1} = N(pi) pi (1/pi)^2.
- e rational means N(T) N(S) in Q*^2, so [T] = [S] in Q(i)*/(Q* Q(i)*^2). Write k = core N(T) (odd part; the factor 2
  is (1+i), absorbed by (T, S) -> ((1+i)T, (1+i)^{-1}S), which changes beta' by the unit i). Then
      T = pi tau^2,  S = pi sigma^2   (up to Q* and units), N(pi) = k, pi a product of one Gaussian prime over each
      p | k.
  The brief's W_{pi,pi'} (T = pi' eps^2, S = pi delta^2) is therefore the same surface for every choice of
  (pi, pi') with N(pi) = N(pi') = k: **W_{pi,pi'} = W_k**, and the problem is symmetric in pi <-> conj(pi), pi'.
- **Corner law <=> k = 1 (k the odd part of core N(T)) <=> the square is on W** (rho a unit times a square iff N(rho) in {1,2} Q*^2 iff k = 1).
- *Check:* `step1_twist.py` (b): 2,023 random violating edge pairs (alpha', beta') of norm e^2 (nine e) all decompose
  as alpha' = c u (pi' pi)(eps delta)^2, beta' = c u' (pi' conj pi)(eps conj delta)^2 with N(pi) = N(pi') = k, k over
  22 values; (c): 60 arrays built from random (pi, pi', tau, sigma, units, c) are magic with square centre, edges,
  corners = {N(Z_j)} and violate the corner law; (d): the conj(pi) identity on 65 cases. 0 failures.

**Definition.** For k > 1 squarefree with all primes = 1 (mod 4), fix pi with N(pi) = k.
    W_k = { (T, S) = (pi tau^2, pi sigma^2), tau, sigma in P^1(Q(i)) up to Q*, units : N(Z_j(T, S)) in Q*^2, j = 1..4 }.
**Corner law <=> W_k(Q) is empty for every such k.** Admissible k (necessary conditions already proved elsewhere):
every prime of k is 1 (mod 8) (push_corner L1: a prime 5 mod 8 of N(rho) to an odd power has no p-adic point), and
(k/7) = (k/31) = (k/47) = 1 (the Lean theorem `IsMSS.isSquare_ratio_norm`: m^2+n^2 is a square mod 7, 31, 47, and
2 is a square there); push_corner L2/Finding 5 add the quartic-symbol parity law. For k = p prime these are
p = 1 mod 8, (p/7) = (p/31) = (p/47) = 1.

## 3. No degenerate points on W_k (k > 1) -- proved (Tier D)
A square with a repeated entry has u = 0, v = 0 (two corners equal the centre) or gives 4 or more squares in
arithmetic progression (review_closure (f), Lean parametrisation), impossible. u v = 0 means Im(T^2)Re(S^2) = 0 or
Re(T^2)Im(S^2) = 0, i.e. T^2 or S^2 in R u iR, i.e. T or S in Q*{1, i, 1+-i}: then N(T) or N(S) is in {1,2}Q*^2,
so k = 1. A zero corner forces sin A cos B = +-1, the same. **So every rational point of W_k (k > 1) is a magic square
of nine distinct non-zero squares; there is no degenerate locus to carry along.**

## 4. Fibration and the sigma-model
Fix T = pi tau^2 (primitive: s1 + i s2 = T / content). The fibre F_T^k over T is the curve in (t1 : t2) in P^1(Q)
cut out by **five forms being squares**: the four corner forms of the reviewer's descent
    C1 = a^2 t1^2 + b^2 t2^2, C2 = b^2 t1^2 + a^2 t2^2, C3 = s1^2 (t1+t2)^2 + s2^2 (t1-t2)^2, C4 = s1^2 (t1-t2)^2 + s2^2 (t1+t2)^2
(exactly as on W, with the twisted s1, s2: s1^2 + s2^2 = k N(tau)^2 / content^2 is NOT a square), and the twisted
fifth form
    W^k = k (t1^2 + t2^2) = |conj(pi) (t1 + i t2)|^2      (on W: t1^2 + t2^2).
So F_T^k is W's fibre with the circle condition twisted by k: (t1 + i t2) = pi sigma^2. Over Q(i), with U = sigma,
V = conj(sigma): Z_j = d_j y_j^2 (d_j rational) and Z1 = s1 pi U^2 + s2 conj(pi) V^2, etc.: **the twist is exactly
sigma^2 -> pi sigma^2, conj(sigma)^2 -> conj(pi) conj(sigma)^2 on the sigma side, and tau^2 -> pi tau^2 on the tau
side** (brief's heuristic confirmed; kill test 1 not triggered). The swap T <-> S is a symmetry (it changes beta' to
+-conj(beta'): the same nine entries), so the second fibration is the same as the first.
*Check:* `twist_sel.py` (forms), `control_k1.py` (with pi = 1 the code returns the reviewer's W result, Selmer =
the two degenerate tuples, on 11 fibres).

## 5. The two global filters on W_k
**Theorem 1(d)^k.** On F_T^k, the e-class d = kappa(Z1 Z2) at a point needs rank E_{core(d m k)}(Q) >= 1, m = s1 s2.
*Proof.* Z1 Z2 = s1^2 pi^2 U^4 - s2^2 conj(pi)^2 V^4 is push3_cong's D_d with (s1, s2) replaced by (s1 pi, s2 conj pi),
whose product is m k; Lemma 1's map x = d s1^2 pi^2 U^2/V^2 sends D_d^k to E_{dmk}; rank over Q(i) is
2 rank E_{core(dmk)}(Q) (Lemma 4). The image of a W_k point is non-torsion: x != 0, infinity (UV != 0), and
x = +-dmk or +-i dmk would make |mk| a square or twice a square; **Lemma 3^k:** that is impossible: s1 s2 k = eps y^2
(eps in {+-1, +-2}) with s1^2 + s2^2 = k w^2 gives (kw)^2 +- 2 eps y^2 = k (s1 +- s2)^2, hence
(kw)^4 - 4 eps^2 y^4 = square, which by Fermat (x^4 - y^4 = z^2, x^4 - 4y^4 = z^2) forces y = 0 or s1 = +-s2, i.e. T
in Q*{1, i, 1+-i}, k = 1. There are no exceptional points (no degenerate class). *Check:* `thm_twist_verify.py`:
#D_d^k(F_p) = p + 1 - a_p(E_core(dmk)) on 2,576 (fibre, d, split p, embedding) cases, 0 failures; the untwisted
E_core(dm) separated on 60/60.

**Theorem T^k.** On F_T^k, the f-class f = kappa(Z3 Z4) at a point needs rank F_T^{(fk)}(Q) + rank F_T^{(-fk)}(Q)
>= 1, F_T: y^2 = x(x - b^2)(x + a^2), unless E'(Q(i)) has torsion beyond E'[2] (only possible for f = k, where
core(fk) = 1, or with 3-torsion; checked case by case).
*Proof sketch.* Z3 Z4 = [ab(pi^2 U^4 + conj(pi)^2 V^4) + i(a^2 - b^2) k U^2 V^2]/2 (sympy); for f y^2 = A x^4 + B x^2 + C
the Jacobian depends on (B, AC) only, and (B, AC) = (k B_1, k^2 A_1 C_1) with (A_1, B_1, C_1) the W-quartic
(pi = 1) of the same s1, s2: a quadratic twist by k. Explicitly E': Y^2 = X(X^2 + BX + AC), X = C/x^2, is isomorphic
over Q(i) to F_T^{(fk)} (substitute X = i X'', twist by -i = 2 mod squares). A W_k point maps to X != 0, infinity
(UV != 0) and not to a root of X^2 + BX + AC (that would be Z3 Z4 = 0, a zero corner). Halving a 2-torsion point
of F^{(g)} over Q(i) needs +-g a square (g = fk, so f = k) or 2k a square up to sign (impossible).
*Torsion caveat resolved for f = k (hand computation, Tier D):* with x = U/V and S = pi U^2, conj S = conj(pi) V^2,
the image of a W_k point is X = C/x^2 = (f a b k / 2) * conj(S)/S, so it lies on the circle |X| = |f a b k|/2. The
2-torsion roots are X = i f k b^2/2, -i f k a^2/2 (on that circle only if |a| = |b|, i.e. s1 s2 = 0), and when
core(fk) = 1 the points with 2P = (0,0) have X = +-f a b k/2, i.e. conj(S)/S = +-1, S real or imaginary: degenerate,
impossible on W_k. So Theorem T^k holds for f = k as soon as |E'(Q(i))_tors| = 8 (the hypothesis push3_cong used for
d = 1); larger torsion would need a look. (badprime_filter.py conservatively never kills f = k.)
*Check:* `thm_twist_verify.py`: #D'_f^k(F_p) = p + 1 - a_p(F_T^{(fk)}) on 2,576 cases, 0 failures; the untwisted
F_T^{(f)} separated on 60/60.

## 6. The descent (fake 2-Selmer set) on F_T^k
`twist_sel.py`: the reviewer's descent (`sel_review.py`, unchanged copy of `next/push/review/sel.py`) on the five forms
of section 4; primes: every prime < 200 in increasing order (stop at the first empty local image), then 2 and the
primes of s1, s2, a, b, k and the pairwise-resultant primes <= 5000; candidates squarefree divisors of 2 det(form)
(det W^k = k). Classes as in review_closure: d_j = class of (w_j + X_j); e = d1 d2, f = d3 d4.
*Checks:* `control_k1.py` (k = 1 reproduces the W result on 11 fibres); `validate_local.py` (independent disc
enumeration without class bookkeeping: every "no l-adic point" claim tested is confirmed, every "soluble" claim
tested has an explicit l-adic point).
*More checks:* `control_k25.py` (pi = 3 + 4i, norm 25 = a square, i.e. W through the twisted code path: Selmer set =
the two degenerate tuples on 22/22 fibres); `plant_twist.py` (24 rational points of genus-one subsystems {C_j, W^k},
all inside the computed subsystem Selmer sets); `equiv_models.py` (isomorphic models over conj T, iT: 184/184 empty
again); `inadmissible_check.py` (k = 17, 41, 13, 85, 113: every fibre r <= 12 has no l-adic point at exactly the
primes 7, 31, 47 / 5 mod 8 named by the Lean theorems and L1).

## 7. Lemma P (which primes can kill a fibre locally) -- proved, Tier D
At (t1 : t2) = (1:0), (0:1) the five forms take the values a^2 (or b^2), b^2 (or a^2), s1^2 + s2^2, s1^2 + s2^2, k; at
(1:1), (1:-1) they take 2(s1^2 + s2^2), 2(s1^2 + s2^2), 4 s1^2 or 4 s2^2, 4 s2^2 or 4 s1^2, 2k (`lemmaP.py`, sympy).
Since s1^2 + s2^2 is in k Q*^2 (N(T) = k N(tau)^2 / content^2) and a, b, s1, s2 != 0, the fibre has a Q_l-point
whenever k or 2k is a square in Q_l. So local insolubility of a fibre is possible only at l | k and at
l = +-1 (mod 8) with (k/l) = -1; never at 2 (k = 1 mod 8) or infinity (k > 0). On W (k = 1) these four points are the
global degenerate points; on W_k they survive only l-adically, at the l where k or 2k is a square.

## 8. The equivalence
Corner law <=> W_k(Q) = empty for every squarefree k > 1 with all primes = 1 (mod 4) (sections 1-2); the k with a
prime = 5 (mod 8) or with (k/7), (k/31) or (k/47) = -1 have no local points (L1; Lean `IsMSS.isSquare_ratio_norm`,
`IsMSS.edge_norm`; checked on every fibre by `inadmissible_check.py`), so only
    k in { squarefree k > 1 : p | k => p = 1 (mod 8); (k/7) = (k/31) = (k/47) = 1 }
need to be excluded. W_k has no degenerate points (section 3).
*Independent sampler:* `brute_local_twist.py` (own class code, PARI p-adic square roots): on 8 fibres emptied by the
global pruning, at 11 primes each, all 219 sampled local class tuples lie in the images computed by `local_image`.
