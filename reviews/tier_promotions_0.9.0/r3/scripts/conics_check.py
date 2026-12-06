# reviewer r3: independent check of Prop. 4.2 (iv): conics tangent to >= 5 cell lines; sympy, explicit intersection points
import itertools, sympy as sp
from sympy import Matrix, Rational
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
E, A, B = sp.symbols('E alpha beta')
PROG = [S for S in itertools.combinations(CELLS, 3)
        if Matrix([[1, *S[0]], [1, *S[1]], [1, *S[2]]]).det() == 0]
assert len(PROG) == 8
def conic_through(pts):
    # dual-plane conic through 5 points (1,i,j): coefficients of X^2,Y^2,Z^2,XY,XZ,YZ
    rows = [[x*x, y*y, z*z, x*y, x*z, y*z] for (x, y, z) in pts]
    ns = Matrix(rows).nullspace()
    assert len(ns) == 1
    a, b, c, d, e, f = ns[0]
    return Matrix([[a, d/2, e/2], [d/2, b, f/2], [e/2, f/2, c]])
seen = {}
for S in itertools.combinations(CELLS, 5):
    if any(set(P) <= set(S) for P in PROG):   # three collinear dual points
        continue
    Cst = conic_through([(1, i, j) for (i, j) in S])
    assert Cst.det() != 0                       # smooth
    G = Cst.adjugate()                          # Gamma = dual conic (matrix up to scalar)
    key = tuple(sp.nsimplify(x / [y for y in G if y != 0][0]) for x in G)
    seen.setdefault(key, (G, Cst, S))
print("distinct conics from 5-subsets without a progression:", len(seen))
results = []
for key, (G, Cst, S) in seen.items():
    X = Matrix([E, A, B])
    eq = sp.expand((X.T * G * X)[0])
    tangent = [c for c in CELLS if (Matrix([1, *c]).T * Cst * Matrix([1, *c]))[0] == 0]
    # explicit intersection points of non-tangent cell lines with Gamma, numerically to 60 digits, grouped
    pts = []; u = {}
    t = sp.symbols('t')
    for c in CELLS:
        if c in tangent: u[c] = set(); continue
        i, j = c
        # parametrise line E + i alpha + j beta = 0: two independent points of the line
        basis = Matrix([[1, i, j]]).nullspace()
        P0, P1 = basis
        sub = {E: P0[0] + t*P1[0], A: P0[1] + t*P1[1], B: P0[2] + t*P1[2]}
        qt = sp.Poly(sp.expand(eq.subs(sub)), t)
        rts = sp.Poly(qt, t).nroots(n=60)
        assert len(rts) == 2 and abs(rts[0] - rts[1]) > 1e-20 or qt.degree() < 2
        pts_c = []
        for r in rts:
            v = [complex(sp.N(P0[k] + r*P1[k], 50)) for k in range(3)]
            pts_c.append(v)
        if qt.degree() < 2:   # one intersection at the point t = infinity
            pts_c.append([complex(x) for x in P1])
        ids = set()
        for v in pts_c:
            # normalise projectively
            piv = max(range(3), key=lambda k: abs(v[k])); w = [x / v[piv] for x in v]
            for n, q in enumerate(pts):
                if all(abs(w[k] - q[k]) < 1e-30 for k in range(3)): ids.add(n); break
            else:
                pts.append(w); ids.add(len(pts) - 1)
        u[c] = ids
    b = len(pts)
    # affine rank over F2 of the u_c in F2^b
    vecs = [sum(1 << n for n in u[c]) for c in CELLS]
    diffs = [v ^ vecs[0] for v in vecs[1:]]
    basis = []
    for v in diffs:
        for bv in basis: v = min(v, v ^ bv)
        if v: basis.append(v)
    r = len(basis)
    g = 1 + Rational(2)**(r - 2) * (b - 4)
    results.append((len(tangent), b, r, g))
    print(sp.factor(eq), "| tangent", len(tangent), "b", b, "r", r, "g", g)
print("summary:", sorted(set(results)))
print("any (b,r)=(5,3) or g in {2,3,4}:", any((x[1], x[2]) == (5, 3) or x[3] in (2, 3, 4) for x in results))
