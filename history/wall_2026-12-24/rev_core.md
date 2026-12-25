Written with Claude (an AI model)

# REV_CORE: hostile review of "the diagnosis" (D-a to D-d)

Run 2026-12-24, from 06:12 UTC (restart after a server restart; nothing from the first 7 minutes was kept) to 06:46 UTC (system clock of the workspace).
Reviewer: agent REV_CORE. Own derivations and own code (the conductor's three scripts were read, not reused). Nothing here is
reviewed by anyone else, and nothing is machine-checked. Status words: PROVED = short elementary proof written out below;
ARGUED = proof sketch by me, or a quoted theorem applied without checking its hypotheses in print; COMPUTED = by the scripts beside
this file; HEURISTIC = density reasoning.

## BOTTOM LINE

- **D-a: HOLDS IN A WEAKER FORM.** The smoothness claims are right (COMPUTED, Jacobian criterion, section 1), and no FINITE set of
  Brauer classes on a class cover that has a smooth rational point can confine the rational points to the trivial locus (ARGUED).
  Not covered: the whole (infinite) Brauer group of the open part, families of classes that change with the fibre (this is what
  Laws N, S, D and the joint test are), and the fibre curves themselves: the smooth rational points of X_e1 and of the class
  (1,1,1,1) cover lie on the degenerate fibre tau = 1, none on a fibre with s != 0.
- **D-b: HOLDS IN A WEAKER FORM.** Reproduced: tau = 4P + i passes the class (1,1,1,1) test at all 80 primes, and exactly so in Q_l
  (sigma = 1 is a Q_l-point because a = b = -1 mod l). But it passes by construction only: the SAME fibre is insoluble in Q_l for
  class (1,1,1,1) at 27 primes l = 1 mod 4 between 1000 and 4889, the first being l = 1021 (COMPUTED, exact l-adic solver). The
  exhibit shows that "80 of 80" is no law; it is not a locally soluble fibre. A stronger exhibit of the same kind does exist
  (COMPUTED, section 2b): with P1 the product of the 609 primes l = 1 mod 4 below 10^4, the fibres tau = 12 P1 + i and 16 P1 + i
  are soluble for class (1,1,1,1) at EVERY prime below 3,000,000. So no test of class (1,1,1,1) at primes below 3·10^6 is a law.
- **D-c: FAILS as stated; survives only as a heuristic.** No fibre with s != 0 on which class (1,1,1,1) is everywhere locally soluble
  is exhibited or proved to exist, and I could not construct one (a certificate would need complete factorisations of two numbers of
  about 150 digits at the least, section 3.5). The two fibres of section 2b are candidates: they are everywhere locally soluble
  if and only if (given the partly proved criterion of 3.4) no prime 5 mod 8 above 10^8 divides four numbers of 2,137 to about
  17,100 digits, which nobody can check; my rough odds for each are 10^-6. What I can state: for every finite set of primes there
  is such a fibre soluble at all of them (PROVED); the conditions at all primes together are explicit (section 3) and sit only at primes l = 1 mod 4; I found no
  parity law that forces a failure; the expected first fibre has r of the order 10^19 to 10^20 (HEURISTIC, rough). The opposite ("every
  fibre with s != 0 is locally obstructed") is not ruled out. Separately, "so no test at any depth" does not follow even from such
  a fibre: for one curve a deeper descent is expected to decide (section 3.6).
- **D-d: FAILS as a statement of necessity; reasonable as an expectation.** Rigorously excluded is only: a finite set of Brauer classes
  on a class cover with a smooth rational point, any fixed finite set of primes for class (1,1,1,1), and (if the coordinator's remark
  is right, section 4: I agree with it, ARGUED) Brauer-Manin and etale-Brauer arguments on the smooth proper models of the
  seven-square and nine-square surfaces. Everything else in D-d is heuristic. Arguments short of "rational points on a surface of
  general type" that stay logically possible are listed in section 5.

**Corrected diagnosis (ten lines).**

1. PROVED (elementary, section 3.1; COMPUTED checks): class (1,1,1,1) on a fibre has no condition at the real place, at 2, or at any prime l = 3 mod 4. All conditions sit at primes l = 1 mod 4.
2. PROVED (section 3.1): at any place, sigma = 1 is a local point of the class (1,1,1,1) cover of the fibre exactly when a and b are local squares in K; so tau = i mod l (first power of l) is enough at l = 1 mod 4, and for any finite set of primes some fibre with s != 0 passes all of them.
3. PROVED (section 3.4): a prime l = 5 mod 8 dividing r^2 - s^2 kills e = 1 on the fibre. COMPUTED + ARGUED (sections 3.4, 2b; 23 + 54 built cases with the exact solver and 8 met on the fibres of 2b): the same for l = 5 mod 8 dividing N(tau) or the octic; above l of about 10^4 these were the ONLY failures seen (one exception at l = 10937); primes dividing rs, a, b did not fail.
4. COMPUTED (sections 2, 2b): the exhibit tau = 4P + i passes the 80 primes below 1000 by construction and fails at 27 primes between 1000 and 4889; it is not an everywhere locally soluble fibre. The fibres 12 P1 + i and 16 P1 + i (P1 = the 609 primes below 10^4) pass every prime below 3·10^6; their status above is unknown. FALSE: "with certainty".
5. HEURISTIC (section 3.5): fibres with s != 0 on which class (1,1,1,1) is everywhere locally soluble should exist, with density about 10^-37 among fibres (so r of order 10^19 to 10^20 for the first); none is known, none can be certified now, and no proof of existence is in sight (it needs prime-factor control of five polynomial values at once).
6. ARGUED (Harari's formal lemma + continuity; section 1): no finite set of Brauer classes on W, X_e1, X_f1, the class (1,1,1,1) cover or a trivial-class cover X_(d1,d2,1,1) can separate the non-trivial points from the trivial ones. NOT covered: infinitely many classes at once, or one class per fibre.
7. ARGUED (section 4, the coordinator's remark, checked): the seven-square and nine-square surfaces are nodal complete intersections with simply connected resolutions; on these proper models etale-Brauer is Brauer-Manin, and it cannot prove "only trivial points" because smooth trivial rational points exist. Class covers are covers branched at nodes, with infinitely many twists.
8. HEURISTIC (58 fibres, master 4.6; not re-examined here): each fixed finite level of local or descent test leaves a remainder at larger height.
9. FALSE as a theorem, HEURISTIC as an expectation: "sieves, descents and reciprocity laws cannot finish". Not excluded: a uniform law on an infinite family of twists (as in the sign -1 theorem), a family of obstructions with one class per fibre, deeper covers that acquire a map to a curve or to an abelian variety of rank 0, or a uniform argument on the fibre curves.
10. The honest sentence: "no argument with a fixed finite set of classes on a cover that contains a trivial point can work (argued), and no fixed finite set of primes can (proved); we expect, but have not shown, that no fixed finite level of tests can work; a proof must supply uniformity in the fibre, and no method we know supplies it."

## 1. D-a: smoothness, and what Harari's lemma gives

**Covers, written out.** Affine cones in the variables r, s, u, v and zeta_j = x_j + i y_j (two scalings, so a surface is a cone of
dimension 4). Fine class cover X_d: Re and Im of Z_j - d_j zeta_j^2 = 0 for j = 1..4 (8 equations, 12 variables). X_e1: Z1 = zeta1^2,
Z2 = zeta2^2, w3^2 = N(Z3), w4^2 = N(Z4) (6 equations, 10 variables). X_f1: the mirror. W: w_j^2 = N(Z_j) (4 equations, 8 variables).

**Jacobian criterion (COMPUTED, exact arithmetic, `da_jac.py`, `out_da_jac.txt`).** Full row rank, so smooth, at:

| cover | point (tau, sigma) | where it lies |
|---|---|---|
| W, X_e1, class (1,1,1,1) | (1, 1) | all Z_j = 1 |
| X_e1 | (1, 2+i), (1, 3+2i) | mirror-trivial curve tau = 1: Z1 = Z2 = sigma^2, Z3 = A, Z4 = B |
| class (1,1,7,1) | (1, 2+i) | the mirror-trivial class of sigma0 = 2+i (A = 7, B = -1 = i^2) |
| X_f1 | (2+i, 1), (3+2i, 1) | trivial curve sigma = 1: Z1 = a, Z2 = b, Z3 = Z4 = tau^2 |
| class (7,1,1,1), class (17,7,1,1) | (2+i, 1), (3+2i, 1) | the trivial class of the fibres tau = 2+i, 3+2i, as surfaces |

Negative controls: (1, 2+i) is not on the class (1,1,1,1) cover; (2+i, 1) is not on X_e1 (a = 7 is not a square in K).
The general reason (PROVED, one line): W is etale over P^1 x P^1 where all N(Z_j) != 0, and a class cover adjoins square roots of
the two components of Z_j, whose product N(Z_j) = w_j^2 is a non-zero square there; so every class cover is etale over W at every
point with all N(Z_j) != 0, and every trivial point with a, b, A, B, N(tau), N(sigma) != 0 is a smooth point of every cover it lies on.

**Which trivial points lie on which cover (PROVED, from the classes given in the task).**
- X_f1 contains the whole curve sigma = 1 (all tau). X_e1 contains the whole curve tau = 1 (all sigma). The swap exchanges them.
- The class (1,1,1,1) cover contains, of the trivial points, only those with T = ±1 and S = ±1 up to rational scalars (tau and
  sigma in {1, i}): a and b, or A and B, both ± squares forces s1 s2 = 0, resp. t1 t2 = 0 (the Fermat argument of master 2.2), and
  at tau or sigma = 1 ± i the Z_j are 2 times squares, with 2 not a square in K.
- The trivial-class cover of a fibre tau0 with s != 0, as a surface, is X_(d1,d2,1,1) with (d1, d2) = (core|a(tau0)|, core|b(tau0)|).
  It contains (tau0, 1), a smooth rational point ON that fibre. It has e = d1 d2 != 1. So D-a does cover it.
- **But:** on a fibre with s != 0 no cover with e = 1 has a known rational point. The smooth rational points of X_e1 sit on the
  degenerate fibre tau = 1. D-a is a statement about surfaces; it does not touch the class-cover curves of a single fibre.

**What Harari's formal lemma gives (ARGUED; quoted from memory, not re-proved).** X a smooth proper model of a cover, U the open
part (trivial locus and bad locus removed), x0 a smooth rational point. (1) A class of Br(X) is locally constant on X(Q_v) and
pairs to 0 with x0, so adelic points of U close to x0 at finitely many places are orthogonal to any finite set of classes of Br(X).
(2) Harari: for a FINITE subset B of Br(U), an adelic point of X orthogonal to B ∩ Br(X) can be changed at places outside any
given finite set into an adelic point of U orthogonal to B. Together: D-a as worded ("any finite set, ramified or not").

**What it does not give.**
- All of Br(U) at once. Br(U)/Br(Q) is infinite; the lemma is for finite subsets, and there is no compactness on U.
- A family of obstructions, one per fibre (classes on the generic fibre that do not come from finitely many classes on an open
  part of the surface). The joint class test and Laws N, S, D are of this kind. D-a says nothing about them.
- Etale-Brauer: for one torsor the same argument applies (take the twist through x0). For all torsors together it needs one
  adelic point that works for all, which is not automatic unless the geometric fundamental group of the proper model is finite
  (on the seven-square and nine-square proper models it is trivial, section 4).

## 2. D-b: the exhibit, rerun

`e1_hensel.py` (`out_e1_hensel.txt`), `e2_exhibit_beyond.py`, `e2b.py` (`out_e2_small.txt`, `out_e2b_k1.txt`), `scan.c`.
P = product of the 80 primes l = 1 mod 4 below 1000 (200 digits), tau = 4P + i.

- Mod l test (some sigma in P^1(F_l) with all eight components a square or 0): passes at 80 of 80; the witness is always sigma = (1 : 0).
  Controls (2,1), (3,2), (208025,147004), (5630393,5152160) fail at 31, 45, 25, 31 of the 80 primes.
- Exact statement at these primes: r = 0 mod l and r != 0 mod l^2, a = b = -1 mod l, and the l-adic solver returns the ball
  sigma = (1 : x), x = 0 mod l, at once at 80 of 80. So the fibre is soluble in Q_l there, with the first power of l.
- **Beyond those primes** (COMPUTED): among the 108,203 primes l = 1 mod 4 in (1000, 3,000,000) there are 27 at which no sigma mod l
  has all eight components non-zero squares; all 27 lie below 4890 (1021, 1069, 1093, 1097, 1153, 1201, 1321, 1489, 1597, 1609, ...,
  3673, 4153, 4729, 4889), and at the 16 of them that I ran, the exact l-adic solver (which also follows non-unit values) says
  insoluble. For tau = 8P + i and 12P + i the first failures are l = 1009 and l = 1021 (solver: insoluble).
- So "passes the test" means: the trivial point sigma = 1 is locally of class (1,1,1,1) at the primes that were put into P.
  It carries no information about any other prime.

### 2b. A stronger exhibit: all primes below 3,000,000 (COMPUTED, `e7_bigP.py`, `e8_c1_check.py`)

P1 = product of the 609 primes l = 1 mod 4 below 10,000 (2136 digits; sha256 of its decimal string starts eaa29efca67ab679).
tau = 4k·P1 + i, k = 1..6. At the 609 primes sigma = 1 is a Q_l-point (a = b = -1 mod l, asserted in the script). At each of
the 107,674 primes l = 1 mod 4 in [10^4, 3·10^6) the scan looks for sigma mod l with all eight components non-zero squares.

| k | primes without a unit solution | primes l = 5 mod 8 in the range dividing (r^2-1)·N(tau)·Q+·Q- |
|---|---|---|
| 1 | 12373, 51157 | 12373, 51157 |
| 2 | 10937, 30781 | 30781 |
| 3 | **none** | none |
| 4 | **none** | none |
| 5 | 2567557 | 2567557 |
| 6 | 10301, 42181, 59509, 607093 | 10301, 42181, 59509, 607093 |

- **tau = 12 P1 + i and tau = 16 P1 + i (r has 2137 and 2138 digits) are soluble for class (1,1,1,1) at every prime below 3,000,000**,
  at 2, at the real place (section 3.1), and at every prime of good reduction above (section 3.2). For these two fibres no prime
  l = 5 mod 8 below 10^8 divides (r^2-1)·N(tau)·Q+·Q- either.
- What is left open for them is exactly criterion C1 of section 3.4 above 10^8: a prime l = 5 mod 8 dividing r - 1, r + 1 (2137
  digits), N(tau) (about 4270 digits) or Q± (about 17,100 digits each) would make the fibre insoluble there. These numbers cannot be
  factored. HEURISTIC, rough: each fibre escapes with probability of order 10^-6 (product of (log 10^8 / log n)^kappa with
  kappa = 1/4, 1/4, 1/2, 1/2, 1/2).
- A test of C1 in the wild: the six fibres have 9 failing primes in the range. Eight of them (10301, 12373, 30781, 42181, 51157,
  59509, 607093, 2567557) are exactly the primes 5 mod 8 in the range that divide (r^2-1)·N(tau)·Q+·Q- (8 of 8 fail; the exact
  solver, run on 7 of them, says insoluble). The ninth, l = 10937 at k = 2, is a prime 1 mod 8 of good reduction (solver:
  insoluble), a late case of the failures of section 3.3. The 7 bad primes 1 mod 8 in the range (types a, N(tau), r^2 - s^2) all pass.

## 3. D-c: what is true

Notation: l = 1 mod 4, iota^2 = -1 in Z_l, K ⊗ Q_l = Q_l x Q_l; T^± = s1 ± iota s2 = (r ± iota s)^2; S^± = (u ± iota v)^2.
The eight components are binary quadratic forms in (u, v): Z1^± = s1 S^± + s2 S^∓, Z2^± = s1 S^± - s2 S^∓,
Z3^± = t1 T^± + t2 T^∓, Z4^± = t1 T^± - t2 T^∓. Class (1,1,1,1) at l: some sigma in P^1(Q_l) with all eight in Q_l^2.
Solver: `local.py` (balls in P^1(Q_l); a ball is rejected when one form has constant non-square class on it, accepted when all
eight have constant square class, split otherwise; both verdicts are rigorous, and no undecided case occurred).

### 3.1 The trivial point, the prime 2, the real place, primes 3 mod 4 (items (i), (ii))

- (PROVED) At sigma = 1: Z1 = a, Z2 = b, Z3 = Z4 = tau^2. So sigma = 1 is a local point of the class (1,1,1,1) cover at a place v
  exactly when a and b are squares in K ⊗ Q_v. It is a smooth point of the (smooth, genus 769) cover curve when s1 s2 a b != 0, so
  there are non-trivial local points next to it.
- Real place: K ⊗ R = C. No condition.
- Prime 2 (PROVED): a = (r+s)^2 - 2s^2 and b = (r-s)^2 - 2s^2 with r - s odd are both = +1 mod 8 (s even) or both = -1 mod 8 (s odd);
  so a, b are ± squares in Q_2 and -1 = i^2. No condition, for every normalized tau. (COMPUTED: 20,000 random tau, 0 exceptions.)
- Primes l = 3 mod 4 (PROVED): K_l is unramified, and a unit is a square iff its norm is a square mod l. If l does not divide ab,
  sigma = 1 works. If l | a (then l = 7 mod 8 and l does not divide b): for any sigma with l not dividing t1 t2, N(Z1) = b^2 t2^2,
  N(Z2) = b^2 t1^2, N(Z3) = N(Z4) = N(tau)^2 N(sigma)^2 mod l, all non-zero squares. Same for l | b. No condition.
  (COMPUTED: 17,587 cases with l < 3000, every l dividing ab included: 0 failures; `e5_misc.py`.)
- Primes l = 1 mod 4 dividing P, tau = 4kP + i (item (i), PROVED + COMPUTED): a = b = -1 mod l, a square; sigma = 1 is a Q_l-point.
  The first power of l is enough (tested with v_l(r) = 1 at l = 5, 13 and at all 80 primes). Nothing about the cusp is needed beyond
  chi_l(a) = chi_l(b) = 1 (242 random cases, solver agrees in all; in the 3 of them with l | N(tau) it needs depth 3 to 5; `e6_trivpt.py`).
- Consequence (PROVED): for any finite set of primes, tau = 4kP' + i with P' the product of its primes l = 1 mod 4 is a fibre with
  s != 0 on which class (1,1,1,1) is soluble at every prime of the set, at 2, at the real place and at all primes 3 mod 4.

### 3.2 Genus and the bound (item (iii))

The eight forms have 16 distinct roots when s1 s2 a b N(tau) octic != 0, so the cover curve of the fibre is the (Z/2)^8 cover of P^1
branched at 16 points: 2g - 2 = 256(-2) + 16·128, **g = 769** (equivalently an etale (Z/2)^4 cover of the genus 49 curve). At a prime
of good reduction the count of F_l-points is at least l + 1 - 1538 sqrt(l) > 0 for **l > 2,365,444** (= 1538^2), and points with
unit values lift trivially. (ARGUED: standard; I did not write out the at most 16·256 boundary points, which move the bound slightly.)
Bad reduction for l = 1 mod 4: l | rs, r^2 - s^2, N(tau), a, b, or Q+ Q- = s1^8 + 14 s1^4 s2^4 + s2^8, where
Q± = p^2 ∓ pq + q^2 with p + iq = tau^4 (PROVED identity; every prime factor of Q± recorded in `out_e4_c1.txt` is 1 or 13 mod 24).

### 3.3 How often a prime fails below the bound (item (iii), COMPUTED, `e5_misc.py`)

300 random normalized tau (r < 10^9), all 1125 primes l = 1 mod 4 below 20000; "fail" = no sigma mod l with all eight components
non-zero squares (for small l this can differ from insolubility in rare non-unit cases; the solver was not run on all of them).

| l in | cases | share failing | share where sigma = 1 works |
|---|---|---|---|
| (4, 30] | 1,200 | 0.643 | 0.273 |
| (30, 100] | 2,100 | 0.671 | 0.214 |
| (100, 250] | 3,900 | 0.585 | 0.249 |
| (250, 500] | 6,000 | 0.504 | 0.234 |
| (500, 1000] | 10,800 | 0.379 | 0.253 |
| (1000, 2000] | 20,100 | 0.210 | 0.250 |
| (2000, 4000] | 36,600 | 0.082 | 0.248 |
| (4000, 8000] | 69,000 | 0.017 | 0.251 |
| (8000, 20000] | 187,800 | 0.0011 | 0.248 |

A random fibre fails at 43 to 88 of these 1125 primes (median 67). On the exhibit fibre, nothing fails between 4889 and 3,000,000.
So failures at good primes die out near l = 10^4, far below the proved bound 2.4·10^6, but they do not stop at 1000.

### 3.4 Exact conditions at primes of bad reduction (item (iv))

Derived, then tabulated with the exact solver on fibres built to have one bad prime l in [9000, 30000], above the range where
good primes still fail (`e3_bad.py`, `out_e3_bad.txt`; 10 cases per type).

| l = 1 mod 4 divides | l = 1 mod 8 | l = 5 mod 8 | status |
|---|---|---|---|
| rs | soluble (5/5) | soluble (5/5) | PROVED: a = b = s1 = ± square mod l, sigma = 1 works |
| r^2 - s^2 | soluble (6/6) | **insoluble** (4/4) | PROVED, both ways (below) |
| N(tau) | soluble (7/7) | **insoluble** (3/3) | ARGUED + COMPUTED |
| a or b (then l = 1 mod 8) | soluble (20/20) | cannot occur | ARGUED + COMPUTED |
| Q+ or Q- | soluble (7/7); chi_l(a) = chi_l(b) = 1 in all 7 | **insoluble** (13/13) | COMPUTED; mechanism ARGUED |

- l | r^2 - s^2 (PROVED). Then s2 = ±2s^2 mod l, a = s2, b = -s2. If l = 1 mod 8, 2 is a square and sigma = 1 works. If l = 5 mod 8:
  for any sigma in P^1(Q_l) one of S^+, S^- is a unit (both non-units would force l | u, v), say S^+; then Z1^- = s1 S^- + s2 S^+ is
  = s2 S^+ mod l, a non-square unit. So Z1 is not a square in K_l for any sigma: e = 1 is insoluble at l, whatever d3, d4.
- l | N(tau), say T^- = 0 mod l (ARGUED). Then Z2^- = iota Z1^+ and Z1^- = -iota Z2^+ mod l, and iota is a square iff l = 1 mod 8.
  For l = 1 mod 8 the reduction is 16 copies of a genus 17 curve over F_l, which has unit points for l above about 1200.
- l | a (ARGUED). Then T^- = iota T^+, Z3^+ = T^+ S^+, Z4^- = iota T^+ S^+, Z1^± = ± iota b t2, Z2^± = b t1 mod l; every constant
  (T^+ = (r + iota s)^2, iota) is a square and what remains is a genus 1 curve.
- l | Q± (ARGUED). The forms become proportional mod l in four pairs (Z1 or Z2 against Z3 or Z4), with constants a/T^± or b/T^±;
  in the solver table every constant has chi = +1 when l = 1 mod 8, and chi = -1 for one of a, b when l = 5 mod 8
  (a on Q+, b on Q-, in all 13 cases). I did not prove this sign rule.
- A second run with l in [20000, 60000], 30 cases per type, gives the same table: N(tau) 10 soluble (1 mod 8) and 20 insoluble
  (5 mod 8); Q± 19 and 41; a, b 60 of 60 soluble; r^2 - s^2 20 and 10; rs 30 of 30 soluble; good reduction 30 of 30 (`out_e3_bad_b.txt`).
  Section 2b gives 8 further cases met without construction, all as predicted.
- This reproduces the "known necessary conditions" of the task and adds: on these samples they are also sufficient above l of about 10^4,
  and primes dividing rs, a, b are harmless.

**Summary criterion (ARGUED + COMPUTED, proved only in part).** Class (1,1,1,1) on the fibre tau is everywhere locally soluble iff
- (C1) no prime l = 5 mod 8 divides (r^2 - s^2) · N(tau) · Q+ · Q-, and
- (C2) the fibre is soluble at each of the finitely many primes l = 1 mod 4 below 2,365,444 (a direct computation per prime;
  in the runs here only l below about 10^4 failed).

### 3.5 Can an everywhere locally soluble fibre be proved to exist? (item (v))

- **No hidden parity law in C1 (COMPUTED, `e4_c1.py`).** Q+ = Q- = 1 mod 8 for all 32,495 normalized tau with r <= 400 (PROVED in one
  line: 8 | 2 s1 s2), so nothing forces a prime 5 mod 8 there. N(tau) = 5 mod 8 exactly when rs = 2 mod 4, which forces a prime
  5 mod 8: fibres with rs = 2 mod 4 are dead for e = 1 (PROVED given the N(tau) row; that row is ARGUED). Among the 16,249 fibres with
  4 | rs, **51 satisfy C1** (0.3%), the first being (52, 5), (55, 52), (65, 48), (85, 52). So C1 is satisfiable.
- **C2 by Chinese remainders needs far more than 80 primes.** By the table in 3.3 one must control the primes l = 1 mod 4 up to
  about 8000 (some 500 primes) to have a fair chance at the rest; then r has well over 1000 digits and Q± have over 10^4 digits.
  C1 cannot be verified for such numbers (it needs their prime factors mod 8).
- **Small examples are not expected either (HEURISTIC).** Multiplying the pass shares of 3.3 over the 1125 primes gives about e^-85,
  i.e. 10^-37 per fibre (300 fibres, independence assumed, rough); the first fibre passing everything is expected near r = 10^19
  to 10^20, where Q± have 150 to 160 digits. A certificate needs their complete factorisation: out of reach in this session.
- **A proof of existence** would need r - s, r + s, N(tau), Q+, Q- to be simultaneously free of primes 5 mod 8 while tau lies in
  prescribed residue classes: a statement of Schinzel / Bateman-Horn type for five forms (degrees 1, 1, 2, 8, 8). I know no
  unconditional method. (One clause can be forced by an identity: tau = x^2 + i y^2 gives N(tau) = x^4 + y^4, whose odd prime factors
  are all 1 mod 8; but then r + s = x^2 + y^2 has to avoid 5 mod 8, and the trick only moves the problem. Not pursued.)
- **Verdict.** "There are fibres with s != 0 on which class (1,1,1,1) is everywhere locally soluble": HEURISTIC (I believe it; the
  density reasoning shows no obstruction). Not proved, not exhibited. "Every fibre with s != 0 has a local obstruction for class
  (1,1,1,1)": not ruled out; it would need a law that C1 and C2 can never hold together, and the data give no hint of one.
  For the other classes (1,1,d3,d4), mirror-trivial or not, I did not redo the analysis.

### 3.6 "At any depth" does not follow

Even with such a fibre in hand, "no local or class test at any depth can close the trivial class" is a non sequitur:
- an everywhere locally soluble class cover of ONE fibre is a curve of genus 769; further descents on it (the next class tests) are
  not blocked by anything said so far, and for a curve of genus at least 2 with no rational point it is a standing conjecture
  (Poonen, Stoll; quoted from memory) that some finite descent proves emptiness. Per fibre, "some depth works" is the expectation;
- what the heuristic supports is the other order of quantifiers: for every FIXED depth, some fibre survives. That is line 8 of
  the corrected diagnosis, and it is heuristic.

## 4. The coordinator's remark (seven-square surface as a Kummer cover): checked

- Arrangement (COMPUTED, `e5_misc.py`): the seven lines c = 0, c ± y1 = 0, c ± y3 = 0, 2c ± (y1 + y3) = 0 have 5 triple points and
  6 double points, no point of higher multiplicity. The nine lines (add 2c ± (y1 - y3) = 0) have 8 triple and 12 double points.
- Equations (PROVED, by inspection): seven (nine) squares of linear forms in three variables satisfy four (six) linear relations,
  which give the four diagonal quadrics stated (six in P^8).
- Nodes (PROVED locally): over a double point the cover is smooth; over a triple point the local equation is z3^2 = z1^2 + z2^2,
  an ordinary node; 8 nodes over each triple point in the seven-square case (40 nodes), 32 over each in the nine-square case (256).
  I checked the rank drop of the Jacobian by hand at the points over (1:1:1) only.
- Topology (ARGUED; standard theorems quoted, not re-proved): a complete intersection of dimension 2 is simply connected even when
  singular (Lefschetz for complete intersections), and a surface with only nodes has a resolution diffeomorphic to a smooth member of
  the same family (simultaneous resolution). So the resolution is simply connected, q = 0, K = O(1) (seven squares) or O(3) (nine
  squares): general type, no etale covers, no map onto a curve of positive genus. I agree with the remark, for both surfaces.
- What it implies. (a) On the smooth proper model, etale-Brauer = Brauer-Manin, and the only invariant is Br of the resolution
  (H^1(Q, Pic), finite, plus a transcendental part, which I did not bound). (b) The model has smooth trivial rational points (for
  example y1 = y3 = 0, all entries equal, off every branch line), so by section 1 no finite set of classes on the proper model can
  prove A+ or the nine-square statement; if Br modulo constants is finite, no Brauer-Manin or etale-Brauer argument on the proper
  model can. This makes that part of D-a and D-d rigorous for these two surfaces, modulo the quoted theorems. (c) The class covers
  are not etale covers of the proper model: they are branched along the exceptional curves of nodes (one abelian cover for each
  "even set" of nodes, so these form a finite 2-group). For covers branched at nodes the Chevalley-Weil argument gives no finite set
  of twists: a rational point p-adically close to a node needs a twist ramified at p. That is why the classes d are unbounded
  (d3 | gcd(A, s2) gcd(B, s1)). (d) Not excluded by any of this: towers of node-branched covers. The first cover can have nodes of
  its own, a non-trivial fundamental group, or q > 0 (for the class (1,1) surface the board reports q = 0; deeper levels are unknown).
- Caveat: I did not verify that W (the Gaussian model with its 4 corner conditions) is a node-branched cover of the nine-square
  surface with the W_k as its twists; the structure fits, the statement is not checked.

## 5. D-d: which arguments are excluded, and how

| kind of argument | status | by what |
|---|---|---|
| a finite set of Brauer classes (ramified along the trivial locus or not) on W, X_e1, X_f1, the class (1,1,1,1) cover, X_(d1,d2,1,1), a mirror-trivial X_(1,1,d3,d4) | excluded, ARGUED | smooth rational point (section 1, COMPUTED) + Harari + continuity |
| Brauer-Manin or etale-Brauer on the proper seven-square / nine-square surface | excluded, ARGUED (finite sets of classes; all of Br if it is finite modulo constants) | section 4 |
| the test "class (1,1,1,1) at the 80 primes below 1000" as a law | excluded, COMPUTED | tau = 4P + i passes it (and fails at l = 1021) |
| class (1,1,1,1) at all primes below 3·10^6 as a law | excluded, COMPUTED | tau = 12 P1 + i, 16 P1 + i (section 2b) |
| any fixed finite set of primes for class (1,1,1,1) | excluded, PROVED | Chinese remainders: tau = i mod every l = 1 mod 4 in the set (section 3.1) |
| all primes together, class (1,1,1,1) (first-level local test on every fibre) | NOT excluded; expected to fail on some fibre, HEURISTIC | section 3.5 |
| a fixed deeper level (descent on the class-cover curves, Cassels-Tate, joint tests) on every fibre | NOT excluded; expected to leave a remainder, HEURISTIC | master 4.6 (58 fibres) |
| a uniform reciprocity law on an infinite family of twists (as for sign -1) | NOT excluded | nothing above speaks to it |
| a family of classes, one per fibre, not coming from finitely many classes on the surface | NOT excluded | Harari's lemma is for finite sets |
| deeper node-branched covers with a map to a curve of genus >= 2 or to an abelian variety of rank 0 | NOT excluded | only the first level (q = 0) is on record |
| uniform control of the fibre curves (a rank 0 quotient for every fibre, uniform Chabauty) | NOT excluded; no known method | the data show ranks and Selmer groups vary |

So "an unconditional proof needs an argument of Bombieri-Lang strength" is an opinion, not a consequence. What is established is
narrower: obstruction theory on a proper model, any finite list of classes on a cover that keeps a trivial point, and any finite
list of primes cannot do it.

## Not done

- No certified everywhere locally soluble fibre; no proof that one exists; no proof that none exists (section 3.5). The two
  candidates of section 2b are undecided above 10^8, and the direct scan for them stops at 3·10^6 (between 3·10^6 and 10^8 only
  divisibility by primes 5 mod 8 was tested, which relies on the criterion of 3.4).
- The joint test over all classes (1,1,d3,d4) was not run on the exhibit fibres: tau = 4P + i has at least 3^37 such classes (one factor 3 for each prime 1 mod 8 below 1000), and
  "class (1,1,1,1) fails at l = 1021" does not say that every class fails there.
- The criterion C1 + C2 is proved only in part: rs and r^2 - s^2 in full; N(tau), a, b, Q± by sketch plus 10 solver cases per type
  with l in [9000, 30000]. Higher powers of a bad prime, two bad types at one prime, and bad primes below 9000 were not tabulated.
  The sign rule at primes dividing Q± (chi_l(a) on Q+, chi_l(b) on Q-) is observed, not proved.
- Classes (1,1,d3,d4) other than (1,1,1,1), in particular the mirror-trivial pairs named in D-c, were not analysed; e = 1 as a whole
  (the genus 193 cover, bound l > 148,996) was not tabulated.
- The Weil bound with boundary points written out; the bound at bad primes (genus of the reduced components).
- Section 4: Br of the resolutions not computed; the link between W, the W_k and the nine-square surface not verified; nodes checked
  by the local model and by hand at one triple point, not by a full singular-locus computation.
- Harari's formal lemma, the Lefschetz and simultaneous-resolution theorems and the conjecture of Poonen and Stoll are quoted from
  memory, without checking the exact hypotheses in print.
- The density 10^-37 comes from 300 random fibres and assumes independence between primes; "r of order 10^19" inherits that.
- The board entry of wall_r3 at 05:30 is not in the board copy I was given (it ends earlier); I worked from the task text.
- No second reader for any derivation here.

## Files (all in <workspace>/outputs/rev_core/)

`local.py` (exact l-adic solver), `scan.c` (unit solutions mod l; compile to /tmp, the output folder does not allow execution),
`e1_hensel.py`, `e2_exhibit_beyond.py`, `e2b.py`, `e3_bad.py`, `e4_c1.py`, `e5_misc.py`, `e6_trivpt.py`, `e7_bigP.py`, `e8_c1_check.py`,
`da_jac.py`, and their `out_*.txt`.
