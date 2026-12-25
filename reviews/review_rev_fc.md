Written with Claude (an AI model) for this project (integrator's note by PACKW, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_fc: integrator's note

**Source.** `rev_fc/rev_fc.md` (sha256 `d3110b59de1732f6112e49dc54b3ff41d7f5a3128b8766a582c3e2a04a3cc168`, 18040 bytes); `rev_fc/rev_fc2.md` (sha256 `f5298fc68299b12a80fc1aa7c9ff941d29ab7923833562569a64c64e3d086340`, 16465 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** Report 1 (03:29 to 03:43 UTC, 24 December 2026): J1 (the candidate set of `(d3, d4)` for `e = 1`), J2 (the local joint test) and J3 (the computation on 36 fibres) of census 1. Report 2 (05:15 to 05:34 UTC): trust-base line B9 (the mixed census) for `r <= 79,000`, and the swap class for `r <= 131,000`.

**Applied, and where.** J1 and J2 as the definition of census 1, step 2, with its normalisation remark (§1.0) and its status words ("prose proof, unreviewed"): `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §1. Report 2's scope ("a sample for the all-classes statement, a complete census for the swap class") in `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §2 and the folder README. Its open point "eight more swap fibres below 131,000; a discrepancy to resolve if fc3 covered this range": resolved by the chunk logs: eight of its eleven fibres in `79,001 ... 131,000` are fc3's SURVIVOR fibres in `79,001 ... 118,000` and `125,001 ... 131,000`; the other three (`118399+50864i`, `120363+92980i`, `122810+45681i`) lie in `118,001 ... 125,000`, which fc3 did not run. So the two programs agree on every range both covered (stated in `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §2).

**Not applied, and why.** Nothing.

**Programs.** `reviews/checks/rev_fc/`: `fc_rev.py` (J2, J3; its output on all 8,934 census fibres is the column `surv_fcrev` of the census-1 tables), `controls.py`, `swapcensus.c` (report 2's swap census), `mask.c`. Needs cypari2 and numpy. Bulky outputs not copied.

---

<!-- report: rev_fc.md -->

Written with Claude (an AI model)

# REV_FC: hostile review of the fine-class claim J1 / J2 / J3 (e = 1 on the 36 fibres)

Run 2026-12-24, 03:29 to 03:43 UTC (system clock of the workspace). Reviewer: agent REV_FC. The claim's own implementation was not read;
everything below was derived and programmed from the prose of the claim and the fibre list only.

## BOTTOM LINE

- J1 (algebra): HOLDS. Prose proof by the reviewer (section 1), unreviewed by anyone else; numeric sanity checks agree (0 violations). The normalisation "u - v odd" is essential for part (a) on Z3, Z4 (see 1.0).
- J2 (local test): HOLDS as a necessary condition. Prose proof by the reviewer (section 2), unreviewed; zero components and sigma with l | N(sigma) must be accepted, and the reviewer's program accepts them.
- J3 (computation): HOLDS (computed, by two separately written programs of the reviewer). On each of the 36 fibres every admissible pair (d3, d4) fails at some prime l = 1 mod 4; primes l <= 149 already suffice on every fibre (so "l < 1000" has a wide margin). For tau = 5630393 + 5152160 i the single prime l = 29 kills all 27 pairs (hand-checkable table in section 5).
- Controls: HOLD (computed). (i) 2000 fibres, 158460 tests, 0 failures; (ii) brute force 120/120 pattern sets equal, and a plain second pipeline reproduces J3 fibre by fibre; (iii) mutations behave as they should; (iv) monotone; (v) three planted positive controls, 0 failures, and they do fail under over-rejecting mutations.
- Verdict on the claim: no gap and no discrepancy found. Status words: J1, J2 "prose proof, unreviewed"; J3 "computed, reproduced by a second separately written program of the same reviewer"; nothing is machine-checked in a proof assistant.

## 1. J1, reviewer's own derivation

Notation as in the task. Parities: s1, t1 odd; s2, t2 even; a, b, A, B odd. gcd(s1, s2) = gcd(t1, t2) = 1 (tau, sigma primitive with odd norm), and
gcd(a, b) = gcd(A, B) = 1 (the gcd is odd and divides 2 s1 and 2 s2, resp. 2 t1 and 2 t2).

### 1.0 Normalisation of sigma (a place where a careless statement would break)

The four norm conditions are homogeneous in S. Replacing sigma by (1 + i) sigma gives the exact identities
Z1' = 2i Z2, Z2' = 2i Z1, Z3' = 2 conj(Z4), Z4' = -2 conj(Z3) (checked numerically, 2000 cases, j1_numeric.py).
So "u, v coprime, u - v odd" loses no rational point, and e is unchanged (2i = (1 + i)^2 is a square).
But for sigma with u, v both odd the classes of Z3, Z4 are 2 d4, 2 d3 (2 = i up to squares), i.e. the unit i DOES occur there.
Part (a) is therefore a statement about the normalised sigma only; the Setting of the claim has this normalisation, so the claim is correct as stated.

### 1.1 Part (a) and "d_j captures everything"

Every Z_j is (odd) + i (even) and non-zero: Z1 = a t1 + i b t2, Z2 = b t1 + i a t2, Z3 = A s1 + i B s2, Z4 = B s1 + i A s2.
Let g_j = gcd(Re Z_j, Im Z_j) (odd) and Z_j = g_j Z'_j with Z'_j primitive. N(Z_j) a square implies N(Z'_j) a square.
A primitive Gaussian integer is divisible by no inert prime, by 1 + i at most once, and for each split p by at most one of pi, pi-bar.
With N(Z'_j) a square all exponents are even (and the exponent of 1 + i is 0), so Z'_j = unit * w^2.
N(w) is odd, so w^2 = (x^2 - y^2) + 2xy i is (odd) + i (even), as is Z'_j: the unit is +-1, not +-i.
Hence Z_j = +- d_j (m w)^2 with g_j = d_j m^2, d_j the squarefree part of g_j: odd, positive, uniquely determined.
The three worries of the task:
- an inert prime q to an odd power in Z_j: it is to an odd power in g_j, so q | d_j;
- a split p with pi and pi-bar both to odd powers: v_p(g_j) = min is odd and the excess is even, so p | d_j;
- a split p with pi to an odd and pi-bar to an even power: impossible, v_p(N(Z_j)) = v_pi + v_pi-bar would be odd.
- the prime 2: Z_j is prime to 1 + i. Units: -1 = i^2 is a square, so "+-" is harmless in every later use; i is excluded by parity.
Numeric check: all 286 primitive x + iy with x odd, y even, |x|, |y| <= 400 and square norm are +- squares in Z[i].

### 1.2 Part (b)

With gcd(A, B) = 1 = gcd(s1, s2), comparing valuations prime by prime: g3 = gcd(A s1, B s2) = gcd(A, s2) gcd(B, s1),
g4 = gcd(B s1, A s2) = gcd(B, s2) gcd(A, s1), and gcd(g3, g4) = 1 (each of the four cross cases needs a common prime of A, B or of s1, s2).
So d3 | gcd(A, s2) gcd(B, s1), d4 | gcd(B, s2) gcd(A, s1), gcd(d3, d4) = 1.
A prime p | d3 d4 is odd and divides s1 s2 = 2 r s (r - s)(r + s), hence r s (r - s)(r + s).
It divides A = (u + v)^2 - 2 v^2 or B = (u - v)^2 - 2 v^2; p | v would force p | u; so 2 is a square mod p and p = +-1 mod 8.
The same valuation count for j = 1, 2 gives g1 = gcd(a, t2) gcd(b, t1), g2 = gcd(b, t2) gcd(a, t1), coprime; so d1, d2 are coprime
and e = d1 d2 = 1 (as an integer or as a class) forces d1 = d2 = 1: the "earlier result" is immediate.
Numeric check: 20000 random (tau, sigma), 6875 of them with g3 g4 > 1, 0 violations of all the statements of (b).
The list in J1 is a superset of what can occur, which is the safe direction for an exclusion.

## 2. J2, reviewer's own argument and conventions

Let l = 1 mod 4, l = pi pi-bar, iota^2 = -1 mod l; Z[i]/l = F_l x F_l by i -> (iota, -iota).
A point of class (1, 1, d3, d4) has Z_j = +- d_j w_j^2 in Z[i]. Reducing this identity mod pi and mod pi-bar gives in each component
Z_j = (+-1) d_j (w_j)^2, and -1 is a square in F_l: each component of Z_j is 0 or lies in d_j * (non-zero squares). No smoothness or good reduction is used,
so the statement holds at every l = 1 mod 4, including l dividing a b s1 s2. The point gives (u, v) mod l, not both 0 because gcd(u, v) = 1, and S = sigma^2 mod l.
Conventions of the reviewer's program, each chosen so that the test accepts at least everything a true point produces:
- sigma mod l runs over ALL of P^1(F_l), l + 1 points, including the two isotropic points u = +-iota v (l | N(sigma) can happen for a true point,
  and the reduced identity still holds there); projective is enough because scaling sigma by c scales every Z_j by c^2;
- a zero component is accepted for every class (a true point can have pi | w_j);
- for a pair (d3, d4) the prime l is skipped when l | d3 d4 (as in the claim; one could instead demand Z_j = 0, which would be stronger).
Hence: if for some l no sigma mod l passes, no point of that class exists. The test at l only depends on (chi_l(d3), chi_l(d4)), so per l one computes the set
Ach(l) of achievable sign pairs (eps3, eps4) and a pair (d3, d4) passes l iff (chi_l(d3), chi_l(d4)) is in Ach(l).
Both conventions matter in practice: at l = 29 on tau = 5630393 + 5152160 i the only sigma with Z1, Z2 squares are the two isotropic points (section 5).

## 3. J3, reviewer's computation

Program fc_rev.py (numpy; characters via a table, components via iota). For each fibre: admissible primes = odd primes = +-1 mod 8 dividing r s (r-s)(r+s);
all 3^k assignments (each prime to d3, to d4, to neither); all 80 primes l = 1 mod 4, 5 <= l < 1000. Output out_j3_1000.txt.
L_min = smallest bound such that the primes l <= L_min kill every pair. The last column is a set of primes that kills every pair on its own (greedy, not claimed minimal);
these sets were re-checked with the plain routines (check_greedy.py, out_check_greedy.txt: all confirmed).

| r | s | admissible primes (= +-1 mod 8, dividing r s (r-s)(r+s)) | pairs (d3,d4) | survivors, l < 1000 | L_min | first l killing (1,1) | a sufficient small set of l |
|---|---|---|---|---|---|---|---|
| 208025 | 147004 | 257, 439, 118343 | 27 | 0 | 89 | 17 | 113 |
| 1318292 | 56225 | 73, 97, 991, 4337, 4919 | 243 | 0 | 89 | 29 | 557 |
| 1333163 | 1280060 | 17, 31, 2207, 102551, 153719 | 243 | 0 | 89 | 41 | 149 |
| 1896256 | 465855 | 7, 127, 1609, 2362111 | 81 | 0 | 61 | 17 | 353 |
| 1966640 | 1010911 | 31, 3169, 330839, 955729 | 81 | 0 | 97 | 17 | 353, 137 |
| 2352285 | 559124 | 23, 113, 126583, 1793161 | 81 | 0 | 41 | 17 | 41 |
| 2458781 | 725580 | 17, 1103, 2887 | 27 | 0 | 137 | 41 | 449 |
| 2613195 | 2458504 | 1489 | 3 | 0 | 53 | 17 | 73 |
| 2776887 | 891280 | 31, 199, 857, 18433, 1885607 | 243 | 0 | 73 | 17 | 521 |
| 3049155 | 2121808 | 7, 5639, 13841, 67759 | 81 | 0 | 61 | 29 | 89, 41 |
| 3177480 | 2137993 | 113, 9199, 14951, 26479, 5315473 | 243 | 0 | 29 | 17 | 137, 409 |
| 3212752 | 500045 | 7, 17, 463 | 27 | 0 | 73 | 29 | 113 |
| 3404700 | 103907 | 71, 97, 3583, 49417 | 81 | 0 | 53 | 17 | 73 |
| 3512785 | 76648 | 743, 4831, 381793 | 27 | 0 | 29 | 17 | 157 |
| 3788999 | 382460 | 47, 1471, 1135513 | 27 | 0 | 17 | 17 | 17 |
| 4150120 | 4061749 | 23, 31, 151, 727 | 81 | 0 | 73 | 17 | 397 |
| 4253080 | 1568791 | 7, 17, 191, 224113 | 81 | 0 | 37 | 29 | 137 |
| 4311691 | 1423500 | 7, 73, 353, 2888191 | 81 | 0 | 101 | 17 | 457 |
| 4575255 | 563264 | 305017, 4011991, 5138519 | 27 | 0 | 73 | 17 | 73 |
| 4692155 | 4456476 | 1951, 123791, 235679, 9148631 | 81 | 0 | 89 | 17 | 257, 41 |
| 4716937 | 3790280 | 23, 311, 887, 926657 | 81 | 0 | 73 | 17 | 857 |
| 5215444 | 2660675 | 7, 47, 151, 673, 2417, 100297 | 729 | 0 | 109 | 41 | 313, 577, 613 |
| 5316460 | 1016873 | 17, 241, 1103, 124183 | 81 | 0 | 101 | 41 | 257 |
| 5392608 | 4061495 | 7, 190159, 9454103 | 27 | 0 | 41 | 17 | 41 |
| 5612960 | 3025529 | 7, 23, 409, 487, 1103, 21121, 35081 | 2187 | 0 | 97 | 17 | 89, 281, 349 |
| 5630393 | 5152160 | 7, 7591, 10782553 | 27 | 0 | 29 | 17 | 29 |
| 5817280 | 3045601 | 7, 17, 31, 8862881 | 81 | 0 | 109 | 109 | 149 |
| 6011889 | 3728320 | 191, 311, 31319 | 27 | 0 | 73 | 17 | 97 |
| 6505044 | 1886695 | 7, 23, 31, 7841 | 81 | 0 | 61 | 17 | 193 |
| 6574031 | 584740 | 7, 47, 3169, 77783 | 81 | 0 | 97 | 97 | 97 |
| 6857469 | 2374060 | 7, 23, 727, 881, 20593 | 243 | 0 | 89 | 17 | 197 |
| 6897332 | 4960925 | 23, 73, 79, 2399, 4943, 58679 | 729 | 0 | 109 | 29 | 353 |
| 6975515 | 1420068 | 7, 17, 47, 73, 409, 9103, 1199369 | 2187 | 0 | 149 | 61 | 401, 457 |
| 7002060 | 6158689 | 7, 47, 191, 98953, 6158689 | 243 | 0 | 53 | 41 | 233, 137 |
| 7235020 | 353313 | 7, 70919 | 9 | 0 | 41 | 41 | 193 |
| 7425080 | 2375101 | 223, 257, 10463, 459089 | 81 | 0 | 17 | 17 | 17 |

Total surviving pairs over the 36 fibres: 0. Largest L_min: 149 (fibre 6975515, 1420068). 3^k ranges from 3 to 2187.

Second pipeline (brute.py j3; no numpy, no iota, no character table: squares of Z[i]/l listed as a set, all (u, v) != (0, 0) enumerated, pairs by itertools,
factoring by trial division), primes l < 200: same admissible primes, same number of pairs, 0 survivors and the same L_min on all 36 fibres (out_brute_j3.txt).

Consistency with the premise: on each of the 36 fibres and each l < 1000 some sigma mod l does have Z1, Z2 squares with Z3, Z4 in some integer classes
(no single prime kills e = 1 irrespective of (d3, d4)); the exclusion really comes from the compatibility of (d3, d4) with the patterns.

Extras not asked for (computed): (1) if EVERY odd prime dividing r s (r-s)(r+s) is admitted (the "+-1 mod 8" clause dropped; up to 3^12 = 531441 pairs per fibre),
still 0 survivors on all 36 fibres (robust.py, out_robust.txt). (2) if the class of Z3, of Z4, or of both is taken as i d instead of d, still 0 survivors (out_controls_vc.txt).
So the J3 verdict does not hinge on the mod 8 clause of J1(b) nor on J1(a) for Z3, Z4.

## 4. Controls

(i) Trivial point sigma = 1, class (core|a|, core|b|, 1, 1), general (d1, d2, d3, d4) test: 1000 random fibres with r <= 300 and 1000 with r <= 7.5e6,
all l = 1 mod 4 below 1000 not dividing d1 d2: 158460 tests, 0 failures (out_control_i.txt).

(ii) Brute force (brute.py, written separately, different method): 10 fibres (6 small, 4 from the list) x 12 primes l <= 101, full 16-pattern sets for general (d1..d4):
120 cases, 0 mismatches (out_brute.txt). Plus the second J3 pipeline of section 3.

(iii) Mutations (out_mut.txt; J3 = fibres with survivors / surviving pairs over the 36 fibres; controls on 300 fibres or plants):

| mutation | J3 survivors | control (i) failures | control (v-b) failures | control (v-a) failures |
|---|---|---|---|---|
| none | 0 fibres / 0 pairs | 0 / 23775 | 0 / 23115 | 0 / 23009 |
| drop the Z2 condition | 8 fibres / 23 pairs | 0 | 0 | not run |
| drop Z1 and Z2 conditions | 36 fibres / 1876 pairs | 0 | 0 | not run |
| class i*d3 for Z3 | 0 / 0 | 6053 / 23775 (300 of 300 fibres) | 4899 / 23026 | not run |
| zero components rejected | 0 / 0 | 234 / 23775 (169 of 300 fibres) | 663 / 23115 | 28 / 23009 |
| isotropic sigma (l divides N(sigma)) excluded | 0 / 0 | 0 | 280 / 23115 | 247 / 23009 |

Reading: weakening the test (dropping Z2) revives pairs on 8 fibres, so the Z2 condition is needed for J3 as stated; wrong-unit and over-rejecting variants
are caught by the positive controls (the isotropic one only by the planted controls, which is why control (i) alone would not have been enough).

(iv) Monotonicity: survivors recomputed from scratch for bounds 30, 50, 75, 100, 150, 200, 500, 1000, 2000; the alive sets are nested on all 36 fibres
and are empty from bound 150 on (out_mono.txt).

(v) Positive controls of the reviewer's design (out_controls_v.txt, out_controls_vc.txt):
- (v-a) random sigma on random true fibres; the classes are the Gaussian squarefree parts of the actual Z_j (PARI factorisation in Z[i], unit included), and the test
  asks for the local characters of those classes: 1500 points (r <= 60, |u|, |v| <= 40) + 300 larger ones, 137911 tests, 0 failures; 151 of the tests had a zero component
  and 1819 had l | N(sigma), so the delicate cases were exercised. The Gaussian routine agrees with the integer routine on 6400 integer-class cases.
- (v-b) planted point of prescribed integer class for the 8-coefficient system Z1 = c1 t1 + i c2 t2, ..., Z4 = c7 B + i c8 A (the fibre is the special case
  c = (a, b, b, a, s1, s2, s1, s2), same code): 1500 plants with d1 = d2 = 1 (115318 tests) and 1500 with general d1..d4 (114575 tests), 0 failures.
- (v-c) the whole J3 pipeline, pair enumeration included, on synthetic integer systems with a planted class (1, 1, d3, d4): the planted pair survives in 400 of 400,
  and in 396 of 400 it is the only survivor (so the pipeline neither kills a true pair nor is it powerless).

## 5. Hand-checkable example: tau = 5630393 + 5152160 i at l = 29

Admissible primes 7, 7591, 10782553; they are 7, 22, 5 mod 29, all squares mod 29 (6^2, 14^2, 11^2). So every admissible (d3, d4) has (chi(d3), chi(d4)) = (+, +) at 29.
Table of all 30 sigma in P^1(F_29) (example29.py):

```
l = 29, iota = 12; r = 14, s = 20, s1 = 28, s2 = 9, a = 8, b = 19 (mod 29)
non-zero squares mod 29: [1, 4, 5, 6, 7, 9, 13, 16, 20, 22, 23, 24, 25, 28]
characters of the admissible primes mod 29: {7: '+', 7591: '+', 10782553: '+'} residues {7: 7, 7591: 22, 10782553: 5}
(u:v) | t1 t2 A B | chi of Z1+ Z1- Z2+ Z2- | Z3+ Z3- Z4+ Z4- | Z1,Z2 squares?
(1: 0) |  1  0  1  1 | - - - - | + + + + |
(1: 1) |  0  2  2 27 | - - - - | - - - - |
(1: 2) | 26  4  1 22 | - - - + | - + + - |
(1: 3) | 21  6 27 15 | + - - - | - + + - |
(1: 4) | 14  8 22  6 | + + - + | - - - + |
(1: 5) |  5 10 15 24 | 0 + - + | + - + + |
(1: 6) | 23 12  6 11 | + 0 + - | + + + - |
(1: 7) | 10 14 24 25 | + + - + | - - - + |
(1: 8) | 24 16 11  8 | - + + + | - + + + |
(1: 9) |  7 18 25 18 | + - + 0 | + - - - |
(1:10) | 17 20  8 26 | - + - - | + - - + |
(1:11) | 25 22 18  3 | + - + + | + + - + |
(1:12) |  2 24 26  7 | + + + + | + + - - | YES
(1:13) |  6 26  3  9 | - + 0 + | - - + - |
(1:14) |  8 28  7  9 | - - - + | - + + - |
(1:15) |  8  1  9  7 | - - + - | + - - + |
(1:16) |  6  3  9  3 | + - + 0 | + - - - |
(1:17) |  2  5  7 26 | + + + + | - - + + | YES
(1:18) | 25  7  3 18 | - + + + | - + + + |
(1:19) | 17  9 26  8 | + - - - | - + + - |
(1:20) |  7 11 18 25 | - + 0 + | - - + - |
(1:21) | 24 13  8 11 | + - + + | + + - + |
(1:22) | 10 15 25 24 | + + + - | - + - - |
(1:23) | 23 17 11  6 | 0 + - + | + - + + |
(1:24) |  5 19 24 15 | + 0 + - | + + + - |
(1:25) | 14 21  6 22 | + + + - | - + - - |
(1:26) | 21 23 15 27 | - + - - | + - - + |
(1:27) | 26 25 22  1 | - - + - | + - - + |
(1:28) |  0 27 27  2 | - - - - | - - - - |
(0: 1) | 28  0 28 28 | - - - - | + + + + |
```

Only (1:12) and (1:17) have Z1 and Z2 square in both components (they are the isotropic points, 1 + 12^2 = 145 = 5 * 29), with (Z3, Z4) classes (+, -) and (-, +).
(+, +) does not occur, so no point of class (1, 1, d3, d4) exists on this fibre, for any admissible (d3, d4): one prime, no Cassels-Tate pairing needed.
Row (1:0) is the trivial point: class (-, -, +, +), as it must be (a = 8, b = 19 are non-squares mod 29).

## 6. Observation (not investigated)

Over the 36 fibres and 80 primes the set of achievable (eps3, eps4) for d1 = d2 = 1 is {(+,+), (-,-)} in 822 cases and {(+,-), (-,+)} in 729 cases of 2880
(and all four patterns in 697): at many l the test only sees chi_l(d3 d4). This suggests an algebraic relation among the four classes; it was not pursued here.

## Not done

- The claim's own program was not read or run; this review confirms the prose claim, not that program's correctness.
- The premise was taken as given: that these 36 are all fibres with r <= 7.5e6 passing the single-prime tests for e = 1 up to 20000, and that
  tau = 5630393 + 5152160 i passes the 2-Selmer level and needed Cassels-Tate before. Only the weak consistency check of section 3 was made (l < 1000).
- J1 and J2 are prose proofs by one reviewer; no second reader, no formal (Lean) check. J3 is "computed"; no kernel-checked certificate was produced
  (the per-fibre killing sets in the table would be natural certificate data).
- Primes l = 3 mod 4 and l = 2 were not used; l | d3 d4 is skipped rather than exploited.
- Nothing was pushed, published or sent anywhere.

## Files (all in <workspace>/rev_fc/)

fc_rev.py (main program), brute.py (brute force and second pipeline), controls.py, robust.py, check_greedy.py, j1_numeric.py, example29.py;
outputs out_j3_1000.txt, out_brute.txt, out_brute_j3.txt, out_control_i.txt, out_mut.txt, out_mono.txt, out_controls_v.txt, out_controls_vc.txt,
out_robust.txt, out_check_greedy.txt, out_j1_numeric.txt, out_example29.txt.

---

<!-- report: rev_fc2.md -->

Written with Claude (an AI model)

# REV_FC second task: hostile review of trust-base line B9 (all fine classes, r <= 79,000)

Run 2026-12-24, 05:15 to 05:34 UTC (system clock of the workspace). Reviewer: agent REV_FC. The claim's program was not read; everything here is
written from the prose of the claim. Assumption about "W": all tau = r + s i with r > s > 0 coprime and r - s odd.

## BOTTOM LINE

- Verdict: no discrepancy with B9 found. What is checked is a SAMPLE for the all-classes statement and a COMPLETE census for the swap-class statement.
- Algebra for (d1, d2) (task 1): HOLDS (prose proof by the reviewer, unreviewed). d1 = core(gcd(a,t2) gcd(b,t1)), d2 = core(gcd(b,t2) gcd(a,t1)), odd, positive, coprime, unit +-1.
  "Each prime of a b to d1, to d2 or to neither" is complete, provided ALL primes of a b are used (also those dividing a or b to an even power).
- B9 on the 11 listed fibres: HOLDS (computed). Survivors at l < 1000 are exactly the trivial class and the swap class; at l < 2700 only the trivial class
  (the swap class dies at a prime between 1013 and 1709, always a prime = 5 mod 8).
- B9(b), "exactly these fibres", for the swap class: HOLDS for all r <= 79,000 (computed, complete census by a second program of a different kind, swapcensus.c:
  1,560,250,000 pairs (r, s) examined, exactly the 11 listed fibres found, each confirmed by the full all-classes program).
- B9, "no other class survives", all classes: HOLDS on every fibre tested (computed): 93,988 fibres = 11 listed + all 18,281 fibres with r <= 300
  + all 65,696 fibres with r in {20000, 20001, 50000, 79000} + 10,000 random with r <= 79,000. On each, the survivor set is exactly {trivial} (plus swap on the 11).
  This is about 0.007 % of the roughly 1.26e9 fibres with r <= 79,000; for the rest the all-classes statement REMAINS SINGLE-PROGRAM.
- Controls: HOLD (computed): trivial class present on all fibres; pruned enumerator equals a plain enumeration (681 fibres) and a direct matrix enumeration
  (322 cases, up to 14,348,907 classes); planted classes returned 400/400; three mutations create exactly the predicted survivors.
- Extra, outside the range of B9: for 79,000 < r <= 131,000 the swap census finds 11 fibres, not 3: the three named by the conductor
  (83524+80951i, 108419+36204i, 130478+51275i) and eight more (section 4). All 11 die at l < 2700.

## 1. Which (d1, d2) can occur (task 1)

Setting and normalisation as in rev_fc.md (sigma primitive, u - v odd). a, b odd, gcd(a, b) = 1, gcd(t1, t2) = 1, t1 odd, t2 even.
Z1 = a t1 + i b t2, Z2 = b t1 + i a t2 are (odd) + i (even), so by rev_fc.md 1.1 the unit is +-1 and d_j = squarefree part of g_j = gcd(Re Z_j, Im Z_j), odd and positive.
Valuation count (as for g3, g4): g1 = gcd(a t1, b t2) = gcd(a, t2) gcd(b, t1), g2 = gcd(b t1, a t2) = gcd(b, t2) gcd(a, t1), gcd(g1, g2) = 1
(numeric check in j1_numeric.py of the first review: 20000 random cases, 0 violations). Consequences:
- every prime of d1 d2 divides a b; d1, d2 coprime; the prime 2 never occurs; no unit i;
- a prime p | a is in d1 iff min(v_p(a), v_p(t2)) is odd, in d2 iff min(v_p(a), v_p(t1)) is odd, never in both (gcd(t1, t2) = 1), and in neither in the generic case
  p not dividing t1 t2; a prime p | b likewise with t1, t2 exchanged. All three options are a priori possible for every prime of a b, and nothing else is possible:
  the enumeration "each prime of a b to d1, to d2 or to neither" is COMPLETE (a superset of what occurs).
- Trap (the dangerous direction): the primes must be those of a b, not those of core|a| core|b|. If p^2 | a and p || t2 then p | d1 although p does not divide core|a|.
  The reviewer's program uses all primes of a b; the claim's prose ("primes dividing a b") is the complete version. Whether the claim's PROGRAM does this was not checked (not read).
- gcd(a b, s1 s2) = 1, so the primes on the e-side (d1, d2) and on the f-side (d3, d4) are disjoint; the two sides can be enumerated independently.
- All primes of a b are = +-1 mod 8 automatically (a = (r + s)^2 - 2 s^2, b = (r - s)^2 - 2 s^2, and p | s would force p | r), so no mod 8 clause is needed on the e-side.
- For sigma with u, v both odd the class is (d2, d1, 2 d4, 2 d3) of the normalised point (rev_fc.md 1.0); odd classes with unit 1 are complete for normalised sigma, which is all that is needed.
- The trivial class is the class of sigma = 1: g1 = |a|, g2 = |b|, Z3 = Z4 = tau^2. It passes every local test because it is the class of an actual point.

## 2. The reviewer's program (task 2)

mask.c (C, 60 lines of logic): for a fibre and every prime l = 1 mod 4 below the bound, the 16-bit mask of achievable sign patterns (eps1..eps4) over all sigma in P^1(F_l),
zero components accepted, isotropic sigma included (the conventions proved safe in rev_fc.md section 2). Checked against the numpy routine of the first review
(itself checked against brute force): 39,680 (fibre, l) cases up to l < 2700, 0 mismatches.
fc2.py: classes = (assignment of the primes of a b to d1 / d2 / neither) x (assignment of the primes = +-1 mod 8 of r s (r-s)(r+s) to d3 / d4 / neither);
l is skipped for a class when l | d1 d2 d3 d4. Pruning is exact, not heuristic: an e-side pair (d1, d2) is dropped only if at some l no (eps3, eps4) at all completes it
(and l is not an f-side prime), likewise on the f-side; all remaining (e, f) pairs are then tested exactly at every l.

## 3. Results (task 3)

### 3.1 The listed fibres (out2_listed.txt, out2_swap_firstfail.txt)

| fibre | primes of a b | f-side primes | classes | survivors l < 1000 | survivors l < 2700 | first l at which the swap class fails |
|---|---|---|---|---|---|---|
| 28843+24878i | 41, 887, 45319, 1222108543 | 7, 47, 127, 1777 | 6561 | trivial, swap | trivial | 1117 |
| 33781+19286i | 533794567, 2072206897 | 7, 223 | 81 | trivial, swap | trivial | 1709 |
| 46154+7185i | 2953, 34327, 79873, 479287 | 7, 47, 479 | 2187 | trivial, swap | trivial | 1093 |
| 46945+25452i | 36551, 107951, 833659559 | 7, 41, 5569 | 729 | trivial, swap | trivial | 1069 |
| 56017+17892i | 23, 463, 1033, 202967, 1756519 | 7, 31, 71, 6719 | 19683 | trivial, swap | trivial | 1069 |
| 56516+55219i | 7, 431, 14817713, 870941959 | 71, 191, 199, 1297 | 6561 | trivial, swap | trivial | 1117 |
| 62517+19142i | 41, 191, 28013617, 31075183 | 7, 17, 2207 | 2187 | trivial, swap | trivial | 1117 |
| 67926+40015i | 7, 23, 6337, 54631, 367341697 | 113, 151, 11321 | 6561 | trivial, swap | trivial | 1109 |
| 68302+8923i | 7, 191, 17626313, 118458383 | 71, 3089, 19793 | 2187 | trivial, swap | trivial | 1621 |
| 68837+63438i | 7, 17, 89, 12872569, 555759761 | 97, 3623, 5399 | 6561 | trivial, swap | trivial | 1061 |
| 78611+55006i | 1697, 96353, 122489, 3237551 | 7, 3929, 4049, 4721, 6047 | 19683 | trivial, swap | trivial | 1013 |
| 130478+51275i | 257, 3948887, 27775901759 | 7, 17, 31, 41, 1553, 65239 | 19683 | trivial, swap | trivial | 1013 |

The last row (130478+51275i) is the fibre beyond 79,000 named with both coordinates by the conductor; it is outside the range of B9.
"trivial" = (core|a|, core|b|, 1, 1), "swap" = (core|b|, core|a|, 1, 1). No mixed class and no other class survives on any of them.
A bound of 1710 instead of 2700 would already remove all eleven swap classes.

### 3.2 Why the swap class is special, and a complete census for it (swapcensus.c, out2_swapcensus_79000.txt)

sigma = 1 + i (not normalised) is a point of the relaxed kind on every fibre: Z1 = 2i b, Z2 = 2i a, Z3 = 2 conj(tau^2), Z4 = -2 conj(tau^2), so its class is (core|b|, core|a|, 2, 2).
Facts (prose proofs, unreviewed):
(1) at l = 1 mod 8, both 2 and iota are squares, so this point shows that the swap class (core|b|, core|a|, 1, 1) passes at every l = 1 mod 8, on every fibre;
(2) at l = 5 mod 8 the same point gives (b, a, -, -); the swap class needs another sigma with (b, a, +, +) there;
(3) no prime l = 5 mod 8 divides a b (2 is a square modulo every prime of a b), and for l not dividing a b the whole local test depends only on (r : s) in P^1(F_l)
    (scaling tau by c multiplies all Z_j by c^2, and chi_l(core|a|) = chi_l(a)).
So the swap class is the integer shadow of the true class of 1 + i, and "swap passes all l < 1000" is equivalent to "(r : s) mod l lies in a fixed subset of P^1(F_l) for each of
the 43 primes l = 5 mod 8 below 1000". swapcensus.c builds these 43 tables with the full mask routine and sieves every pair (r, s), r <= 79,000, 0 < s < r, r - s odd:
1,560,250,000 pairs, exactly 11 coprime candidates, and they are exactly the 11 fibres of B9(b). Each was then confirmed with the full program (3.1).
Table check: on 543,601 fibres in four complete windows at reduced bounds the table sieve and the numpy mask routine select the same 1885 fibres (out2_controls_F.txt).
Consequence (census level, r <= 79,000): with l < 2700 the swap class survives on NO fibre.

### 3.3 Other fibres, all classes (out2_census_r300.txt, out2_win_*.txt, out2_random10000.txt)

| set | fibres | trivial class missing | swap survives | any other survivor | largest class count |
|---|---|---|---|---|---|
| complete: all fibres with r <= 300 | 18,281 | 0 | 0 | 0 | 19,683 |
| complete: r in [20000, 20001] | 14,496 | 0 | 0 | 0 | 1,594,323 |
| complete: r = 50000 | 20,000 | 0 | 0 | 0 | 1,594,323 |
| complete: r = 79000 | 31,200 | 0 | 0 | 0 | 14,348,907 |
| random, r <= 79,000 (seeded) | 10,000 | 0 | 0 | 0 | 1,594,323 |

So on all 93,977 non-listed fibres tested the survivor set at l < 1000 is exactly the trivial class. No mixed class survives anywhere.

### 3.4 Fibres with large class counts (out2_controls_B.txt)

The eight fibres with the most primes among 40,000 random ones (r <= 79,000), plus three hand-made ones rich in small primes = +-1 mod 8, plus 150 random ones,
each at l < 1000 and l < 200: the pruned enumerator and a direct enumeration without pruning (sign arrays by products, full e x f matrix) give identical survivor lists
in all 322 cases. Examples at l < 1000:

```
    55646 39813: e-side primes 8, f-side primes 7, classes 14348907, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.03s vs 4.24s
    70802 60959: e-side primes 7, f-side primes 7, classes 4782969, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.01s vs 1.59s
    64796 34275: e-side primes 7, f-side primes 7, classes 4782969, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.01s vs 1.64s
    78542 51761: e-side primes 8, f-side primes 5, classes 1594323, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.00s vs 0.53s
    75701 72364: e-side primes 7, f-side primes 6, classes 1594323, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.00s vs 0.48s
    75079 69126: e-side primes 7, f-side primes 6, classes 1594323, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.01s vs 0.70s
    74743 1614: e-side primes 7, f-side primes 6, classes 1594323, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.00s vs 0.53s
    74287 50922: e-side primes 6, f-side primes 7, classes 1594323, bound 1000: after pruning E 2 x F 1; survivors 1 (trivial in: True; others: []); equal to direct: True; 0.01s vs 0.63s
```
"E 2 x F 1": after the e-side pruning only two (d1, d2) remain (the trivial and the swap pair, which survive e-side pruning on every fibre because of sigma = 1 and sigma = 1 + i)
and only (d3, d4) = (1, 1) on the f-side.

## 4. Extra, outside the range of B9: swap survivors with 79,000 < r <= 131,000 (out2_swapcensus_79001_131000.txt, out2_beyond.txt)

The same census on 2,730,000,000 further pairs finds 11 fibres; each was confirmed with the full program: survivors at l < 1000 exactly trivial and swap, at l < 2700 only trivial.

| fibre | first l at which the swap class fails |
|---|---|
| 83524+80951i | 1021 |
| 84799+50170i | 1117 |
| 85301+23816i | 1277 |
| 90312+56407i | 1069 |
| 93561+92140i | 1229 |
| 98285+18088i | 1069 |
| 108419+36204i | 1381 |
| 118399+50864i | 1013 |
| 120363+92980i | 1117 |
| 122810+45681i | 1021 |
| 130478+51275i | 1013 |

The conductor's message named three fibres beyond 79,000 (83524+?, 108419+?, 130478+51275i). They are in this list (s = 80951 and s = 36204 fill the question marks),
but there are eight more below 131,000. If the claim's program is believed to have covered this range completely, that is a discrepancy to resolve; if its list
beyond 79,000 was only a partial scan, there is none. Inside the range of B9 the two programs agree exactly (11 of 11).

## 5. Controls (task 4)

- Trivial class: present in the survivor set of every one of the 93,988 + 11 fibres run (column "trivial class missing" = 0 everywhere).
- (A) Pruned enumerator vs plain itertools enumeration with pow() characters, masks from the numpy routine instead of mask.c: all fibres with r <= 40 plus random ones,
  681 fibres, 0 mismatches (out2_controls_AD.txt).
- (B) Pruned vs direct matrix enumeration: 322 cases up to 14,348,907 classes, 0 mismatches (section 3.4).
- (D) Planted integer class (d1, d2, d3, d4) on synthetic 8-coefficient systems (a point of that class exists by construction): returned in 400 of 400, the only survivor in 396 of 400.
- (E) True Gaussian classes (routine of the first review) for random sigma on random fibres with r <= 79,000: 30,627 tests, 0 failures; the same control with zero components
  rejected fails 39 times, so it has teeth (out2_controls_CE.txt).
- (F) Table sieve vs mask routine: 543,601 fibres, identical selections (section 3.2).
- Mutations that must create survivors (400 random fibres, out2_controls_CE.txt):
  (C1) Z3 and Z4 conditions dropped: the predicted classes (core|a|, core|b|, any d3, any d4) all appear, on 400 of 400 fibres (plus 113,800 further survivors);
  (C2) Z2 condition dropped: the predicted classes (core|a|, any admissible d2, 1, 1) all appear, on 400 of 400 fibres (plus 108 further);
  (C3) fewer primes: with l < 60 a non-trivial class survives on 253 of 400 fibres (2180 classes), l < 100: 84 fibres, l < 200: 2 fibres, l < 400 and l < 1000: none.

## 6. What of B9 is checked, plainly (task 5)

- Checked completely for r <= 79,000 by a second program: the list of fibres on which the SWAP class passes l < 1000 (exactly the 11), and that none of them passes l < 2700.
- Checked on a sample (93,988 of about 1.26e9 fibres, including the complete range r <= 300 and four complete r-slices): that NO OTHER class passes, in particular no mixed class.
- Proved in prose (unreviewed): that the class list enumerated is complete (section 1), that the trivial class always passes, and the three facts behind the swap census.
- Remains single-program: "no class other than trivial / swap passes" on the fibres with r <= 79,000 that are not in the sample. A second all-classes census needs a
  factorisation of a b and r s (r-s)(r+s) per fibre; the reviewer's Python does about 4 to 7 ms per fibre, so the full range was out of reach in this time box.

## Not done

- The claim's program was not read; in particular it was not checked that it uses all primes of a b (section 1, "Trap").
- The definition of W was assumed, not looked up.
- No all-classes census beyond the sample; beyond r = 79,000 only the swap census (section 4) and 12 full runs.
- Proofs in sections 1 and 3.2 are prose by one reviewer; no second reader, no formal check. Computations are "computed"; no kernel-checked certificate.
- Primes l = 3 mod 4 and l = 2 are not used; l | d1 d2 d3 d4 is skipped, not exploited.
- Nothing was pushed, published or sent anywhere.

## Files (all in <workspace>/rev_fc/; the two C programs were compiled to <workspace>/revfc_bin because the outputs folder does not allow execution)

mask.c, swapcensus.c, fc2.py, controls2.py (and fc_rev.py, controls.py, brute.py from the first review, which they import);
outputs out2_listed.txt, out2_swap_firstfail.txt, out2_swapcensus_79000.txt/.log, out2_swapcensus_79001_131000.txt/.log, out2_beyond.txt, out2_census_r300.txt,
out2_win_20000_20001.txt, out2_win_50000.txt, out2_win_79000.txt, out2_random1500.txt, out2_random10000.txt, out2_controls_AD.txt, out2_controls_B.txt,
out2_controls_CE.txt, out2_controls_F.txt.

