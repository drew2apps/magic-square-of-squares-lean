> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push_corner.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 fe3dcff9d7fd5676…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# Push: the JOINT corner law (two edge ratios of one square) -- report

Written with Claude (an AI model). Tier D. No claim of novelty. Nothing sent or pushed. Work folder:
`<workspace>/next/push/corner/`. Sections are appended as the work proceeds (times UTC, approximate);
the verdict is at the top once written.

## Verdict (written 01:36 UTC, updated 01:45)
**The joint corner law does not close at the bad primes. The hoped-for inconsistency at primes p = 1 (mod 8)
dividing e does not exist, and the descent on V itself (not fibred by a ratio) has locally soluble twists with an
odd exponent at such a p. Obstruction, with explicit examples; nothing proved about the corner law itself.**
1. *There is only one joint condition.* For every 3x3 array with the middle row, middle column and centre square,
   `[(z2+z4)^2+(z8+z6)^2][(z2+z4)^2+(z8-z6)^2] = 8 e^2 (z2+z4)^2` (polynomial identity), so the corner laws of the two
   ratios are equivalent; equivalently N(rho) and N(h_prim) have the same odd square class. The law reads:
   `(2e+z2+z8)(2e+z4+z6)` is a square or twice a square (Finding 1).
2. *Local lemma L1 (proved by hand, checked exactly):* at a split p, in the "odd pattern" (p divides N(rho) to an odd
   power) every corner is `2 e^2` times a p-adic square. So p = 5 (mod 8) is impossible (a three-line proof of the
   p = 5 (mod 8) part of `IsMSS.edge_norm` for these ratios), and at p = 1 (mod 8) the corners are AUTOMATICALLY
   squares: the joint corner conditions impose nothing at p (Finding 2).
3. *Lemma L2 (proof sketch, checked on explicit points):* in the odd pattern at p = 1 (mod 8) the four circle classes are (a1, b1, lambda c, lambda c) with
   lambda = (2/p)_4 (quartic character of 2); the odd-pattern local image at p is exactly 16 tuples (Finding 3).
4. *Everywhere local solubility (computed to l = 10^6; every l by a hand argument, Finding 6):* the class tuple (5233, 1, 1, 1) of the four-circle
   descent on V -- corner class t_a t_b = 5233, an odd exponent at a prime = 1 (mod 8) -- has an explicit local point
   at 5233, at 2, at infinity and at every prime l <= 1,000,000 (Finding 4). Finding 6 closes the large-l gap with a
   genus-5 curve inside V and Weil's bound: for EVERY prime p = 1 (mod 8) with (2/p)_4 = 1 and
   (p/7) = (p/23) = (p/31) = (p/47) = 1 (3761, 5233, 12377, ...; positive density), (p,1,1,1) is in the local image at
   every place, i.e. in the Selmer set of the four-circle descent (Tier D: L2 and the Weil step are hand arguments
   by an AI model). Likewise (2753, 1, 2237, 2837) with (2/2753)_4 = -1, checked to 20,000
   (Finding 5).
5. *The only reciprocity law found* (Finding 5; derived from L2 and two observed local rules, 0 violations on 23,916
   locally admissible tuples): the primes of N(rho) with (2/p)_4 = -1 are paired, up to helper primes = 5 (mod 8) in
   the diagonal classes. It never forbids a prime with (2/p)_4 = 1.
6. *What this means.* Single-ratio descents (COMPLETE.md section 7) kill each ratio with good primes l at which the
   FIXED ratio m/n mod l falls in a row R/N/E of Theorem C'. On V the ratio varies, a non-residue corner class with
   trivial other classes occurs at every l = +-1 (mod 8) except 7, 23, 31, 47, and those conditions disappear; the bad primes (L1, L2, 2, the Lean laws at 7, 31, 47, and 23) leave a
   Selmer set that contains odd patterns for a positive density of primes p (Finding 6).
   Extra input needed for a uniform proof: something that is not a local condition on V -- e.g. a Brauer-Manin
   obstruction on the twists V_T (T = (p,1,1,1)), a second descent on V_T (L2 suggests quartic, then higher, power
   symbols), or the fibre-wise argument with ratio-dependent good primes. See "What would be needed".
Tier D. No claim of novelty (the Kummer map of the circle group and two-cover descent are standard; Bruin-Stoll, Stoll
as cited in COMPLETE.md). No person has read any of this. Nothing sent, pushed or committed.

## Finding 1 (01:08): the two corner laws of one square are the SAME condition
Rows `z1 z2 z3 / z4 z5 z6 / z7 z8 z9`, `e = z5`, `r1 = (z2+z4):(z8+z6)`, `r2 = (z2+z4):(z8-z6)`.
Polynomial identity (Groebner reduction, `identity.py`): if `z2^2+z8^2 = z4^2+z6^2 = 2E`, then

    [(z2+z4)^2 + (z8+z6)^2] * [(z2+z4)^2 + (z8-z6)^2] = 8 E (z2+z4)^2.

(Proof by hand: the product is `(4E+2 z2 z4)^2 - 4 z6^2 z8^2`, and `z6^2 z8^2 = (2E-z4^2)(2E-z2^2)`.)
With `E = e^2` the right side is `2*(2e(z2+z4))^2`. So for every 3x3 array with the middle row, middle column and
centre squares (corners not used), `m1^2+n1^2` and `m2^2+n2^2` of the two reduced ratios differ by a factor 2 modulo
squares: **the corner law for r1 holds iff it holds for r2.** In NOTE.md's terms: `N(rho)` and `N(h_prim)` have the
same odd square class (because `N(h) N(rho) = e^2` and `h/h_prim` is rational times a power of `1+i`), and `rho`,
`h_prim` are odd and contain at most one of `pi, conj(pi)` for each split p, so "rho a square up to units" iff
"h_prim a square up to units". Checked exhaustively on all 82,944 pairs (alpha', beta') of norm e^2 for 16 values of
e (`identity2.py`): 0 differences. So the "joint" corner law is one condition, not two:

    (*)  c(eta_a) * c(eta_b)  in {1, 2} mod Q*^2,

where `eta_a = alpha'/e`, `eta_b = beta'/e` are rational points of the unit circle and `c(eta) = N(gamma)` for
`eta = gamma/conj(gamma)` -- explicitly `c(eta) = 2(1 + Re eta)`, so `c(eta_a) = e(2e + z2 + z8)`,
`c(eta_b) = e(2e + z4 + z6)` mod squares. Identity (2) of `identity.py`: `(z2+z4)^2+(z8+z6)^2 = 2 c(eta_a) c(eta_b)`
mod squares on 4,000 random rational points (0 failures). **The corner law of a square is: `(2e+z2+z8)(2e+z4+z6)` is
a square or twice a square.** (`c` is the Kummer map of the 2-isogeny of the circle group; `c(i) = 2`, `c(-1) = 1`.)
Consequence for the plan: there is no second, independent condition to play against the first at the primes of e.
Consequence for NOTE.md and moon_tower.md: the reduction to W (z2+i z8 = (1+i)u(tau sigma)^2, ...) and the conditional
closure need the corner law for ONE edge ratio of the square, not two.

## Finding 2 (01:11): the local lemma at a split prime -- the corners say NOTHING at p = 1 (mod 8)
Let p = 1 (mod 4), iota in Z_p with iota^2 = -1, and identify Q_p(i) = Q_p x Q_p by x+iy -> (x+iota y, x-iota y).
Then alpha'/e -> (a1, 1/a1), beta'/e -> (b1, 1/b1) with a1, b1 in Q_p* free, and with X = a1 b1, Y = a1/b1,

    corners / e^2 = 1 +- S, 1 +- T,   S = (X - 1/X)(Y + 1/Y)/(4 iota),   T = (X + 1/X)(Y - 1/Y)/(4 iota).

v(Y) = v_pi(alpha') - v_pi(beta') and v(X) = v_pi(alpha') + v_pi(beta') - 2 v_p(e); NOTE.md's "odd exponent of p in
rho (equivalently in h_prim)" is exactly "v(Y) odd" (then v(X) is odd too), and it is also exactly "v_p(m^2+n^2) odd"
for both ratios (m1^2+n1^2 = 2Y(1+Y)^{-2} e^2 * square).

**Lemma L1.** If v(X) != 0 and v(Y) != 0 (in particular in the odd pattern), every corner is nonzero and
`= 2 e^2 (mod Q_p*^2)`. *Proof.* Put X' = X^{+-1}, Y' = Y^{+-1} with positive valuation. Then
S = +-(X'Y')^{-1}(1-X'^2)(1+Y'^2)/(4 iota), and X'Y' is one of a1^2, b1^2, a1^-2, b1^-2, a square; (1-X'^2)(1+Y'^2) is in
1 + pZ_p, a square; so S = iota (mod squares) (as -1 and 4 are squares), v(S) < 0, and 1 +- S = +-S(1 +- 1/S) = iota.
Same for T. Finally (1+iota)^2 = 2 iota, so iota = 2 mod squares. QED.
**Consequences.** (a) p = 5 (mod 8): no p-adic point with v(X) v(Y) != 0; in particular p never divides N(rho) to an
odd power. This is the Lean theorem `IsMSS.edge_norm` (p = 5 mod 8 part) for these two ratios, by a different
three-line argument; the Lean proof is the same fact seen through the centre: p | u^2+v^2 makes the corner -2 n^2 v^2
(mod p), and -2 = 2 = iota is a non-residue. (b) **p = 1 (mod 8): every pair (a1, b1) with v(X) v(Y) != 0 is a
p-adic point of V** (corners automatically squares, edges and centre by construction). So in the odd pattern the
corner conditions impose nothing at p, with any unit classes of a1, b1. The hoped-for inconsistency "at the primes
of e" cannot exist; the mechanism of `edge_norm` (a quadratic character of 2 at p) is exactly what disappears at
p = 1 (mod 8).
Checks (`local_lemma.py`): (A) exact, all pairs of Gaussian integers of norm e^2 for 16 values of e and every split
p | e, odd pattern: 2*corner is a nonzero p-adic square in all 321,536 cases (188,416 with p = 5 mod 8, 133,120 with
p = 1 mod 8). (B) p-adic (PARI, 18 primes 5..241, 400 random (a1,b1) each): v(X)v(Y) != 0 -> all four corners = 2
mod squares in 5,257/5,257 samples (1,760 odd pattern + 855 even with both nonzero at p = 1 mod 8: all four squares;
1,762 + 880 at p = 5 mod 8: never all squares); with v(X) = 0 or v(Y) = 0 corners vary (some samples all squares, also at p = 5 mod 8).

## Finding 3 (01:19): the four circle classes, and their exact local image at p in the odd pattern
A point of V with centre 1 is four rational points of the unit circle, eta_a (middle column), eta_b (middle row),
eta_d (diagonal, pair (z9,z1)), eta_e (antidiagonal, pair (z7,z3)), with Im eta_a^2 = Im eta_d^2 + Im eta_e^2 and
Im eta_b^2 = Im eta_d^2 - Im eta_e^2 (Lucas form). The natural "joint" descent on V (not fibred by a ratio) is by the
four classes t_k = c(eta_k) (pull-backs of the Kummer map of [2] on the circle group; sign changes of single roots
multiply a class by 2, so classes live in Q*/<squares, 2>). The corner law is t_a = t_b; NOTE.md's rho, h are
recovered as N(rho) = t_a t_b (up to 2).
**Lemma L2** (odd pattern at p = 1 mod 8). With a1, b1 as in L1 and lambda_p = class of sqrt(2) in Q_p*
(lambda_p = 1 iff 2 is a quartic residue mod p, iff p = x^2 + 64 y^2), every point has
`(t_a, t_b, t_d, t_e) = (a1, b1, lambda_p c, lambda_p c)`, c = whichever of a1, b1 has the larger |valuation|.
*Proof sketch.* In the case v(X), v(Y) > 0, S and T have the same leading term iota/(4 a1^2), so z1 ~ zeta8/(2 a1) (zeta8^2
= iota), z9 ~ +-iota z1, and 2 + z9 + z1 ~ z1(1 +- iota); zeta8(1 +- iota) is zeta8 -+ zeta8^-1 = sqrt(-2) or sqrt(2),
both of class lambda_p (iota = 2 = 1 mod squares); same for eta_e. The other three cases are X -> 1/X, Y -> 1/Y, which
replace a1^2 by b1^2 or the inverses. So the odd-pattern part of the local image at p is exactly 16 tuples.
Checked (`odd_point.py`): 10 primes 17..257, 1,399 explicit odd-pattern points rebuilt as p-adic magic squares of
squares (all eight line sums = 3 to p^45), 0 failures of L1, of the magic sums, or of the L2 prediction; each prime
shows exactly the 16 predicted tuples. Example: at p = 73, 89, 113, 233, 257 (lambda = 1) the tuple (p, 1, 1, 1)
occurs; at 17, 41, 97, 137, 193 (lambda = -1) (p, 1, e, e) occurs instead (e = a non-residue).
So the joint conditions at p are not inconsistent; they only tie the corner classes to a quartic symbol of 2.

## Consistency with the Lean laws at 7, 17, 31, 47 (01:20)
Local images found by two independent samplers (`localimg.py`: split model / Lucas form; `circimg.py`, `verify_all.py`:
circle charts, every point rebuilt and its eight line sums checked; 0 failures in 9,036 points at 17):
at l = 7, 31, 47 every point found has t_a = t_b (as `IsMSS.isSquare_ratio_norm` says: m^2+n^2 is a square mod
7, 31, 47); at 23, 71, 79, 103, 127, 151, 167 points with t_a != t_b exist (explicit). At 17 there are 17-adic magic
squares of squares with m^2+n^2 of class "non-residue": they have 17^2 | m^2+n^2 (checked on the rebuilt points:
m/n = 4373 mod 17^3, a root of x^2+1), which the Lean statement (a square mod 17, 0 included) allows.
At 2 the found image is {(1,1,1,1), (1,1,5,5), (5,5,1,5), (5,5,5,1)} (odd parts mod 8; 2 samplers, ~10^4 points):
t_a = t_b 2-adically (observed, not proved).
At p = 5 mod 8 the valuation patterns found are {0000, 0001, 0010, 1101, 1110, 1111} (never v(t_a) != v(t_b) mod 2,
as L1 proves).

## Finding 4 (01:23): an odd pattern at p = 1 (mod 8) that is locally solvable at every place checked
Global class tuple T = (t_a, t_b, t_d, t_e) = (p, 1, 1, 1): the corner-law class is t_a t_b = p, so p divides
N(rho) (and N(h_prim), and m^2+n^2 of both ratios) to an odd power. Local conditions (`sel_check.py`):
- at p: needs (p, 1, 1, 1) in the odd-pattern image, i.e. lambda_p = 1 (L2); explicit point a1 = p, b1 = p^2 (e = 1),
  rebuilt as a p-adic magic square of squares (line sums checked), tuple (p, 1, 1, 1);
- at 2 (p = 1 mod 8), at infinity, at every l = +-3 (mod 8) (unit classes are trivial modulo <squares, 2>) and at every
  l = +-1 (mod 8) with (p/l) = 1: the trivial square (tuple (1,1,1,1) = T_l);
- at every l = +-1 (mod 8) with (p/l) = -1: an explicit l-adic magic square of squares with tuple (e, 1, 1, 1).
The tuple (e,1,1,1) was NOT found at l = 7, 23, 31, 47, 89 (at 7, 31, 47 it is impossible: Lean's
`isSquare_ratio_norm`; at 23, 89 only "not found in 6,000 samples"). So take p = 1 (mod 8), 2 a quartic residue,
(p/l) = 1 for l in {7, 23, 31, 47, 89}: the smallest is **p = 5233** (then 14249, 23857, 27073, 27281, ...; 51 below
200,000). **For p = 5233, T = (5233, 1, 1, 1) lies in the local image at p, at 2, at infinity and at every prime
l <= 10,000**: 305 places needed a search and all 305 have an explicit l-adic point with tuple (e,1,1,1)
(`sel_check_5233_10000.txt`, chart and parameters listed; `sel_check_5233.txt` for l <= 1500).
Not proved: that the image contains (e,1,1,1) at every l > 10,000. It should follow from Lang-Weil for the twisted
surface (the four classes look independent: the samplers find 16 of the 16 unit tuples at 41, 97, 137, 193 and
15 at 89, 113, 167, 191, 199),
with an explicit constant that was not computed. With that, Chebotarev gives a positive density of primes p
(p = 1 mod 8, 2 a quartic residue, five Legendre conditions) for which T = (p,1,1,1) is in the Selmer set of the
four-circle descent on V.
Validation of the samplers: every point used is rebuilt and its eight line sums checked; the identity
(z2+z4)^2+(z8+z6)^2 = 2 t_a t_b (mod squares) holds at every rebuilt point (l = 2, 5, 7, 17, 23, 71, 89, 5233; ~38,000
points, 0 failures; one 2-adic point with z2+z4 = z8+z6 = 0, ratio undefined, skipped).

## Finding 5 (01:30): the one reciprocity law of the joint descent, and why it does not close anything
Hilbert symbols of the global classes, with odd squarefree representatives t_k and kappa = t_a t_b (odd part):
the product formula for (kappa, t_b t_d) gives, using L2 at the primes P where kappa has odd exponent, and two
OBSERVED (not proved) local rules -- (i) at q = 1 (mod 8) with valuation pattern 0010 or 1101 the unit parts of t_a,
t_b agree; (ii) 2-adically t_a = t_b (mod 8) (found image above) --

    prod_{p in P} (2/p)_4  =  prod_{q = 5 (mod 8), v_q(t_b t_d) odd} (kappa/q).

(At p in P: (kappa,t_d)_p (kappa,t_b)_p = lambda_p in all four odd patterns; at q = 1 (mod 8) the even patterns
contribute 1; primes outside the support of T contribute 1; at 2 and infinity 1.) So: if no prime = 5 (mod 8) divides
t_b t_d to an odd power, the primes of N(rho) at which 2 is a quartic non-residue come in pairs. Test (`law_test.py`):
all tuples supported on <= 3 primes from 21 primes = 1 mod 4 below 200 that lie in the found local images at their
primes and at 2: 146,893 tuples, 23,916 with odd kappa, 2,032 of them with prod lambda = -1; 0 violations.
The law does not forbid odd kappa: lambda = 1 primes are untouched (Finding 4), and a lambda = -1 prime is balanced
by helper primes = 5 (mod 8) in t_d, t_e. Example (`tcheck.py`): **T = (2753, 1, 2237, 2837)** (2 is not a quartic
residue mod 2753; (2237/2753) = (2837/2753) = -1; both helpers = 5 mod 8) lies in the found local images at 2, at
2753 (odd-pattern construction, tuple (p,1,e,e)), at 2237 and 2837 (near-cancellation construction, patterns 0010
and 0001) and at every prime <= 20,000 (996 places with a nontrivial target, all with an explicit point;
`tcheck_2753_20000.txt`).
Also re-checked with the same program: T = (5233,1,1,1) at every prime <= 3000 (118 nontrivial places) and
T = (73*89*113, 1, 1, 1) at every prime <= 1000 (found by `selmer_search.py`, the only odd-kappa tuples supported on
<= 3 primes of a 14-prime pool that pass every prime <= 199).

## Remark: all edge ratios of one square carry the same corner class (01:32)
With gamma1 = alpha' conj(beta') = x + iy, |gamma1| = E: (E+x)(E-x) = y^2, so (z2+z4)^2+(z8+z6)^2 and
(z2-z4)^2+(z8-z6)^2 have the same square class, and with Finding 1 all four ratios (z2 +- z4):(z8 +- z6) have
m^2+n^2 in one class up to a factor 2; the rotations and reflections of the square permute these. So "the corner law
for every edge ratio of one square" is the single statement t_a t_b in {1, 2} (mod squares).

## Comparison with the single-ratio data (COMPLETE.md section 7)
Per ratio: at an odd prime q of m^2+n^2 the four-form curve has points of first order for q >= 17 (Theorem C list),
so q = 1 (mod 8) dividing m^2+n^2 once is not excluded by q itself; there, too, the centre is what kills q = 5 (mod 8)
(Lean `edge_norm` uses the diagonal/centre forms) -- L1 is the same fact on V. What excludes a ratio in section 7 is
the good primes (rows R, N, E of Theorem C', and the four-class descent with good primes <= 150/181; test 6: bad
primes alone leave tuples for 101 of 997 and 836 of 8,739 ratios). On V the ratio is not fixed: the local image at a
good l is the union over all l-adic ratios: it contains (e,1,1,1) (a corner class that is a non-residue at l) at every
l = +-1 (mod 8) up to 10^6 except the Lean primes 7, 31, 47 (where t_a = t_b is forced) and 23, 89 (only "not
found"); for l = 1 (mod 8) the 8 unit tuples with t_d = t_e are in the image by the L1/L2 construction; the samplers
find 10 to 16 of the 16 unit tuples at the other primes <= 200 sampled. So the V-level (joint) descent sees
strictly less than the union of the single-ratio descents, not more: the joint structure adds L2 and the parity law,
and nothing at the primes = 1 (mod 8) with (2/p)_4 = 1.

## The Lean p = 5 (mod 8) mechanism and p = 1 (mod 8)
`IsMSS.edge_norm` -> `no_point_of_five_mod_eight`: the centre gives p | U^2+V^2, then the corner m^2V^2+n^2U^2 is
-2 n^2 V^2 (mod p), and -2 is a non-residue. In the joint coordinates this is L1: in the odd pattern every corner is
2e^2 = iota e^2 times a square. At p = 1 (mod 8) the character is trivial and L1 says the corners are then squares
with no further condition; the first non-trivial symbol in the joint setting is the quartic character of 2 (L2), which
only ties the diagonal classes to the edge classes and enters the parity law. So the mechanism does not extend to
p = 1 (mod 8), with or without the second ratio.

## What would be needed (not attempted)
- An obstruction that is not a local condition on V: (a) Brauer-Manin on the twists V_T, T = (p,1,1,1) (the
  quaternion algebras (kappa, t_b t_d) etc. used for the parity law are the obvious algebraic classes; they give
  nothing for lambda_p = 1); (b) a second 2-descent on V_T (eta_b, eta_d, eta_e are squares there; at p the next
  local symbols should be octic characters of 2 and of units, so Chebotarev again leaves admissible p -- expected,
  not computed); (c) ratio-dependent good primes as in the single-ratio descent, i.e. a statement uniform in the
  ratio that is not of local-global type on V; (d) the fibre laws of `moon_tower.md`.
- For Finding 4/6 as a theorem: a person reading L2 and the Weil/specialisation step of Finding 6 (the large-l bound
  itself is now there); deciding whether (e,1,1,1) occurs at l = 23. For Finding 5: proofs of the 2-adic image and of
  the observed rule (i).

## Finding 4, extended (01:33)
- `sel_check_5233_100000.txt`: T = (5233,1,1,1) has an explicit local point at every prime l <= 100,000: 2,405 places
  needed a search ((5233/l) = -1, l = +-1 mod 8), all found.
- **Proof for all l = 1 (mod 8)** (L1 and L2 do not need the odd pattern, only v(X) v(Y) != 0): take v(a1) = 2 with
  unit part a non-residue and b1 = 1 if lambda_l = -1, or a1 a non-residue unit and v(b1) = 2 if lambda_l = 1; the point
  exists by L1 and has tuple (e, 1, 1, 1) by L2. Checked (`even_check.py`): 794 even-pattern points at 20 primes
  = 1 (mod 8), 0 failures of L1/L2; the (e,1,1,1) witness built at all 20. Together with the trivial square at
  l = +-3 (mod 8) and where (p/l) = 1, the only places not covered by a proof are l = 7 (mod 8) with (p/l) = -1,
  computed to 100,000. (L2 is a proof sketch by an AI model; nobody has read it.)

## Scripts and outputs (all in `<workspace>/next/push/corner/`, each labelled "Written with Claude")
- `identity.py` (Groebner check of the product identity; class identity on 4,000 rational points),
  `identity2.py` (N(rho) vs N(h_prim), 82,944 pairs).
- `local_lemma.py` (L1: exact Gaussian-integer test, 321,536 cases; p-adic test, 18 primes).
- `odd_point.py` (L1 + L2 in the odd pattern, explicit p-adic squares, 10 primes), `even_check.py` (L1 + L2 in the
  even pattern with v(X)v(Y) != 0, and the (e,1,1,1) witness at 20 primes = 1 mod 8).
- `localimg.py`, `show_split.py`, `show_inert.py` (first samplers: split model and Lucas form),
  `circimg.py` (circle-chart sampler), `verify_all.py` (circle charts with every point rebuilt and checked),
  `verify17.py`, `lean_cmp.py` (17-adic points against the Lean G1 forms), `build_cache.py` -> `cache_a.json`,
  `cache_b.json` (found local images at 32 primes), `target.py` -> `target_3_200.txt`, `target_201_400.txt`.
- `sel_check.py` -> `sel_check_5233.txt`, `sel_check_5233_10000.txt`, `sel_check_5233_100000.txt` (and json);
  `sel_check7.py` -> `sel_check7_5233_400000.txt`, `sel_check7_5233_1000000.txt` (l = 7 mod 8 only, beyond 100,000).
- `tcheck.py` (any tuple T, all primes <= B and the primes of T; near-cancellation and odd-pattern constructions;
  output `tcheck_2753_20000.txt`), `selmer_search.py`, `lam_minus.py`, `law_test.py`.
- `c5.py` (the genus-5 curve C5: (e,1,1,1) at every l = +-1 mod 8 up to 200,000 except the listed small primes;
  character statistics), `smooth_fl.py` (exact local images at inert primes by enumerating F_l-points), `c5_check.py` (C5 points rebuilt as l-adic squares at 11 primes, classes recomputed with the
  generic class function: 34 points, 0 inconsistencies).
- Outputs of samplers: `img_inert7.txt`, `img_split1.txt`, `cache_a.txt`, `cache_b.txt`.

## Checked / not checked
Checked: the product identity (symbolic); class identities (exact rationals and ~38,000 rebuilt l-adic points); L1
(exact, 321,536 cases; p-adic, 5,257 samples); L1/L2 on 2,193 explicit p-adic magic squares of squares at 30 primes;
consistency with the Lean laws at 7, 17, 31, 47 (including the explanation of the 17-adic points with
17^2 | m^2+n^2); every local point used as a witness is rebuilt and its eight line sums checked; the derived parity
law against 23,916 locally admissible tuples.
Not checked / not proved: L2 is a proof sketch (leading terms; the four sign cases argued by symmetry); the found local
images are lower bounds, so "not found" (e.g. (e,1,1,1) at 23, 89) is not "impossible"; the 2-adic image and the
rule (i) of Finding 5 are observed, not proved; the large-l step (Finding 6) is a hand argument (Weil + specialisation)
not read by anyone; only the descent by the four circle classes was examined (other unramified covers of V,
and Brauer-Manin obstructions, were not); no literature search beyond the sources already cited in the repository;
nobody has read this.

## Finding 4, extended again (01:37)
`sel_check7.py` (only l = 7 mod 8 with (5233/l) = -1; l = 1 mod 8 is covered by the L1/L2 construction for every l):
l in (100,000, 400,000]: 3,039 places, l in (400,000, 1,000,000]: 5,579 places; an explicit l-adic magic square of
squares with tuple (e,1,1,1) found at every one (`sel_check7_5233_400000.txt`, `sel_check7_5233_1000000.txt`).
So T = (5233, 1, 1, 1) is in the found local image at every place l <= 10^6, at 5233, at 2 and at infinity.

## Finding 6 (01:46): the large-l step, by a genus-5 curve inside V -- T = (p,1,1,1) is in the Selmer set
C5 = {a = b in the Lucas form}: entries 1+x, 1-2x, 1+x / 1, 1, 1 / 1-x, 1+2x, 1-x (e = 1), a curve of genus 5
((Z/2)^4-cover of the x-line branched at +-1, +-1/2, infinity). On C5, z4 = z6 = 1 gives t_b = 1, and z3 = z1,
z7 = z9 give t_e = t_d; so C5 carries tuples (t_a, 1, t_d, t_d), t_a = 2+z2+z8, t_d = 2+z9+z1 (classes mod <sq, 2>).
- Computed (`c5.py`): for every prime l = +-1 (mod 8) with 7 <= l <= 200,000 (8,977 primes) there is x in F_l with
  1+-x, 1+-2x nonzero squares, chi(t_a) = -1, chi(t_d) = +1, except l = 7, 17, 23, 31, 47, 73, 89, 113, 151, 193. Such an
  x lifts (all four roots are simple units, Hensel) to an l-adic magic square of squares with tuple (e, 1, 1, 1).
  The exceptions are covered otherwise: 17, 41, 73, 113, 151, 193 by explicit sampled points (`target_3_200.txt`), 89
  (and every l = 1 mod 8) by the L1/L2 construction (`even_check.py`, explicit witness); 7, 31, 47 are impossible
  (Lean); at 23 it is impossible too (exhaustive F_23 enumeration below).
- Weil bound (argument by an AI model, not formalised): the double covers w^2 = f of C5, f in {t_a, t_d, t_a t_d}, are
  pull-backs of the Kummer cover of the circle, so ramified at most at the 8 points over x = infinity: genus <= 13.
  With <= 48 excluded points (over +-1, +-1/2, infinity, and the zeros x = 0 of t_a, t_d),
  #{good P in C5(F_l) with chi(t_a) = -1, chi(t_d) = 1} >= (l - 118 sqrt(l) - 335)/4 > 0 for l > 14,590, provided no f is
  a constant times a square over F_l-bar. Non-squareness: all four sign patterns occur with near-equal frequency at
  l = 1009, 10007, 99991 (e.g. 1582/1534/1558/1541 at 99991), so no f is a constant times a square there, hence over
  Q-bar, hence (specialisation of 2-torsion, good reduction for l >= 5) at every l >= 5. Since 14,590 < 200,000, the
  computation and the bound together cover every l.
**Statement (Tier D: L2 is a proof sketch; the Weil/specialisation step is a standard argument written by an AI
model; nobody has read it).** For every prime p = 1 (mod 8) with 2 a quartic residue mod p and
(p/7) = (p/23) = (p/31) = (p/47) = 1, the tuple T = (p, 1, 1, 1) lies in the local image of the four-circle descent
on V at every place (at p by L1/L2; at 2, infinity, l = +-3 mod 8 and where (p/l) = 1 by the trivial square; at the
other l by the computations and the bound above). The smallest such p are 3761, 5233, 12377, 12497, 14249, ...;
`tcheck.py 3761,1,1,1 3000`: explicit witnesses at all 115 nontrivial places <= 3000 and at 3761. These p have positive
density (Chebotarev). A rational point of the twist V_T would be a magic square of squares whose corner class is p,
i.e. a counterexample to the corner law; so **the four-circle (joint) descent on V cannot prove the corner law**, and
in particular cannot do so uniformly at p = 1 (mod 8). (The condition at 23 is only because (e,1,1,1) was not found
there; the enumeration below shows it is impossible at 23, so the condition is needed for this T.)

## Exact local images at the inert primes 7, 23, 31, 47, 71 (01:50)
At an inert l every point of V(Q_l) with e = 1 has its four circle points in S^1(Z_l), and the class of each is
determined by its reduction mod l (c(eta) = 2(1 + Re eta) is a unit unless eta = -1 mod l, and then c(eta) = c(-eta)
= 1). So the local image is contained in the set of class tuples of F_l-points, and contains those of smooth
F_l-points (Hensel). `smooth_fl.py` enumerates all F_l-points (circle coordinates): at 7, 31, 47 both sets are
{1111, ee1e, eee1}; at 23 both are {1111, 1eee, e1ee, ee1e, eee1}; at 71 both are the 11 tuples the samplers found.
So these images are exact, they agree with the samplers, and **(e,1,1,1) is impossible at 7, 23, 31, 47**: the
condition (p/23) = 1 in Finding 6 is necessary for T = (p,1,1,1) (and 23 joins 7, 31, 47 as a prime where t_a = t_b is
forced unless t_d = t_e = e: at 23 the corner class can be a non-residue, but only together with t_d = t_e = e).
