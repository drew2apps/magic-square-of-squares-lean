import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
# No-undercount control for z49_descent.py: curves with many rational points; rank lower bound from the rank of the
# matrix of p-adic abelian logarithms of [Q_i - oo] (Sage Coleman integrals), compared with dim Sel - dim J(Q)[2].
import sys, time; sys.path.insert(0, str(_I16A_HERE)); sys.dont_write_bytecode = True
from sagestub import *
import z49_descent as ZD
print("# Written by an AI model (z49), not read by a person.")
R = PolynomialRing(QQ, 'x'); x = R.gen()
curves = [('g2: x^5 - 5x^3 + 4x + 1', x**5 - 5*x**3 + 4*x + 1, [-2, -1, 0, 1, 2]),
          ('g3: x(x^2-1)(x^2-4)(x^2-9) + 1', x*(x**2-1)*(x**2-4)*(x**2-9) + 1, [-3, -2, -1, 0, 1, 2, 3]),
          ('g2: x^5 - x + 1', x**5 - x + 1, [-1, 0, 1])]
for lab, f, xs in curves:
    t0 = time.time()
    g = (f.degree() - 1) // 2
    assert all(f(a).is_square() for a in xs), 'not rational points'
    res = ZD.descent(ZD.pari(str(f)), lab, seed=1, verbose=False)
    ub = res['dimSel'] - (len(res['comps']) - 1)
    # p-adic logs at a good prime with unit y at the chosen points
    disc = f.discriminant()
    for p in primes(5, 60):
        if disc % p == 0: continue
        if all(f(a) % p != 0 for a in xs): break
    K = Qp(p, 30); HK = HyperellipticCurve(f).change_ring(K); Inf = HK(0, 1, 0)
    rows = []
    for a in xs:
        yv = K(f(a)).sqrt()
        Q = HK(K(a), yv)
        I = HK.coleman_integrals_on_basis(Inf, Q)
        rows.append([I[i] for i in range(g)])
    M = matrix(K, rows)
    # rank with precision: largest r with an r x r minor of valuation < 20
    import itertools
    lr = 0
    for r in range(1, g + 1):
        found = False
        for I_ in itertools.combinations(range(len(rows)), r):
            for J_ in itertools.combinations(range(g), r):
                d = M.matrix_from_rows_and_columns(list(I_), list(J_)).determinant()
                if d != 0 and d.valuation() < 20:
                    found = True; break
            if found: break
        if found: lr = r
    print(lab, ": descent bound rank <= %d (dim Sel %d); rank >= %d from %d-adic logs of the points x in %s; consistent: %s; %.1fs"
          % (ub, res['dimSel'], lr, p, xs, lr <= ub, time.time() - t0))
print("# end")
