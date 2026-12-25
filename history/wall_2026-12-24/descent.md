Written with Claude (an AI model)

# DESCENT: is there an infinite descent for A+?

Run: 24 December 2026, 06:08 to 06:56 UTC (one restart at about 06:10), cloud workspace. Tier D (AI-written, not read by a person). Nothing was pushed, published or sent. Status words: "computed" = exact computation, script and log beside this file; "sampled" = finitely many rational points tried, so a missed case is possible; "argued" = a few lines of reasoning written here, unreviewed; "by hand" = a short calculation not machine-checked; "on record" = taken from the program's files without re-deriving. No novelty is claimed.

## BOTTOM LINE

1. **NO** for all five sources. None gives a map from a non-trivial solution to a smaller solution of A+ or of a finite list of sibling systems. This is a verdict on the five sources and on one cross-fibration check, not a proof that no descent of another kind exists.
2. **Obstruction (argued, with computations).** On a sigma-fibre a solution is a point P of the group E_t(Q) (every point solves the relaxed system) plus one condition that is not a coset condition: delta_A(P) = class of 2(Z(2P) + t^2) = 1. Halving P is the only height-lowering operation available, and it does not carry that condition to the half: the branch points of the condition are the halves of a 4-torsion point that is not a double, and they stay one Galois orbit (N4 and N16 irreducible on 10 of 10 fibres). In Fermat's cases the solution set is the whole group, so the half is a solution; here it is a genus 5 curve inside the group.
3. **What does work, fibre by fibre (computed; not found in the four files I read).** The first half of a Fermat step holds on every positive-rank fibre tested: congruences force the witness into the class of the degenerate points, P = (point of order 8) + 2P', on 34 of 34 fibres (33 by an exact test at good primes, the one rank 3 fibre only with a sampled test at the bad places), and up to level 8, P = (point of order 8) + 8P''', on the 22 small ones. The primes that do it change with the fibre; no uniform reason was found, and the tower cannot close because the degenerate points sit in the surviving class.
4. **Kill tests.** The twisted sibling 29(1+xi^2) = square has a solution on t = 8/15 (witness = generator + point of order 8) and the same sieve leaves exactly its class; the genus 2 quotient D_t has a non-torsion point with delta = 1 that is not a double (sigma = 34+13i); the circle form of the problem without the "square in the circle group" condition has 87 primitive solutions with radius at most 12,000. A step blind to the constant 2, to "Q is a double", or to squares in the circle group is wrong.
5. **Isogenies, torsion, symmetries.** The isogeny class of E_t has 8 curves and only E_t has torsion Z/8 x Z/2 (131 of 131 fibres); a return to the family is decided by conductor-32, rank-0 curves (Fermat's right-triangle theorem), a statement about the base and not about points of fibres. Torsion translations of order 1, 2, 4 are the sign and (a,b) -> (b,a) symmetries; order 8 gives an equivalent system of the same height. The symmetry group of the seven-line picture has order 4. Between different fibrations the only shared elliptic factor is the CM curve y^2 = x^3 - q^2 x.

## 0. Setup and dictionary

Brief's notation. xi = a/b, t = y/x, so up to squares the three forms are 1 + t^2, xi^2 + t^2, 1 + xi^2 t^2, and 1 + xi^2 is twice a square automatically (class 1). Pi = {t : 1 + t^2 square}, t = 2uv/(u^2 - v^2) for sigma = u + vi; z0 = sqrt(1 + t^2).

- **Sigma-fibre.** Fix t in Pi. G_t: y1^2 = xi^2 + t^2, y2^2 = 1 + xi^2 t^2. E_t: Y^2 = Z(Z+1)(Z+t^4). G_t is E_t itself, and (xi, y1, y2) -> (t^2 xi^2, t^2 xi y1 y2) is P -> 2P (computed on every point used: Z(2P), Z(2P)+1, Z(2P)+t^4 are squares; the converse is the standard 2-descent fact). This confirms what wild_a.md lists as argued. I call P the **witness** of the relaxed solution xi: Z(2P) = t^2 xi^2, and z(P) = t (xi + y1)(t xi + y2) for a suitable choice of signs (computed, 72 of 72 points, `s11_checks.py`).
- **The third condition.** 2(1 + xi^2) square <=> 2(Z(2P) + t^2) square <=> 2 N4(z(P)) square, where (identities computed with sympy)

      N4(z) = z^4 + 4t^2 z^3 + (4t^2 - 2t^4 + 4t^6) z^2 + 4t^6 z + t^8
            = (z^2 - t^4)^2 + 4t^2 z(z+1)(z+t^4) = (z + t^2)^4 + (2t(1 - t^2) z)^2.

  N4 is the norm form of the halves of R = (-t^2, t^2(1 - t^2)), the rational point of order 4 that is not a double; its splitting field is Q(i, sqrt(1 - t^2)). delta_A(P) := squarefree class of 2 N4(z(P)).
- **A+ on the fibre** <=> delta_A(P) = 1 only for the 8 points of exact order 8 (the degenerate points xi = +-1).
- **Tau-fibre** (fix xi in Pi_2, vary t): the same with E_xi: Y^2 = Z(Z+1)(Z+xi^4); torsion Z/4 x Z/2 on 9 of 9 tau tested, and all 8 torsion points are the trivial solutions t = 0, infinity (computed, `s4_factors.log`); third condition 1 + Z(2P)/xi^2 square.
- **Circle (torus) form (argued; control computed).** Let C be the circle group x^2 + y^2 = 1 and Sigma = {(z1, z2, z3) in C^3 : Im z1 + Im z3 = 2 Im z2}, a K3 surface (the (Z/2)^3 cover of the plane branched in the six lines y_j = +-1). A right triangle on the diameter with apex z has rational legs exactly when z is a square in C(Q) (2(1 + Re z) is a square). So A+ <=> Sigma(Q) has no non-trivial point whose three coordinates are squares in C(Q). The A+ surface is the preimage of Sigma under squaring on the torus C^3, unramified over the affine part. C(Q) is Z/4 times a free group on the primes 1 mod 4, so C(Q)/2C(Q) is infinite.

## 1. Source 1: halving on E_t and on the other elliptic factors. Verdict: NO

**1a. What "comes from a solution" means (computed).** Every P in E_t(Q) is the witness of a relaxed solution (two forms squares, t in Pi); in terms of the point Q = (t^2 xi^2, .) the relaxed solutions are exactly 2E_t(Q) (trivial 2-descent class). The third form is delta_A(P) = 1. Table for sigma = 4+i (t = 8/15, rank 1, generator G of height 2.035; `s1_fibres.log`):

| P | 2-descent class of P: (Z, Z+1, Z+t^4) | delta_A(P) |
|---|---|---|
| G | (-2, 2737, -5474) | 91802 |
| G + Q8 | (30, 345, 46) | 58 = 2 * 29 |
| 2G | (1, 1, 1) | 31970450352353 |
| 2G + Q8 | (-15, 1785, -119) | 1191826107025954 |

On the fibres 4+i, 5+2i, 5+4i (rank 1) and 8+5i (rank 2): 36 points tested, all classes delta_A different within each fibre, none equal to 1. delta_A is not a homomorphism and not a function of the 2-descent class; its image is infinite when the rank is positive (each class is the set of rational points of a twist of the genus 2 curve D_t). The set {delta_A = 1} has no group structure to descend in.

**1b. The half does not inherit a condition (computed + argued).** If P = 2P' then the condition on P' is "2 N4(z(2P')) square", i.e. 2 N16(z(P')) square with N16 of degree 16. N4 is irreducible with Galois group (Z/2)^2 and N16 is irreducible on 10 of 10 fibres (`s2_structure.log`). Argued: a sibling condition "g(P') is a square" implied algebraically would need a rational function g whose divisor is odd exactly on a proper Galois-stable part of the 32 zeros; irreducibility rules that out. So the only condition on the half is the pulled-back one: the same solution in other coordinates, on the unramified degree 4 cover of the genus 5 curve (genus 17). The other genus 5 quotients of that cover are pull-backs of D_t by cyclic 4-isogenies; they carry the same point at the same height. Argued for higher levels: E_t has no CM (its torsion is too large), so the Galois image on the 2-power torsion is open and the 2^k-division points of R lie in orbits of growing size; no finite list of siblings appears.

**1c. Step one of a descent does hold fibre by fibre (computed; `s8_sieve.log`, `s9_sieve_batch.log`, `s10_highrank.log`; first seen by sampling in `s7_local.log`).** Write P = B + sum n_i G_i with B torsion modulo the symmetries (O or a point Q8 of order 8) and G_i independent points saturated at 2. For each class (B, n mod N) I test whether 2 N4 can be a square at every good prime below 300 (exact, on E_t(F_p)) and at the bad places (sampled).

| level N | fibres on which only the class (Q8, n = 0) of the degenerate points survives |
|---|---|
| 8 (hence 2 and 4) | 22 of 22 fibres with u <= 14, proved positive rank and all generators found (19 of rank 1, 3 of rank 2): with the good primes below 300 alone (exact), one class of 2 * 8^r survives, necessarily that of the degenerate points |
| 16 | 16 of 22 (on 8+5i, 9+8i, 10+i, 10+3i, 11+10i, 14+3i one further class is alive with primes below 300; on the rank-1 ones it is n = 8) |
| 2, larger fibres | 11 of 11 fibres of rank 2 with 15 <= u <= 40 (good primes below 120, exact). On the rank 3 fibre 17+12i one further class survives all good primes below 100 and is removed only by the sampled test at the bad places (343 points; `s12_rank3.log`) |
| 4, larger fibres | 10 of 11 of those rank-2 fibres (24+11i keeps four classes with primes below 120) |

So on the 22 small fibres a hypothetical solution has witness P = Q8 + 8P''' (canonical height at least 64 times the smallest height of a non-torsion point). With z(P) = t(xi + y1)(t xi + y2), level 2 reads: (xi + y1)(t xi + y2) is +-2 times a square, with two companion statements. This is probably the fibre form of the program's class statements (e = 1; A8), which I did not read. Cautions. (i) The killing primes differ from fibre to fibre (small primes where E_t(F_p) is small do most of it); I found no uniform reason, and for high rank a bounded set of small primes cannot kill 2^(r+1) classes. (ii) One uniform local fact (argued, by residues): modulo 3 every solution has xi = +-1 and t = 0 or infinity, i.e. it reduces to a degenerate point; this fixes only the 3-adic class. (iii) The tower cannot terminate by congruences, since the degenerate points lie in the surviving class at every level; closing a fibre needs Chabauty-type input on that fibre.

**1d. The other elliptic factors (computed, `s4_factors.log`).** In X = xi^2 the A+ curve over sigma is the (Z/2)^4 cover of the line branched at 0, infinity, -1, -t^2, -1/t^2, and its Jacobian is isogenous to E_t x F_b^2 x F_d^2 with F_b: V^2 = (U+2t^2)(U+2t^4)(U+2) and F_d: V^2 = U(U+2)(U+2t^2) (the repetitions come from X -> 1/X; by hand). On 9 of 9 fibres the degenerate point xi = 1 maps to a torsion point of E_t but to a point of infinite order on F_b and on F_d, with 2-descent classes (1, 2, 2) and (2, 2, 1): not a double. So on F_b and F_d the solutions lie in a fixed non-trivial coset and halving does not even start at the degenerate point. E_t (and E_xi on the tau side) is the only factor on which "degenerate = torsion".

## 2. Source 2: the torsion Z/2 x Z/8. Verdict: NO (symmetries only)

Computed on 14 of 14 fibres (`s1_fibres.log`): of the 16 torsion points of G_t = E_t, the 8 of exact order 8 have xi^2 = 1 and class 1 (the degenerate points); the 4 of order 4 have xi = 0 (class 2, not on the A+ curve); the 4 of order 1 or 2 have xi = infinity. Translation by a torsion point T acts through 2T:

- order 1, 2: signs of (xi, y1, y2);
- order 4 (2T = (0,0)): xi -> +-1/xi, i.e. (a, b) -> (b, a); delta_A is unchanged (computed);
- order 8: delta_A changes. Computed (same classes on all points tested, 4 fibres): 2(Z(2P + Q4) + t^2) = Y(2P)(Y(2P) + (1 + t^2) Z(2P)) up to squares. So P + Q8 solves A+ exactly when y1 y2 (y1 y2 + z0^2 xi) is a square. Since (z0^2 xi, t(xi^2 - 1), y1 y2) is a right triangle (identity checked), this says that its half-angle parameter t(xi^2 - 1)/(y1 y2 + z0^2 xi) lies in Pi_2. This sibling is A+ translated: same solutions, same heights, its trivial points are xi = 0, infinity. It is not A+ for another progression (a', b').

No translate lowers the height and none lands in a system where more is known.

## 3. Source 3: 2-isogenies and the degeneracy maps of X_1(2,8). Verdict: NO; the quartic is the Fermat obstruction to returning to the family, not a descent mechanism

Computed (`s3_isogeny.log`): on 131 of 131 fibres (u <= 25) the isogeny class of E_t over Q has 8 curves:

| vertex | degree from E_t | torsion | what the relaxed system becomes (argued) |
|---|---|---|---|
| E_t | 1 | Z/8 x Z/2 | xi^2 + t^2 and 1 + xi^2 t^2 squares |
| hub E_t/<(0,0)>: Y^2 = Z(Z - (1-t^2)^2)(Z - (1+t^2)^2) | 2 | Z/4 x Z/2 | the quartic v^2 = (xi^2 + t^2)(1 + xi^2 t^2): product of the two corner forms a square (P12/P34 type) |
| two leaves E_t/<(-1,0)>, E_t/<(-t^4,0)> | 2 | Z/8 | {X(X + t^2), 1 + t^2 X squares} and {X(1 + t^2 X), X + t^2 squares}, X = xi^2 |
| behind the hub: one vertex with two leaves, one leaf | 4, 4, 8, 8 | Z/2 x Z/2, Z/4, Z/2, Z/2 | further quotients |

No second vertex has torsion Z/8 x Z/2 on any fibre. By hand: the hub has a point of order 8 exactly when +-2t is a square, i.e. uv(u^2 - v^2) = +-square (the triangle of sigma^2 has square area); its Legendre parameter is again a fourth power exactly when +-(1 - t^2) is a square, i.e. u^4 - 6u^2v^2 + v^4 = +-square. Computed: y^2 = x^4 - 6x^2 + 1, its twist by -1 and y^2 = x^3 - x have conductor 32 and rank 0.

Reading (argued). The pairs (E, E') of 2-isogenous curves that both carry the level structure form a curve of genus 1 over the base, and Fermat's right-triangle theorem says it has only degenerate rational points. That is a statement about which fibres are isogenous to which (none): about the base. A solution of A+ is a non-torsion point of a fibre; pushing it along an isogeny gives the same point on a curve of the same rank in a family where nothing more is known (rank positive on 17 of 31 fibres u <= 12; PARI's upper bound plus its Sha[2] bound positive on 20 of 31, so the 2-Selmer group is not the torsion image there). The forgetful maps to X_1(2,4) and X_1(8) do not change the curve; the quotient by the point of order 8 (Atkin-Lehner type) is a vertex with torsion Z/2, because the dual kernel is mu_8 and not rational points. So the quartic is not an accident: it is the mechanism of Proposition P, where the pure pattern itself forces a rational point on that quartic (same equation in u/v; equations matched, nothing more checked). For a general solution nothing forces a point on it. Kill test: relaxed solutions exist on the positive-rank fibres while +-2t and +-(1 - t^2) are non-squares there.

Isogeny chain, for the record (by hand): P is the image of a point P'' of the hub exactly when Z(P) is a square, and then xi = (xi''^4 - 1)/(2 t xi'' v'') with (xi'', v'') on the quartic. Heights halve at each such step; the third condition is not transported, exactly as in 1b.

## 4. Source 4: swap and symmetries. Verdict: NO

- x <-> y is t -> 1/t (E_t and E_{1/t} are isomorphic); (a, b) -> (b, a) and the signs are the torsion translations of order at most 4 and P -> -P (section 2). They commute with halving up to torsion and preserve heights.
- Computed (`s6_symmetry.log`): the projective symmetry group of the seven-line arrangement has order 4, generated by A <-> B (n1 <-> n3) and (A, B, C) -> (2C - A, 2C - B, C) (n -> -n). Argued: the surface is of general type (canonical class the pull-back of half a line), so its group of birational self-maps is finite; there is no map of infinite order to jump with.
- The swap (tau, sigma) -> (sigma, tau) is not a symmetry of A+: it carries the corner pair (F1, F2) to the other pair (F3, F4) (the Cayley map of wild_a.md; by hand the image conditions are forms of the type (1 + xi^2)(1 + t^2) - 4 xi t). It identifies A+ for one corner pair with A+ for the other and is a symmetry only of the nine-square problem; it preserves the centre root.

No composition of these with halving lowers the height unless halving alone does.

## 5. Source 5: the classical descent, and the step without an analogue

Four squares in progression (computed): y^2 = x(x+1)(x+2)(x+3) has conductor 24, torsion Z/4 x Z/2, rank 0; Legendre form Y^2 = Z(Z+1)(Z+4) (same j = 35152/9, same a_p for 7 <= p <= 59), the member lambda = 4 of the Legendre family that contains E_t (lambda = t^4). Web sources identify this curve with the modular curve X_0(24) (snippets only, section 9).

| step | Fermat, four squares | A+ on a sigma-fibre |
|---|---|---|
| F1 solution set | the (Z/2)^3 cover of the line branched at 4 points is the curve itself via P -> x(2P): every rational point is a solution, the 8 torsion points are the trivial ones | the cover is branched at 5 points; solution = point P of E_t(Q) AND delta_A(P) = 1: a genus 5 curve inside the group |
| F2 classes | branch points differ by 1, 2, 3, so the 2-descent image lives on the primes 2 and 3 for all solutions at once and equals the torsion image | bad primes move with sigma; E_t(Q) has positive rank on about half the fibres. The analogue for solutions (witness in the degenerate class) is true on 34 of 34 fibres tested, by fibre-dependent primes (1c) |
| F3 the half is a solution | automatic: P = T + 2P', and P' is a point of the same curve with a quarter of the height | **fails**: P' is a point of E_t(Q) only; its own third condition is delta_A(Q8 + 2P') = 1, a new system at every level (1b) |

The step with no analogue is F3, and behind it F1. In each classical descent (four squares, x^4 - y^4 = z^2, right triangle with square area) the solution variety is a torsor under one fixed elliptic curve of rank 0, so the theorem is about a curve: in modular terms about the rational points of X_0(24) or of the conductor-32 curve of section 3. A+ is about non-torsion points on the fibres of the universal curve over X_1(2,8), cut by one more square condition. It has the shape of the cuboid problems (two quadric conditions give a group, the next one does not), not of Fermat's. On the surface, four squares in progression occupy the lines n3 = 3 n1 and their images through the point n1 = n3 = 0 (by hand: there the seven forms are in progression), which is where Proposition P uses Fermat.

## 6. The coordinator's structural remark; playing fibrations against each other. Verdict: no bridge except the CM factor

Checked: the seven lines and five triple points (computed: exactly three lines through each of p1 = {u1,u2,u3}, p2 = {u1,w,v1}, p3 = {u3,w,v3}, p4 = {u2,w,v2}, p5 = {v1,v2,v3}); genus 5 for each line pencil (Riemann-Hurwitz, by hand); the tau- and sigma-fibres are conics tangent to the four edge lines (argued: A, B, C are quadratic in (x : y) and the four edge forms are squares of linear forms), and both belong to the same one-parameter family, two members through each point.

Census (computed, `s4_factors.log`): through a plane point take the five line-pencil fibres and the tau- and sigma-fibres, 35 elliptic factors in all. At 3 of 3 points they fall in 28 isogeny classes (over Q, up to twist), and the only class shared by two different fibrations is j = 1728, in the pencils p1 and p5 (omit the centre line). Argued: it must be so, because a factor of one fibration that stayed isogenous to a fixed curve along a whole fibre of another would be isotrivial. The shared factor is y^2 = x^3 - q^2 x with q the common difference: the progressions (u3^2, u2^2, u1^2) and (v1^2, v2^2, v3^2) give two points P_u, P_v on it, both doubles, and A+ says that x(P_u) + x(P_v) is twice a square only when P_u = +-P_v. This is the rank law of wild_b.md in other words. A descent there is the (1+i)-descent on the twists of y^2 = x^3 - x, on record as dead at every level (wild_a.md, idea 9); not re-examined. The other 14 choices of four tangent lines were not examined.

## 7. Kill tests (computed)

| relaxed system | solutions? | what it kills |
|---|---|---|
| two forms squares, t in Pi (all of E_t(Q)) | yes, infinitely many on 17 of 31 fibres | any step that does not use delta_A |
| c(1 + xi^2) square with c = 29 instead of 2: (xi, t) = (7/26, 8/15) | yes; witness = generator + point of order 8; the sieve leaves exactly n = +-1 at N = 2, 4, 8 (`s8_twist.log`) | any step blind to the constant 2; shows the sieve does not over-kill |
| c = 1 and c = 58 on t = 8/15 | c = 1: only the class of xi = 0, infinity survives; c = 58: no class survives | consistency of the sieve |
| delta(Q) = 1 on D_t without "Q is a double": sigma = 34+13i, X = -119 (47/533)^2 | yes: non-torsion (height 6.9), 2-descent class (-119, 191065, -464015), rank E_t = 1 | any step that only sees the genus 2 quotient |
| circle form without "squares in C(Q)": lattice points on a circle with heights in progression | yes: 87 primitive triples for radius <= 12,000 (for example radius 65: (25,60), (33,56), (39,52)); squares in C(Q) among the three coordinates: none for 83 triples, one for 4, never two or three (`s5_torus.log`) | any step that does not use 2-divisibility in the circle group |

No step examined sends a non-trivial solution to a trivial one: halving and torsion translations preserve "torsion or not".

## 8. The obstruction in one paragraph

A Fermat descent needs a group in which the solutions form a subgroup or coset, and a division step whose result is again a solution. For A+ the groups exist (E_t(Q) on a fibre, C(Q)^3 globally), and division by 2 is even available in the degenerate class, as the sieve shows on every fibre tested. But the solution set is the group cut by one further condition whose branch locus is not 2-torsion: on a fibre the halves of the 4-torsion point R that is not a double (N4, N16 irreducible: computed), globally a K3 surface Sigma in the torus that is not a coset. Division by 2 therefore lands on an unramified cover of growing genus (5, 17, 65, ...; globally the preimages of Sigma under 2^k) with no map back to a system of bounded shape, so the height never drops on anything that is again a solution. The isogenies do not help because they leave the family (8 vertices, one with Z/8 x Z/2: computed) and a return is forbidden by Fermat's theorem itself; the symmetries form a finite group; the only factor shared between fibrations is the CM curve of the rank law.

## 9. What would be needed, prior art, limits

- A descent would need (a) a uniform reason for step one (witness in the degenerate class: true on 34 of 34 fibres here, one of them by a sampled test; unproved in general) and a replacement for F3, for instance a rational map from the genus 17 cover to a curve of the A+ type on another fibre (the census of section 6 and the general-type argument speak against it; I found none); or (b) a group in which the solutions themselves form a coset. I see neither.
- What the sieve gives is per fibre: a lower bound for the height of a solution on a given sigma-fibre, and a first step for Chabauty-type closures of single fibres (wild_a.md, section 4, item 1).
- Prior art (web, 24 December 2026). [mathpages, "Discordance Impedes Square Magic"](https://www.mathpages.com/home/kmath511/kmath511.htm), read through a summarising fetch and not line by line: it poses the three-triangles question, reports that no example is known and that its author has no proof of the general case, and tabulates 41 primitive triples of circle points with heights in progression, none with rational edges; my search reproduces its first three rows. [mathpages kmath512](https://mathpages.com/home/kmath512/kmath512.htm): snippet only. Four squares: [K. Conrad's notes](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/4squarearithprog.pdf), [van der Poorten, arXiv:0712.3850](https://arxiv.org/pdf/0712.3850), [arXiv:0903.3856](https://arxiv.org/pdf/0903.3856) and [arXiv:1210.6612](https://arxiv.org/pdf/1210.6612) (the identification with X_0(24)): snippets only, not read. A descent for A+ or for the seven-square pattern: not found in two searches.
- Limits of the sieve: the generators are PARI's `ellrank` points saturated at the primes up to 50, so they generate E_t(Q) modulo torsion up to an index with no prime factor below 53 (not proved to be 1); the test at a good prime is a necessary condition (residues where N4 vanishes are counted as allowed).
- Not done: the 2-adic tower beyond level 16; an exact treatment of the bad places (sampled); fibres of rank at least 3 other than 17+12i; the sieve on the tau-fibration; the 14 other conic fibrations; any reading of the program's notes on fine classes (e, f; A5, A8), so overlap of 1c with them is likely and unchecked. The larger-fibre scan was time-boxed (150 s) and is not exhaustive.

## 10. Files (all in this folder)

`s1_fibres.py/.log` (torsion dictionary, delta_A tables, invariance under torsion); `s2_structure.py/.log` (N4, N16, order-8 sibling, sporadic point, twisted sibling); `s3_isogeny.py/.log` (isogeny classes, Fermat curves, four-squares curve, Selmer counts); `s4_factors.py/.log` (other factors, tau side, 35-factor census); `s5_torus.py/.log` (circle triples); `s6_symmetry.py/.log` (arrangement symmetries); `s7_local.py/.log` (first local test, by sampling; superseded by s8); `s8_sieve.py`, `s8_sieve.log` (fibre sieve on six fibres, primes below 200), `s8_twist.log` (twisted kill test); `s9_sieve_batch.py/.log` (22 fibres, levels 2 to 16); `s10_highrank.py/.log` (larger fibres; run before the generator check was added to s8_sieve.py, so its lines for 18+17i, 24+17i and 40+i, where PARI returned fewer points than the rank, are invalid and were discarded by hand); `s11_checks.py/.log` (identities); `s12_rank3.py/.log` (the rank 3 fibre with more primes; PARI's generators change from call to call, so class labels are not comparable between runs, only counts). Every run took under 3 minutes. Python 3 with cypari2 (PARI 2.19) and sympy.
