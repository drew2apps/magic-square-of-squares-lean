# Written by an AI model (m3p), not read by a person.
# Contradiction test for M3-12 against Auel-Singer's 148 "preimages of lines on cubic surfaces".
# Model (derived in the report, not taken from the paper): the magic cubic surface is the projection of a magic
# quartic del Pezzo dP4_S (5 of the 9 roots, S a 5-set of cells) from p = [1:...:1], which lies over the plane point
# O = (E:alpha:beta) = (1:0:0). Lines on the cubic that are not images of dP4 lines are images of conics on dP4_S
# through p; on a smooth dP4 those lie over plane conics through O tangent to 4 of the 5 lines of S.
# For every 4-set T of cell lines with no three concurrent, and each of the (two) conics through O tangent to the
# four lines of T, compute the genus of the components of its preimage in V (the (Z/2)^8-cover branched on the nine
# cell lines): g = 1 + 2^(r-2)(b-4), b = number of points with non-zero parity vector, r = rank.
import itertools, sympy as sp, mpmath as mp
mp.mp.dps = 80
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def concurrent3(T):
    for a, b, c in itertools.combinations(T, 3):
        if (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) == 0:
            return True
    return False
u0, u1, u2, lam, t, w = sp.symbols('u0 u1 u2 lam t w')
mons = [u0**2, u1**2, u2**2, u0*u1, u0*u2, u1*u2]
results = []
seen = set()
for T in itertools.combinations(cells, 4):
    if concurrent3(T):
        continue
    # conics in dual coords u through the 4 dual points (1,i,j)
    M = sp.Matrix([[m.subs({u0: 1, u1: i, u2: j}) for m in mons] for (i, j) in T])
    ns = M.nullspace()
    assert len(ns) == 2
    Q1 = sum(c*m for c, m in zip(ns[0], mons)); Q2 = sum(c*m for c, m in zip(ns[1], mons))
    Ql = sp.expand(Q1 + lam*Q2)
    # tangent to the dual line of O: u0 = 0
    r = sp.Poly(Ql.subs(u0, 0), u1, u2)
    A_ = r.coeff_monomial(u1**2); B_ = r.coeff_monomial(u1*u2); C_ = r.coeff_monomial(u2**2)
    disc = sp.expand(B_**2 - 4*A_*C_)
    sols = sp.solve(disc, lam)
    if sp.Poly(disc, lam).degree() < 2:
        sols = sols + ['inf']
    for sol in sols:
        Qs = Q2 if sol == 'inf' else sp.expand(Ql.subs(lam, sol))
        H = sp.hessian(Qs, (u0, u1, u2)) / 2
        if sp.simplify(H.det()) == 0:
            results.append((T, sol, 'degenerate', None, None, None)); continue
        A = sp.simplify(H.adjugate())  # matrix of the point conic Gamma
        assert sp.simplify(A[0, 0]) == 0  # passes through O
        # parametrisation from O, homogeneous in (t:w)
        X = [sp.expand(-(A[1,1]*w**2 + 2*A[1,2]*t*w + A[2,2]*t**2)),
             sp.expand(2*w*(A[0,1]*w + A[0,2]*t)),
             sp.expand(2*t*(A[0,1]*w + A[0,2]*t))]
        key = tuple(sp.nsimplify(sp.simplify(A[k, l] / A[1, 1])) if A[1,1] != 0 else None for k in range(3) for l in range(3))
        # roots of each cell line restricted to Gamma (in t, after w=1; root at infinity if degree drops)
        pts = []  # list of (complex value or 'inf', cell index, multiplicity)
        for ci, (i, j) in enumerate(cells):
            q = sp.Poly(sp.expand(X[0] + i*X[1] + j*X[2]).subs(w, 1), t)
            assert not q.is_zero
            co = [complex(sp.N(c, 90)) for c in q.all_coeffs()]
            deg = q.degree()
            coeffs = [mp.mpmathify(sp.N(c, 90)) for c in q.all_coeffs()]
            if deg == 2:
                a2, a1, a0 = coeffs
                sq = mp.sqrt(a1*a1 - 4*a2*a0)
                rts = [(-a1 + sq)/(2*a2), (-a1 - sq)/(2*a2)]
            elif deg == 1:
                rts = [-coeffs[1]/coeffs[0]]
            else:
                rts = []
            # multiplicity: exact discriminant
            if deg == 2 and sp.simplify(sp.discriminant(q.as_expr(), t)) == 0:
                rts = [rts[0]]; mult = [2]
            else:
                mult = [1]*len(rts)
            for z, m in zip(rts, mult):
                pts.append((z, ci, m))
            if deg < 2:
                pts.append(('inf', ci, 2 - deg))
        # group coincident points
        groups = []
        for z, ci, m in pts:
            for g in groups:
                if (z == 'inf' and g[0] == 'inf') or (z != 'inf' and g[0] != 'inf' and abs(z - g[0]) < mp.mpf(10)**-50):
                    g[1][ci] = (g[1][ci] + m) % 2; break
            else:
                v = [0]*9; v[ci] = m % 2; groups.append([z, v])
        vecs = []
        for z, v in groups:
            if any(v) and not all(v):
                vecs.append(v)
            elif all(v):
                pass  # trivial modulo the diagonal
        b = len(vecs)
        # rank over GF(2) modulo the all-ones vector
        # proper GF(2) rank
        rows = [int(''.join(map(str, v)), 2) for v in vecs] + [int('1'*9, 2)]
        basis = []
        for x in rows:
            for bb in basis:
                x = min(x, x ^ bb)
            if x: basis.append(x)
        r = len(basis) - 1
        g = 1 + sp.Rational(2)**(r-2) * (b - 4) if r >= 1 else (None if b else 0)
        results.append((T, sol, 'smooth', b, r, g))
from collections import Counter
print('number of (T, conic) pairs:', len(results))
print(Counter((x[2], x[3], x[4], x[5]) for x in results))
low = [x for x in results if x[5] is not None and x[5] <= 1]
print('components of genus <= 1:', low)
