> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `moon_tower.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 a75f8deb3a5d9370…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. Where this report states the closure as a conditional theorem or a route, `LEDGER.md` (row "The Fermat closure, a remark (surface W)", rev010_B FATAL 1, applied by INT010) and `docs/SURFACE_W.md` §7 replace it; review_closure finding 5 corrects one sentence of the "late finding" (see `reviews/review_closure.md`).

# Moon tower: a 2-cover descent on the fibres F_tau of W (infinite-descent idea)

Written with Claude (an AI model). Tier D. No claim of novelty. Nothing sent or pushed. Work folder:
`<workspace>/next/moonshot/tower/`. (Report appended as work proceeds; verdict first, later sections in the order written; times approximate.)

## Verdict (written 00:50 UTC)
- **Task 1-2 (descent on the fibres): (a) on every fibre computed -- supported by computation.** For all 37 primitive
  tau = r+is, 0<s<r<=13, r-s odd (the 18 with r<=9 asked for, and 19 more), for all 149 with 14<=r<=30, and for a
  seeded random sample of 30 with 31<=r<=80 (216 fibres), the fake 2-Selmer set of the five-form descent on F_tau is
  exactly the set of the two degenerate classes (t1/t2 = infinity, 0). Never strictly larger; no degenerate class
  ever lost (after one bug, below, was fixed). Computed with incomplete prime sets (bad primes <= 5000, good
  p = 1 mod 4 < 200, primes with undetermined discs dropped), which can only enlarge the set, so "= degenerate" is
  a statement about the true fake Selmer set -- if the code is right. Not proved; no person has read anything.
- **The concrete level-2 law (classes force N(sigma) in sq u 2sq): refuted as a descent statement.** The class of
  sigma is ramified on F_tau; for each of 5 fibres tested there are primes l = 1 mod 8 (e.g. 337 for tau = 2+i) with
  l-adic points in an allowed class and v_l(N(sigma)) odd. The descent does forbid l | N(sigma) for most l (a sieve).
  Fibres with N(tau) a square ((4,3), (12,5)) behave like the others.
- **The tower as "infinite 2-divisibility in the circle group": not coherent beyond this level** (degenerate points lift
  to the next cover with a non-trivial next class, g3 = tau). **But it is not needed:** [rev010_B FATAL 1, applied by INT010; it replaces the text from here to the end of this bullet, and supersedes review_closure finding 1's replacement text, which it incorporates]

> **Fermat closure (remark, tier D; not a route).** If the corner law holds and (3') for every non-special tau every
> tuple of the fake 2-Selmer set of F_tau has d1 d2 = |s1^2 - s2^2| and d3 d4 = 1 modulo squares, then every 3x3 magic
> square of squares is degenerate (swap tau <-> sigma, then x^4 - y^4 = z^2). **(3') is false if Schinzel's Hypothesis H
> holds:** in its coordinates, (d0, d8, dL, dU; d4) = (2d3, d4, d2, d1; 2d5), the witnesses of round 16's M4-H
> (`moonshot_m4_m5_scouting/SCOUTING_M4.md` section 2) are (7,1,1,1,1) and (2,14,1,1,2), which keep law B and break law A
> on the fibres tau = (s+1) + is of M4-H's family (four forms: proved given H, Proposition N and LG-1, 4, 5, 6, none
> reviewed; five forms: M4-H^5, an outline). Stated for rational points instead of Selmer sets, (3') is equivalent to
> the conclusion (review_closure, finding 1). So laws A and B, if true, are not consequences of the first 2-descent on
> single fibres.

- **Late finding** (section near the end): {C1..C4} over tau IS the corner-law curve of `docs/COMPLETE.md` at the
  ratio m:n = Im tau^2 : Re tau^2 (m^2+n^2 = N(tau)^2, first degenerate type), and Wt is the centre form. So the
  descent result here largely re-derives the repository's four-class result for degenerate-type ratios (m <= 5000);
  the new piece is only the Fermat closing step.
- Overall: **undecided** for the original problem; **supported** (computation) for "non-degenerate points are forced
  into the degenerate descent classes"; the infinite-descent mechanism is replaced by a one-step closure. [rev010_B FATAL 1, noted by INT010: that closure's hypothesis (3′) is false if Hypothesis H holds; not a route]

## Setup (written 00:25 UTC)
Fixed tau = r+is, tau^2 = s1+i s2. Fibre forms, each a sum of two squares of rational linear forms in (t1,t2):
C1: X=(s1+s2)t1, Y=(s1-s2)t2; C2: X=(s1-s2)t1, Y=(s1+s2)t2; C3: X=s1(t1+t2), Y=s2(t1-t2);
C4: X=s1(t1-t2), Y=s2(t1+t2); Wt: X=t1, Y=t2.  (C3 = N(Z3), Z3 = t1 tau^2 + t2 conj(tau)^2, etc.)
Class of a point: d_j = (w_j + X_j) mod Q*^2 (w_j>0; 2w_j when Y_j=0), (t1,t2) primitive integers.
Since (w+X)(w-X)=Y^2, d_j is a unit at every odd p not dividing det_j: d1,d2 | rad(2(s1^2-s2^2)),
d3,d4 | rad(2 s1 s2), d_w | 2; all d_j > 0 (real place). Locally the sign of w_j is free, so the local
image L_p is closed under d_j -> -d_j per coordinate and under a common unit scaling of (t1,t2).
Degenerate points: (t1,t2)=(1,0): (2|s1+s2|, 2|s1-s2|, 2, 2, 2); (0,1): (|s1-s2|, |s1+s2|, 2, 2, 1).

## Scripts and validation (00:24 UTC)
- `fibre_selmer.py`: local image L_p by p-adic discs (chart (x,1) and (1,py)); a disc is resolved when every N_j has
  determined valuation and square class and w_j +- X_j has determined class; next to a simple zero of one N_j the class
  is that of X_j (w_j is small there); otherwise the disc is split (max depth 12). Undetermined discs are counted
  and reported (if 0, the computed image is the full local image, given the code is right). Global candidates:
  d_j squarefree, positive, supported on rad(2 det_j). Primes used: all bad primes (2, primes of leading
  coefficients, discriminants and pairwise resultants of the five forms) and good primes p = 1 mod 4 below a
  bound (good p = 3 mod 4 give nothing: -1 is a non-square and signs are free).
- `brute_check.py` (independent code: integer grid mod p^k, PARI p-adic sqrt): 16 (tau, p) cases; every class found
  by brute force lies in the disc image (0 missing); the closures agree in 15 cases, in one ((4,1), p=17, k=2) the
  grid sees 4 of the 6 classes of the disc image (grid is only a lower bound). Output `brute_check.txt`.
- Built-in checks in every run: the two degenerate class tuples must survive (reported as `missing`), and all
  other candidates are forged classes that the test may reject.

## Task 1 result (00:36 UTC): fake Selmer set of F_tau = the two degenerate classes, for all 37 tau with r <= 13
`run_all.py 13 200` -> `run_R13_G200.txt`, `sel_R13_G200.json`. Primes used: all bad primes <= 5000 and good
p = 1 mod 4 < 200; bad primes > 5000 (pairwise-resultant primes, listed as `skipped`) were not used. Skipping a
prime can only enlarge the computed set, and every degenerate class is in the true set, so computed = degenerate
implies true fake Selmer set = degenerate (given the code and complete local images: 0 undetermined discs everywhere).
Every one of the 37 fibres (all primitive tau, 0<s<r<=13, r-s odd; this includes r<=9 asked for) gives |Sel| = 2 =
the two degenerate tuples; no degenerate class is missing; 512 to 524,288 candidates per fibre.

### Which primes do the cutting (`killers.py` -> `killers.txt`)
p = 2 alone leaves 8 to 8192 tuples; 2 + the primes of 2 s1 s2 (s1^2-s2^2) (the only primes that can divide a class)
leave 4 to 54; all bad primes <= 5000 (adding resultant primes such as 5, 13, 37, 73, ...) leave 2 for 33 of 37
fibres; for (9,4), (10,9), (12,1), (13,10) good primes p = 1 mod 4 below 200 are also needed (4, 4, 4, 6 -> 2).
So, as for the corner law, the cut is not done by the primes of the classes alone; it uses resultant primes and,
for some fibres, good primes. No uniform (all-tau) proof is in sight from this data.

## What Sel = degenerate means on a fibre (00:37 UTC)
Since 2(w+X)(X+iY) = (w+X+iY)^2, X_j + iY_j = 2 d_j in Q(i)*/Q(i)*^2 (and 2 = i there, -1 a square). So the
fibre result says: every rational point of F_tau with t1+i t2 a Gaussian square has
  Z1 in |s1+s2| Q(i)*^2,  Z2 in |s1-s2| Q(i)*^2,  Z3, Z4 in Q(i)*^2   (the other class: t1+i t2 in i Q(i)*^2).
In both classes the products satisfy
  law A(tau): d1 d2 = |s1^2 - s2^2|  (Z1 Z2 in |s1^2-s2^2| Q(i)*^2),   law B(tau): d3 d4 = 1  (Z3 Z4 in Q(i)*^2).
(Consistency: at the degenerate points (tau=1, sigma) of a special fibre, Z1 Z2 = sigma^4 and Z3 Z4 = t1^2-t2^2, which
is what A(sigma), B(sigma) give on the fibre over sigma.)

## The tower closes at level 2 by Fermat's right-triangle theorem -- conditionally (short argument, not proved formally)
W is symmetric under tau <-> sigma, and the swap sends Z1 <-> Z3, Z2 <-> Z4 exactly (checked by hand from
Z1 = s1 sigma^2 + s2 conj(sigma)^2, Z3 = t1 tau^2 + t2 conj(tau)^2). On the fibre over sigma the forms C3, C4 take
the Gaussian values Z1, Z2. So for a point (tau, sigma) of W:
  A(tau) gives Z1 Z2 = |s1^2 - s2^2| and B(sigma) gives Z1 Z2 = 1 (in Q(i)*/Q(i)*^2),
hence |s1^2 - s2^2| is a positive rational Gaussian square, i.e. a rational square. With s1^2 + s2^2 = N(tau)^2 this
gives s1^4 - s2^4 = +-(square), so by Fermat (x^4 - y^4 = z^2 only with xyz = 0) s1 s2 (s1^2 - s2^2) = 0: tau^2 is on
an axis, tau has angle a multiple of pi/4, the fibre is special and the point degenerate. (Equally A(sigma) + B(tau)
make sigma special.) **So: corner law + "fibre law" (A and B for every non-special primitive parameter) imply that W,
hence the magic square of squares, has only degenerate solutions.** The products only are needed, so the
normalisation (sigma of odd or even norm, unit choices) does not matter: rescaling (t1,t2) by c multiplies Z1 Z2 by c^2.
Status: a short hand argument by an AI model, checked only for consistency on degenerate points; nobody has read it.
The fibre law itself is NOT proved: it is computed for finitely many tau (above), and the cutting primes are not
uniform (resultant primes, and good primes for 4 of 37 fibres), so it is in the same position as the corner law.

### A and B do not come from the genus-1 subcurves (`sublaws.py` -> `sublaws.txt`)
On D12 = {w1^2=C1, w2^2=C2} alone the fake Selmer set of d1 d2 is the single class |s1^2-s2^2| for 16 of 37 tau (two
classes for the other 21); on D34 = {w3^2=C3, w4^2=C4} alone d3 d4 is never forced to 1 (2 to 16 classes; some D34
images incomplete, so these are lower bounds). Laws A and B need the joint five-form descent on the genus-49 fibre.

## Task 2b: the concrete "level-2 law" N(sigma) in sq u 2sq is NOT forced by the classes (`level2.py`, `level2_closed.py`)
The class of sigma itself (whether N(sigma) is a square) is the class of the function w_W + t1 + i t2 = sigma*2Re(sigma)
up to rationals; on F_tau it is ramified (it vanishes to odd order over the zeros x = +-i of Wt), so it is not an
unramified descent class and local conditions cannot force it. Computed: at good l = 1 mod 4 there are l-adic points of
F_tau whose class tuple is the local image of a global Selmer class and with v_l(N(sigma)) odd (points next to x = +-i):
(2,1): l = 337, 1129, 1201; (3,2): 1193, 1433; (4,3): 929, 1049, 1193; (5,2): 761, 881; (12,5): 1217 (l < 1500).
The disc method and an independent closed form (classes at x0 = iota are 2(X_j + iota Y_j)(x0)) give the same lists.
For l < 120 there is no such prime for any of the 37 fibres: the descent does forbid l | N(sigma) for most l
(a strong sieve on N(sigma)), but it is not a law. Likewise nothing distinguishes tau with N(tau) a square
((4,3), (12,5)) from the others: every fibre has Sel = degenerate.

## More validation (00:41 UTC)
- `checks_misc.py`: swap identity Z1(tau,sigma)=Z3(sigma,tau), Z2<->Z4 on 1000 random pairs: 0 failures; degenerate
  classes recomputed from the points (1,0), (0,1) equal the formula; explicit forged tuples rejected.
- `plant_check.py 400` -> `plant_check.txt` (over-rejection test where real points exist): on the genus-1 subsystems
  D12, D34 of 12 fibres, 108 rational points with |t| <= 400 were found, 36 of them with t1 t2 != 0 and some with
  non-degenerate classes (e.g. (15,119) on D34 of (12,5)); every class found lies in the computed Selmer set (0 missing).
- A bug found and fixed on the way: for r >= 14 some primes p | s1 -+ s2 hit the disc cap, and the run then lost a
  degenerate class (the built-in `missing` check caught it). `run_big.py` now drops any prime whose image has
  undetermined discs (this keeps the computed set an upper bound).

## Task 3: the next-level cover, and whether the tower is coherent (00:39 UTC)
Since (a) holds on every fibre computed, every rational point of F_tau (normalised so that t1 + i t2 = sigma^2) lifts
to ONE twist of the unramified (Z/2)^4-cover (the products of pairs of the d_j are unramified on F_tau)
  Y_tau = { Z1 = |s1+s2| g1^2, Z2 = |s1-s2| g2^2, Z3 = g3^2, Z4 = g4^2, t1 + i t2 = sigma^2 },  g_j, sigma in Q(i),
with Z1..Z4 the linear forms in (t1,t2) above (the other class, t1 + i t2 = i sigma^2, is the twist by the second
degenerate tuple). Its fibres again contain degenerate points: (t1,t2) = (1,0) lifts with sigma = 1, g1 = g2 = 1,
g3 = g4 = tau. So a descent cannot empty Y_tau either, and the literal mechanism "every level forces one more
2-divisibility in the circle group" is NOT coherent beyond this level: at the lifted degenerate point g3 = tau, whose
class (N(tau) mod squares) is non-trivial for general tau, and the next class of sigma (N(sigma) mod squares) is
ramified on F_tau and locally unconstrained (Task 2b). What does work is different: level 1 on BOTH fibrations
(laws A at tau and B at sigma) already contradicts Fermat's x^4 - y^4 = z^2, so no further level is needed --
conditional on the fibre law for all non-special tau, which is only computed.

## Table per tau (r <= 13; from `sel_R13_G200.json`, `killers.txt`; columns = size of the candidate set after each group of primes)
| tau | N(tau) | s1, s2 | candidates | after p=2 | after 2+class primes | after all bad <=5000 | final (with good p=1(4)<200) | Sel = degenerate? | degenerate classes (d1,d2,d3,d4,dW) |
|---|---|---|---|---|---|---|---|---|---|
| 2+1i | 5 | 3, 4 | 512 | 8 | 6 | 2 | 2 | yes | [1, 7, 2, 2, 1], [14, 2, 2, 2, 2] |
| 3+2i | 13 | 5, 12 | 8192 | 128 | 4 | 2 | 2 | yes | [7, 17, 2, 2, 1], [34, 14, 2, 2, 2] |
| 4+1i | 17 | 15, 8 | 8192 | 128 | 4 | 2 | 2 | yes | [7, 23, 2, 2, 1], [46, 14, 2, 2, 2] |
| 4+3i | 25 | 7, 24 | 8192 | 128 | 10 | 2 | 2 | yes | [17, 31, 2, 2, 1], [62, 34, 2, 2, 2] |
| 5+2i | 29 | 21, 20 | 8192 | 128 | 6 | 2 | 2 | yes | [1, 41, 2, 2, 1], [82, 2, 2, 2, 2] |
| 5+4i | 41 | 9, 40 | 8192 | 128 | 6 | 2 | 2 | yes | [2, 62, 2, 2, 2], [31, 1, 2, 2, 1] |
| 6+1i | 37 | 35, 12 | 32768 | 512 | 4 | 2 | 2 | yes | [23, 47, 2, 2, 1], [94, 46, 2, 2, 2] |
| 6+5i | 61 | 11, 60 | 32768 | 512 | 6 | 2 | 2 | yes | [1, 71, 2, 2, 1], [142, 2, 2, 2, 2] |
| 7+2i | 53 | 45, 28 | 32768 | 512 | 4 | 2 | 2 | yes | [17, 73, 2, 2, 1], [146, 34, 2, 2, 2] |
| 7+4i | 65 | 33, 56 | 32768 | 512 | 10 | 2 | 2 | yes | [23, 89, 2, 2, 1], [178, 46, 2, 2, 2] |
| 7+6i | 85 | 13, 84 | 32768 | 512 | 4 | 2 | 2 | yes | [71, 97, 2, 2, 1], [194, 142, 2, 2, 2] |
| 8+1i | 65 | 63, 16 | 8192 | 128 | 54 | 2 | 2 | yes | [47, 79, 2, 2, 1], [158, 94, 2, 2, 2] |
| 8+3i | 73 | 55, 48 | 32768 | 512 | 4 | 2 | 2 | yes | [7, 103, 2, 2, 1], [206, 14, 2, 2, 2] |
| 8+5i | 89 | 39, 80 | 131072 | 2048 | 4 | 2 | 2 | yes | [41, 119, 2, 2, 1], [238, 82, 2, 2, 2] |
| 8+7i | 113 | 15, 112 | 32768 | 512 | 4 | 2 | 2 | yes | [97, 127, 2, 2, 1], [254, 194, 2, 2, 2] |
| 9+2i | 85 | 77, 36 | 32768 | 512 | 18 | 2 | 2 | yes | [41, 113, 2, 2, 1], [226, 82, 2, 2, 2] |
| 9+4i | 97 | 65, 72 | 32768 | 512 | 4 | 4 | 2 | yes | [7, 137, 2, 2, 1], [274, 14, 2, 2, 2] |
| 9+8i | 145 | 17, 144 | 32768 | 512 | 18 | 2 | 2 | yes | [127, 161, 2, 2, 1], [322, 254, 2, 2, 2] |
| 10+1i | 101 | 99, 20 | 131072 | 2048 | 10 | 2 | 2 | yes | [79, 119, 2, 2, 1], [238, 158, 2, 2, 2] |
| 10+3i | 109 | 91, 60 | 131072 | 2048 | 4 | 2 | 2 | yes | [31, 151, 2, 2, 1], [302, 62, 2, 2, 2] |
| 10+7i | 149 | 51, 140 | 131072 | 2048 | 10 | 2 | 2 | yes | [89, 191, 2, 2, 1], [382, 178, 2, 2, 2] |
| 10+9i | 181 | 19, 180 | 131072 | 2048 | 18 | 4 | 2 | yes | [161, 199, 2, 2, 1], [398, 322, 2, 2, 2] |
| 11+2i | 125 | 117, 44 | 131072 | 2048 | 12 | 2 | 2 | yes | [73, 161, 2, 2, 1], [322, 146, 2, 2, 2] |
| 11+4i | 137 | 105, 88 | 131072 | 2048 | 4 | 2 | 2 | yes | [17, 193, 2, 2, 1], [386, 34, 2, 2, 2] |
| 11+6i | 157 | 85, 132 | 524288 | 8192 | 4 | 2 | 2 | yes | [47, 217, 2, 2, 1], [434, 94, 2, 2, 2] |
| 11+8i | 185 | 57, 176 | 131072 | 2048 | 18 | 2 | 2 | yes | [119, 233, 2, 2, 1], [466, 238, 2, 2, 2] |
| 11+10i | 221 | 21, 220 | 131072 | 2048 | 10 | 2 | 2 | yes | [199, 241, 2, 2, 1], [482, 398, 2, 2, 2] |
| 12+1i | 145 | 143, 24 | 131072 | 2048 | 8 | 4 | 2 | yes | [119, 167, 2, 2, 1], [334, 238, 2, 2, 2] |
| 12+5i | 169 | 119, 120 | 32768 | 512 | 18 | 2 | 2 | yes | [1, 239, 2, 2, 1], [478, 2, 2, 2, 2] |
| 12+7i | 193 | 95, 168 | 131072 | 2048 | 4 | 2 | 2 | yes | [73, 263, 2, 2, 1], [526, 146, 2, 2, 2] |
| 12+11i | 265 | 23, 264 | 131072 | 2048 | 22 | 2 | 2 | yes | [241, 287, 2, 2, 1], [574, 482, 2, 2, 2] |
| 13+2i | 173 | 165, 52 | 524288 | 8192 | 4 | 2 | 2 | yes | [113, 217, 2, 2, 1], [434, 226, 2, 2, 2] |
| 13+4i | 185 | 153, 104 | 32768 | 512 | 6 | 2 | 2 | yes | [1, 257, 2, 2, 1], [514, 2, 2, 2, 2] |
| 13+6i | 205 | 133, 156 | 131072 | 2048 | 10 | 2 | 2 | yes | [2, 46, 2, 2, 2], [23, 1, 2, 2, 1] |
| 13+8i | 233 | 105, 208 | 131072 | 2048 | 4 | 2 | 2 | yes | [103, 313, 2, 2, 1], [626, 206, 2, 2, 2] |
| 13+10i | 269 | 69, 260 | 524288 | 8192 | 18 | 6 | 2 | yes | [191, 329, 2, 2, 1], [658, 382, 2, 2, 2] |
| 13+12i | 313 | 25, 312 | 131072 | 2048 | 4 | 2 | 2 | yes | [287, 337, 2, 2, 1], [674, 574, 2, 2, 2] |

Larger tau: `run_big.py 14 30 200` (`runbig_14_30.txt`) and a seeded random sample of 30 fibres with 31 <= r <= 80 (`run_sample.py 31 80 1 30` -> `runsample_31_80.txt`): every fibre computed so far has Sel = the two degenerate classes (candidate sets up to 33,554,432). In these runs a prime whose local image has undetermined discs is dropped (listed as `dropped(undet)`/`undet`), which only enlarges the computed set. 3- and 4-form subsystems: no rational point with t1 t2 != 0 and |t| <= 150 exists for r <= 13 (`plant_check3.txt`), so the over-rejection test could only be run on the 2-form subsystems.

## Late finding (00:55 UTC): F_tau is the corner-law curve at a ratio of the first degenerate type
`ident_check.py` (10,000 random integer tests, 0 failures): with u = t1+t2, v = t1-t2, m = s2, n = s1,
  C3 = F0 = m^2 v^2 + n^2 u^2,  C4 = F8 = m^2 u^2 + n^2 v^2,  4 C1 = GU,  4 C2 = GL,  2 Wt = u^2 + v^2
(F0, GL as written in `docs/LAST_PAIR.md` near line 347; F8, GU by the m <-> n symmetry stated there -- not
re-read against the code). So {C1..C4} over tau is the genus-17 curve of the corner law at the ratio
m : n = Im tau^2 : Re tau^2, which has m^2 + n^2 = N(tau)^2 a square (the first degenerate type), and Wt is the
centre form (8e^2 = (m^2+n^2)(u^2+v^2)). W is the union of the corner-law curves over the degenerate-type ratios,
and the degenerate points t1/t2 = 0, oo are u/v = +-1.
Consequences:
- `sublaws2.py` -> `sublaws2.txt`: on {C1..C4} alone (no Wt) laws A and B are forced for all 37 fibres r <= 13;
  A is forced already by {C1, C2, Wt} (37/37), B by {C3, C4, Wt} for 35/37 ((10,3), (13,8) need more).
- So laws A, B are statements about the four-class descent on the corner-law curve at degenerate-type ratios.
  `docs/COMPLETE.md` §7 (literature paragraph) already reports that this four-class descent leaves exactly the classes
  of the degenerate points for all 1,523 degenerate-type ratios with m <= 5000 (programs of `LAST_PAIR.md` §12; not
  re-run here). Read with the identification above, that is laws A and B for every tau with max(|s1|,|s2|) <= 5000,
  i.e. the Task 1 result here is mostly a re-derivation, in W's coordinates, of data the repository has. What is new
  in this report (to our knowledge, not checked against the literature) is only the closing step: A at one edge
  ratio + B at the other (the tau and sigma ratios of the same square) + Fermat's x^4 - y^4 = z^2.
- [review_closure finding 5, applied by INT010; it replaces the original bullet "In the original language: ..."]
  In the original language: in one arrangement a magic square of squares on W has the edge ratios
  (s1-s2):(s1+s2) (m^2+n^2 = 2N(tau)^2) and t1:t2 (m^2+n^2 = N(sigma)^2); the rotated arrangement has their partners
  s1:s2 (N(tau)^2) and (t1-t2):(t1+t2) (2N(sigma)^2). If the four-class descent at the tau-ratio gives d1 d2 =
  |s1^2 - s2^2| and at the sigma-ratio d3 d4 = 1 (on the corner forms of the other fibration), then |s1^2 - s2^2| is
  a square and s1^4 - s2^4 = +-square contradicts Fermat unless the square is degenerate.

## Scripts (all in `<workspace>/next/moonshot/tower/`, each labelled "Written with Claude")
`fibre_selmer.py` (descent, local images by discs), `run_all.py` (r <= 13), `run_big.py` (pruned candidates, drops
incomplete primes), `run_sample.py` (random larger tau), `killers.py`, `killers2.py` (which primes cut),
`brute_check.py` (independent local images), `checks_misc.py` (swap identity, forged and degenerate classes),
`plant_check.py`, `plant_check3.py` (over-rejection tests on subsystems), `sublaws.py`, `sublaws2.py` (laws A, B on
subsystems), `level2.py`, `level2_closed.py` (level-2 law), `ident_check.py` (identification), `make_table.py`.
Outputs: `run_R13_G200.txt`, `sel_R13_G200.json`, `runbig_14_30.txt`, `selbig_14_30_G200.json`, `runsample_31_80.txt`,
`selsample_31_80_1.json`, `killers.txt`, `brute_check.txt`, `plant_check.txt`, `plant_check3.txt`, `sublaws.txt`,
`sublaws2.txt`, `level2_R13.txt`.

## Checked / not checked
Checked: local images against an independent brute force (16 cases), degenerate classes survive everywhere,
forged classes rejected, real points' classes on 2-form subsystems never rejected (36 points with t1 t2 != 0), swap
identity, identification with the corner-law forms (numerically), level-2 lists by two methods.
Not checked: the disc code's branch-point rule is argued, not proved (a disc next to a simple zero has square points);
large bad primes (> 5000) and primes with undetermined discs are not used (safe for "= degenerate", but means the
computed set is only an upper bound); the symmetry reduction to primitive tau of odd norm is taken from NOTE2;
the closing argument has not been read by a person and is not in Lean; no literature search; the repository's
four-class results to m <= 5000 were quoted from COMPLETE.md, not re-run. Section times above are approximate.
