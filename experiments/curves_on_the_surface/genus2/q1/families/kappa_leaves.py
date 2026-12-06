"""Written by an AI model (g2), not read by a person.
Odd points of the cell forms on a leaf of the omega_4-web (M3-12 sec. 5): the leaf Gamma_lam is the dual curve of the
smooth cubic K_lam : c1(c1^2 - c0^2) = lam c2(c2^2 - c0^2) in the dual plane; Gamma_lam~ = K_lam (genus 1), with
x(q) = grad F(q) (Gauss map).  l_c(x(q)) = c . grad F(q) = the polar conic of p_c = (1, i, j) evaluated at q.
For several lam (exact, sympy): intersect the polar conic of each p_c with K_lam (resultant in the affine chart
c0 = 1 plus a check at infinity), record the points of odd intersection multiplicity, and count distinct ones.
Claim to test: every smooth leaf has b = 36 odd points (4 per cell, pairwise distinct across cells), so the Kummer
rank is >= 4 and the components over it have genus >= 1 + 2^(4-2) * 36 (h = 1) -- far above 4."""
import sympy as sp
c0, c1, c2, X, Y = sp.symbols('c0 c1 c2 X Y')
import sys
A = sp.Matrix([[3, 1, 2], [1, 5, -2], [2, -1, 7]]) if len(sys.argv) < 2 else sp.Matrix([[5, 2, -3], [1, 4, 6], [-2, 3, 1]])     # generic coordinate change (det != 0): c = A c'
def analyse(lam):
    F0 = c1 * (c1**2 - c0**2) - lam * c2 * (c2**2 - c0**2)
    grad0 = [sp.diff(F0, v) for v in (c0, c1, c2)]
    sub = dict(zip((c0, c1, c2), list(A * sp.Matrix([c0, c1, c2]))))
    F = sp.expand(F0.subs(sub, simultaneous=True))
    grad = [sp.expand(gq.subs(sub, simultaneous=True)) for gq in grad0]
    odd_all = []
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            pol = sp.expand(1 * grad[0] + i * grad[1] + j * grad[2])
            f = sp.expand(F.subs({c0: 1, c1: X, c2: Y})); g = sp.expand(pol.subs({c0: 1, c1: X, c2: Y}))
            # points at infinity of K_lam: c0 = 0, c1^3 = lam c2^3; polar conic there:
            inf = sp.Poly(sp.expand(g.subs({}) ), X, Y)
            res = sp.Poly(sp.resultant(f, g, Y), X)
            fac = sp.factor_list(res)
            # degree of res should be 6 (= 3*2) if no intersection at infinity and no vertical coincidences
            odd = [(q, e) for q, e in fac[1] if e % 2 == 1]
            odd_all.append(((i, j), res.degree(), [(sp.factor(q.as_expr()), e) for q, e in fac[1]]))
    return odd_all
for lam in ((2, 3, sp.Rational(1, 2), -5) if len(sys.argv) < 2 else (2,)):
    data = analyse(lam)
    allodd = set(); tot = 0
    for (cell, deg, fl) in data:
        oddf = [q for q, e in fl if e % 2 == 1]
        nodd = sum(sp.Poly(q, X).degree() for q in oddf)
        tot += nodd
        for q in oddf: allodd.add(sp.Poly(q, X).monic().as_expr())
    nd = sum(sp.Poly(q, X).degree() for q in allodd)
    assert all(d == 6 for _, d, _ in data)
    print('lam = %s: resultant degrees %s; odd X-roots per cell %s; distinct odd X-roots total %d'
          % (lam, [d for _, d, _ in data], [sum(sp.Poly(q, X).degree() for q, e in fl if e % 2) for _, _, fl in data], nd))
