> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push_lawAB.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 ac7a14a61fb1f3c1…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. rev010_B SHOULD 10: "Not uniform" should cite M4-H: if Schinzel's Hypothesis H holds, law A fails on the fake Selmer set of infinitely many fibres, so no local or first-descent argument can prove it (applied in `LEDGER.md`).

# Push on laws A and B (the product laws of the fibre descent on F_tau)

Written with Claude (an AI model). Tier D. No claim of novelty. Nothing sent or pushed. Work folder:
`<workspace>/next/push/lawAB/`. Report appended as work proceeds (times UTC, approximate).

## VERDICT (final; data updated to r <= 1000 at the end of the session)
**Not uniform.** [rev010_B SHOULD 10, added by INT010: if Schinzel's Hypothesis H holds, law A fails on the fake Selmer set of infinitely many fibres (round 16's M4-H), so no local or first-descent argument can prove it.] Laws A and B are NOT forced by the bad primes alone, for a stable positive proportion of tau
(A: 8-11%, B: 7-8% of fibres in every range of r up to 1000; 30,770 of 202,861 fibres need more). What IS uniform,
with short hand proofs (by an AI model, not read by a person; Tier D):
1. **Local lemmas (Proposition L, section "Local lemmas").** At p = 2 and the odd primes of s1 s2 N W:
   e = d1 d2 = ab (mod +-squares); at p = 2 and the odd primes of ab N W: f = d3 d4 = 1. At the primes of ab the class
   e/ab, and at the primes q = +-1 mod 8 of s1 s2 the class f, are free (rows of COMPLETE.md's Theorem C, of which the
   pair is a refinement: Theorem C's class is D = 2ef). Checked by exact p-adic computation at 72,747 points (92 tau,
   all bad primes <= 3000): 0 classes outside the table, every class of every row seen.
2. **Criterion.** g_A = e/core|ab| and g_B = f solve explicit F2 systems in Legendre symbols; if both have only the
   trivial solution, A and B hold on F_tau. In elementary terms: **A(tau) <=> |s1^2-s2^2| / gcd(s1^2-s2^2, t1 t2) is a
   square; B(tau) <=> gcd(s1 s2, t1^2-t2^2) is a square** (t1, t2 primitive).
3. **Per fibre (computer-assisted): A and B hold on every F_tau with tau primitive, 0 < s < r <= 1000, r-s odd
   (202,861 fibres)**: the criterion settles 172,091; the other 30,770 are finished by 1-4 good primes p = 1 mod 4,
   all <= 337 (pair images at good primes from the F_p points of the smooth model). **No fibre where A or B fails to
   be forced (0 of 202,861).** This uses only the lemmas proved here (not the law at 5), PARI factorizations with
   every prime certified, and code not reviewed by a person.
The obstruction to uniformity is structural in the sense of COMPLETE.md section 7: reciprocity makes some
conditions automatic (e.g. N or W prime gives no condition on g_B), the remaining Legendre symbols are unrelated,
and the residual classes are removed only by small good primes whose effect depends on tau mod p (here up to p of
a few thousand, the fibre having genus 49). The smallest extra hypothesis found that makes the argument go through
is the per-fibre statement itself, "the pair descent on F_tau is sharp" (for each tau a finite computation; by the
Weil bound for the genus-193 twists, good primes above about 1.5e5 cannot help -- argued, not checked). For the
closing step only A'(tau): "e != 1 on F_tau" plus B is needed; A' is forced by the bad primes on 98.8% of fibres
(r <= 300) but not uniformly either (e.g. tau = 180 + 143 i needs B(tau) and the good prime 97).
No novelty is claimed; the methods are the classical 2-descent with norms, as in the repository.

## 01:05 Setup
Forms in x = t1/t2 with a = s1+s2, b = s1-s2 (both odd, coprime), A = s1^2-s2^2 = ab, N = N(tau):
C1 = a^2 x^2 + b^2, C2 = b^2 x^2 + a^2, C3 = N^2(x^2+1) + 2A x, C4 = N^2(x^2+1) - 2A x, Wt = x^2+1.
Pair classes e = d1 d2 (law A: e = sqf|ab|), f = d3 d4 (law B: f = 1), both in Q*/(+-Q*^2).
Bad primes: 2 and the primes of s1, s2, a, b, N and of the octic W(s1,s2) = s1^8+14 s1^4 s2^4+s2^8 (the pairwise
resultants; Res(C1,C3) etc. give W, as in COMPLETE.md with m = s2, n = s1).

## 01:15 First results (pair-only descent)
- `pairs.py` (projection of the 5-form local images of `fibre_selmer.py`, copied from the tower folder, to the pair
  (e, f) = (d1 d2, d3 d4) in Q_p*/(+-Q_p*^2)); `classify.py` aggregates the pair images at bad primes by prime type.
- r <= 13 (37 fibres, bad primes <= 5000 and good primes < 200): the pair-only Selmer set is {(sqf|ab|, 1)} on all 37
  (A and B forced). With bad primes only: B forced on 37/37, A forced on 33/37; not forced: (9,4), (10,7), (12,1),
  (13,10) (one extra class each; good primes < 200 remove it).
- Observed pair images at bad primes, relative to the degenerate pair (e/e0, f), e0 = sqf|ab| (all 37 fibres):
  | prime p | image of (e/e0, f) |
  |---|---|
  | 2 | {(1,1)} |
  | odd p dividing N or W(s1,s2) | {(1,1)} |
  | p | ab (then p = +-1 mod 8 automatically, since a^2+b^2 = 2N^2) | f = 1; e/e0 in {1,p} (p = 7 mod 8), all of Gamma_p (p = 1 mod 8) |
  | p | s1 s2, odd | e/e0 = 1; f in {1} (p = 3 mod 8, and p = 5), {1,eps} (p = 13 mod 16 seen), {1,p} (p = 7 mod 8), all (p = 1 mod 8) |
  So at each bad prime only one of e, f moves, and the moving one follows the rows of Theorem C (COMPLETE.md); the
  product e f is Theorem C's class (up to the degenerate constant).
- `lawcrit.py`: the resulting F2 criterion (no disc computation): g_A = e/e0 in <primes of ab>, (g_A/p) = 1 at the
  primes p = 1 mod 4 of s1 s2 N W; g_B = f in <primes q | s1 s2, q = +-1 mod 8>, (g_B/p) = 1 at the primes p = 1 mod 4
  of N W ab and at 5 if 5 | s1 s2. It reproduces the disc result for r <= 13 exactly (same 4 fibres).
  r <= 30 (186 fibres): A not forced by bad primes on 17, B not forced on 4 ((24,7), (24,17), (27,14), (28,11)).
  So **neither law is forced by the bad primes alone, uniformly**: both criteria are "random" F2 systems.

## 01:20 Verdict so far (may be refined below)
**Not uniform; proved fibre by fibre (computer-assisted, modulo hand proofs of the local lemmas written here and
not read by a person) for all 4,582 primitive tau with r <= 150.**
- The local images of the pair at the bad primes have a uniform description (table above), and its upper bounds have
  short hand proofs (section "Local lemmas" below). They give, for every tau, an F2 criterion (`lawcrit.py`).
- That criterion alone does NOT force the laws for every tau: r <= 150 (4,582 fibres): A not forced by the bad primes
  on 493 (10.8%), B on 212 (4.6%) (using the law at 5 only when 25 does not divide s1 s2, the proved form of
  Theorem C; 341 without the law at 5 at all). 667 fibres have some extra class.
- On every one of these 667 fibres the extra classes are removed by one to three GOOD primes p = 1 mod 4, the largest
  needed being 137 (`extra.py`, pair images at good primes from the F_p points of the smooth model, `goodimg.py`).
  So on every fibre with r <= 150 laws A and B hold (if the code and the lemmas are right). Most used: 29 (247
  fibres), 17 (175), 37 (130), 41 (66).
- No fibre was found where A or B is not forced (0 of 4,582).
- Structural in the sense of COMPLETE.md section 7: the good-prime images depend only on tau mod p; the bad-prime
  systems are F2 systems whose kernels are non-zero for a positive proportion of tau (no decay seen), so no fixed
  finite set of extra primes is expected to work for all tau.

## 01:35 Local lemmas (hand proofs, by an AI model, not read by a person)
Notation. p a prime, A_p = Q_p (x) Q(i). For z in A_p* with N(z) in Q_p*^2 let kappa(z) in Q_p*/(+-Q_p*^2) be the
class with z in kappa(z) A_p*^2 (COMPLETE.md Lemma 1: it exists and kappa(x+iy) = 2(w+x)); kappa is multiplicative,
kappa(conj z) = kappa(z), kappa(c) = c for c in Q_p*, kappa(i) = 2. At a Q_p-point P = (t1,t2) of F_tau (t1, t2 in
Z_p, not both in pZ_p, the five forms nonzero squares) put e(P) = kappa(Z1 Z2) (= d1 d2) and f(P) = kappa(Z3 Z4)
(= d3 d4); both are unchanged by (t1,t2) -> lambda (t1,t2). Throughout: tau = r+is primitive, r-s odd, s1 s2 ab != 0,
so N, s1, a, b are odd, 4 | s2, and gcd(s1,s2) = gcd(a,b) = gcd(ab, N s1 s2) = 1.

Three facts. (F1) p = 1 mod 4: A_p = Q_p x Q_p by i -> (iota, -iota), z -> (z', z''); if z'z'' is a square then
kappa(z) = class of z' = class of z''; so kappa(z) is the residue symbol of any unit component. (F2) p = 3 mod 4: A_p =
Q_p(i) is unramified, a unit of square norm is a square (a unit of F_{p^2} is a square iff its norm is), so
kappa(z) = p^{v(z)} in {1, p}. (F3) p = 2: 1 + 8u (u in Z_2[i]) is a square in Z_2[i] (Newton, v_{1+i}(8u) >= 6 > 4).

Identities (polynomial, checked by hand and in `ident_lawAB.py`):
  Z1 = a t1 + i b t2,  Z2 = b t1 + i a t2,  Z3 = t1 tau^2 + t2 conj(tau)^2,  Z4 = t1 tau^2 - t2 conj(tau)^2,
  (I1) Z1 Z2 = ab (t1 + i t2)^2 + 4 i s2^2 t1 t2 = ab (t1 - i t2)^2 + 4 i s1^2 t1 t2,
  (I2) Z3 Z4 = tau^4 Wt - 2ab t2^2 = 2ab t1^2 - conj(tau)^4 Wt.

**Proposition L.** At every Q_p-point of F_tau:
 (L1) e = ab (mod +-squares) if p = 2 or p is an odd prime of s1 s2 N W;
 (L2) f = 1 if p = 2 or p is an odd prime of ab N W.
*Proof.* p = 2: Wt is a nonzero square and (t1,t2) is primitive, so exactly one of t1, t2 is even and t1 + i t2 is a
unit of Z_2[i]. By (I1), Z1 Z2 = ab (t1+it2)^2 (1 + 64u) (as 16 | s2^2), a square times ab by (F3). By (I2), if t2 is
even Z3 Z4 = (tau^2 w)^2 (1 + 8u) (w^2 = Wt), if t1 is even Z3 Z4 = -(conj(tau)^2 w)^2 (1 + 8u): squares (-1 = i^2).
 p odd, p | s2 (so ab = s1^2 is a unit square mod p): if p = 3 mod 4, t1 + i t2 is a unit (p does not divide Wt) and
(I1) gives Z1 Z2 = ab (t1+it2)^2 (1 + O(p^2)). If p = 1 mod 4, one of t1 +- iota t2 is a unit (their product is Wt and
(t1,t2) is primitive); the matching component of (I1) is ab (unit)^2 (1 + O(p^2)); conclude by (F1). p | s1: the same
with the second form of (I1).
 p | N (so p = 1 mod 4): choose iota with tau' = r + iota s = 0 mod p; then s1 + iota s2 = tau'^2 = 0, s1 - iota s2 =
tau''^2 a unit, a = (1+iota)s1, b = (1-iota)s1 (mod p), and mod p
  Z1' = (1+iota)s1(t1+t2), Z1'' = (1+iota)s1(t1-t2), Z2' = (1-iota)s1(t1-t2), Z2'' = (1-iota)s1(t1+t2),
  Z3' = t2 tau''^2, Z4' = -t2 tau''^2, Z3'' = Z4'' = t1 tau''^2.
p divides at most one of t1+t2, t1-t2 and at most one of t1, t2; choosing unit components, e = class of
(1+iota)(1-iota)s1^2(t1 -+ t2)^2 = class of 2 = class of ab (ab = 2 s1^2 mod p), and f = class of -t2^2 tau''^4 or of
t1^2 tau''^4, i.e. 1.
 p | ab (then p = +-1 mod 8 because a^2 + b^2 = 2N^2): L2 only. p = 7 mod 8: tau and Wt are units, so by (I2)
Z3 Z4 = tau^4 Wt (1 + O(p)) is a unit and f = 1 by (F2). p = 1 mod 8, p | a: s2 = -s1, tau'^2 = (1-iota)s1,
tau''^2 = (1+iota)s1, and with y' = t1 + iota t2, y'' = t1 - iota t2 (y'y'' = Wt): Z3' = (1-iota)s1 y',
Z4' = (1-iota)s1 y'', Z3'' = (1+iota)s1 y'', Z4'' = (1+iota)s1 y' (mod p). If y', y'' are units, f = class of
(1-iota)^2 s1^2 Wt = class of -2 iota Wt = 1 ((1-iota)^2 = -2 iota, Wt a square); if p | y', f = class of
Z3'' Z4' = (1+iota)(1-iota) s1^2 y''^2, the class of 2, which is 1 as p = 1 mod 8; if p | y'' the same with Z3' Z4''.
p | b: the same with (1+iota) and (1-iota) exchanged.
 p | W (p does not divide 2 s1 s2 ab N; W = (s1^4 - s2^4)^2 + 16 s1^4 s2^4, so p = 1 mod 4). With J1 = s1^2 - 2 s1 s2
- s2^2, J2 = s1^2 + 2 s1 s2 - s2^2 one has 4W = (N^4 + J1^2)(N^4 + J2^2) (s1 = 3, s2 = 4: 1586 * 914 / 4 = 362401 = W),
and p divides exactly one factor (their difference is J1^2 - J2^2 = -8 s1 s2 ab). Put c = (s1 + iota s2)/a,
c~ = (s1 - iota s2)/b (units; c c~ = N^2/(ab)). Expanding the 2x2 determinants: if N^2 + iota J1 = 0 mod p, then mod p
  Z4' = c Z1',  Z3' = c Z1'',  Z3'' = c~ Z2',  Z4'' = c~ Z2''        (configuration R1);
if N^2 + iota J2 = 0 mod p, then  Z3' = c Z1', Z4' = c Z1'', Z3'' = c~ Z2'', Z4'' = c~ Z2'   (configuration R2)
(each determinant is +- N^2 + iota J or a multiple of it by +-iota). The four roots of Z1', Z1'', Z2', Z2'' are
distinct mod p (p does not divide ab s1 s2 N), so at most one of these vanishes at the point. Take R1. If none
vanishes: C4 square and (F1) give chi(c Z1') = chi(c~ Z2''), so e = chi(Z1' Z2'') = chi(c c~) = chi(ab), and
f = chi(Z3' Z4') = chi(c^2 Z1' Z1'') = chi(C1) = 1. If Z1' (and Z4') vanish: C3 gives chi(c Z1'') = chi(c~ Z2'), so
e = chi(Z1'' Z2') = chi(ab), and f = chi(Z3' Z4'') = chi(c c~) chi(Z1'' Z2'') = chi(ab)^2 = 1 (chi(Z2'') = chi(Z2')
by C2). The other three cases and R2 are the same with the roles of C3 and C4 (and of ' and '') exchanged. QED

**Support and law E for the pair.** For an odd p not dividing ab, Z1 and Z2 have a unit component (p = 1 mod 4) or
are units (p = 3 mod 4: p | Z1 forces p | a t1, p | b t2), so v_p(e) is even; likewise v_p(f) is even for p odd
not dividing s1 s2. So g_A := e/(sqf|ab|) and g_B := f are supported on the odd primes of ab and of s1 s2 (L1, L2 at 2
give even 2-valuation). If v_p(f) is odd for p | s1 s2, then p divides t1 + t2 or t1 - t2 (else Z3, Z4 are units mod
p: Z3 = i s2 (t1-t2), Z4 = i s2 (t1+t2) if p | s1; Z3 = s1(t1+t2), Z4 = s1(t1-t2) if p | s2), and then
C1 = a^2 t1^2 + b^2 t2^2 = 2 s^2 t1^2 (mod p) with s = s2 or s1 a unit, so 2 is a square mod p: p = +-1 mod 8.
(The law at 5 of Theorem C, which needs D = 2ef, the class of COMPLETE.md, is NOT used in the main run below.)

**Criterion (consequence).** For every rational point of F_tau: g_A is a product of primes of ab, g_B a product of
primes q = +-1 mod 8 of s1 s2, (g_A/p) = 1 at every prime p = 1 mod 4 of s1 s2 N W, and (g_B/p) = 1 at every prime
p = 1 mod 4 of ab N W (at p = 3 mod 4 the unit conditions are empty modulo +-). If these F2 systems have only the
trivial solution, laws A and B hold on F_tau. At a good prime p (not dividing 2 s1 s2 ab N W) the pair class of a
p-adic point is the residue class at its reduction, so the image is read off the F_p points of the smooth model
(`goodimg.py`); that gives further conditions, which depend only on tau mod p.
(Identification check: with alpha_0 = i conj(Z3), alpha_8 = Z4, alpha_L = -2i Z2, alpha_U = 2i Z1 (corner-law pairs at
m = s2, n = s1, u = t1+t2, v = t1-t2), Theorem C's class is D = kappa(prod alpha) = 2 e f. So at each bad prime
Theorem C's single class splits into the two pair classes, and only one of them moves.)

## 01:45 Checks of the local lemmas and of the criterion
- `ident_lawAB.py` (sympy): (I1), (I2), the norms, 4W = (N^4+J1^2)(N^4+J2^2), J1^2 - J2^2 = -8 s1 s2 ab, the eight
  determinants of the configurations R1, R2 (each is +-1 or +-iota times N^2 + iota J1, resp. N^2 + iota J2, modulo
  iota^2 + 1), the constants c, c~, and the corner-law identification alpha_0 = i conj(Z3), alpha_8 = Z4,
  alpha_L = -2i Z2, alpha_U = 2i Z1: 27 identities + 4, all true.
- `padic_check.py` (independent of the disc code: exact p-adic square tests and PARI p-adic square roots at integer
  points, random and planted near the p-adic roots of the forms and of t1, t1 +- t2, both charts): 12 random tau with
  9,243 points, and 80 random tau (r <= 120, bad primes <= 3000) with 63,504 points: **0 classes outside the table**;
  every class of every row of the table occurs (lower bounds seen, incl. p = 5 with and without 25 | s1 s2).
- `compare.py`: the criterion with the same primes as the exact disc computations (bad primes <= 5000, primes with
  undetermined discs dropped) against `classify.py` for all 186 fibres r <= 30: same verdict on 185; on (17,8)
  (25 | s1) the disc images are smaller than the table at p = 5 (law at 5 holds there too); never the other way
  (0 violations of "table = upper bound").
- Planted degenerate classes: the pair (e0, 1) is in every image (bad primes by the table; at good primes it was
  never missing for any residue tau mod p, p = 1 mod 4 <= 409, `goodrows.py`).
- Forged classes: every candidate (g_A, g_B) != (1, 1) is a forged class; the criterion + good primes refused all of
  them on every fibre computed.

## 01:50 Data: how far the bad primes go, and the good primes that finish
Main run WITHOUT the law at 5 (so only the lemmas proved above are used); primes of N, W, s1, s2, a, b fully
factored by PARI, every prime certified by `isprime` (`lawcrit.py ... nolaw5 prove`).
| r range | fibres | A not forced by bad primes | B not forced | either |
|---|---|---|---|---|
| 2-50 | 518 | 49 (9.5%) | 36 (6.9%) | 79 |
| 51-100 | 1522 | 155 (10.2%) | 127 (8.3%) | 259 |
| 101-150 | 2542 | 289 (11.4%) | 178 (7.0%) | 435 |
| 151-200 | 3574 | 318 (8.9%) | 281 (7.9%) | 556 |
| 201-250 | 4551 | 428 (9.4%) | 358 (7.9%) | 724 |
| 251-300 | 5574 | 506 (9.1%) | 435 (7.8%) | 871 |
Kernel dimensions over r <= 300 (18,281 fibres): dim K_A = 0/1/2/3 for 16,536/1,671/73/1; dim K_B = 0/1/2/3 for
16,866/1,314/95/6. No decay with r: the failure of the bad primes is a positive proportion, as for the criterion of
CLASS.md (185 of 306 degenerate ratios).
Good primes (`extra.py`): every one of the 2,924 fibres with an extra class (773 with r <= 150, 2,151 with
151 <= r <= 300) is finished by 1 to 4 good primes p = 1 mod 4; the largest needed is 157 for r <= 150 and 241 for
r <= 300 (r <= 300: 1 prime for 1,896 + ..., see `extra_*.txt`). With the law at 5 (Theorem C, 25 not dividing
s1 s2) the counts for r <= 150 are 493 / 212 and the largest good prime 137.
**Unresolved fibres: 0 of 18,281** (r <= 300). So, if the code and the lemmas are right, laws A and B hold on every
fibre F_tau with tau primitive, 0 < s < r <= 300, r - s odd (computer-assisted, fibre by fibre).

Good-prime images (`goodrows.py`, all residues tau mod p): at every p = 1 mod 4 from 17 to 409 most residues have a
restricted pair image (e.g. p = 409: 272 of 384 good residues), and the residues where (e/e0, f) = (nonres, 1) is
missing are 30-50% of all. Random samples (`goodrows_sample.py`, 25 residues each): restricted 3/25 at p = 1009, 1/25
at 2017, 0/25 at 4001, 8009, 16001. So, unlike COMPLETE.md section 7 (rows only up to 617 for a genus-17 curve), the
good primes of this genus-49 curve restrict the pair up to a few thousand: they are point-count accidents of a curve
with few F_p-points (about p/32 values of x make the five forms squares), not laws; which ones act depends on tau mod p.

## 02:00 LaTeX-ready text (the part that is proved for every tau, and the per-fibre theorem)
```latex
\paragraph{Setting.} Let $\tau=r+is$ with $\gcd(r,s)=1$, $r\not\equiv s \pmod 2$, $\tau^2=s_1+is_2$,
$s_1s_2(s_1^2-s_2^2)\neq0$; put $a=s_1+s_2$, $b=s_1-s_2$, $N=r^2+s^2$, $W=s_1^8+14s_1^4s_2^4+s_2^8$, and
$Z_1=at_1+ibt_2$, $Z_2=bt_1+iat_2$, $Z_3=t_1\tau^2+t_2\bar\tau^2$, $Z_4=t_1\tau^2-t_2\bar\tau^2$, $W_t=t_1^2+t_2^2$.
$F_\tau$: the curve on which $N(Z_1),\dots,N(Z_4),W_t$ are squares. For a field $K\supseteq\mathbb Q$ and
$z\in (K\otimes\mathbb Q(i))^\times$ with $N(z)\in K^{\times2}$ let $\kappa(z)\in K^\times/\pm K^{\times2}$ be the
class with $z\in\kappa(z)\,(K\otimes\mathbb Q(i))^{\times2}$. For a point $P$ put $e(P)=\kappa(Z_1Z_2)$,
$f(P)=\kappa(Z_3Z_4)$. \textbf{Law A}: $e=|ab|$; \textbf{Law B}: $f=1$.

\begin{lemma}[identities]
$Z_1Z_2=ab(t_1+it_2)^2+4is_2^2t_1t_2=ab(t_1-it_2)^2+4is_1^2t_1t_2$ and
$Z_3Z_4=\tau^4W_t-2ab\,t_2^2=2ab\,t_1^2-\bar\tau^4W_t$.
\end{lemma}

\begin{proposition}[local images at the bad primes]
Let $P\in F_\tau(\mathbb Q_p)$. (L1) If $p=2$ or $p\mid s_1s_2NW$ then $e(P)=ab$ in
$\mathbb Q_p^\times/\pm\mathbb Q_p^{\times2}$. (L2) If $p=2$ or $p\mid abNW$ then $f(P)=1$.
(S) $v_p(e/ab)$ is even unless $p\mid ab$, and $v_p(f)$ is even unless $p\mid s_1s_2$ and $p\equiv\pm1\pmod 8$.
\end{proposition}
\begin{proof}[Proof sketch] Use $\mathbb Q_p\otimes\mathbb Q(i)\cong\mathbb Q_p\times\mathbb Q_p$ for
$p\equiv1\ (4)$, where $\kappa(z)$ is the class of either component, hence the residue symbol of a unit
component; for $p\equiv 3\ (4)$, $\kappa(z)=p^{v(z)}$; for $p=2$, $1+8\mathbb Z_2[i]\subseteq\mathbb Z_2[i]^{\times2}$.
$p=2$ and $p\mid s_1s_2$: the identities. $p\mid N$: the components of $Z_j$ modulo $p$ are explicit multiples of
$t_1\pm t_2$, $t_1$, $t_2$ (choose $\iota$ with $r+\iota s\equiv0$). $p\mid ab$: modulo $p$ the components of
$Z_3,Z_4$ are $(1\mp\iota)s_1(t_1\pm\iota t_2)$, and $(1-\iota)^2=-2\iota$, $(1+\iota)(1-\iota)=2$, $2$ a square
as $p\equiv1\ (8)$. $p\mid W$: $4W=(N^4+J_1^2)(N^4+J_2^2)$, $J_{1,2}=s_1^2\mp2s_1s_2-s_2^2$; modulo $p$ the
components of $Z_3,Z_4$ are $c\,Z_1^{(\cdot)}$ or $\tilde c\,Z_2^{(\cdot)}$ with $c\tilde c=N^2/(ab)$, and the
squareness of $N(Z_j)$ transfers residue symbols between components. (Full text in the report.)
\end{proof}

\begin{corollary}[criterion]
Let $P\in F_\tau(\mathbb Q)$, $g_A=e/|ab|$, $g_B=f$ (squarefree, positive). Then $g_A\mid ab$, every prime factor
$q$ of $g_B$ divides $s_1s_2$ with $q\equiv\pm1\ (8)$, $\left(\frac{g_A}{p}\right)=1$ for every prime
$p\equiv1\ (4)$ dividing $s_1s_2NW$ and $\left(\frac{g_B}{p}\right)=1$ for every prime $p\equiv 1\ (4)$ dividing
$abNW$. If the two $\mathbb F_2$-systems have only the trivial solution, Laws A and B hold on $F_\tau$.
\end{corollary}

\begin{theorem}[computer-assisted, fibre by fibre]
For every $\tau$ as above with $0<s<r\le 1000$ (202{,}861 fibres) Laws A and B hold on $F_\tau(\mathbb Q)$.
\end{theorem}
\begin{proof}[Proof (by computation)] The criterion leaves only $(1,1)$ for 172{,}091 fibres; for the other
30{,}770 the remaining pairs $(g_A,g_B)$ are excluded at 1 to 4 primes $p\equiv1\ (4)$ of good reduction
($p\le 337$), where the image of $(e,f)$ is read off the $\mathbb F_p$-points of the smooth model.
\end{proof}
```

## 02:10 The laws in elementary terms (gcd form)
For z = x + iy in Z[i] with x^2 + y^2 a square, z = g z0 with g = gcd(x, y), z0 primitive of square norm, so
z0 = unit * (Gaussian square) and kappa(z) = core(g) * (1 if x/g is odd, 2 if x/g is even) (`gcd_form.py`: 20,000
random cases, 0 failures). At a point of F_tau with (t1, t2) primitive (Wt square forces one of t1, t2 even), using
gcd(a,b) = gcd(s1,s2) = gcd(t1,t2) = gcd(t1+t2, t1-t2) = 1 and 4 | s2, the parity factors cancel in pairs and
  e = kappa(Z1) kappa(Z2) = core gcd(ab, t1 t2),        f = kappa(Z3) kappa(Z4) = core gcd(s1 s2, t1^2 - t2^2)
(only C1, C2, resp. C3, C4 square are used; checked on the few points of {C1, C2} with |t| <= 400, r <= 13). So
  **Law A(tau): |s1^2 - s2^2| / gcd(s1^2 - s2^2, t1 t2) is a perfect square;**
  **Law B(tau): gcd(s1 s2, t1^2 - t2^2) is a perfect square.**
At a point (tau, sigma) of W (sigma^2 = t1 + i t2, so sigma's "s1, s2" are t1, t2) the four laws involve only
G1 = gcd(s1^2 - s2^2, t1 t2) and G2 = gcd(s1 s2, t1^2 - t2^2): A(tau): |s1^2-s2^2|/G1 = square, B(sigma): G1 = square,
B(tau): G2 = square, A(sigma): |t1^2-t2^2|/G2 = square. The closing step is then visible directly: A(tau) and
B(sigma) make |s1^2 - s2^2| a square (Fermat), B(tau) and A(sigma) make |t1^2 - t2^2| a square.
In these terms the criterion says: the primes q of ab with v_q(ab) - v_q(G1) odd (they are the primes of g_A) form a
solution of the F2 system of A, etc. What no local argument gives is that this set is empty.

## 02:20 More data (r <= 500) and the class that matters for the closing step
- r = 301..500 (32,484 fibres; `lawcrit.py 301 500 ... nolaw5 prove`, `extra.py ... 3000`): A not forced by bad
  primes on 2,844 (8.8%), B on 2,621 (8.1%); 5,050 fibres with extra classes, all finished by 1-4 good primes
  <= 277; unresolved 0. **Total r <= 500: 50,765 fibres, 0 unresolved.**
- Which bad primes do the work (`primetypes.py`, r <= 150, 4,582 fibres): A forced using conditions at the primes of
  s1 s2 only: 0 fibres; s1 s2 N: 2,041; s1 s2 N W: 4,089 (all bad primes). B with N only: 1,323; N ab: 2,647;
  N ab W: 4,241. So the octic primes W (the "resultant primes" of the tower report) carry half of the work, and the
  primes of s1 s2 alone never force A: the class g_A = core|ab| (that is, e = 1) satisfies every condition at the
  primes of s1 s2 ((ab/p) = (s1^2/p) or (-s2^2/p)).
- **The closing step needs less than A.** At a point (tau, sigma) of W the classes are e = core G1, f = core G2 (gcd
  section); a contradiction needs [e != 1 on F_tau and B(sigma)] or [B(tau) and f != 1 on F_sigma]. So A can be
  replaced by A'(tau): "e = 1 does not occur on F_tau". At the bad primes e = 1 is excluded iff some prime p = 1 mod 4
  of N W has (ab/p) = -1; for p | N, (ab/p) = (2/p) (so every N with a prime 5 mod 8 does it), and for p | W,
  (ab/p) = (r s (r^2 - s^2)/p) (from (ab)^2 - 2 ab s1 s2 + 4 (s1 s2)^2 = 0 mod p, i.e. ab = (1 +- sqrt(-3)) s1 s2 and
  1 + sqrt(-3) = -2 omega^2; checked at 102,226 octic primes, 0 failures). `closure_class.py`, r <= 300: e = 1
  survives the bad primes on 214 of 18,281 fibres (1.2%); on 213 a good prime <= 557 removes it whatever f is; on
  (180,143) (N = 41 * 1289, g_A = core|ab| = 7*137*463*5647 the only extra class) no good prime < 3000 removes it
  alone, but B(tau) (forced there by the bad primes) plus p = 97 does. So A' is not uniform either.

## 02:25 Task 1 answer on the tower's 216 fibres (r <= 30 and the 30 sampled with 31 <= r <= 80)
Pair-only descent, proved lemmas only (no law at 5): A forced by the bad primes on 198/216, B on 201/216; the other 30
fibres need one or two good primes (all <= 73): (9,4) 17; (10,3) 17; (10,7) 29, 73; (12,1) 37; (13,10) 29; (15,2) 37;
(17,8) 29; (17,16) 29; (18,17) 29; (19,16) 29; (20,3) 29, 53; (20,7) 17, 37; (22,19) 17; (22,21) 17; (24,1) 41;
(24,7) 53; (24,17) 37; (25,8) 29; (25,16) 37; (26,25) 29; (27,14) 17; (27,20) 17; (28,11) 37; (28,13) 29;
(28,19) 17; (29,18) 41; (30,11) 29; (69,22) 37; (73,24) 37; (80,31) 53.
Minimal prime sets: in F2 terms a minimal set of condition primes is a basis of the row space, so its size is the
number of unknown primes (primes of ab for A; primes = +-1 mod 8 of s1 s2 for B), plus p = 2 for the 2-parts; the
choice is not unique. The types needed: the primes of s1 s2 never suffice for A; s1 s2 + N suffices for 45% of
fibres; the octic primes are needed for the rest (`primetypes.py`). For the pair, bad primes are NOT always enough.

## 02:30 The global step: what reciprocity gives, and why it is not enough
The global step is the product formula in its simplest form: a positive squarefree g supported on a set S of
primes is 1 iff its class is trivial at every q in S; the criterion transfers this to residue symbols at the other
bad primes, and Hilbert reciprocity then forces relations among those conditions (the degenerate class always
satisfies them). Checked relations (`python3` snippet in the 02:30 run, r < 120): for every unknown q of the B-system,
Jacobi (q/N) = (q/W) = 1 (4,695 cases, 0 failures; by hand: q | s1 gives N = 2s^2, W = s2^8 mod q, q | s2 gives
N = r^2 or s^2, W = s1^8), so the product of the conditions at the primes of N, and at the primes of W, is
automatic: a prime N or a prime W (to an odd power) gives NO condition on g_B. For the A-system (q | ab),
(q/N) = 1 iff q = +-1 mod 16 (9,076 cases, 0 failures; by hand: q | a gives N = 2s^2(2 -+ sqrt 2) and
2 + sqrt 2 = (2 cos(pi/8))^2), and (q/W) = 1 (W = 16 s1^8 mod q). So the number of independent conditions is about
omega(N) + omega(W) + omega(s1 s2) - 2 for A (fewer for B), against omega(ab) unknowns: when N and W have few prime
factors the system is degenerate, and nothing ties the remaining symbols together. This is the obstruction to a
uniform proof by this descent: it is the same F2 mechanism as CLASS.md's criterion (185 of 306 ratios), now for two
classes, and the residual cases are removed only by small good primes whose action depends on tau mod p.

## 02:40 r = 501..700
48,642 fibres: A not forced by bad primes on 4,092 (8.4%), B on 3,814 (7.8%); dim K_A = 0/1/2/3 for
44,550/3,884/195/13, dim K_B = 0/1/2/3/4 for 44,828/3,448/329/35/2; 7,311 fibres with extra classes, all finished by
1-4 good primes <= 317 (e.g. (697,388) needs 317); unresolved 0. Running totals r <= 700: 99,407 fibres,
15,285 needing good primes, 0 unresolved.

## Scripts (all in `<workspace>/next/push/lawAB/`, each labelled "Written with Claude")
`fibre_selmer.py` (unchanged copy of the tower's disc code), `pairs.py` (pair images from the disc images, pair-only
Selmer set, minimal prime sets), `show_img.py`, `classify.py` (table by prime type, outputs `cls_2_13.json`,
`cls_14_30.{txt,json}`), `compare.py` (criterion vs discs), `lawcrit.py` (F2 criterion; options `nolaw5`, `prove`;
outputs `crit_*.{txt,json}`), `goodimg.py` (good-prime pair images from F_p points), `goodcheck.py` (vs discs: 158
(tau, p), 0 differences), `extra.py` (good primes for the fibres with extra classes; `extra_*.{txt,json}` list for
each such tau the good primes used), `goodrows.py`, `goodrows_sample.py` (good-prime rows; `goodrows_5_420.*`),
`padic_check.py` (exact p-adic test of the table; `padic_12_60_1.txt`, `padic_80_60_2.txt`), `ident_lawAB.py`
(sympy identities), `gcd_form.py` (gcd form), `primetypes.py` (which kinds of bad primes do the work),
`closure_class.py` (the class e = 1), `recip_check.py` (reciprocity relations).

## Checked / not checked
Checked: the identities of the proofs (sympy); the table at bad primes against exact p-adic classes (72,747 points,
92 tau, 0 outside, all classes seen) and against the disc images (186 fibres, criterion = disc verdict on 185, disc
stronger on 1, never weaker); good-prime images against the disc method (158 cases); the degenerate pair is in every
image computed; the gcd form (20,000 random triples; the few points of {C1, C2}); reciprocity relations (13,771 cases);
every prime used in the criterion certified by PARI `isprime`.
Not checked: nobody has read the hand proofs (Proposition L, the support/E lemma, the gcd form); the step "class of
a p-adic point = residue class of a unit component" is standard but written here only in outline; the symmetry
reduction to primitive tau with r - s odd, 0 < s < r is taken from NOTE2; the Weil-bound remark (good primes above
~1.5e5 cannot restrict the pair) is argued, not checked (irreducibility of the genus-193 twists not verified); the
code has not been reviewed; nothing is in Lean; no literature search. The closing step (corner law + A, B + Fermat)
is the tower report's and remains conditional on the corner law and on A, B for ALL tau, which is not proved.

## 02:50 Spot check at larger r, and small remarks
- `compare_big.py 11 8 1500`: 8 random fibres with 300 <= r <= 700, criterion vs exact disc images, both with bad
  primes <= 1500 (undetermined primes dropped on both sides): same verdict on 8/8, 0 violations, the degenerate pair
  never lost.
- 5 and 13 are bad for every tau (5 | s1 s2 (s1^4 - s2^4); 13 | s1 s2 (s1^12 - s2^12) and
  s1^8 + s1^4 s2^4 + s2^8 = W mod 13), so the first possible good prime = 1 mod 4 is 17; the good primes that act
  are the small ones (29, 17, 37, 41, 53 most often).

## 02:55 r = 701..850
47,129 fibres: A not forced by bad primes on 3,948 (8.4%), B on 3,737 (7.9%); 7,089 fibres with extra classes,
all finished by 1-4 good primes <= 257; unresolved 0. **Running total r <= 850: 146,536 fibres, 22,374 needing good
primes, 0 unresolved.** (r = 851..1000 running; appended below if it ends in time.)

## 03:05 r = 851..1000 (final run)
56,325 fibres: A not forced by bad primes on 4,588 (8.1%), B on 4,524 (8.0%); 8,396 fibres with extra classes, all
finished by 1-4 good primes <= 337; unresolved 0. **Total r <= 1000: 202,861 fibres; 30,770 need good primes (all
<= 337); 0 unresolved.** The proportion not settled by the bad primes is flat from r = 50 to r = 1000.
