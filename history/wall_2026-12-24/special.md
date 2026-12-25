Written with Claude (an AI model)

# SPECIAL: low-degree curves of geometric genus 0 or 1 on the NINE and SEVEN surfaces

Run 2026-12-24, 06:27 to 07:32 UTC. Every claim here is tier D (computed in this run, unreviewed). "Degree" always means the degree of the image curve in the plane (c:a:b), not the degree in P^8 or P^6. No positive find: there is nothing to report at the top.

## BOTTOM LINE
1. NINE, degree 1: the only lines with at most 4 branch points are a = 0 and b = 0 (3 branch points, genus 0 components, trivial locus). Complete over Q-bar (exact).
2. NINE, degree 2: no smooth conic has at most 4 branch points. Complete over Q-bar (exact enumeration of 3130 cases; independent exhaustive searches modulo p = 7 to 29 also find none).
3. SEVEN, degree 1: a = 0 (A = B) and b = 0 (A + B = 2C) with 3 branch points (trivial locus), and four lines with 4 branch points, A = 4C, A = -2C, B = 4C, B = -2C, none with a real point on the surface. Complete over Q-bar (exact). This agrees with the conductor's list.
4. SEVEN, degree 2: exactly five smooth conics with at most 4 branch points, all defined over Q, all with exactly 4: Q1: c^2 + a^2 = b^2 (the known AB = C(A+B)); Q2+-: c^2 + (c -+ a)^2 = b^2; Q3+-: 9c^2 + 16a^2 -+ 8ab - 8b^2 = 0. Over each, the surface splits into 8 curves of genus 1, each defined over Q(i, sqrt 2) and over no smaller field; on each conic (c+b)(c-b) = -(square), so there is no real point off (c+b)(c-b) = 0, and no point with (c+b)(c-b) = 0 lifts to a rational point. Complete over Q-bar (exact enumeration of 636 cases; an independent exhaustive search modulo p gives exactly these five for p = 11, 13, 19, 23, 29).
5. Consequence: over lines and conics the only curves of genus 0 or 1 defined over Q are the rational curves over a = 0 and b = 0 (trivial solutions). All others (over the four SEVEN lines, the five SEVEN conics, and the arrangement lines themselves) are defined only over Q(i), Q(sqrt 2), Q(sqrt -2) or Q(i, sqrt 2) and carry no rational point with all entries non-zero, so there is no Weierstrass model or rank to compute and no non-trivial solution. Cubics are NOT classified: an exhaustive search of all rational cubics over F_p (section 6) finds none for p = 11 and p = 23 and only prime-specific ones for p = 7, 13, 17, 19, which is evidence, not proof, that no rational cubic over Q has at most 4 branch points.

## 0. Set-up and what was verified
Coordinates (c:a:b); magic square rows (c-b, c+a+b, c-a), (c-a+b, c, c+a-b), (c+a, c-a-b, c+b). Checked on random integers (arr.py): all eight line sums are 3c.

- NINE: the nine forms c, c+-a, c+-b, c+-(a+b), c+-(a-b). Computed: 8 triple points, 12 double points (36 = 8*3 + 12). Projective symmetry group of the arrangement: order 8 (signed permutations of (a, b)).
- SEVEN (A+): with A = c+a-b, B = c-a-b, C = c the conductor's seven lines are A = c+a-b, B = c-a-b, A+B = 2(c-b), C = c, 2C-A = c-a+b, 2C-B = c+a+b, 4C-A-B = 2(c+b) (checked on random integers). So SEVEN is NINE without the two lines c+a, c-a, and in the coordinates (c:a:b) there are no twists: the seven forms c, c+-b, c+-(a+b), c+-(a-b) must all be squares. The twists by 2 in (A:B:C) are an artefact of writing 2 u2^2 = A+B. The surface X is a quotient of W. Computed: 5 triple points, 6 double points (21 = 5*3 + 6). Symmetry group: order 4, (a, b) -> (+-a, +-b) (a -> -a is A <-> B; (a,b) -> (-a,-b) is A <-> 2C-A, B <-> 2C-B).
- Smooth plane cubics need no search: a line meets a cubic in an odd number of points counted with multiplicity, so every arrangement line gives at least one branch point, and a cover of a genus 1 curve with a branch point has genus >= 2. The same holds for every smooth plane curve of odd degree. So in degree 3 only singular (rational) cubics matter.
- Framework (rechecked by hand): for an irreducible plane curve D not in the arrangement, the part of the surface over D has function field K(D)(sqrt(L_i/L_j)); a point p of the normalisation is a branch point exactly when the vector (mult_p(L_i) mod 2) is non-zero (it can never be all ones, since no point lies on all lines). Inertia groups have order 2, so for D rational with k branch points and Kummer group of rank r each component has 2g-2 = 2^r (k-4)/2: genus 0 for k <= 3, genus 1 for k = 4, genus >= 2 for k >= 5. Rational points: a point (c:a:b) lifts to a rational point iff all L_i L_j are rational squares there; a relation prod_{i in I} L_i = gamma * square on D (|I| even) with gamma not a square kills all rational points of D off the zeros of the product, and gamma < 0 kills all real points.
- Lemma used for conics: on a smooth conic D, a point of D on the arrangement has even local vector only if it is a non-special point where the (single) line through it is tangent. Hence with M = special points on D and T = lines tangent to D: #branch points = |M| + sum over non-tangent lines of (2 - |M cap L|).
- Trivial locus used: a = 0, b = 0, a = +-b, a = +-2b, b = +-2a, c = 0 (for SEVEN: a = 0 is A = B, b = 0 is A + B = 2C, a = +-b is A = C or B = C, a = +-2b gives a repeated entry, b = +-2a four squares in progression).

## 1. LINES not in the arrangement (analysis.py, log_analysis.txt)
A line through at most one special point has at least n-2 branch points (7 for NINE, 5 for SEVEN), so only lines through two special points need checking.

| surface | candidates | histogram of #branch points | lines with <= 4 |
|---|---|---|---|
| NINE | 60 | 3: 2, 5: 10, 6: 20, 7: 28 | a = 0, b = 0 (3 points, genus 0, trivial) |
| SEVEN | 14 | 3: 2, 4: 4, 5: 8 | a = 0, b = 0 (3 points, genus 0, trivial); a+b = 3c (B = -2C), a+b = -3c (B = 4C), a-b = 3c (A = 4C), a-b = -3c (A = -2C) (4 points, genus 1) |

Components and fields (linefields.py, log_linefields.txt): over a = 0 and over b = 0 the Kummer rank is 2, all relation constants are squares, so the components (64 each on NINE, 16 each on SEVEN) are rational curves defined over Q; they carry the trivial solutions. Over each of the four SEVEN lines the Kummer rank is 3 and the relation constants have squareclasses 1 and -2: 8 components of genus 1, each defined over Q(sqrt -2) and not over Q. The four lines form one orbit of the symmetry group; each passes through one triple and one double point. On a+b = 3c: c * (c-a-b) = -2c^2; on the others likewise a product of two of the seven forms is -2 times a square. No real points (sampling: 0 of 2000 random rational points per line have the seven forms of one sign; checks.py).

## 2. The lines of the arrangement themselves (one entry zero; arrlines.py, log_arrlines.txt)
Branch points of the cover of an arrangement line = special points on it.

| surface | line | special points | genus | obstruction |
|---|---|---|---|---|
| NINE | c = 0 | 4 | 1 | (c+a)(c-a) = -a^2: components over Q(i), no real points off a = 0 |
| NINE | the other eight | 5 or 6 | >= 2 | not needed |
| SEVEN | c = 0 | 3 | 0 | (c+b)(c-b) = -b^2: components over Q(i), no real points off b = 0 |
| SEVEN | c+b = 0, c-b = 0 | 4 | 1 | (c+a+b)(c-a+b) = -a^2 resp. (c-a-b)(c+a-b) = -a^2, and constants 2, -2 occur: components over Q(i, sqrt 2), no real points off a = 0 |
| SEVEN | c+-(a+b) = 0, c+-(a-b) = 0 | 4 | 1 | a product of two forms is 2*square (on c+a+b = 0: c(c-a-b) = 2c^2): components over Q(sqrt 2); real points exist, no rational points off the zeros |

## 3. CONICS on NINE (conics.py, log_conics_NINE.txt)
Enumeration: all sets M of at most 4 special points with no three collinear, all assignments of the lines to {tangent, chord} with (i) lines through two points of M are chords, (ii) at most one tangent line through each point of M (tangent there), (iii) sum over chords of (2 - |M cap L|) <= 4 - |M|. Only inclusion-minimal tangent sets are solved (more conditions give a subset of the solutions) and every solution is re-analysed from scratch. 3130 cases. Each case is solved twice, for the conic matrix (points linear, tangencies quadratic) and for the dual conic (tangencies linear, points quadratic): linear algebra over Q in PARI, then gcd of binary quadratics (pencils) or resultants (nets); roots are kept in number fields (PARI Mod), so the enumeration is over Q-bar.

Result: no smooth conic solves any of the 3130 minimal systems. The dual formulation is finite in all cases (3061 with no solution of the linear part, 59 unique, 10 pencils); primal and dual agree wherever both are finite (0 mismatches); no positive-dimensional family; no uncovered case. Excluded: line pairs and double lines (line pairs reduce to LINES).
Count check: a conic on NINE needs |M| + |T| >= 7 conditions in a 5-parameter family, so none is expected.

## 4. CONICS on SEVEN (conics.py, log_conics_SEVEN.txt; analysis.py, log_analysis.txt; checks.py, log_checks.txt)
Same enumeration: 636 cases, all covered. Dual formulation: 351 with no solution of the linear part, 196 unique, 68 pencils, 18 nets (solved by resultants), 3 with a larger linear solution space (those 3 are solved in the primal formulation). Primal: 2 nets would need a tower of fields and are covered by the dual. 0 mismatches, no positive-dimensional family. Exactly five smooth conics solve some minimal system and all five have exactly 4 branch points:

| name | equation in (c,a,b) | in (A,B,C) | tangent lines | branch points (c,a,b) | j of components |
|---|---|---|---|---|---|
| Q1 | c^2 + a^2 = b^2 | AB = C(A+B) | c+b, c-b (at triple points) | (0,1,1), (0,1,-1), (1,0,-1), (1,0,1): four triple points | 1728 |
| Q2+ | 2c^2 - 2ca + a^2 = b^2 | AB = C(2B + C) | c+b, c-b, c-a-b, c-a+b (the last two at the triple points on c = 0) | (0,1,1), (0,1,-1), (4,1,-5), (4,1,5) | 148176/25 |
| Q2- | 2c^2 + 2ca + a^2 = b^2 | AB = C(2A + C) | c+b, c-b, c+a+b, c+a-b | (0,1,1), (0,1,-1), (4,-1,5), (4,-1,-5) | 148176/25 |
| Q3+ | 9c^2 + 16a^2 - 8ab - 8b^2 = 0 | 4A^2 - 12AB + 4AC + 12BC + C^2 = 0 | c+b, c-b, c+a+b, c-a-b | (0,1,1), (0,1,-2), (24,1,25), (24,-1,-25) | 1728 |
| Q3- | 9c^2 + 16a^2 + 8ab - 8b^2 = 0 | 4B^2 - 12AB + 4BC + 12AC + C^2 = 0 | c+b, c-b, c+a-b, c-a+b | (0,1,-1), (0,1,2), (24,1,-25), (24,-1,25) | 1728 |

Three orbits under the symmetry group: {Q1}, {Q2+, Q2-}, {Q3+, Q3-}. Q2+- and Q3+- were not in the conductor's list. On NINE each of the five has 8 branch points (each of the two extra lines c+-a adds two; log_five_on_nine.txt), consistent with section 3.

For each conic (rational parametrisations in log_analysis.txt, e.g. Q1: (c,a,b) = (2mn, n^2-m^2, m^2+n^2); Q2+: (2m(n-m), n^2-2m^2, 2m^2-2mn+n^2); Q3+: (24mn, 8n^2-9m^2, -9m^2-16n^2)):
- the multiplicative relations among the seven restricted forms have F_2-rank 3, so the Kummer group has rank 3 and the part of the surface over the conic has 8 geometric components, each a (Z/2)^3 cover of the conic branched at 4 points, of genus 1;
- the constants gamma of the relations run through the squareclasses 1, -1, 2, -2 (for example (c+b)(c-b) = -(square) on all five; on Q1 also (u1 u3)^2 = 2 (w u2)^2 as the conductor noted; on Q2+ (c+b)(c-a-b) = -2 square and (c+b)(c-a+b) = 2 square), so every component is defined over Q(i, sqrt 2) and over no proper subfield;
- real points: none off (c+b)(c-b) = 0; at the two points of each conic where (c+b)(c-b) = 0 the seven values were evaluated: for Q2+-, Q3+- they have mixed signs (no real point); for Q1 they are (2,4,0,4,0,0,4) up to scaling, at (c,a,b) = (1,0,+-1) on the trivial line a = 0, of one sign but not of one squareclass (no rational point);
- sampling check (2000 random rational points per conic): 0 points with the seven forms of one sign; modulo p the seven values lie in one squareclass for no sampled point when p = 7, 11, 13, 19, 23 and for some points when p = 17 (Q2+-, Q3+-), as expected for components defined over Q(zeta_8) (17 = 1 mod 8). For Q1 there is no such point modulo 17 either: it would need t-1, t, t+1 all non-zero squares modulo 17, and there is no such t.

So these are genus 1 curves, but none is defined over Q and none has a rational point; there is nothing to feed to ellrank.

## 5. Independent cross-check of the conic enumeration modulo p (modp.py with d = 2, log_modp_conics.txt)
Exhaustive search over F_p of all parametrised conics t -> (P(t):R(t):Q(t)) (P up to PGL2 and scalar, Q and R all binary quadratics, independent and coprime), counting odd places over F_p-bar. Any conic over Q with at most 4 branch points and good reduction, and any conic over a number field with a degree 1 prime above p, shows up.

| p | 7 | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---|---|---|---|---|---|---|
| conics with <= 4 branch points, SEVEN | 33 | 5 | 5 | 17 | 5 | 5 | 5 |
| of these with <= 4 on NINE | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

For p = 11, 13, 19, 23, 29 exactly five, as in section 4. A run for p = 41 (1 mod 8, like 17) was started and not finished: 5 conics after the first of the three types of P (log_modp_41_2.txt). The 12 extra at p = 17 fall into three orbits; for one representative of each, the corresponding characteristic 0 system was solved exactly: the defect of the last tangency condition is non-zero, equal to -68 and -17/16 in two cases and of norm 37^4/(4*49*17) in the third (log_sporadic17.txt), so these exist only modulo 17. Of the 28 extra at p = 7 one was inspected (tangency discriminant -7); the rest are taken to be of the same kind, not checked one by one.

## 6. CUBICS: exhaustive search modulo p only (modp.py with d = 3; log_modp_P_3.txt)
This is not an enumeration in characteristic 0. Searched: all parametrised rational cubics over F_p, t -> (c:a:b) = (P:R:Q), with P one representative of each of the five PGL2-types of binary cubics and Q, R all binary cubics (p^8 pairs, pruned after Q), independent and coprime; branch points counted over F_p-bar on the normalisation. Nodes with rational or conjugate branches and cusps are all included, and so are points with even local vector (for example a cusp at a triple point, where each of the three lines meets the branch twice).

| p | 7 | 11 | 13 | 17 | 19 | 23 |
|---|---|---|---|---|---|---|
| cubics with <= 4 branch points, SEVEN | 8 | 0 | 12 | 4 | 4 | 0 |
| of these with <= 4 on NINE | 0 | 0 | 0 | 0 | 0 | 0 |

The p = 23 run finished at 07:31 UTC with no solution. All solutions found have 4 branch points at four F_p-rational places. No combinatorial signature (which lines are odd at each branch point, and the multiplicity pattern of each line) occurs at two different primes (log_cubic_signatures.txt), which is what prime-specific solutions of an overdetermined system look like; a cubic over Q would show the same signature at every prime of good reduction, a cubic over a quadratic field at about half of them. With the line names forgotten, one shape recurs at p = 13, 17 and 19 (one line through three branch points, one flex line, five tangent lines; the four branch points carry 3, 3, 2 and 1 odd lines), but with different incidences each time. The counts are multiples of 4, the order of the symmetry group, which the search does not use. The same program with d = 2 reproduces the five conics (section 5). The pruning inside the search was checked at p = 7 by a recount with no pruning over all 5 * 7^4 * 7^4 triples (modp_brute.py, log_modp_brute_7_3.txt): 120 parametrisations and 8 curves, the same as modp.py.

One of the p = 13 cubics was re-verified independently with sympy factorisation over GF(13): a cuspidal cubic with the cusp at the triple point (0,1,0), five tangent lines and one flex line, 4 odd places.
What this gives: a singular cubic defined over Q with at most 4 branch points on SEVEN (a fortiori on NINE), whose parametrisation by primitive integer forms stays independent and coprime modulo 11, would reduce to a solution modulo 11 (odd places can only merge or disappear under reduction), and likewise modulo 23. There is none at either prime. So such a cubic, if it exists, has bad reduction at 11 and at 23 in this sense. This is evidence against rational cubics over Q, not a proof; cubics defined only over number fields are not excluded (they would show up only at primes with a degree 1 place).
Count check: on SEVEN a cubic needs at least 9 conditions in an 8-parameter family (on NINE at least 12), so none is expected generically, but the same kind of count allowed the five conics.

## 7. Prior art (searched 06:52 to 06:56 UTC; none of the papers was read line by line by me: the statements below come from the fetch tool's summaries of the arXiv PDFs and must be checked against the papers before being quoted)
- Bruin, Thomas, Varilly-Alvarado, "Explicit computation of symmetric differentials and its application to quasihyperbolicity", Algebra and Number Theory 16 (2022) 1377-1405, arXiv:1912.08908. Per the summary of the full PDF: Theorem 1.5 states that the magic square surface in P^8 is algebraically quasi-hyperbolic (finitely many curves of geometric genus 0 or 1). Method: its 256 nodes exceed a threshold (217 for this type of complete intersection), a Chern-number lower bound gives symmetric differentials (stated: sections for m >= 47), then a Jouanolou-type argument (Prop. 6.2). Finiteness only: no list of the curves, no bound on their number or degree, no explicit differential for this surface (said to be out of range of current computation), no "must pass through k nodes" statement for it (such statements are given there for Barth's sextic and the perfect cuboid surface). Nothing on a seven-square surface; Bremner is not cited. Consequence for this note: it neither shortens the enumeration nor proves completeness beyond conics, and it does not apply to SEVEN (X is a quotient of W, and X does carry genus 1 curves, sections 1, 2 and 4, whose preimages on W have higher genus).
- Auel, Singer, "The algebraic geometry of 3-by-3 magic squares of squares", arXiv:2609.09351. Per the summary (text cut off in section 5; Appendix A not seen): 256 A1 points defined over Q(sqrt 2, i); quasi-hyperbolicity is cited from the paper above, not reproved; explicit low-genus curves listed: 128 conics (degree 2 in P^8) in the non-distinct locus (Prop. 3.1), the section "centre = 0" splitting over Q(i) into 16 elliptic curves isomorphic to y^2 = x^3 - x (Prop. 3.3), and 16 genus 1 components of degree 4 over Q(i, sqrt 2) (Prop. 3.6); "V contains no lines over Q" (Appendix A, not seen). Match with this note: the 128 conics are the 64 + 64 components over my lines a = 0 and b = 0 (cover degree 2^8 / 2^2 = 64 each; plane degree 1 is degree 2 in P^8); the 16 curves over c = 0 match section 2 (4 branch points with cross-ratio -1, j = 1728, 2^7 / 2^3 = 16 components). I could not match Prop. 3.6 to an item here without reading it. Projections to 5 and 6 entries (del Pezzo, K3, Enriques) are studied there; no seven-entry surface; Bremner's seven-square curves are cited in connection with one K3.
- Bremner, "On squares of squares", Acta Arith. 88 (1999) 289-297, and "On squares of squares II", Acta Arith. 99 (2001) 289-308: located, NOT READ. Whether they classify low-genus curves on the seven-square Kummer cover: not found.
- A classification of the genus 0 and 1 curves of low plane degree on W or X (the lists of sections 1 to 4): not found in what was searched.

## Not done
- Cubics in characteristic 0: no exact enumeration (neither nodal nor cuspidal, neither "through many triple points" nor in general). Only the search modulo p of section 6; its solutions were not lifted or individually shown to be prime-specific (only compared by combinatorial signature). A route to an exact enumeration, not started: normalise the at most 4 branch points to 0, 1, infinity, lambda on the normalisation; for each assignment of an odd point (or of three branch points) to each line, the condition "g_i vanishes at its odd point" is linear in the 12 coefficients of (P, Q, R), leaving a P^4 depending on lambda, on which the conditions "g_i / l_i is a square" are 7 quadrics; this needs a Groebner basis engine (Singular, Magma or msolve), which was not available here.
- Curves of plane degree >= 4, and plane curves of genus 1 with no branch points.
- Other seven-entry subsets of the nine (only the A+ pattern; its mirror with the other corner pair is the image under a <-> b).
- The 28 extra conics modulo 7 were not checked one by one to be prime-specific.
- The symmetry groups were computed and used to organise the output into orbits, not to cut the conic enumeration, which was run in full.
- Prop. 3.6 of Auel-Singer not matched; Bremner's papers not read.
- No review by a second agent; the lemma of section 0 and the case logic of conics.py are the places for a referee to attack.

## Files (all in this folder)
arr.py (arrangements, special points, symmetry groups; log_arr.txt), conics.py (exact conic enumeration; log_conics_NINE.txt, log_conics_SEVEN.txt, pass-1 logs *_pass1.txt), analysis.py and analysis_util.py (lines, conic analysis, sampling; log_analysis.txt), arrlines.py (log_arrlines.txt), linefields.py (log_linefields.txt), checks.py (log_checks.txt, log_five_on_nine.txt), modp.py and modp_brute.py (searches modulo p; log_modp_brute_7_3.txt, log_modp_conics.txt, log_modp_7_2.txt, log_modp_P_3.txt, log_cubic_signatures.txt, modp_pP_dD.json, modp_sigs_pP_dD.json), log_sporadic17.txt. Run with python3 -I from this folder. Nothing was pushed, published or sent.
