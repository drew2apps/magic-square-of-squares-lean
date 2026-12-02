"""Written by an AI model (g1c), not read by a person.
Conics avoiding the 8 triple points: a curve of genus 1 over a smooth conic Gamma needs b = 4 odd points; each cell
line is tangent to Gamma (no odd point) or meets it in two odd points; an odd point lies on <= 2 cell lines (no
triple points), so at most 4 lines are non-tangent and at least 5 cell lines are tangent.  A smooth conic tangent to
5 lines (no three concurrent) is unique: the dual conic through the 5 dual points.  For every such 5-set: compute the
conic exactly over Q(bar) (it is defined over Q), and check (i) it is smooth, (ii) it avoids the triple points,
(iii) the odd points (transversal intersections with the other cell lines) number exactly 4.
"""
import itertools
import sympy as sp
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def norm(v):
    v = sp.Matrix(v); lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(norm(LV[c1].cross(LV[c2])), set()).update({c1, c2})
TRIPLES = [frozenset(s) for s in pts.values() if len(s) == 3]
TP = [P for P, s in pts.items() if len(s) == 3]
y = sp.symbols('y0:3')
x = sp.symbols('x0:3')
mons = [y[i]*y[j] for i in range(3) for j in range(i, 3)]
results = []
for five in itertools.combinations(CELLS, 5):
    if any(T <= set(five) for T in TRIPLES):
        continue
    # dual conic through the five dual points (the covectors)
    M = sp.Matrix([[m.subs(dict(zip(y, LV[c]))) for m in mons] for c in five])
    ns = M.nullspace()
    if len(ns) != 1:
        results.append((five, 'conic through dual points not unique')); continue
    coef = ns[0]
    Qd = sp.Matrix(3, 3, lambda i, j: 0)
    k = 0
    for i in range(3):
        for j in range(i, 3):
            if i == j: Qd[i, i] = coef[k]
            else: Qd[i, j] = Qd[j, i] = coef[k] / 2
            k += 1
    if Qd.det() == 0:
        results.append((five, 'dual conic singular')); continue
    Q = Qd.inv()                                   # the conic tangent to the five lines: x^T Q x = 0
    Qx = sp.expand((sp.Matrix(x).T * Q * sp.Matrix(x))[0])
    through_triple = [P for P in TP if sp.simplify(Qx.subs(dict(zip(x, P)))) == 0]
    # odd points: for each other line, tangent? (dual point on the dual conic)
    nontangent = [c for c in CELLS if c not in five and sp.simplify((LV[c].T * Qd * LV[c])[0]) != 0]
    b = 2 * len(nontangent)       # transversal intersections, counted on Gamma (points shared by two lines counted once below)
    # intersection points of nontangent lines with Gamma, merged
    t = sp.symbols('t')
    odd = set()
    for c in nontangent:
        # parametrise line c
        A = sp.Matrix(norm(LV[c].cross(sp.Matrix([1, 2, 3]))))
        B = sp.Matrix(norm(LV[c].cross(sp.Matrix([3, 1, 7]))))
        X = A + t * B
        r = sp.solve(sp.expand((X.T * Q * X)[0]), t)
        for rr in r:
            odd.add(norm(sp.simplify(A + rr * B)))
    results.append((five, 'smooth conic, through triple points: %d, non-tangent cell lines: %d, odd points: %d'
                    % (len(through_triple), len(nontangent), len(odd))))
from collections import Counter
print('5-sets of cell lines with no three concurrent:', len(results))
cnt = Counter(r[1] for r in results)
for k, v in sorted(cnt.items()):
    print('  %4d  %s' % (v, k))
ok = all(not (('odd points: 4' in r[1]) and ('through triple points: 0' in r[1])) for r in results)
print('no smooth conic avoiding the triple points with exactly 4 odd points:', ok)
