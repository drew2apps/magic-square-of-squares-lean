Written with Claude (an AI model)

# BRIDGE_MOD: working backward from the classification theorems for 2-power level structure

Run: 24 December 2026, 06:33 to 07:35 UTC, cloud workspace. Tier D (AI-written, not read by a person). Nothing was pushed, published or sent. No novelty is claimed. Status words: "computed" = exact computation, script and log in this folder; "argued" = a few lines of reasoning written here, unreviewed; "quoted" = taken from a paper's abstract or from a search-result snippet of the paper or of a paper that restates it (the paper itself was NOT read unless said).

## BOTTOM LINE

1. Bridge: none found, and for the 66 curves tested none can exist as an identity on the solution variety: the nine squares force no smaller 2-adic image, no extra torsion over Q, Q(i), Q(sqrt 2), Q(sqrt -2), Q(zeta_8), no 32-isogeny and no isogeny of prime degree 3 to 13 on any of them.
2. Mechanism: every such curve has pro-2 image, so a forbidden structure needs one product of five explicit quadratic characters to be a square; on the nine-square variety the natural square classes have rank 30 and their 20 relations are tautologies, none on a single curve (computed on F_p-points; proved by factoring for the characters that are polynomials in tau, sigma).
3. Best near-miss: a cyclic 32-isogeny over Q on the curve of a line of three squares needs the line's difference (n1, n2, n1+n2 or n1-n2) to be +-1 or +-2 times a square; a solution gives n2 = (character of the sigma-curve) x (character of the tau-curve), a product over two curves. Second: Z/4 x Z/8 over Q(i) needs C1 C2 = +-square; a solution gives C1^2 and C2^2.
4. Assumed: A1 to A9 below (Frattini reduction, the explicit characters, F_p-points as a test of identities, class 1, the list of curves, the descent step); all kill-tested on numbers except A7 (a choice) and the descent claim in A9 (argued); irreducibility of the varieties is not proved.
5. Open: bridges that are not identities (true for rational points only), objects other than elliptic curves with full 2-torsion, and two-dimensional targets; the pairs of curves found only reach the modular diagonal surfaces of level 2 and 4, which are rational.

Expanded:

- **Item 1.** The curves: 30 from the ten Pythagorean triples of the web (E_k, Frey_k, Leg_k), 36 from pairs of entries, plus the difference curves and the CM curves. The test uses F_p-points of the nine-square variety, so no rational solution is needed. The same holds in every class with square centre for the eight line curves (`wfp_general.log`), and one descent step up, on the cover where all ten triples are exact Gaussian squares (section 4.1).
- **Item 2.** The solution ties characters of DIFFERENT curves together; the theorems of Mazur, Kenku, Kamienny-Kenku-Momose, Najman, Fujita and Rouse-Zureick-Brown constrain ONE curve at a time. Each curve of the web already sits at the edge of what those theorems allow (torsion Z/2 x Z/8, isogeny class of 8 curves with a 16-isogeny, Z/4 x Z/16 resp. Z/8 x Z/8 over the compositum of all quadratic fields), which is why every near-miss is exactly one square away.
- **Item 3.** In full: n1 = chi1(E_tau) chi2(E_sigma) and n2 = chi2(E_tau) chi1(E_sigma), where chi1 = 2uv is the 32-isogeny character and chi2 = u^2 - v^2 the full-4-torsion character of a triple (u, v, w); each factor is a non-square by Fermat, the product is unconstrained.
- **Item 5.** Confidence that item 1 is correct as stated: high for the 2-power part (F_p-points and rational test beds agree, and both near-misses are covered by the factoring proof of section 5); moderate that the list of curves is the right list.

## Numbered assumptions and their kill tests

| # | assumption | kill test | result |
|---|---|---|---|
| A1 | Frattini reduction. A curve with full rational 2-torsion has pro-2 image G inside the forced group H. A proper closed subgroup of a pro-2 group lies in a subgroup of index 2. So "the image is smaller than H", equivalently "the point lifts to some modular curve of 2-power level strictly above X_H", happens iff some non-trivial product of the quadratic characters of H (the Frattini quotient H/Phi(H)) is a square. | `frattini.py`: H/Phi(H) computed in GL2(Z/16) and GL2(Z/32) for H_T8, in GL2(Z/8) and GL2(Z/16) for H_Frey and H_24 | order 32 (rank 5) in all three cases, the same at both levels. The group theory is standard; the computed part passed |
| A2 | The five characters are: for E(u,v): Y^2 = X(X+u^4)(X+v^4), u^2+v^2 = w^2 (torsion Z/2 x Z/8, group H_T8): -1, 2, chi1 = 2uv, chi2 = u^2-v^2, chi3 = u w (u+v)(v+w). For Frey(u,v,w): Y^2 = X(X+u^2)(X+w^2) (Z/2 x Z/4 over Q, Z/4 x Z/4 over Q(i)): -1, 2, uv, uw, u(u+w). For Leg(p,q): Y^2 = X(X+p^2)(X+q^2) (Z/2 x Z/4): -1, 2, q^2-p^2, pq, p(p+q). (Derived by halving torsion points.) | `validate_chars.py`, `validate_h24.py`: for 5 + 5 + 6 curves, every prime that splits completely in Q(E[16]) (resp. Q(E[8])) must split in the five quadratic fields, and the space of square classes trivial at all such primes must have dimension exactly 5 | 0 violations at 607 + 1385 + 1462 split primes; dimension 5 in all 16 cases except where two of the five classes coincide numerically (Frey(3,4,5), Frey(8,15,17), Frey(7,24,25), Leg(3,5): dimension 4, as it must be) |
| A3 | The ten triples and the atom group. A class-1 solution carries ten Pythagorean triples (section 2); every character of every curve considered is a product of the atoms a1 = uv, a2 = uw, a3 = u(u+w), a4 = u(u+v), a5 = u(u-v) of one triple (50 atoms), or of the pair atoms of section 2.3. | identities by sympy (`irred.py`); the edge-root identities come out of the F_p computation without being put in | passed |
| A4 | Identity test on F_p-points. If a product f of atoms equals (constant) x (square) in the function field of the nine-square variety W, then the Legendre symbol of f is constant on the F_p-points of W for all good p. So two F_p-points with different symbols kill the identity; the surviving products are then checked to be polynomial identities by hand. | positive control: the method returns exactly the known identities (2 on the five-square family, where the function field is rational; 20 on W, each explained in section 4); negative control: rank 30 is reached at 8 single primes separately (`wfp_perprime.log`) | passed. Not proved: that no bad prime interferes (22 primes agree), and that W is irreducible (a relation valid on one component only would be reported as "no relation"). Evidence for one geometric component: the number of F_p-points of W with all atoms non-zero is 1.00, 0.97, 0.95 times p^2 at p = 1009, 1033, 1097 (`wfp5.log`), and the points of the cover W' number 233,472 against 222,496 expected for a connected cover of degree 64 |
| A5 | Class 1 is enough for the eight line triples. The general case N(T)N(S) = square is T = zeta^2 conj(S) up to a rational factor; class 1 is its pull-back under S = sigma^2. A relation on the general variety pulls back to a relation on W, so absence on W gives absence in every class for triples 3 to 10. | `wfp_general.py`: the same search in the general parametrisation, 17 primes, 473,088 points, 40 atoms (triples 3 to 10) | passed: rank 28, 12 relations, all of the tautological shapes of section 4, none on one triple |
| A6 | Sign symmetry. The variety of nine roots R_ij (R_ij^2 = c + i n1 + j n2) has the automorphisms that flip the sign of one root. | immediate from the equations | used in section 6 |
| A7 | The list of curves is the natural list (section 2). | none possible | a choice; other curves are not covered |
| A8 | The quoted theorems (section 1) are as quoted. | consistency with my computations only: the torsion of every E_k is [8,2] over the three quadratic fields and Q(zeta_8), isogeny classes have 8 curves and largest cyclic degree 16, the eight genus-1 double covers have rank 0 | consistent; papers not read |
| A9 | Descent step (used only in section 4.1). The six classes kappa_k = 2(u_k + w_k), k = 5..10, are unramified in codimension 1 on W because kappa_k times 2(w_k - u_k) is the square (2 v_k)^2. A rational solution therefore lies on the twist W'_d of W' = W(sqrt kappa_5, ..., sqrt kappa_10) by d = (the classes of the kappa_k at the solution). The d that occur are not confined to a fixed finite set of primes: kappa_5 has odd order along the exceptional curves over the nodes of W above a = t2 = 0 and b = t1 = 0 (argued), and on rational six-square points its class is +-1 or +-2 times a divisor of gcd(a, t2) gcd(b, t1) (`kappa_gcd.log`: 63 points with r, g < 60, 0 violations, 36 different classes). These look like the program's fine classes. Claim: an identity f = c g^2 on any twist W'_d becomes, over Q(sqrt d_5, ..., sqrt d_10), an identity on W'; since f is defined over Q it is then c'' times a square on W' with a rational c''. So testing W' alone covers every twist. | `kappa_patterns.py`: all 64 sign patterns of (kappa_5, ..., kappa_10) occur on F_p-points for p = 179, 181, 191, 197, 199, so the cover does not split; `kappa_quad.py`: for p = 1 mod 8 the pooled patterns (60 of 64 seen) satisfy no polynomial relation of degree <= 3. The descent claim itself is ARGUED (it needs W' geometrically irreducible, not proved) | partly tested |

## 1. The theorems worked backward from

All "quoted, not read" unless said. Links are to the place where the wording was seen.

- **Mazur (torsion over Q).** Z/N for N = 1..10, 12; Z/2 x Z/2N for N = 1..4. So Z/2 x Z/8 is the largest 2-primary group and Z/2 x Z/16 does not occur. (From memory; restated in most of the papers below.)
- **Mazur, Kenku (cyclic isogenies over Q).** Degrees N <= 10, 12, 13, 16, 18, 25 (X_0(N) of genus 0) and 11, 14, 15, 17, 19, 21, 27, 37, 43, 67, 163; nothing else. 32 and 48 are not on the list. Kenku: at most eight curves in an isogeny class. Quoted from Table 1.1 and Theorem 1.1 of [arXiv 2206.08891](https://arxiv.org/pdf/2206.08891v1) and from [Chou, arXiv 1711.00412](https://arxiv.org/pdf/1711.00412).
- **Kenku-Momose, Kamienny (torsion over quadratic fields).** 26 groups: Z/N, 1 <= N <= 18, N != 17; Z/2 x Z/2N, N <= 6; Z/3 x Z/3N, N = 1, 2; Z/4 x Z/4. So Z/2 x Z/16 and Z/4 x Z/8 occur over no quadratic field. Quoted from the introduction of [Najman, arXiv 1211.2188](https://arxiv.org/pdf/1211.2188).
- **Najman; Gonzalez-Jimenez and Tornero (curves over Q, base-changed to quadratic fields).** In the growth table of [arXiv 1411.3468](https://ar5iv.labs.arxiv.org/html/1411.3468) the row for E(Q)_tors = Z/2 x Z/8 contains only Z/2 x Z/8: the torsion of such a curve does not grow in any quadratic field. (Seen in a snippet of the table.)
- **Chou (curves over Q over quartic Galois fields).** The list in Theorem 1.2 of [arXiv 1511.01126](https://arxiv.org/pdf/1511.01126) includes Z/2 x Z/16 (the snippet shows "Z/2 x Z/2N2, N2 = 1..6, 8"); Z/4 x Z/8 over biquadratic fields is from memory, not seen. So over quartic fields the one-step structures are no longer forbidden in general.
- **Fujita (curves over Q over F = Q(2^infinity), the compositum of all quadratic fields).** If E(Q)_tors = Z/2 x Z/8 then E(F)_tors = Z/4 x Z/16. If E(Q)_tors = Z/2 x Z/4 then E(F)_tors is Z/4 x Z/8 or Z/8 x Z/8, the latter exactly when M - N is a square (for Y^2 = X(X+M)(X+N)), which is the case of the Frey curves here. Quoted from Fujita's own summary, [RIMS Kokyuroku 1376](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1376-10.pdf) (snippet). Consequence used below: every E_k has Z/4 x Z/16 and every Frey_k has Z/8 x Z/8 over F; as I remember Fujita's list these are its two largest 2-primary groups; and over F a square condition on rational numbers is empty, so nothing can be added there.
- **Rouse and Zureick-Brown (2-adic images, non-CM curves over Q).** Exactly 1208 possible images; the index divides 64 or 96; the image is the full inverse image of its reduction mod 32; outside eight listed j-invariants every case is a rational point of a modular curve with infinitely many points. [arXiv 1402.5997](https://arxiv.org/abs/1402.5997) (abstract seen; statement quoted from the restatements in [arXiv 2302.06094](https://arxiv.org/pdf/2302.06094) and [arXiv 2310.19987](https://arxiv.org/pdf/2310.19987)). I did not look up which of the 1208 groups have torsion Z/2 x Z/8. My own computation (section 3): all 28 non-constant index-2 covers of X_1(2,8) have genus 1 (rank 0), 2 or 3 and no non-cuspidal point with m, |n| <= 700, which is what the theorem predicts if the image for torsion Z/2 x Z/8 is always the full group H_T8. The classification of 2-adic images of whole isogeny-torsion graphs (arXiv 2302.06094) would settle this by table look-up; not read.
- **Kani and Schanz (modular diagonal quotient surfaces Z_{N,eps}: pairs of curves with isomorphic N-torsion).** Rational for N <= 5; K3 for (6,5), (7,3), (8,3), (8,5), (9,1), (12,1); Kodaira dimension 1 for (8,7), (9,2), (10,1), (10,3), (11,1); general type for N >= 11 otherwise. Quoted through a machine summary of the introduction of [Frengley, arXiv 2408.09830](https://www.arxiv.org/pdf/2408.09830), which also says that infinite families of N-congruent pairs are known for N <= 14 and states the Frey-Mazur conjecture as: no non-isogenous N-congruent pairs over Q for N large.

## 2. The curves attached to a solution

### 2.1 Ten Pythagorean triples (identities computed, `irred.py`)

Notation of the brief; class 1: T = tau^2, S = sigma^2, tau = r1 + i r2, sigma = g1 + i g2, n_tau = N(tau), n_sigma = N(sigma), M = n_tau n_sigma, T S = p1 + i p2, T conj(S) = q1 + i q2, corner roots C1^2 = c0 + n1, C2^2 = c0 - n1, C3^2 = c0 + n2, C4^2 = c0 - n2. Edge roots: e1 = p1 + p2, e2 = p1 - p2, e3 = q1 + q2, e4 = q1 - q2, with e1^2 = c0 + n1 + n2, e2^2 = c0 - n1 - n2, e3^2 = c0 + n1 - n2, e4^2 = c0 - n1 + n2, and

    e1 = a t1 + b t2 = A s1 + B s2,   e3 = a t1 - b t2 = B s1 + A s2,
    e4 = b t1 + a t2 = A s1 - B s2,   e2 = b t1 - a t2 = B s1 - A s2.

| k | triple (u, v, w) | line of three squares (difference) | exists when |
|---|---|---|---|
| 1 | (s1, s2, n_tau) | none: N(T) is a square | class 1 |
| 2 | (t1, t2, n_sigma) | none: N(S) is a square | class 1 |
| 3 | (p1, p2, M) | e2^2, M^2, e1^2 (n1 + n2) | centre and edges (five squares) |
| 4 | (q1, q2, M) | e4^2, M^2, e3^2 (n1 - n2) | centre and edges |
| 5 | (a t1, b t2, C1) | e3^2, C1^2, e1^2 (n2) | corner c0 + n1 |
| 6 | (b t1, a t2, C2) | e2^2, C2^2, e4^2 (n2) | corner c0 - n1 |
| 7 | (A s1, B s2, C3) | e4^2, C3^2, e1^2 (n1) | corner c0 + n2 |
| 8 | (B s1, A s2, C4) | e2^2, C4^2, e3^2 (n1) | corner c0 - n2 |
| 9 | ((C1+C2)/2, (C1-C2)/2, M) | C2^2, M^2, C1^2 (n1) | corner pair c0 +- n1 (the A+ configuration) |
| 10 | ((C3+C4)/2, (C3-C4)/2, M) | C4^2, M^2, C3^2 (n2) | corner pair c0 +- n2 |

A line x^2, y^2, z^2 with difference d corresponds to the triple ((z+x)/2, (z-x)/2, y), and 2uv = d. Triples 3, 4, 9, 10 share the hypotenuse M.

### 2.2 Three curves per triple

- **E_k: Y^2 = X(X+u^4)(X+v^4).** Torsion Z/2 x Z/8 (the point (u^2 v^2, u^2 v^2 w^2) has order 4 and is a double). This is the universal curve over X_1(2,8) = the conic u^2 + v^2 = w^2. Its 2-isogeny class is the tree of eight curves with a cyclic 16-isogeny (computed symbolically, section 3, and by `ellisomat` on every test bed): the class is already at Kenku's bound.
- **Frey_k: Y^2 = X(X+u^2)(X+w^2)** (= Y^2 = X(X-u^2)(X+v^2) after a shift; this is P12 of quot.md for the triple of T). Torsion Z/2 x Z/4, full 4-torsion over Q(i), Q(E[8]) multiquadratic of degree 32 (computed: Phi(H_Frey) is trivial modulo 8), isogeny class of eight curves with largest cyclic degree 16 on every test bed.
- **Leg_k: Y^2 = X(X+u^2)(X+v^2).** Torsion Z/2 x Z/4, generic for X_1(2,4).

Characters (A2), all with -1 and 2: E_k: 2 a1, a4 a5, 2 a2 a3 a4. Frey_k: a1, a2, a3. Leg_k: a1, a4, a4 a5.

### 2.3 Curves from pairs of entries, from differences, and from lines

- **Pair curves** Leg(R_i, R_j): Y^2 = X(X+R_i^2)(X+R_j^2) for each of the 36 pairs of the nine roots; this is Y^2 = X(X-P)(X+Q) with P = R_i^2, Q = R_j^2 - R_i^2, P + Q = R_j^2. Characters -1, 2, D_ij = R_j^2 - R_i^2, A_ij = R_i R_j, B_ij = R_i(R_i + R_j).
- **Difference curves** Y^2 = X(X-n1)(X+n2), Y^2 = X(X+n1)(X+n2) and the like (the second carries the four points X = c0 - n1 - n2, c0 - n1, c0 - n2, c0, all doubles). Characters among -1, 2, n1, n2, n1 + n2, n1 - n2.
- **Roots in progression**: Y^2 = (X-x^2)(X-y^2)(X-z^2) is the congruent number curve of the difference, j = 1728, CM; its quadratic characters are -1, 2 and the difference (argued, not computed). Rouse-Zureick-Brown does not apply (CM); nothing to force.
- **Curves of quot.md** depend on T alone (with t as the coordinate on the fibre). By the lemma in section 5 a function of tau alone never becomes a square on W unless it already is one, so their images are those of the relaxed family. Not examined further.

## 3. Backward pass: what one step beyond Z/2 x Z/8 needs (computed and argued)

With (u, v, w) = (m^2-n^2, 2mn, m^2+n^2) up to scaling: chi1 = 2uv ~ mn(m^2-n^2); chi2 = u^2-v^2 = m^4 - 6m^2n^2 + n^4; chi3 = uw(u+v)(v+w) ~ (m^4-n^4)(m^2+2mn-n^2). The 2-isogeny tree of E = E(u,v), by the rule "the curve 2-isogenous to Y^2 = X(X^2+alpha X+beta) has full 2-torsion iff beta is a square":

    E_c --- E --- E_a --- E_b --- L1          E_a: Y^2 = X(X-w^4)(X-(u^2-v^2)^2)
            |      |       |                  E_b: Y^2 = X(X-(u+v)^4)(X-(u-v)^4)
           E_d    L3      L2

E_c, E_d have full 2-torsion iff u^2-v^2 resp. v^2-u^2 is a square; L1, L2 iff 2uv resp. -2uv is a square; L3 iff -1 is a square. (E_b has Legendre parameter ((u-v)/(u+v))^4: for k = 1 this is x^-4 with x = a/b, so the "x in Pi_2" side of A+ sits in the same isogeny class as the tau-curve.)

| forbidden structure | theorem | needs | a solution supplies (for the triple k in question) |
|---|---|---|---|
| cyclic 32-isogeny over Q through L1 or L2 | Kenku (X_0(32) has only cusps) | chi1 = +-square | chi1(E_k) = the difference of the line, up to squares: n2 (k = 5, 6, 10), n1 (k = 7, 8, 9), n1+n2 (k = 3), n1-n2 (k = 4); and n1 = chi1(E_tau) chi2(E_sigma), n2 = chi2(E_tau) chi1(E_sigma) |
| cyclic 32-isogeny through E_c or E_d; equivalently Z/4 x Z/8 over Q(i) | Kenku; Kamienny-Kenku-Momose | chi2 = +-square | chi2 = e1 e2, e3 e4, e1 e3, e2 e4, e1 e4, e2 e3 for k = 3..8 (products of two edge roots); C1 C2, C3 C4 for k = 9, 10 (products of opposite corner roots); ab, AB for k = 1, 2 |
| Z/2 x Z/16 over Q | Mazur | chi1 and chi3 squares | nothing on chi3 |
| Z/2 x Z/16 over a quadratic field Q(sqrt d) | Kamienny-Kenku-Momose | chi1 and chi3 in {1, d} x squares | over Q(sqrt n2) the curves E_5, E_6, E_10 have chi1 trivial; chi3 is unconstrained |
| any 2-adic image smaller than H_T8 | Rouse-Zureick-Brown (if their table says the image is always H_T8 for this torsion; not looked up) | one of the 31 products of -1, 2, chi1, chi2, chi3 a square | none (section 4) |
| more than Z/4 x Z/16 over Q(2^infinity) | Fujita | cannot be produced by square conditions on rational numbers | not applicable |

Computed (`onestep.log`): the 28 non-constant double covers z^2 = c chi1^e1 chi2^e2 chi3^e3 of X_1(2,8) are 8 curves of genus 1 (c times chi1 or chi2; all of rank 0 by PARI `ellrank`, torsion [2,2]), 16 of genus 2 and 4 of genus 3; no non-cuspidal rational point with 1 <= m <= 700, |n| <= 700. The genus-1 covers z^2 = c mn(m^2-n^2) are the congruent number curves for 1 and 2: "no cyclic 32-isogeny in this family" is Fermat's theorem.

**Dictionary (argued).** The d-twist of the cover z^2 = mn(m^2-n^2) is the congruent number curve E_d: Y^2 = X^3 - d^2 X, and "three squares in progression with difference d" is a rational point on it. In modular terms such a line is an elliptic curve E_k over Q with a rational cyclic 16-isogeny whose last curve acquires full 2-torsion, hence a 32-isogeny, over Q(sqrt d). So Robertson's three points on E_{n1} are the three curves E_7, E_8, E_9, which acquire 32-isogenies over the same field Q(sqrt n1), and the condition that their hypotenuses squared C4^2, M^2, C3^2 are in progression with difference n2 is one more curve of the same kind, E_10, for the field Q(sqrt n2). The web closes on itself; no single curve in it leaves the allowed list.

## 4. The main computation: square classes on the nine-square variety (computed)

Scripts `wfp.py`, `wfp_perprime.py`, `wfp_analyse.py`, `wfp2.py`, `wfp3.py`. W = class-1 parameters (tau, sigma) in P^1 x P^1 together with square roots of the required corners. For each prime p all F_p-points with every atom non-zero are enumerated (all sign choices of the corner roots), each point gives the vector of Legendre symbols of the atoms, and the relations "product of atoms = constant x square" are the vectors orthogonal to all differences of points, intersected over the primes.

Result, 22 primes from 131 to 251 (`wfp_analyse.log`; the code labels S6, S7 mean five and six squares):

| system | squares | triples | F_p-points | atoms | rank | relations | relations on one curve | pairs of curves sharing a character |
|---|---|---|---|---|---|---|---|---|
| centre + edges | 5 | 1-4 | 745,216 | 20 | 18 | 2 | none | Frey_3, Frey_4 (the class of M) |
| + corner c0+n1 | 6 | 1-5 | 717,312 | 25 | 20 | 5 | none | same |
| + corner c0-n1 (A+) | 7 | 1-6, 9 | 674,816 | 35 | 24 | 11 | none | + (5,6): the step n2 |
| + corner c0+n2 | 8 | 1-7, 9 | 599,296 | 40 | 26 | 14 | none | + (7,9): the step n1 |
| all nine | 9 | 1-10 | 493,568 | 50 | 30 | 20 | none | (3,4): M; (5,6), (5,10), (6,10): n2; (7,8), (7,9), (8,9): n1 |

Each new triple adds 5 atoms, 2 to the rank and exactly the 3 tautologies that define it. Extrapolation is not needed: the last row is the nine-square variety itself. (The rows are consistent with each other as they must be: W covers the A+ variety, so a relation there would pull back to W.)

The 20 relations on W, each a polynomial identity (read off from `wfp.log`):
- a2 a3 of triples 1, 2, 3 (and of 1, 2, 4) multiply to a square: for a triple that is a Gaussian square w(u+w) is 2w times a square, and n_tau n_sigma = M (2 relations).
- For k = 5, 6, 10: 2uv = n2 = (2 t1 t2)(ab); for k = 7, 8, 9: 2uv = n1 = (2 s1 s2)(AB) (6 relations).
- For k = 5, 6, 7, 8: u+v and u-v are edge roots, for example a t1 + b t2 = e1 and a t1 - b t2 = e3 (8 relations).
- For k = 9, 10: u+v and u-v are the corner roots C1, C2 (resp. C3, C4), which are the hypotenuses of triples 5, 6 (resp. 7, 8) (4 relations).

With the twist-sensitive classes kappa_k = 2(u+w) and w_k added (70 atoms, `wfp3.log`, 17 primes, 446,464 points) the rank stays 30; the 20 further relations are definitional (kappa is a square for the Gaussian triples 1 to 4, u_5 = a t1, and so on). A basis of the 30 independent classes: s1, s2, n_tau, a, b; t1, t2, n_sigma, A, B; p1, p2, q1, q2; e1, e2, e3, e4; C1, C2, C3, C4; a t1 + C1, b t1 + C2, A s1 + C3, B s1 + C4; C1 + C2, C1 + C2 + 2M, C3 + C4, C3 + C4 + 2M.

Pair curves and difference curves (`wfp2.log`, 17 primes, 161,280 points with random signs of all nine roots): of the 36 x 7 products of the three non-constant characters of one pair curve, none is constant modulo squares; of the 15 products of n1, n2, n1+n2, n1-n2, none; the only coincidences between two different pair curves are equal differences (96 cases, all of the form D = D).

Per-prime behaviour (`wfp_perprime.log`, `wfp5.log`): the non-degenerate F_p-points of W come in orbits of 2048 or 4096 under the visible symmetries (sign changes of the four corner roots and a group of order about 256 acting on (tau, sigma)), so there are only about p^2/4096 independent orbits: about 2 at p = 100, about 90 at p = 600. 12 of the 18 primes from 43 to 127 have no point at all. This is small-number scatter, not an obstruction, and it is the reason the final runs use primes above 130 and pool many of them.

**Consequences (argued from A1, A2, A4).**
- For every k and each of E_k, Frey_k, Leg_k the five characters stay independent on W, so the image of Galois over the function field Q(W) is the whole forced group. There is no rational map from W to a modular curve of 2-power level strictly above X_1(2,8) (resp. the level-8 curve of the Frey family, resp. X_1(2,4)) compatible with the moduli maps. Same for the 36 pair curves.
- In particular nothing is forced beyond Z/2 x Z/8 over Q, Q(i), Q(sqrt 2), Q(sqrt -2), Q(zeta_8) for E_k: growth over a subfield of Q(zeta_8) would make a product of chi1, chi2, chi3 equal to +-1 or +-2 times a square, a relation with a constant, and those are excluded too.

### 4.1 One descent step up, and the half-angle classes (computed; uses A9)

The identity test on W could miss an identity that only appears after a descent. Two further runs:

- **Perimeters** (`wfp4.log`, 17 primes, 446,464 points, 80 atoms). Add P_k = u_k + v_k + w_k for each triple. If u + iv = kappa (m + in)^2 then P = 2 kappa m(m+n), so P_k carries the class m(m+n) that decides whether the point of the line is divisible by 4 and that enters the curves built from the half-angle pair (m, n). Result: rank 40 = 30 + 10. The ten perimeter classes are independent of everything else and of each other.
- **The cover W'** (`wfp5.log`). On a rational solution kappa_5, ..., kappa_10 take some values d_5, ..., d_10 modulo squares (A9), so the solution lifts to a twist of W' = W(sqrt kappa_5, ..., sqrt kappa_10); on W' every one of the ten triples is an exact Gaussian square u + iv = (m + in)^2 with m = rho/2, n = v/rho, rho^2 = kappa. New invariant classes on W': the products rho_k rho_l of even bidegree (8 of them: rho_3 rho_4, rho_1 rho_2 rho_3, rho_3 rho_k for k = 5..10). By A9 an identity on any twist gives an identity on W' with another constant, so it is enough to test W'; W' has F_p-points with all symbols of -1 and 2 trivial when p = 1 mod 8, which is the convenient case. Run: the 30 primes p = 1 mod 8 from 281 to 1097; W' has points at 19 of them, 233,472 points in 57 orbits; 68 atoms (50 old, 10 perimeters, 8 new). Result: rank 42, 26 relations = the 20 tautologies plus the 6 statements "kappa_k is a square". No relation involves a rho-product or a perimeter. So also after this descent step, with all ten Gaussian square roots in hand, no product of natural classes is forced to be a square.

Scope of this run: by A9 it covers every twist. (The kappa_k are therefore not torsor or Brauer classes on a smooth model, and I did not look at the algebras (kappa_k, kappa_l); that belongs to the Brauer search.) Not excluded: identities that need a second descent step (square roots of the rho-products), and anything that is not an identity.

## 5. A lemma on separated functions (argued; irreducibility computed)

The corner forms F1, ..., F4 are irreducible over Q of degree 8 in (r1, r2, g1, g2), pairwise coprime, and each involves both tau and sigma (`irred.log`). By Kummer theory a function f of (tau, sigma) becomes a square in Q(W) = Q(tau, sigma)(sqrt F1, ..., sqrt F4) iff f is a product of some of the F_i times a square. A product g(tau) h(sigma) is never of that form unless it is a square already. So no curve that depends on tau alone, on sigma alone, or whose characters are products of a tau-character and a sigma-character changes its image when the corners are imposed. This covers E_1, E_2, their Frey and Leg curves, the curves of quot.md, and the steps n1, n2 themselves.

**Proof-level check for the polynomial characters (computed by factoring, `kummer_proof.log`).** The same criterion decides any character that is a polynomial in (tau, sigma): it is a constant times a square on W iff its squarefree part is a product of F_i's. Factoring over Q: every irreducible factor of s1, s2, a, b, n_tau, t1, t2, A, B, n_sigma, p1, p2, q1, q2, e1, ..., e4 has degree at most 4, so no F_i (degree 8) occurs, and no non-trivial product of the characters of one curve is a constant times a square on the base, for: E_1, ..., E_4 (all 7 products of chi1, chi2, chi3 each), E_5, ..., E_8 (the 3 products of chi1 and chi2, i.e. exactly the 32-isogeny and the Z/4 x Z/8-over-Q(i) near-misses of section 3), Frey_k and Leg_k for k = 1..4, and the 15 products of n1, n2, n1+n2, n1-n2. For these the statement "not forced on W" does not rest on F_p-points; it rests on Kummer theory for Q(W) over Q(tau, sigma), the irreducibility of the F_i, and sympy's factorisations. For chi3 of E_5, ..., E_10, for chi2 of E_9, E_10 (which is C1 C2, resp. C3 C4, not a square because the sign change of C1 negates it), for the Frey and Leg curves of triples 5 to 10 and for the pair curves, the evidence is the F_p computation of section 4.

## 6. Points: forced torsion or forced divisibility (argued)

The brief's obstacle is that a solution gives points, not level structure. Could the nine squares force a point to be torsion, a combination of points to vanish, or a point to be divisible by 4? On the variety of nine roots each root can be sign-flipped by an automorphism (A6).
- The points given by a solution have Y = product of three roots (for example X = c0 on Y^2 = X(X+n1)(X+n2) with Y = M C1 C3). On each curve considered (the four L-shaped points on Y^2 = X(X+n1)(X+n2); Robertson's three points on E_{n1}), every point uses a root that no other point on that curve uses. Flipping that root negates that point only, so a forced relation sum n_i P_i = torsion forces 2 n_i P_i = torsion for each i, i.e. n_i = 0 (the P_i are not torsion on the relaxed families). No forced relation, no forced torsion.
- A point with X = R_a^2, X + d1 = R_b^2, X + d2 = R_c^2 is a double; one of its halves is again a double iff (R_a+R_b)(R_a+R_c) and (R_a+R_b)(R_b+R_c) are squares. Flipping R_b turns the first into (R_a-R_b)(R_a+R_c); the quotient is -d1 up to squares. So 4-divisibility forced for all sign choices would force a step to be a constant times a square, which section 4 excludes.

## 7. Test beds: actual rational relaxed solutions (computed, `testbeds.log`, `pairs.log`)

TB1 five squares (tau = 3+2i, sigma = 4+i); TB2 six squares (tau = 2+i, sigma = 3+2i, the A+ example with two of three forms: 35^2 + 12^2 = 37^2); TB3 six squares (tau = 4+3i, sigma = 7+2i); TB4 the seven-square square 373^2, 289^2, 565^2 / 360721, 425^2, 23^2 / 205^2, 527^2, 222121, which has four lines of three squares, triples (385,180,425), (408,119,425), (275,252,373), (156,133,205) (it is not in the brief's parametrisation: one edge is not a square); TB5 the wrong-class A+ point T = (4-i)^2, S = 165+124i of wild_a; six random triples as control. 27 triples in all.

- Every E_k: torsion [8,2] over Q, Q(i), Q(sqrt 2), Q(sqrt -2) and Q(zeta_8); isogeny class of 8 curves, largest cyclic degree 16; the five characters independent, so the 2-adic image is the full H_T8. No difference between test beds and controls, and no growth from five to seven squares.
- Every Frey_k: [4,2], [4,4], [4,2], [4,2], [4,4]; class of 8 curves, largest cyclic degree 16. Its five characters have rank 5, or rank 4 in 8 of 27 cases (7 on test beds, 1 control). Each drop is a coincidence inside one triple: mn equal to +-1 or +-2 times a square, or the primitive hypotenuse a square (tau = 2+i, 4+i, 4+3i, 8-i, both triples of hypotenuse 425 in TB4, control m = 32, n = 9). These are genus-0 subfamilies of the Frey family, visible because the examples are small; nothing forbidden, and nothing that grows with the number of squares.
- Pairs (`pairs.log`, primes below 20,000): a_p is p+1 modulo 16 for every curve with Z/2 x Z/8, so traces modulo 16 cannot distinguish anything; I compared a_p modulo 32 and the group E(F_p)[16]. Agreement 54 to 59 % (mod 32) and 34 to 39 % (group) for control pairs and for all test-bed pairs, except the two pairs that share the step character (TB4: the two columns with difference n2; TB5: triples 5 and 6): 62 % and 43 to 44 %. Never near 100 %.

## 8. Second kind of bridge: pairs of curves (computed + argued)

- E_k[2] is the trivial Galois module for all k, and Frey_k[4] is the same module for all k (rational point of order 4, Q(Frey[4]) = Q(i)). So every pair (E_k, E_l) is a point of Z_{2,1} and every pair (Frey_k, Frey_l) a point of some Z_{4,eps}; both are rational surfaces (Kani-Schanz, N <= 5), so there is no information.
- E_k[4] is isomorphic to E_l[4] only if chi2(k) = chi2(l) up to -1 and squares (Q(E_k[4]) = Q(i, sqrt chi2)); E_k[8] needs the same; E_k[16] needs all three non-constant characters to agree. Section 4: no two of the ten curves share chi2, and the only shared characters are the steps (chi1) inside {5, 6, 10} and inside {7, 8, 9}. So the solution conditions do NOT say "E_k[2^j] is isomorphic to E_l[2^j]" for any j >= 2 (j >= 3 for Frey) and any pair; through these pairs the solution surface is not one of the K3 or general-type modular diagonal quotient surfaces. In particular E_tau and E_sigma share nothing beyond the forced torsion.
- What the solution does give is entanglement among THREE or more curves, all tautological: chi2(3) chi2(5) chi2(8) = (e1 e2)(e1 e3)(e2 e3) = square, and so on. The level-4 fields of the six curves E_3..E_8 are generated by the six pairwise products of the four edge roots, those of E_9, E_10 by C1 C2 and C3 C4. I know no classification theorem for such triples; over the five-square family they exist in a two-parameter family, so there is no finiteness to work backward from.
- Odd level (computed, `oddcong.log`): for the 190 pairs among E_1, ..., E_10, Frey_1, ..., Frey_10 and l = 3, 5, 7, a forced l-congruence (even up to a quadratic twist) would give a_p = +-a_p' modulo l at every F_p-point of W; every case fails at 407 or more of 1,500 base points. No forced congruence of level 3, 5 or 7.
- No two of the 66 curves are isogenous, even up to quadratic twist, identically on W (argued): isogenous curves have the same 2^infinity division field, a twist changes the character group by at most one class, and every pair differs in at least two non-constant characters.

## 9. Odd level (computed, `oddiso.log`)

Each E_k and Frey_k already has a cyclic 16-isogeny in its class, so a forced rational 3-isogeny would give a 48-isogeny, excluded by Kenku. Test: an l-isogeny forced identically on W would give an F_p-rational l-isogeny at every F_p-point, i.e. a_p^2 - 4p a square modulo l. On 2,400 base points of W (primes 131 to 181), for every k = 1..10, both families and l = 3, 5, 7, 11, 13 (`oddiso2.log`), between 21 % and 65 % of the points have a_p^2 - 4p a non-square modulo l. So no isogeny of degree 3, 5, 7, 11 or 13 is forced. On the 27 test-bed curves `ellisomat` finds no odd isogeny either.

## 10. Why the bridge cannot exist in this form, in three sentences

A solution is a rational point of a surface that maps to ten copies of X_1(2,8), a curve of genus 0 with infinitely many rational points; the corner conditions are conditions on PRODUCTS and SUMS of coordinates of different copies (the legs of the corner triples are a t1 and b t2; in Legendre terms the parameters are t^4, x^-4, (t/x)^4, (xt)^4), and multiplication of Legendre parameters is not a Hecke correspondence. The only way such a point can violate a classification theorem for ONE elliptic curve with full 2-torsion is through an index-2 lift, and the 30 independent square classes on the surface leave no such lift. The model case (four squares in progression) works because there the whole solution set is a curve of genus 1 that has rank 0; here the solution set is a surface, and the modular curves through which it could be squeezed are exactly the ones section 4 rules out.

Context (argued): the surface G0 of wild_a (x^2+t^2 and 1+x^2 t^2 squares) is the elliptic surface Y^2 = Z(Z+1)(Z+t^4) over the t-line, with fibres I_8, I_8 and four I_2 (Euler number 24): an elliptic modular K3 surface for a level-8 group of index 24 with cusp widths 8, 8, 2, 2, 2, 2 (my reading: Gamma_0(8) intersected with Gamma(2); not checked against a table). The A+ surface is its (Z/2)^2 cover by the two modular double covers of the two bases (t in Pi, x in Pi_2). A rational point of an elliptic modular surface is a point on a curve with level structure, which is the obstacle named in the brief; the Kummer computation says the cover adds no level structure to any of the curves in sight.

## Not done

- Irreducibility of W, and a proof that no bad prime spoils A4, are missing; so "no relation" is computed, not proved. The tautologies are proved (they are identities).
- The Rouse-Zureick-Brown tables were not consulted: which labels correspond to H_T8, H_Frey, H_24 and to their 31 index-2 subgroups, and whether the genus 2 and 3 covers of section 3 are among their curves with only cuspidal points.
- Curves without full 2-torsion, curves over Q(i) that are not base changes, abelian surfaces (for example the Jacobians of the genus-2 quotients in wild_a and quot.md) and their level structures were not examined. Over Q(i) the allowed torsion groups are Mazur's list and Z/4 x Z/4 (quoted from a snippet of arXiv 1602.03582), a sharper target if a natural curve over Q(i) exists.
- Entanglement of three or more curves (section 8) has no classification theorem behind it that I know of; I did not search the literature on entanglement fields.
- Isogenies of odd degree above 13 were not tested.
- A9: which twists carry rational points was not determined; a second descent step was not tried.
- The pair curves and the general class were not rerun on the cover W'.

## Files

`frattini.py/.log` (A1); `validate_chars.py/.log`, `validate_h24.py/.log` (A2); `irred.py/.log` (identities, irreducibility); `kummer_proof.py/.log` (section 5); `wfp.py/.log`, `wfp_perprime.py/.log`, `wfp_analyse.py/.log/.json`, `wfp_relations.json` (section 4, triples); `wfp2.py/.log` (pair and difference curves); `wfp3.py/.log` (twist-sensitive classes); `onestep.py/.log` (section 3); `testbeds.py/.log`, `pairs.py/.log` (section 7); `wfp4.py/.log`, `wfp5.py/.log`, `wfp5_test.log`, `kappa_patterns.py/.log`, `kappa_quad.py/.log`, `kappa_gcd.py/.log` (section 4.1, A9); `wfp_general.py/.log` (A5); `oddiso.py/.log`, `oddiso2.py/.log` (section 9); `oddcong.py/.log` (section 8); `bridge_mod_checkpoint_0702.md` (earlier checkpoint, superseded).
