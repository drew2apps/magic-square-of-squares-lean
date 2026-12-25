Written with Claude (an AI model)

# BRIDGE_SURF: are the magic-square surfaces members of a studied family?

Run 2026-12-24, 06:34 to 07:31 UTC. One agent, no review. Every statement marked (C) is computed in this run and is tier D.
(Q) = quoted from a source; the reading status of each source is in section 3. Nothing was pushed, published or sent.
NINE = W, the nine-square surface (9 lines c, c+-a, c+-b, c+-(a+b), c+-(a-b) in the plane (c:a:b)).
SEVEN = X, the A+ surface (7 lines: NINE without c+-a). CUBOID and BUCHI7 are controls.

## BOTTOM LINE

0. **The two papers on the nine-square surface (conductor's request).**
   - Bruin, Thomas, Varilly-Alvarado, arXiv:1912.08908 (Algebra Number Theory 16 (2022) 1377): Theorem 1.5 says the resolution of W is
     *algebraically quasi-hyperbolic*: it has only finitely many curves of geometric genus 0 or 1. **Finiteness only.** The set is
     not determined and no curve is exhibited; their section 7 calls W out of range for explicit computation (their bound becomes
     positive at symmetric degree 47). Method: Omega^1 of the resolution is big as soon as (number of nodes) > (9/8)(c2 - c1^2);
     for W this is 256 > 216. Nothing on rational points, Brauer groups, quotients, or seven-square surfaces.
   - Auel, Singer, arXiv:2609.09351 (8 Sep 2026): W is a complete intersection of six quadrics in P^8 with 256 A1 points over
     Q(zeta_8); K = O(3), K^2 = 576, c2 = 768, Hodge diamond 1 / 0 0 / 111 544 111 / 0 0 / 1, simply connected, geometric
     automorphism group of order 2048; no lines on W; 128 conics over Q (the squares with three distinct entries); finiteness of
     the set of conics is taken from BTV and whether the 128 are all conics is left open; 126 quartic del Pezzo, 126 cubic, 84 octic K3
     projections (16 orbits, Picard numbers 20, 19, 18), 10 Enriques surfaces; rational points only as motivation (the picture
     is said to agree with Bombieri-Lang; an etale Brauer-Manin obstruction is proposed, no Brauer group is computed). No seven-square surface of
     general type is treated. **Nothing contradicts the conductor's invariants for NINE; all are confirmed.**
     One thing does not fit: their stated bound 518 <= rho (rank 518 sublattice of Pic) against their own table of K3 quotients,
     which forces rho <= 456; the dispute is already recorded in lit2.md; section 5 gives an independent reason and the estimate 426.
   - **For our conditional statement:** under Bombieri-Lang for W, all but finitely many rational points of W lie on a finite,
     *inexplicit* set of curves of genus 0 or 1. Known members: the 128 conics (degenerate squares). SPECIAL (special.md) finds no
     further curve of genus <= 1 over Q in plane degree <= 2.
   - **Does the symmetric-differential method reach SEVEN? No, not in the published form.** (C) SEVEN has 40 nodes; the BTV
     threshold for four quadrics in P^6 is 73 (their own table; the cuboid surface with 48 also fails it). Even the weaker orbifold
     inequality c1^2 > c2 fails: 16 against 20. And the explicit degree 2 route that BTV used for the cuboid surface is empty:
     h^0 of the sheaf of symmetric 2-differentials regular on the smooth locus is **0** for SEVEN (and 0 for NINE, 0 for BUCHI7),
     against **13** for the cuboid surface, which is BTV's published number (control passed). Degrees >= 3 were not computed.

1. **What the surfaces are.** Exponent 2 Hirzebruch-Kummer covers of the plane branched on real line arrangements with only
   double and triple points; equivalently nodal complete intersections of diagonal quadrics. (C) All invariants of the brief are
   confirmed for both. In addition (C): the orbifold fundamental group of (P^2, weight 2 on the lines) is **finite: order 2^10
   for SEVEN and 2^15 for NINE** (coset enumeration closes; two programs, two projections each). So the smooth locus of X has
   fundamental group (Z/2)^4 and that of W has (Z/2)^7; X has a 16-sheeted cover Z_7 and W a 128-sheeted cover Z_9, ramified
   exactly at the nodes, smooth and simply connected (Z_7: K^2 = 256, e = 320, chi = 48; Z_9: K^2 = 73728, e = 49152,
   chi = 10240; q = 0). After these there are no further covers ramified only at nodes, of any degree.
   H^2 of SEVEN is made of seven K3 pieces: one with CM by Q(i) (level 16), two with CM by Q(sqrt -2) (level 8), four that are
   Sym^2 of the elliptic curve of conductor 128 twisted by (-2/p) (non-CM); predicted geometric Picard number 60 of 64.
2. **Closest studied relatives.** The perfect cuboid surface (7 lines, 6 triple points, 48 nodes; same K^2, chi, e as SEVEN)
   and Buchi's surfaces (n lines in general position; n = 7 and 9 are the smooth deformations of SEVEN and NINE).
3. **What is proved there, and how.** Cuboid: it is a quotient of X(8) x X(8) (Freitag, Salvati Manni), has a double cover
   ramified at the 48 nodes with q = 4 which is (C x C')/(Z/2)^2 with C, C' of genus 5 (Beauville), Picard number 64 (Stoll,
   Testa); rational points open. Buchi: Vojta (2000) determined all curves of genus <= 1 for n >= 8 by an explicit symmetric
   differential, so Bombieri-Lang implies Buchi's problem; unconditional only over function fields.
   NINE: BTV finiteness of curves of genus <= 1 (above).
4. **Does it transfer?** The modular route (cuboid) does not: (C) orbifold Chern numbers are c1^2 = 2 c2 for the cuboid
   arrangement (1/4, 1/8) but (1/4, 5/16) for SEVEN and (9/4, 3/2) for NINE, so neither is a quotient of H x H or of the ball;
   the orbifold groups are finite, so on neither surface does a cover ramified at nodes have q > 0 or map to an abelian variety
   or to a curve of positive genus, and the class covers are exhausted by Z_7, Z_9 and their twists (four independent classes on
   X, seven on W). The cuboid surface is different for a visible reason: its seven lines contain three complete quadrilaterals
   (6 lines, 4 triple points), whose Kummer covers are Kummer surfaces of abelian surfaces; any six of the nine lines have at
   most 3 triple points and any seven at most 5. Vojta's route does not transfer either (no symmetric 2-differentials).
5. **Best honest conditional statement.** NINE: *assume the weak Bombieri-Lang conjecture for W over Q; then all but finitely
   many rational points of W lie on the finitely many curves of geometric genus <= 1 (BTV); if every such curve that is defined
   over Q and has infinitely many rational points lies in the degenerate locus, there are only finitely many primitive 3x3 magic
   squares of nine distinct squares.* It gives finiteness, never non-existence, and the list of curves is not known.
   SEVEN: only "X(Q) lies on finitely many curves of genus <= 1 plus finitely many points" under the same conjecture; no finiteness
   theorem for its curves of genus <= 1 was found. Nothing stronger is available from abc (no orbifold base) or Frey-Mazur
   (no modular structure). The problem is not an orphan, but no member of the family has its rational points determined.

## Assumptions (numbered) and kill tests

| # | assumption | kill test | result |
|---|---|---|---|
| A1 | The conductor's description: W and X are the (Z/2)^(n-1) Kummer covers of the nine and seven lines; my traces t_S(p) are right | brute-force count of X(F_p) in P^6 from the four quadrics (brute.c) against the character-sum count (ptcount.py), p = 3..17; for NINE: brute-force counts of four octic K3 quotients in P^5 from their three quadrics (k3check.py), p = 5, 7, 11, 13; invariants against Auel-Singer | passed: 64, 104, 112, 320, 424, 552 both ways; 16 of 16 K3 counts agree; NINE invariants agree with the paper |
| A2 | My wiring-diagram (Randell, Arvola) presentation presents pi_1 of the complement of a real arrangement (orbi.py) | (i) two or three generic projections give the same answers; (ii) BUCHI7 must give the abelian group of order 64; (iii) cuboid: the 48 nodes must be an even set and the double cover must have q = 4 (Beauville; Freitag, Salvati Manni); (iv) hand prediction: for triple points p, q the nodes over p and q form an even set | all passed: (i) SEVEN seeds 1, 3, 7 and 4; cuboid seeds 1, 5; (ii) 64; (iii) b_1 = 8; (iv) exactly these classes for SEVEN and NINE |
| A3 | The coset enumerations are right (finiteness of the SEVEN and NINE groups) | lower bounds from an independent construction: the quotient of order 2^(n-1) * 2^k built by linear algebra over F_2 (k = 4, 7); upper bounds by two enumerators (sympy for SEVEN; my own C program tc.c for both, which re-traces every relator at every coset at the end), two projections each; controls: BUCHI7 must close at 64, the complete quadrilateral and the cuboid must not close | passed: 1024 and 32768 from below and from above; controls 64, not closed at 2*10^7, not closed at 2*10^7 |
| A4 | rank modulo 32003 = rank over Q in the b_1 computations | for SEVEN superseded by A3 (finite group gives b_1 = 0); for the cuboid the value 8 is the published one | passed where it matters; a second prime was not run |
| A5 | Reading Picard numbers off traces: a K3 over Q with Picard number 20 has a CM transcendental part, so p divides the trace for every inert p (Livne's modularity of singular K3 surfaces, from memory); non-CM pieces have rank >= 3 | cuboid must come out with all seven pieces CM, i.e. rho = 64 (Stoll, Testa); the count of CM pieces of NINE must be 20 (Auel, Singer, Table 2) | passed: 7 of 7; 20 of 84 |
| A6 | The space of symmetric 2-differentials regular on the smooth locus is computed correctly (symdiff.py) | cuboid must give 13, with one section vanishing on a hyperplane (BTV, Table 7.1); the complete quadrilateral (Kummer surface of an abelian surface) must give 3 | passed: 13 and 1; 3 |
| A7 | Sources read through the fetch tool are relayed correctly | none available here; the PDFs were not read by eye | OPEN: see "reading status" in section 3 |

## 1. Invariants (question 1)  [arr_inv.py, log_arr_inv.txt]

| | lines | t2, t3 | nodes | K | K^2 | e | chi | p_g, q | h11 | orbifold (c1^2, c2) | symmetries, cover group |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NINE | 9 | 12, 8 | 256 | O(3) | 576 | 768 | 112 | 111, 0 | 544 | (9/4, 3/2) | 8, 2048 |
| SEVEN | 7 | 6, 5 | 40 | O(1) | 16 | 80 | 8 | 7, 0 | 64 | (1/4, 5/16) | 4, 256 |
| CUBOID | 7 | 3, 6 | 48 | O(1) | 16 | 80 | 8 | 7, 0 | 64 | (1/4, 1/8) | 24, 1536 |
| BUCHI7 | 7 | 21, 0 | 0 | O(1) | 16 | 80 | 8 | 7, 0 | 64 | (1/4, 5/4) | 2, 128 |

- e is the Euler number of the minimal resolution (= that of a smooth complete intersection); the singular surface has e minus
  the number of nodes. Checked two ways: Chern classes of the complete intersection, and the stratification of the cover.
- Local group at a triple point: <a,b,c | a^2, b^2, c^2, abc central>, order 16 (= G(4,2,2)); its commutator subgroup has order
  2, which is why the Kummer cover has a node there. The orbifold c2 uses 1/16 at triple points and 1/4 at double points.
- Lines of SEVEN in the conductor's coordinates (A, B, A+B, C, 2C-A, 2C-B, 4C-A-B): five triple points, as claimed; C carries three.
- Automorphisms: an automorphism of X or W preserves the net (resp. the 5-dimensional system) of quadrics and its discriminant,
  a union of coordinate hyperplanes of the system, hence permutes the coordinate points: it is monomial. So the groups are
  256 and 2048 (argued, tier D; for NINE this is Auel-Singer's Theorem 1).
- General formula (C): for n lines with only double and triple points, c2_orb = 3 - n + n(n-1)/8 - 3 t3/16. For n = 7 the
  bidisc proportionality c1^2 = 2 c2 holds only for t3 = 6 (the cuboid arrangement) and c1^2 > c2 only for t3 >= 6.
  **SEVEN misses both by one triple point.** For eight of the nine lines: omit a corner (c+-a or c+-b): t3 = 6, (1, 7/8),
  c1^2 > c2; omit an edge: t3 = 5, (1, 17/16); omit the centre: t3 = 4, (1, 5/4).

## 2. Identification (question 2)

### 2.1 Point counts and the motive  [ptcount.py, ident.py, ident_all.py, ident_nine.py, ident_nine2.py, cmtest.py]
For an even set S of lines put t_S(p) = sum over P^2(F_p) of chi(prod_{i in S} L_i). Then #X_sing(F_p) = sum_S t_S(p), and
H^2 of the singular surface splits into the anti-invariant parts of the double planes z^2 = prod_S L_i, of dimension
(2k-3)(k-1) - t3(S) for |S| = 2k >= 2. Bookkeeping check: 1 + 78 + 344 + 87 + 256 = 766 (NINE), 1 + 15 + 22 + 40 = 78 (SEVEN),
1 + 11 + 18 + 48 = 78 (cuboid).

SEVEN, all 94 primes 3 <= p <= 499 (C):

| piece (omit) | dim | trace | meaning |
|---|---|---|---|
| c | 4 | a_p(y^2 = x^3 - x)^2 = a_p(f_16) + p + (-4/p) p | Kummer surface of E_i x E_i; rho = 20; f_16 = weight 3, level 16, CM Q(i) |
| c+b, c-b | 3 each | a_p(f_8) + p | rho = 20; f_8 = weight 3, level 8, CM Q(sqrt -2) (the form of the elliptic modular surface of Gamma_1(8); from memory) |
| c+a+b, c-a-b, c+a-b, c-a+b | 3 each | (-2/p)(a_p(E)^2 - p), E: y^2 = x^3 + x^2 + x + 1, conductor 128 | Sym^2 of a non-CM curve: rank 3, rho = 19 |
| 15 pieces with four lines | 1 each | p (13 times), (-2/p) p (twice) | algebraic |

So the transcendental part has rank 2 + 2 + 2 + 12 = 18 and the predicted geometric Picard number of the resolution of X is
78 - 18 = **60** (h11 = 64). Total counts: #X_sing(F_p) = 64, 104, 112, 320, 424, 552, 576, 880, 1320, 1520 for p = 3..31.
Answer to "which forms appear": weight 3 CM forms of level 16 and 8, and Sym^2 of the weight 2 form of level 128. No
product of two different weight 2 forms was needed.

Cuboid (61 primes): all seven K3 pieces are CM (three f_16, four f_8 up to twist): rho = 64, the published value.

NINE (44 or 45 primes <= 199): of the 84 K3 pieces, **20 are CM** (6 like "omit c" above; 8 with f_8; 2 with the weight 3 form of
level 12, CM Q(sqrt -3); 4 with level 24, CM Q(sqrt -6)) and **64 are not** (8 of them are (-2/p) Sym^2(E_128); 56 not
identified by Sym^2 or products of the 58 curves with good reduction outside {2, 3} found in a box). The 9 pieces with eight
lines (p_g = 3 each) are not CM-like. The prime 3 occurs in NINE and not in SEVEN.

Consequences. (i) 2a in its strong form is dead for SEVEN and NINE: a surface dominated by a product of CM (Fermat-type)
curves has only CM pieces. (ii) Three of the seven K3 pieces of SEVEN are of CM type, with the same two weight 3 forms (levels
16 and 8) that make up all seven pieces of the cuboid surface; the four Sym^2(E_128) pieces are what separates SEVEN from it.

### 2.2 The orbifold fundamental group and covers ramified at the nodes  [orbi.py, orbi_scan.py, orbi2.py, order.py, order2.py]
Gamma = pi_1(P^2 minus the lines) / (squares of meridians). The smooth locus of the Kummer cover has fundamental group
Gamma' = ker(Gamma -> (Z/2)^(n-1)); double covers ramified at most at nodes correspond to H^1(Gamma', F_2), i.e. to even sets of nodes.

| | dim H^1(Gamma', F_2) | even sets | next layer | order of Gamma |
|---|---|---|---|---|
| BUCHI7 | 0 | none | 0 | 64 (abelian, as it must be) |
| SEVEN | 4 | nodes over two or over four triple points (10 + 5) | 0 | **1024** (enumeration closed, two projections) |
| NINE | 7 | generated by the nodes over two triple points (64 nodes) | 0 (follows from the order) | **32768 = 2^15** (tc.c, two projections, 153,119 and 209,718 cosets defined) |
| CUBOID | 10 | 1023 sets, of 16, 24, 32 and 48 nodes | not computed | enumeration not closed at 2*10^7 cosets (infinite: a subgroup of finite index has b_1 = 8) |
| complete quadrilateral (control) | - | - | - | not closed at 2*10^7 (must be infinite: flat orbifold, c1^2 = c2 = 0, the cover is a 16-nodal Kummer K3) |

- By hand (tier D): at a triple point p the three lines give a conic x3^2 = x1^2 + x2^2; the linear forms x3 - x1 etc. cut
  twice a Weil divisor, so H = 2 M_p + (nodes over p) on the resolution, and M_p - M_q is 2-torsion in the class group of the
  singular surface. The computation shows that these are all the classes for SEVEN and NINE. The set of all nodes is even
  exactly when the number of triple points is even (NINE and cuboid yes, SEVEN no).
- b_1 of the double covers (Fox calculus, rank mod 32003): SEVEN: 0 for all 15. Cuboid: 8 for the cover branched at all 48
  nodes (q = 4, as published), 0 for the six other types tested.
- **SEVEN: |Gamma| = 1024. NINE: |Gamma| = 32768.** Hence: pi_1 of the smooth locus is (Z/2)^4 for X and (Z/2)^7 for W; the
  universal covers Z_7, Z_9 are compact, smooth, simply connected, Galois over the plane with group Gamma; Z_7: K^2 = 256,
  e = 320, chi = 48, p_g = 47; Z_9: K^2 = 73728, e = 49152, chi = 10240, p_g = 10239; q = 0; the canonical class is 2M.
  Z is the surface on which the conics at all triple points are parametrised at once. In a magic square of squares the eight
  triple points are the eight 3-term progressions (four through the centre, four "broken"); each has a Gaussian class in
  Q*/Q*^2, and the seven ratios of these classes are the twist of Z_9 on which the square lies. I take this to be the geometric
  form of the Gaussian model and of the classes k, e, f, but I did not match coordinates with MASTER_PROOF.md, except for k
  (by hand, tier D): in step 1b of its Theorem 1.1, b + ih = alpha * conj(beta) and d + if = alpha * beta, so
  (b + ih)(d + if) = alpha^2 N(beta); writing each edge progression as (1 + i) kappa zeta^2 gives N(beta) = kappa_1 kappa_2
  times a rational square, up to sign. So **k is the ratio of the classes of the two edge progressions through the centre**,
  one of the seven.
- Each conic at a triple point has the rational point (1:1:1), so the classes M_p are rational and every class cover is
  defined over Q; the classes of a rational point are honest elements of Q*/Q*^2 (by hand, tier D).
- Z_9 is smooth with c1^2 > c2, so Bogomolov's theorem (1977; from memory) applies to it directly; Z_7 has c1^2 < c2.
- Why the cuboid surface is different: its arrangement contains three complete quadrilaterals. The Kummer cover of a complete
  quadrilateral is a 16-nodal K3, i.e. an abelian surface modulo -1, so the group is infinite and a node-ramified cover maps
  to an abelian surface. (C) any six of the nine lines carry at most 3 triple points, so W and X have no such quotient; and
  since the group of a sub-arrangement is a quotient of the group of the arrangement, every sub-configuration of the nine
  squares (eight squares, seven squares, ...) has a finite orbifold group as well.
- What this kills for both surfaces (2a, 2b, 2c, 2d): no cover of X or W ramified only at nodes has q > 0; none is a
  product-quotient or is uniformised by a bounded domain; X, W and their node-ramified covers have no fibration over an
  orbifold curve of general type in the classical (gcd) sense, since that would give an infinite quotient of pi_1 of the
  smooth locus. In particular there is no base for Darmon's M-curve method and no second level of class covers: a rational
  point off the nodes lifts to one of the twists of Z_7 (resp. Z_9), and that is all that covers can say. Chabauty-Kim on the
  smooth locus has nothing to work with (finite fundamental group).
- Pencils (by hand, tier D): a pencil with k members of the form (product of arrangement lines) x (square) makes the Kummer
  cover map to a (Z/2)^(k-1) cover of P^1 branched at k points; q = 0 forces k <= 3, and k = 3 is the pencil through a triple
  point (base: a conic). So no pencil of any degree has four such members, on either surface. Campana's non-classical
  multiplicities were not examined.
- Not found in the literature searched: the order of these groups, or pi_1 of the smooth locus of X or W.
  Related and not the same: Eyssidieux (arXiv:1611.09178, Theorem 2.4 as relayed) treats the resolved surface (weight 2 also on
  the exceptional curves), which is simply connected for N = 2 and triple points at most.

### 2.3 Symmetric differentials  [symdiff.py]
Sections of S^2 Omega regular on the smooth locus of the Kummer cover, split by characters (a linear algebra problem on the
plane: forms a/prod L with a(P) of rank <= 1 along each line, or isotropic on the line for lines in S):
cuboid 13 (9 with |S| = 2, 4 with |S| = 4; one section of the twist by O(-1) with S = the three face diagonals) = BTV's table;
SEVEN 0; NINE 0; BUCHI7 0; twists by O(-1): 1, 0, 0, 0. Also 0 (and 0 for the twist) for the three kinds of eight-square
surface (NINE minus a corner, minus an edge, minus the centre), and 3 for the complete quadrilateral (control: dz1^2, dz1 dz2,
dz2^2 on the abelian surface) [symdiff8.py].

### 2.4 Verdicts on the hypotheses

| hypothesis | SEVEN | NINE |
|---|---|---|
| a. product-quotient, or dominated by a product of CM curves | dead: finite orbifold group; non-CM pieces | dead: finite orbifold group; 64 non-CM pieces |
| b. modular surface (bidisc or ball quotient; Hilbert, Kani-Schanz diagonal quotient, Shimura) in the orbifold sense | dead twice: c1^2 - 2c2 = -3/8, 3c2 - c1^2 = 11/16; finite group | dead twice: c1^2 - 2c2 = -3/4, 3c2 - c1^2 = 9/4; finite group |
| b'. only *dominated* by a modular surface | not tested | not tested |
| c. finite map to an abelian variety after a cover ramified at nodes | dead (group of order 2^10) | dead (group of order 2^15) |
| d. fibration over an orbifold curve of general type | dead in the classical sense | dead in the classical sense |
| e. cuboid-type or Kummer-type quotient | dead | dead: any seven of the nine lines have at most 5 triple points, any six at most 3 |

## 3. Literature (question 3) and reading status
"fetched" = the text was read by the fetch tool, which returned a summary to me; I did not see the PDF. "snippet" = search
result only. "memory" = not looked up.

| source | what I use | status |
|---|---|---|
| Bruin, Thomas, Varilly-Alvarado, arXiv:1912.08908, ANT 16 (2022) 1377-1405 | Thm 1.5 (W quasi-hyperbolic, finiteness only); threshold (9/8)(c2 - c1^2), l_min = 217 in P^8 and 73 in P^6; cuboid: 13 symmetric 2-differentials, rational curves other than 32 conics pass through >= 7 nodes, 60 known genus 1 curves | fetched (abstract and body) |
| Auel, Singer, arXiv:2609.09351 | as in item 0; Table 2 of K3 orbits; Prop. 4.8 (rho = 19 for orbit 7); Remark 5.2 (an expectation that the geometric Picard rank is maximal) | fetched (five passes) |
| Vojta, Diagonal quadratic forms and Hilbert's tenth problem, Contemp. Math. 270 (2000) | all curves of genus <= 1 on Buchi's surfaces for n >= 8; Bombieri-Lang implies Buchi | snippets (quoted by Garcia-Fritz, Artebani-Laface-Testa, Xiao); not read |
| Beauville, A tale of two surfaces, arXiv:1303.1910 | cuboid: X = (C x C')/(Z/2)^2, q = 4, p_g = 7, K^2 = 32, 2-to-1 onto the 48-nodal surface | fetched |
| Freitag, Salvati Manni, arXiv:1303.6495 | the box variety is a quotient of X(8) x X(8) by a group of order 8 | snippet |
| Stoll, Testa, arXiv:1009.0388 | rho = 64, curves of degree <= 6 classified | snippet |
| Horie, Yamauchi, arXiv:2512.22520 | L-function of the cuboid surface (weight 2 and 3 forms) | snippet |
| Enriquez, Jarossay, Saettone, Svoray, arXiv:2310.12710 | complete intersections with isolated singularities are simply connected; some open parts of the face-cuboid surface have infinite pi_1 | abstract fetched |
| Eyssidieux, arXiv:1611.09178 | pi_1 of Hirzebruch covering surfaces; finite iff only double points, or N = 2 and at most triple points | fetched (summary reported an internal inconsistency in the relayed wording) |
| Garcia-Fritz, Urzua (Math. Z., arXiv:1804.07671); Garcia-Fritz arXiv:1610.05340 | Vojta's method on other surfaces; on the cuboid surface curves of genus <= 1 pass through >= 2 nodes | snippets |
| Xiao, arXiv:2412.16740v3 | abstract claims Buchi's assertion for five squares, with no condition; method not stated in the abstract | abstract fetched; not assessed |
| Artebani, Laface, Testa, arXiv:1212.1426 | Buchi's K3 is a Kummer surface | snippet |
| Rome, Yamagishi, arXiv:2406.09364, Res. Number Theory 11 (2025) 91 | n x n magic squares of powers by the circle method; for 3 x 3 they quote Lang's conjecture and BTV's finiteness | snippet |
| Hill, arXiv:2510.08286 (math.GM) | claims non-existence; already assessed in lit.md (an audit there reports a gap) | abstract fetched; not assessed by me |
| Long's audits; Bak, aiXiv:2612.01669 | the rank 518 dispute, values 424 and 426 | only through lit2.md |
| Bremner 1999, 2001; Robertson 1996; Schoen (dominated by products); Bogomolov-Tschinkel; Campana; Kani-Schanz; Fisher; Livne; McQuillan | background only | memory; not looked up |

Not found (searches run): any determination of the curves of genus <= 1 on W; any statement on rational points of W beyond
the expectation that they are sparse; any treatment of the seven-square surface X; any analogue for W of Vojta's explicit list for Buchi's surfaces.

## 4. Conditional statements (question 4)

**T1 (NINE; unconditional, (Q) BTV Thm 1.5).** The set C_W of curves of geometric genus <= 1 on W is finite. Hence there are
only finitely many one-parameter families of magic squares of squares parametrised by rational or elliptic curves, and for
every number field K a curve on W with infinitely many K-points belongs to C_W (Faltings).

**T2 (NINE; conditional).** Assume weak Bombieri-Lang for this one surface over Q (W(Q) is not Zariski dense). Then
W(Q) minus the union of C(Q), C in C_W, is finite. If in addition
(G) every C in C_W defined over Q with C(Q) infinite lies in the locus of squares with a repeated entry,
then the set of primitive 3x3 magic squares of nine distinct squares is finite.
What has to be checked for (G): the curves of genus 0 with a rational point and of genus 1 with positive rank in C_W.
Known: the 128 conics, all degenerate. SPECIAL: nothing else over Q in plane degree <= 2 (cubics not classified).
A full determination of C_W is out of reach of the published method (degree 47). T2 never gives non-existence.

**T3 (SEVEN).** No analogue of T1 was found: the BTV criterion fails (40 < 73), the orbifold inequality fails (16 < 20), there
are no symmetric 2-differentials. Under weak Bombieri-Lang for X: X(Q) is contained in finitely many curves of genus <= 1
defined over Q and finitely many points. SPECIAL: in plane degree <= 2 the only such curves over Q are in the trivial locus;
the four lines and five conics with genus 1 components have components only over Q(i, sqrt 2). So A+ would follow from
Bombieri-Lang only together with a determination of the rational and elliptic curves over Q on X, which is not available,
and only up to finitely many exceptions.

**Stronger named conjectures.** Vojta's conjecture with the exceptional set equal to the union of C_W: same conclusion as T2.
abc through an orbifold base (Darmon, Campana): not available for either surface in the classical sense (section 2.2). Frey-Mazur
or any statement about modular diagonal quotient surfaces: not applicable (2.4 b). Function field and Nevanlinna analogues
for NINE follow from bigness of Omega^1 (McQuillan; from memory, not checked that BTV state it).

**Eight squares (remark, (C)).** The eight-square surfaces omitting a corner have orbifold c1^2 > c2 (128 against 112) but fail
the BTV threshold (96 nodes against 145). So finiteness of low genus curves is published for nine squares only.

## 5. Flag: the Picard number of NINE (tier D; an apparent inconsistency, to be checked by someone who reads the PDF)
Argument. For a dominant map from W to a quotient Y, the transcendental lattice of Y injects into that of W. The 84 octic K3
quotients (six of the nine squares) have their transcendental parts in 84 different eigenspaces of the sign group. The
algebraic classes of W in the eigenspace of S are exactly those pulled back from the K3 quotient, rho(K3_S) - 16 - t3(S) of
them. With the bookkeeping of 2.1 (b_2 = 766 = 1 + 78 + 344 + 87 + 256, where 1 + 78 + 256 is algebraic for free):
  rho(W resolved) = 335 + sum over S of (rho(K3_S) - 16 - t3(S)) + (algebraic part of the nine eight-line pieces, at most 33).
Inputs.
- Auel-Singer, Table 2 with Remark 4.9 (which says the entries are geometric Picard ranks of the octic K3 surfaces), as
  relayed: rho = 20 for 20 of the quotients, 19 for 40, 18 for 24. The sum is 88, so **rho(W resolved) <= 335 + 88 + 33 = 456**.
- My own data, independent of theirs: exactly 20 of the 84 pieces are CM-like and 64 are not (cmtest.py: p divides the trace
  for about half of the primes, resp. for at most 11 percent), so rho <= 544 - 64 = **480**. Eight of the 64 are
  (-2/p) Sym^2(E_128), their orbit 11 by size and number of nodes.
- Their Proposition 4.8 alone (geometric Picard rank 19 for orbit 7, eight surfaces) gives rho <= 536, so the
  expectation of Remark 5.2 (maximal rank) cannot hold if maximal means 544.
Conflict. Their Theorem 3 states that the geometric Picard group is torsion-free of rank between 518 and 544, the lower bound
from the rank of a 1204 x 1204 intersection matrix. 518 > 480 > 456: the lower bound is incompatible with their own Table 2 and with
my traces. In favour of the bookkeeping: it gives 766 and 544 in the extreme case, reproduces rho = 64 for the cuboid surface
(Stoll, Testa), agrees with the count "20 quotients with rho = 20", and the traces behind it were checked against brute-force
counts of four octic K3 quotients.
Already on record: lit2.md (another agent of this program) reports that the rank 518 claim is disputed (a GitHub issue of
1 October 2026; Long's audit: the posted matrix has 63 positive directions, conditional repair 424; Bak, aiXiv:2612.01669,
claims Picard number 426). I read none of these. What this section adds is an independent reason and a formula:
with Table 2, **rho = 423 + r_8**, where 0 <= r_8 <= 33 is the algebraic rank inside the nine eight-line eigenspaces.
Estimate of r_8 (alg8.py; heuristic: means of chi_D(p) t_S(p)/p over the 123 primes 5..691 and again over the 237 primes
5..1499, for 16 quadratic characters, with three six-line controls that come out right, 2, 1 and 0): r_8 = 3 in both runs, all
in the piece that omits the centre (characters 1, (-1/p), (3/p): means 0.85, 0.87, 0.86; all other means at most 0.23 in
absolute value), 0 in the other eight. That gives **rho = 426**, the value attributed to Bak. Tier D, numerical.
This does not touch the arithmetic of the problem; it matters for what may be quoted: do not rely on the lower bound 518 or on
maximality of the Picard rank. For the seven-square surface the same bookkeeping gives rho = 60.

## Not done
- A proof of finiteness of the two groups that a reader can check without a machine (the enumerations are finite certificates:
  the closed coset tables can be rechecked; they were rechecked inside tc.c only).
- Symmetric differentials of degree >= 3 on SEVEN, and on Z_7 (which is smooth, with c1^2 = 256 < c2 = 320).
- Identification of 56 K3 pieces and the 9 eight-line pieces of NINE; proof (rather than 94 primes) of the SEVEN identifications.
- Campana's non-classical orbifold bases; domination (not uniformisation) by modular surfaces or by products of curves.
- Matching Z_7, Z_9 and their twists with the classes k, e, f of MASTER_PROOF.md; equations for Z_7, Z_9; which twists have points everywhere locally.
- The PDFs were not read by eye; Vojta's paper and Freitag-Salvati Manni only through snippets.
- Rank over Q in A4 with a second prime.

## Files (all in this folder)
arr_inv.py (invariants, symmetries), ptcount.py + pt_*.json (traces), brute.c (control), ident.py, ident_all.py, ident_nine.py,
ident_nine2.py, cmtest.py (motives), orbi.py, orbi_scan.py, orbi2.py, order.py, order2.py, tc.c, export_rel.py, rel_*.txt
(orbifold group; log_tc.txt), a3test.py, subarr.py (controls, sub-arrangements), symdiff.py, symdiff8.py (symmetric
differentials), k3check.py (control of the NINE traces), alg8.py (algebraic rank in the eight-line pieces),
analyse.py, log_*.txt. All python is run with -I; tc.c closes NINE in 2 seconds; nothing else needs more than a minute.
