# Written by an AI model (m3p), not read by a person.
# Lines L through O = (1:0:0) that pass through at least two intersection points of the nine cell lines
# (the degenerate members found by as148_conics.py: plane images of the dP4-conics through p of type "line through
# two double points of S"). Genus of the components of the preimage of L in V.
import itertools, sympy as sp
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
vec = {c: sp.Matrix([1, c[0], c[1]]) for c in cells}
pts = {}
for a, b in itertools.combinations(cells, 2):
    p = vec[a].cross(vec[b])
    # normalise
    k = next(x for x in p if x != 0); p = tuple(sp.nsimplify(x / k) for x in p)
    pts.setdefault(p, set()).update([a, b])
print('intersection points:', len(pts), 'triple:', sum(1 for v in pts.values() if len(v) == 3))
O = sp.Matrix([1, 0, 0])
lines = {}
for p in pts:
    L = O.cross(sp.Matrix(p))
    if all(x == 0 for x in L): continue
    k = next(x for x in L if x != 0); L = tuple(sp.nsimplify(x / k) for x in L)
    lines.setdefault(L, []).append(p)
out = []
for L, P in lines.items():
    if len(P) < 2: continue
    # parametrise L: points O + s*q with q a point of L other than O
    q = sp.Matrix(P[0]); s = sp.symbols('s')
    vecs = {}
    for c in cells:
        f = sp.expand((vec[c].T * (O + s * q))[0])  # linear in s; root at s0 (or at infinity = q)
        if sp.degree(f, s) == 1:
            key = sp.nsimplify(sp.solve(f, s)[0])
        else:
            key = 'inf'
        vecs.setdefault(key, [0]*9)[cells.index(c)] ^= 1
    vv = [v for v in vecs.values() if any(v) and not all(v)]
    b = len(vv)
    basis = []
    for x in [int(''.join(map(str, v)), 2) for v in vv] + [511]:
        for bb in basis: x = min(x, x ^ bb)
        if x: basis.append(x)
    r = len(basis) - 1
    g = 1 + sp.Rational(2)**(r - 2) * (b - 4)
    out.append((L, len(P), b, r, g))
    print('line', L, 'special points on it:', len(P), 'b =', b, 'r =', r, 'genus =', g, 'components =', 2**(8 - r))
