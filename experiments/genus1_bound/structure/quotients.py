"""Written by an AI model (g1c), not read by a person.
Item 3 (structure): intermediate quotients V/H and the genus-1 pencils on them.
(1) Every intermediate cover Y_U of P^2 (U = a subspace of the character group = even subsets of the nine lines) is
    branched exactly along the lines occurring in some T in U (n_U of them); K_Y = pi*(K_P2 + (1/2) sum) = pi*O(n_U/2 - 3)
    up to the exceptional correction at the singular points.  Count the double covers (dim U = 1) by |T| and the
    subspaces by n_U.  Double covers with |T| = 6 are K3 surfaces (double sextics; singular points A1 over double
    points of the six lines, D4 over triple points of three of them).
(2) Pencils of lines through a special point P (20 of them).  On a K3 double sextic X_T: the pencil through a triple
    point of T, or a double point of T, gives an elliptic fibration (the fibre is a double cover of P^1 branched at 4
    points).  Lifted to V: a general line L through P has odd points at P (parity = the cell lines through P) and at the
    9 - k other intersections with cell lines (k = number of cell lines through P), b = 1 + 9 - k, and the components
    over L have genus 1 + 2^(r-2)(b-4) with r = rank of the parity vectors.  Computed exactly below.
(3) The pencil's special members (lines through P and a second special point) are the lines of M3-16; recomputed
    here: for every line through two special points that is not a cell line, (b, r, genus over it).
"""
import itertools
import sympy as sp
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def norm(v):
    v = sp.Matrix(v)
    lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(norm(LV[c1].cross(LV[c2])), set()).update({c1, c2})
special = list(pts)
# (1) double covers by |T|
from collections import Counter
cnt = Counter(len(T) for k in range(2, 10, 2) for T in itertools.combinations(CELLS, k))
print('(1) double covers X_T (T even subset of the nine lines): by |T|:', dict(cnt),
      ' -> |T| = 2, 4 rational; |T| = 6: K3 (84 of them); |T| = 8: general type (K = pi*O(1))')
def rank2(vecs):
    rows = [sum(1 << k for k in range(9) if v[k]) for v in vecs]
    r = 0
    for bit in range(9):
        piv = next((i for i in range(r, len(rows)) if rows[i] >> bit & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1: rows[i] ^= rows[r]
        r += 1
    return r
def modall(vecs):
    # parity vectors live in F_2^9 / <(1,...,1)>; append the all-ones vector and subtract 1 from the rank
    return rank2(vecs + [[1] * 9]) - 1
def line_data(L):
    """L a covector (line).  For each cell line: intersection point; group by point; parity vector at each point
    (lines meeting L transversally there: L is not a cell line, contacts are 1)."""
    groups = {}
    for k, c in enumerate(CELLS):
        P = norm(sp.Matrix(L).cross(LV[c]))
        groups.setdefault(P, []).append(k)
    vecs = []
    for P, ks in groups.items():
        v = [0] * 9
        for k in ks: v[k] = 1
        vecs.append(v)
    b = len(vecs)            # each point has a nonzero parity vector (at least one line, not all nine)
    r = modall(vecs)
    genus = 1 + sp.Rational(2) ** (r - 2) * (b - 4)
    return b, r, genus, len(groups)
print('(2) general line through each special point P (k = number of cell lines through P):')
seen = set()
for P in special:
    k = len(pts[P])
    # a general line through P: choose a direction not through any other special point
    Pm = sp.Matrix(P)
    for t_ in range(2, 50):
        Q = sp.Matrix([1, t_, t_**2 + 3])
        L = list(Pm.cross(Q))
        others = [S for S in special if S != P and sp.Matrix(L).dot(sp.Matrix(S)) == 0]
        if not others and all(sp.Matrix(L).cross(LV[c]).norm() != 0 for c in CELLS):
            break
    b, r, g, npts = line_data(L)
    key = (k, b, r, g)
    if key not in seen:
        seen.add(key)
        print('   P on %d cell lines: b = %d, r = %d, genus of the components over a general line through P = %s' % key)
print('(3) lines through two special points, not cell lines:')
lines = {}
for P, Q in itertools.combinations(special, 2):
    L = norm(sp.Matrix(P).cross(sp.Matrix(Q)))
    if any(norm(LV[c]) == L for c in CELLS):
        continue
    lines.setdefault(L, set()).update({P, Q})
res = Counter()
low = []
for L, S in lines.items():
    b, r, g, _ = line_data(list(L))
    res[(len(S), b, r, g)] += 1
    if g <= 1:
        low.append((L, g))
for key in sorted(res):
    print('   %d special points on the line, b = %d, r = %d, genus %s: %d lines' % (key + (res[key],)))
print('   lines carrying genus <= 1:', low)
print('   total lines through two special points (not cell lines):', len(lines))
