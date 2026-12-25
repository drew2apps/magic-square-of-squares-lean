> Integrator's note (INT095, agent PACK3, 24 December 2026; written with Claude, an AI model): the report of the separate hostile AI review REV_PAT (not peer review), copied from `<workspace>/rev_pat/rev_pat.md` (sha256 0f9c262751a14d514ebe32b417e728e9488ba68c207949370ad8ac2983733ede), unedited except that machine paths are replaced by `<workspace>/`. It judged the reduction of a square with centre root `M0·p·q·r` to 356 pattern orbits in 39 classes, and the exclusions of link 1 (202 orbits in 12 classes), in PATTERN's `pattern.md` (final version, with the classes (1,1,1,1), (1,1,2,2), (2,2,1,1)); also PATTERN's statements on one and two primes, which this folder does not use. Where its findings went: Its note 4 (the count 356 uses the row lemma; the closure of (0,1,1,1) uses that blocks are squares in the circle group) is applied word for word in `THREE_PRIMES_SQUAREFREE.md` sections 2.3 and 3, marked `[rev_pat note 4, applied:]`. Notes 1, 2, 3, 6 and 7 concern statements about two primes, the genera of open classes, search counts, shorter alternative proofs and a header time of `pattern.md`, none of which the folder restates: not applied, for that reason. Note 5 (MathPages kmath417 and Weisenberg 2023 as prior art for one and two primes) goes to the proposed `docs/NOVELTY.md` entry, not to the folder. Its section 3 (two points of the circle, by hand) is what the folder cites for the 28 orbits of rank 2. Its main programs are in [checks/rev_pat/](checks/rev_pat/README.md); the rest of its record (logs, outputs and further scripts) is not in the repository. The folder it bears on: `experiments/centre_primes/nine_three_primes_squarefree/`.

Written with Claude (an AI model)

# REV_PAT: hostile review of pattern.md (Statement A)

Agent REV_PAT, 2026-12-24, 05:42 UTC to 06:20 UTC (the session's server restarted at about 06:10 UTC; all logs were kept). One agent; my own code has not been reviewed by anyone. Nothing was pushed, published or sent. I reviewed the final pattern.md (modified 05:56:39 UTC, 45,304 bytes); I did not run, open or copy its code. Every number below comes from the scripts beside this file (python3 -I, cypari2 with PARI 2.19.1, sympy, gcc).

## BOTTOM LINE

- **A1 (M = M0 p^e impossible for every e): HOLDS.** Proof re-derived by hand and written out in section 2 so that it can be checked line by line (ten lines, p-adic valuations only). Brute force with own code: 37 primes, e up to 30, five values of M0; and every p^e up to 10^9: no relation.
- **A2 (listed shapes p^a q^b impossible, now including (6,4)): HOLDS, as a computed statement.** My own solver (a different method) reproduces all 22 boxes of the final list with identical matrix and orbit counts and 0 non-degenerate points. Also clean in my runs: (6,5), (6,6), (7,3), (8,2), (9,1), (10,1), and, without the lemma, every box up to (3,3) and (4,2). p q has a proof by hand (section 3), so it does not depend on a computer. One wording error remains in pattern.md's bottom line (section 3).
- **A3 (Omega1 >= 3; Omega1 = 3 forces p q r): HOLDS.** "Omega1 >= 3" is proved in prose (prime powers: section 2; p q: section 3). "Omega1 = 3 forces p q r" needs in addition p^2 q, which is computed (two independent implementations; by the lemma it is one pattern set, {(2,1), (2,-1), (1,1), (2,0)}).
- **A4, final version (356 orbits, 39 classes, 202 orbits in 12 classes excluded, 154 orbits in 27 classes open): HOLDS for what it asserts.** Counts reproduced exactly. All exclusions re-derived: the nine three-term classes by hand plus PARI (184 orbits); (1,1,1,1) orbit by orbit (2); **(1,1,2,2) by the class-level transfer argument, which I checked and which is sound (8 orbits); (2,2,1,1) by the conductor 11 curve, re-derived, rank 0 with exactly 5 rational points (8 orbits).** Open classes are really open (six orbits of five classes examined). It is not shown that p q r is impossible, and pattern.md says so. One sentence of pattern.md's bottom line is stronger than its evidence (the Faltings remark; section 4).
- **A5 (no M <= 10^9 with Omega1 <= 3): HOLDS.** Reproduced in full: 47,529,426 values of M (same count), 0 Schur triples, 0 three-term progressions, 0 quadruples, 0 pairs n, 2n. My pair count is larger by exactly 1,692, the number of M = p^2 (a counting convention of pattern.md).
- **Prior art (mathpages kmath417; read through a summarising fetch four times and one search snippet showing the proposition; not line by line):** Proposition 1 there excludes centres with at most four representations: as stated, M0 times p, p^2, p^3, p^4 or p q; the proof, as summarised, is written for the two-factor form (A^2+B^2)(X^2+Y^2). The page then says the root "would have to be the product of more than two distinct primes of the form 4k+1". So **A1 to A3 are stronger than what the page proves** (nothing there on p^e for e >= 5 or on p^a q^b beyond p q; in particular not p^2 q, which A3 needs) and **weaker than what that sentence asserts** (read literally it excludes every p^a q^b; A2 does that for a finite list only). "Omega1 >= 3" alone is within the page's statement (p, p^2, p q).

**The strongest statement I would sign** (section 8 has the exact split between prose and computation): a 3x3 magic square of nine distinct squares with centre M^2 has Omega1(M) >= 3 (prose proof, elementary), and Omega1(M) = 3 only for M = M0 p q r with three distinct primes (prose plus one finite computation for p^2 q). Not "at least three distinct primes" (two primes with large exponents are open) and not "at least four".

## 1. The reduction: no hole found

**Shape of the square.** Every 3x3 magic square with centre c is [c-b, c+a+b, c-a / c-a+b, c, c+a-b / c+a, c-a-b, c+b] (eight sums checked). The four differences are a, b (corners), a+b, a-b (edges).

**Distinctness.** Nine distinct entries iff i a + j b != 0 for all (i, j) in {-2..2}^2 other than (0,0), i.e. with n1, n2 > 0: n1 != n2, n1 != 2 n2, n2 != 2 n1; the same as n1, n2, n3 = n1 + n2, n4 = |n1 - n2| positive and pairwise different. pattern.md has exactly this. A zero entry is impossible (2 M^2 is not a square).

**C(M) = pattern values.** M^2 -+ n = (x -+ y)^2 with x^2 + y^2 = M^2, n = 2xy. The number of unordered {x, y}, x, y > 0, is (r2(M^2) - 4)/8 = (prod(2 e_j + 1) - 1)/2, and different {x, y} give different n. Units change alpha^2 by a sign; the prime 2 enters as (1+i)^(2f) = (2i)^f; primes 3 mod 4 are inert; alpha with common factors are the patterns with |k_j| < e_j. Computed (rp_dict.py): literal brute force from the definition for every M <= 3000 (all integers, so with 2, primes 3 mod 4, non-coprime x, y): 0 mismatches, 3,172 elements. In the search to 10^9 each of the 280,595,929 elements was tested against the definition and each |C(M)| against the count formula.

**Same or conjugate patterns.** k and -k give the same n, so two of the four values from one pattern up to sign means two equal n: excluded by distinctness. Enumerating four patterns pairwise different up to sign with all signs is right.

**Symmetries.** Row sign (conjugating a block), permuting rows of equal bound, and the role moves (k1,k2,k3,k4) -> (k2,k1,k3,-k4), (k1,-k2,k4,k3), checked against Y3 = Y1 + Y2, Y4 = Y1 - Y2. For p q r the effective group has order 192 (orbit sizes 192, 96, 48). To see that orbit reduction loses nothing I solved all 384 matrices of p q and all 13,440 of the box (2,1) one by one: 0 non-degenerate points. Matrix counts agree with closed formulas (12*11*10*9*16 = 190,080 for the box (2,2)).

**Non-primitive squares.** A prime of M may be absent from all four patterns (zero row); the square is then a multiple of one with a smaller centre. The shape list of A2 is closed under lowering exponents, so nothing is lost.

## 2. A1: proof written out for checking

Notation: p = 1 mod 4 prime, p = pi * conj(pi) in Z[i] with pi, conj(pi) non-associate primes; v = pi-adic valuation on Q(i), so v(pi) = 1, v(conj(pi)) = 0, v(p) = 1, v(2) = v(i) = 0, and v(r) = v_p(r) for rational r.

**Step 1 (valuation of an element of C(M)).** Let p^e be the exact power of p in M, e >= 1, and n in C(M): n = 2xy, x^2 + y^2 = M^2, x, y > 0. Put alpha = x + iy, a = v(alpha), b = v(conj(alpha)). Then a + b = v(M^2) = 2e and n = (alpha^2 - conj(alpha)^2)/(2i), with v(alpha^2) = 2a and v(conj(alpha)^2) = 2b. If a != b the two terms have different valuations, so v_p(n) = 2 min(a, b) = 2(e - k) with k = |a - b|/2, an integer in 1..e. If a = b then v_p(n) >= 2e.

**Step 2 (one prime).** Let M = M0 p^e where no prime 1 mod 4 divides M0. Then alpha = unit * M0 * pi^a * conj(pi)^b (unique factorisation; M0 is a product of inert primes and a power of 2 = -i(1+i)^2, and v_q(alpha) is forced for each of them by the norm). a = b would give alpha = unit * M0 * p^e, i.e. xy = 0: excluded. So every n in C(M) has some k in 1..e, and n depends only on k: exchanging a and b conjugates alpha, and a unit multiplies alpha^2 by +-1. Hence C(M) = {n_1, ..., n_e} with v_p(n_k) = 2(e - k): **different elements of C(M) have different p-adic valuations.**

**Step 3.** Suppose n_a + n_b = n_c with all three in C(M). If a != b then v_p(n_c) = min(v_p(n_a), v_p(n_b)) equals the valuation of n_a or of n_b, so n_c is n_a or n_b and the other one is 0: impossible. If a = b then n_c = 2 n_a has the valuation of n_a, so n_c = n_a = 0: impossible. So C(M0 p^e) contains no solution of x + y = z at all, and a square needs one (n1 + n2 = n3). QED.

This is shorter than pattern.md's version (three of four patterns equal) and uses only the first relation. It does not involve the prime 2 or p = 5, 13, 17 in any special way.

**General lemma (several primes), also re-derived.** With Z = prod u_j^(k_j): v(Z - 1/Z) = -2|k_j| if k_j != 0 and >= 0 if k_j = 0. Each of the four triples of indices carries a relation with coefficients that are units at p: n3 = n1 + n2, n4 = +-(n1 - n2), 2 n1 = n3 +- n4, 2 n2 = n3 -+ n4. In a three-term relation the minimum valuation is attained twice. Sorting |k_j1|, ..., |k_j4| as a >= b >= c >= d with a > 0: the triple (a, b, c) gives a = b, the triple (a, c, d) gives a = c. So the maximum is attained at least three times in every row. No gap found.

Computed: rp_val.py, all M <= 30,000: the valuation formula of step 1 holds in all 74,133 cases (element, prime). rp_a1.py: 37 primes below 400, e = 1..30, M0 in {1, 2, 6, 12, 7}, 5,550 values of M with big integers: |C| = e, valuations 2(e - k), no a + b = c, no n and 2n, no three-term progression. rp_brute mode 1 (section 3) contains every p^e <= 10^9.

## 3. A2: two primes

**p q by hand (complete).** Let t, f be the angles of the two blocks; the four elements of C(pq) are M^2 times |sin t|, |sin f|, |sin(t+f)|, |sin(t-f)|.
(a) Three-term fact: sin(x+y) = +-sin x +- sin y forces sin x = 0, sin y = 0 or sin(x+y) = 0. Proof with S = (x+y)/2, D = (x-y)/2: the four sign cases read 2 sin S cos S = 2 sin S cos D, 2 cos S sin D, -2 sin S cos D, -2 cos S sin D; so sin S = 0 or cos S = 0 (then sin(x+y) = 0), or cos S = +-cos D or sin S = +-sin D (then x or y is 0 or pi).
(b) If at least one of |sin t|, |sin f| is a corner: then one of the relations n3 = n1 + n2, n4 = +-(n1 - n2) joins sin t, sin f and one of sin(t +- f) with signs (when both are corners, either relation; when one is a corner and the other an edge, the relation for that edge), and (a) applies (for t - f replace f by -f). So some n is 0.
(c) If the corners are sin(t+f), sin(t-f) up to sign: n1 +- n2 are 2 sin t cos f and 2 cos t sin f up to sign and order. Either |sin t| = 2|sin t cos f| and |sin f| = 2|cos t sin f|, so |cos t| = |cos f| = 1/2 and |sin t| = |sin f|; or |sin t| = 2|cos t sin f| and |sin f| = 2|sin t cos f|, and with s = sin^2 t, r = sin^2 f: s = 4(1-s)r, r = 4s(1-r), so s - r = 4(r - s), s = r. Either way two of the four n are equal.
So p q is impossible for any two points of the real circle, with no arithmetic at all. This agrees with pattern.md's remark that the c1 = c2 = 0 patterns reduce to p q for all exponents (I checked that reduction: the patterns (A,B), (A,-B), (0,B), (A,0) are the p q patterns in u1^A, u2^B).

**Own solver (rp_two.py).** u_j = (1 + i t_j)/(1 - i t_j), t_j rational; P1, P2 in Z[t1, t2]; G = gcd; every irreducible factor of G must divide one of t_j, t_j +- 1, 1 + t_j^2, Y_a, Y_a +- Y_b (otherwise reported); cofactors: resultant in t2, rational roots, back-substitution, exact check, classification. Positive control (rp_control.py): four perturbed systems with a planted non-degenerate rational point; the solver returns it each time.

Without the lemma:

| box | matrices | orbits | systems solved | components outside the degenerate locus | affine rational points | non-degenerate |
|---|---|---|---|---|---|---|
| (1,1) | 384 | 18 | all 384 | 0 | 304 (always t1 = t2 = 0) | 0 |
| (2,1) | 13,440 | 856 | all 13,440 | 0 | 14,976 | 0 |
| (2,2) | 190,080 | 6,034 | 6,034 | 0 | 9,121 | 0 |
| (3,1) | 80,640 | 5,076 | 5,076 | 0 | 6,194 | 0 |
| (3,2) | 913,920 | 57,264 | 57,264 | 0 | 87,375 | 0 |
| (3,3) | 4,080,384 | 127,968 | 127,968 | 0 | 195,032 | 0 |
| (4,1) | 274,176 | 17,200 | 17,200 | 0 | 22,020 | 0 |
| (4,2) | 2,808,576 | 175,792 | 175,792 | 0 | 292,954 | 0 |

(pattern.md did (1,1), (2,1), (2,2), (3,1) without the lemma; the other four lines are new checks that the lemma discards nothing.)

With the lemma (rp_two_lemma.py): all boxes (a,b), b <= a <= 5, and (6,1), (6,2), (6,3), (6,4), (7,1), (7,2), (8,1): **matrix and orbit counts equal pattern.md's table in all 22 lines** (its 18 lines with the lemma against my runs with it, its 4 lines without the lemma against my runs without it; compared by script) (for example (5,5): 240,000 and 7,650; (6,4): 221,184 and 13,920; (8,1): 24,576 and 1,568); 0 components outside the degenerate locus, 0 non-degenerate points, 0 errors. Beyond the list, same result in my runs only: (6,5) 345,600 / 21,720; (6,6) 497,664 / 15,768; (7,3) 169,344 / 10,668; (8,2) 98,304 / 6,208; (9,1) 31,104 / 1,980; (10,1) 38,400 / 2,440.

**Brute force (rp_brute.c mode 1).** Every M <= 10^9 that is a product of powers of at most two primes 1 mod 4, any exponents: 36,596,897 values (largest |C| = 59), 231,466,999 pairs: 0 Schur triples, 0 progressions, 0 quadruples, 0 pairs n, 2n.

**Not reconciled.** My counts of "orbits with a common component" and of points are smaller than pattern.md's (for (1,1): 4 and 15 against 7 and 58): I list affine points over Q in the chart u != -1, pattern.md lists norm-one points over Q(i) including u = -1. Both give 0 non-degenerate.

**Wording error in pattern.md.** Bottom line, item 2: "each pattern system is zero-dimensional". Not so: many systems have common components (its own table has a column for them); they lie in the degenerate locus, and the sentence should say that.

## 4. A4: p q r

**Enumeration (rp_three.py).** Without the lemma: 273,408 matrices, 1,480 orbits. With it: **67,968 matrices, 384 orbits, 356 of rank 3, 28 of rank 2**, as in pattern.md; the number 356 therefore depends on the lemma (it removes 1,096 orbits). With the coset sign defined as the sign of prod Z_a^|mu_a| after Z_a -> -1/Z_a where mu_a < 0, and classes up to the role moves and mu -> -mu: **39 classes**, with the same orbits per class as pattern.md (rp_control.py). Rank 2 (rp_rank2.py): all 28 orbits reduce to two-block systems with entries in {-1, 0, 1}; 0 non-degenerate points.

### 4.1 Priority 1: the class-level transfer argument and the two classes it closes

**The argument, checked.** Fix mu primitive and a 3x4 integer matrix Kt whose rows are a basis of the lattice orthogonal to mu (gcd of the 3x3 minors = 1). The map V -> (V^(kt_1), ..., V^(kt_4)) from (circle)^3 to T_mu = {Z^mu = 1} is then an isomorphism of tori whose inverse is given by monomials (the dual map Z^4 -> Z^3, m -> Kt m, is onto with kernel Z mu). So every rational point Z of the class curve S' ∩ T_mu comes from rational "virtual blocks" v_j = Z^(m_j), Kt m_j = e_j, which solve the Kt system. For an actual K of the class and actual prime blocks, Z^m = prod u_j^((K m)_j) is a root of unity only if K m = 0, i.e. m in Z mu; m_j is not in Z mu. Hence: if every rational solution of the Kt system has a virtual block equal to +-1 or +-i, no K of the class has a genuine solution. The passage between sign patterns of mu inside a class uses Z_a -> -1/Z_a (free when mu_a is even, a coset change when odd) and the role moves, which are automorphisms of S' that send monomials to +- monomials; **I find no gap.** Its status is still "prose, one author, one reviewer".

Two checks of the transfer itself. (i) rp_transfer.py: for each of the 8 orbits of (1,1,2,2) and each of the 8 of (2,2,1,1), a search finds a composition of these automorphisms carrying {Z^mu(K) = 1} onto {Z^mu(Kt) = 1}: 8 of 8 and 8 of 8. (ii) rp_transfer_num.py, end to end on real points: 6 real non-degenerate solutions of every one of the 16 orbits (Newton), pushed through the automorphisms, virtual blocks computed as monomials in Z; they reproduce Z, satisfy G = 0, and satisfy the identity used below (A^2 + B^2 - c0^2 = 16k^2 - 15k + 3, resp. the formula for |V1|^2) with errors below 2e-13 in all 96 cases. So the class-level formulas are the right ones for every K of the class, not only for Kt.

**(1,1,2,2), own derivation (rp_classlevel.py).** Kt = [[1,1,1,1],[1,1,0,0],[1,-1,1,0]], mu = (1,-1,-2,2), index 1. Eliminating the block of row 1, the block x of row 2 enters G = Im(V1 conj V2) with the single frequency 1, and D = A^2 + B^2 - c0^2 = 16 k^2 - 15 k + 3 with k = cos^2 of the angle of the block y of row 3. D, k and 1 - k must be rational squares. PARI: y^2 = (1 - k)(16 k^2 - 15 k + 3) has Jacobian [0,1,0,-32,-12], conductor 528, ellrank [0,0,0,[]], torsion Z/2; rational points k = 1 and infinity only. So y = +-1 at every rational point: all 8 orbits are closed. (The choice of quotient matters: with the factor k as well, or with k instead of 1 - k, the rank is 1.) Orbit by orbit only 4 of the 8 have a single frequency (rp_full.py), so the transfer argument is what closes the other 4.

**(2,2,1,1), own derivation (rp_classlevel.py).** Kt = [[1,1,1,-1],[1,1,0,0],[-1,0,0,2]], mu = (-2,2,-1,-1), index 1. By hand: V1 = 1 - x(1/y + 1), V2 = -1/y^2 + x(1 - 1/y), G = Im(x beta) + c0 with beta = y^2 + y + 1/y - 1, c0 = Im(-y^2 - 1/y + y), and |beta|^2 - c0^2 = 4 cos^4 of the angle of y: a square identically (by hand and by sympy). Two branches for x: one is x = -1/y identically, where Y1 = Y4 and so Y2 = 0 (degenerate); on the other, sympy gives |V1|^2 = (t^6 - 5t^4 + 11t^2 + 1)/(t^6 + 11t^4 - 5t^2 + 1), t the slope of y, exactly pattern.md's formula, and |V2|^2 is the same times a square. The eliminated block is +-conj(V1)/|V1|, rational only if |V1|^2 is a rational square, i.e. P12(t) = t^12 + 6t^10 - 49t^8 + 148t^6 - 49t^4 + 6t^2 + 1 is; P12 = t^6 h(s), s = t^2 + 1/t^2, h = s^3 + 6s^2 - 52s + 136 (identity checked), and s + 2 = (t + 1/t)^2. PARI: y^2 = (s + 2) h(s): Jacobian [0,-1,1,0,0], conductor 11, ellrank [0,0,0,[]], torsion Z/5, rational points s = -2, s = 2 (two), infinity (two): exactly 5. s = 2 is t = +-1 (y = +-i), s = infinity is t = 0 or infinity (y = +-1), s = -2 has no real t. The numerator of |V1|^2 has no rational zero, so V1 != 0. Direct search on y^2 = P12(t) to height 10^5: t = 0, +-1 only. **Closed, 8 orbits.** The factor s + 2 is essential: y^2 = h(s) alone has rank 1 (conductor 88), and y^2 = (s - 2) h(s) has rank 1 (conductor 176).

### 4.2 Priority 2: the hand reductions of pattern.md section 4

The relation avoiding one index is one of Y1 + Y2 - Y3 = 0, Y1 - Y2 - Y4 = 0, Y3 + Y4 - 2 Y1 = 0, Y3 - Y4 - 2 Y2 = 0.
- **(1,1,0,1), 44 orbits:** fact (a) of section 3. No curve, no rationality. Agrees.
- **(0,1,1,1), 44 orbits:** 2 sin(t3 +- t4) = +-(sin t3 - sin t4) gives, after the degenerate factors cos S = 0 and sin D = 0, either 2 sin S = +-sin D or 2 cos D = +-cos S (S, D half sum and half difference). e^(iS), e^(iD) are rational points because every Z_a is the square of a rational point when the blocks are (pi/conj pi)^2. So a rational s has 1 - s^2 and 1 - 4 s^2 squares. Agrees with pattern.md. Dependence to state in the table: this closure uses "blocks are squares in the circle group"; it is valid for squares, not for the larger sets of pattern.md's section 7.
- **One exponent 2, 114 orbits:** with a the doubled index, s = sin t_a, mu normalised to mu_c = -1, beta = mu_b: P cos t_b + Q sin t_b = R with P^2 + Q^2 - R^2 = (lam_b + beta lam_c)^2 - (4 beta lam_b lam_c + lam_a^2) s^2: pattern.md's formula, derived independently in four separate hand computations (3 s^2 and 4 - 5 s^2; 0, which forces Y4 = -Y2, and 4 - 8 s^2; 1 + 7 s^2 and 9 - 9 s^2). Per orbit (rp_three.py): 30, 27, 12, 9, 18, 18, the same six numbers as pattern.md. Numeric check on all 114 orbits (rp_curves.py): 0 failures; 3,614 real solutions verified against the monomial and the linear relation.
- **Curves (rp_curves.py), s = 2t/(1 + t^2):**

| condition | quartic | Jacobian | conductor | ellrank | torsion | rational points |
|---|---|---|---|---|---|---|
| 1 - s^2, 1 - 4 s^2 squares | y^2 = t^4 - 14 t^2 + 1 | [0,1,0,-4,-4] | 48 | [0,0,0,[]] | Z/2 x Z/2 | t = 0 (two), infinity (two) |
| 1 - s^2, 4 - 5 s^2 | y^2 = t^4 - 3 t^2 + 1 | [0,0,0,-7,6] | 80 | [0,0,0,[]] | Z/2 x Z/2 | the same four |
| 1 - s^2, 1 - 2 s^2 | y^2 = t^4 - 6 t^2 + 1 | [0,0,0,-1,0] | 32 | [0,0,0,[]] | Z/2 x Z/2 | the same four |
| 1 - s^2, 1 + 7 s^2 | y^2 = t^4 + 30 t^2 + 1 | [0,0,0,-19,30] | 56 | [0,0,0,[]] | Z/2 x Z/2 | the same four |

  (pattern.md's second model y^2 = t^4 + t^2 + 1: same Jacobian, same four points.) Each quartic has a rational point, hence exactly as many rational points as its Jacobian: 4, all with s = 0. Upper bound 0 from ellrank is a 2-descent, unconditional. Direct search s = a/b, b <= 3000: only s = 0.
- **(1,1,1,1), 2 orbits (rp_full.py, rp_curves2.py):** every row is full; my D is one of 32k^2 - 8k + 1 (or its mirror 32k^2 - 56k + 25), -16k^2 + 16k + 1, 4(5k^2 - 5k + 1); the first two are pattern.md's. y^2 = k(1-k)(32k^2 - 8k + 1): [0,0,0,13,34], conductor 80, rank 0, Z/4, points k = 0, 1, 1/6 (two). y^2 = k(1-k)(-16k^2 + 16k + 1): [0,0,0,-107,426], conductor 80, rank 0, Z/4, points k = 0, 1 and two at infinity. k = 0, 1 are blocks +-i, +-1; 1/6 is not a square. Closed. (pattern.md's class-level curve y^2 = t^4 - 3t^2 + 1 for this class: I confirmed only its rank 0, not its derivation; not needed.)

Total closed: 44 + 44 + 96 (three-term with a doubled exponent, without D5) + 2 + 8 + 8 = 202. Conductors 11, 32, 48, 56, 80, 80, 80, 528: all confirmed.

**Cross-check (rp_closed_sample.py, seed 417).** Eight closed orbits, plane model by resultant, all rational points with t1 of height <= 60: 1 to 17,620 points per orbit, 0 non-degenerate.

### 4.3 Open classes

Six orbits (rp_open.py): D5; (1,2,1,2) twice; (1,1,1,2); (3,4,1,2); one orbit of (1,1,2,2) (now closed by 4.1). Newton iteration from 4,000 random starts finds more than 3,900 real non-degenerate solutions each; rational points with t1 of height <= 60: 0 non-degenerate. For D5 I re-derived pattern.md's branch (y4 = s, y3 = s(15 - 16 s^2)/(9 - 8 s^2), y2 = s(3 - 4 s^2)/(9 - 8 s^2), y1 = 12 s(1 - s^2)/(9 - 8 s^2); conditions 1 - s^2 and N(s^2) squares) and the rank 1 of the quotients of conductors 492, 123, 1968. Not trivially excluded, not trivially soluble: agreed.

**Overstatement in pattern.md's bottom line.** "Genus >= 2 everywhere, so finitely many rational points on each (Faltings)" rests on genera that its own section 4 labels "computed, not proved" (random projections) and on absolute irreducibility that is only supported by point counts modulo three primes for 82 of 144 models. I did not check any genus. The sentence should carry that condition.

**Side observation on D5 (rp_d5.py; not a closure).** N(s^2) = (9 - 8 s^2)^2 - (12 s(1 - s^2))^2, so the degree 12 model is y^2 = g(t) g(-t), g = 9t^6 - 24t^5 - 5t^4 + 48t^3 - 5t^2 - 24t + 9 irreducible, positive on the reals, Res(g(t), g(-t)) = 2^36 * 3^10. A point of D5 lies on d y^2 = g(t) for some d in {1, 2, 3, 6}: four genus 2 curves, whose only rational points up to height 200,000 are t = 0 (d = 1) and t = +-1 (d = 2), all degenerate.

## 5. A5

rp_brute.c, written from scratch: sieve; a^2 + b^2 = p; C(M) from Gaussian products; every element checked against the definition, every |C(M)| against the count formula. Self-test on the planted set {2, 3, 5, 7, 8, 16}: exactly the 3 Schur triples, 2 progressions, 2 quadruples, 1 pair n, 2n counted by hand.

| bound | values of M | pairs | Schur | progressions | quadruples | n, 2n |
|---|---|---|---|---|---|---|
| 10^5 | 5,738 | 77,223 | 0 | 0 | 0 | 0 |
| 10^7 | 522,126 | 10,052,656 | 0 | 0 | 0 | 0 |
| 10^8 | 4,977,733 | 106,086,471 | 0 | 0 | 0 | 0 |
| 10^9 | 47,529,426 | 1,093,051,641 | 0 | 0 | 0 | 0 |

Same convention as pattern.md (single primes above bound/5 not enumerated). The numbers of M agree at 10^5, 10^8, 10^9. My pair counts are larger by 609 at 10^8 and 1,692 at 10^9: the number of M = p^2, which pattern.md evidently leaves out. With M0 > 1, C(M) = M0^2 C(M/M0), so the statement for all M <= 10^9 follows. (The shape table printed by my program has index collisions for exponent sums of 8 and more; totals are not affected.)

## 6. Controls

- **425 (rp_dict.py).** The square 373^2, 289^2, 565^2 / 360721, 425^2, 23^2 / 205^2, 527^2, 222121 has all eight sums 541,875. C(425) = {54600, 72384, 97104, 138600, 150000, 173400, 180576} = patterns (1,1), (2,-1), (2,0), (1,-1), (0,1), (1,0), (2,1) for 5^2 * 17. Its differences: n1 = 138600 (corners 205^2, 565^2; pattern (1,-1)), n4 = 97104 (edges 289^2, 527^2; pattern (2,0)), n2 = 41496 and n3 = 180096, which are **not** in C(425): 425^2 - 41496 = 373^2 but 425^2 + 41496 = 222121 is not a square; 425^2 - 180096 = 23^2 but 425^2 + 180096 = 360721 is not a square. Two patterns plus two one-sided conditions: seven squares, not nine. A2 and A3 are about nine-square squares, where all four differences lie in C(M); here no relation among three elements of C(425) holds, so neither the lemma nor A2 is contradicted. Valuations as predicted: v_5(138600) = 2, v_17(97104) = 2.
- Planted solutions for the solver; self-test of the search; numeric check of the discriminant formula: above.

## 7. Prior art

- **mathpages kmath417** (old text page and the "updated version" kmath417/kmath417.htm). Read through a summarising fetch (three queries on the old page, one on the updated one) and one search snippet that shows the proposition; **not read line by line**; a direct download was refused by this session's network settings. Proposition 1: a square satisfying the four central sums whose central number has at most four representations as a sum of two squares fails on the outer rows and columns (the count is of non-trivial representations of 2e^2; example e = 65). The proof, as summarised, uses e = (A^2+B^2)(X^2+Y^2) and algebraic identities ("pure" and "cross" terms, a "3 times a square" step), no valuations. The page says this shows the root must be "the product of more than two distinct primes of the form 4k+1"; according to the summaries it does not discuss repeated prime factors, prime powers, or a formula for the number of representations, and the updated version concedes that centres with more than four representations are not covered. No author or date on the page according to the summary (pattern.md says K. Brown; not verified).
  - A1: e <= 3 vacuous (|C| < 4); e = 4 inside the proposition as stated (whether the written proof covers p^4 I could not tell); e >= 5 not on the page. A2: only (1,1) is on the page. A3: "Omega1 >= 3" is within the proposition's statement; "Omega1 = 3 forces p q r" needs p^2 q (seven representations), not on the page.
  - The page's closing sentence, read literally, claims more than Statement A (every p^a q^b). pattern.md does not say this; it should.
- **Weisenberg, Rose-Hulman Undergrad. Math. J. 24 (2023), art. 7** (abstract page and PDF through a summarising fetch, not line by line): its section 3 writes 2e^2 = (1+i)(1-i) prod (x_l +- y_l i)^(2 n_l), iterates over the exponents and proposes to enumerate the "forms" of the square for each prime signature of e and to rule out forms or signatures; per the summary it does not carry this out and states no excluded signature. So the dictionary and the plan are in print as a proposal. Its Lemma 2.1 (a prime dividing the centre cannot divide exactly two entries of an outer row or column) is near the valuation lemma; not compared carefully.
- Wikipedia "Magic square of squares" (summarising fetch): nothing on the number of prime factors 4k+1 of the centre.
- A statement of A1 for all e, of A2, or of the valuation lemma in the form "maximum attained three times": not found in one search. One search is not a literature review; no novelty claim should rest on it.

## 8. Priority 4: what is proved in prose and what is computed

Statement: a 3x3 magic square of nine distinct squares with centre M^2, M = M0 prod p_j^(e_j).

| centre root M | excluded? | by what |
|---|---|---|
| no prime 1 mod 4 | yes | prose: C(M) is empty |
| M0 p^e, every e >= 1 | yes | **prose** (section 2, ten lines); brute force support |
| M0 p q | yes | **prose** (section 3, trigonometry); also computed twice; also mathpages Proposition 1 |
| M0 p^A q^B, any A, B, patterns with c1 = c2 = 0 only | yes | prose (reduces to p q) |
| M0 p^2 q | yes | **computed** (two implementations; mine also without the lemma and without orbit reduction) |
| M0 p^a q^b, b <= a <= 5, and (6,1) to (6,4), (7,1), (7,2), (8,1) | yes | **computed**, two implementations, identical counts |
| M0 p^a q^b for (6,5), (6,6), (7,3), (8,2), (9,1), (10,1) | yes | computed, one implementation (mine), unreviewed |
| M0 p^a q^b otherwise | open | brute force: none with M <= 10^9 |
| M0 p q r | open | 12 of 39 classes (202 of 356 orbits) excluded: prose reductions plus PARI 2-descents; 27 classes open; none with M <= 10^9 |

So: **"Omega1(M) >= 3" is proved in prose** (rows 1 to 3; the shapes are M0, M0 p, M0 p^2, M0 p q). **"Omega1(M) = 3 implies M = M0 p q r"** needs rows 2 and 5 (p^3 in prose, p^2 q computed). Both proofs are one author plus one reviewer, both AI sessions, no human check.

## Notes for PATTERN

1. Bottom line, item 2: "each pattern system is zero-dimensional" is false as written (section 3).
2. Bottom line: the Faltings sentence needs its condition (section 4.3).
3. Section 5 (ii): the pair counts leave out M = p^2.
4. Section 4 table: say that (0,1,1,1) uses "blocks are squares in the circle group" and that 356 uses the lemma.
5. Prior art: the mathpages sentence is literally stronger than Statement A in the two-prime direction; Weisenberg proposes the prime-signature enumeration.
6. A1 has a shorter proof (section 2, step 3); p q has a proof by hand (section 3).
7. Header: "to 06:05 UTC", but the file was last modified at 05:56:39 UTC by the clock of this machine.

## Not done

- mathpages and Weisenberg were not read line by line; Bremner, Robertson, Buell, Morgenstern's notes, multimagie.com, Cain, Woll, Auel and Singer: not read. m3_open_table.md of PATTERN: not opened (the table inside pattern.md section 4 was read).
- A2 beyond the boxes named in section 3: not done; no uniform argument attempted. p^2 q by hand: not attempted.
- The 1,096 orbits of p q r that the lemma removes were not solved separately; they are covered by the lemma and, numerically, by the search (11,319,480 values M = p q r up to 10^9).
- Open classes: six orbits only, height 60 in one coordinate; no genus, no irreducibility, no Chabauty; pattern.md's genus table and its plane models were not checked. Its class-level curve for (1,1,1,1) and its class curves for (1,2,1,2) were not re-derived.
- pattern.md's point counts over Q(i) were not reconciled with mine; points with a block equal to -1 are not listed by my solver (degenerate by definition).
- My code was written and run once, by one agent; no review.

## Files (all in this folder)

rp_dict.py (+log): dictionary by literal brute force, 425. rp_val.py (+log): valuation formula. rp_a1.py (+log): prime powers. rp_brute.c, brute_*.log: search (mode 0: Omega1 <= 3; mode 1: at most two primes; mode 2: self-test). rp_two.py, rp_two_lemma.py, rp_two_11_all.log, rp_two_21_all.log, rp_two_runs.log, rp_two_runs2.log, rp_two_lemma.log: two blocks. rp_three.py (+log, rp_three_orbits.json, rp_three_rank2.json): p q r enumeration. rp_rank2.py (+log). rp_curves.py, rp_curves2.py (+logs): curves. rp_full.py (+log): full-support discriminants orbit by orbit. rp_classlevel.py (+log): class-level closures of (1,1,2,2) and (2,2,1,1). rp_transfer.py, rp_transfer_num.py (+logs): the transfer, by search and numerically. rp_closed_sample.py (+log), rp_open.py (rp_open_H60.log), rp_d5.py (+log). rp_control.py (+log): planted solutions and the 39 classes.
