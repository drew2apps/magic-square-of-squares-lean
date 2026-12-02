"""Written by an AI model (g1c), not read by a person.
Degree-5 case with S1 = 1 (G1C.md 3.4): a rational quintic through exactly one triple point P (multiplicity 1) whose
4 odd points are: one over P with all three cell lines through P odd (t = 3), and three over double points with both
lines odd (t = 2), every cell line carrying exactly one odd point (Sum t = 9).  Enumerate: P, then a partition of the
six cell lines not through P into three pairs, each pair meeting at a double point (not at a triple point).
Up to D4.  Writes configs_d5.json in the format of configs_d4.json.
"""
import itertools, json
import sympy as sp
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def norm(v):
    v = sp.Matrix(v); lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(norm(LV[c1].cross(LV[c2])), set()).update({c1, c2})
TP = [P for P, s in pts.items() if len(s) == 3]
def meet(c1, c2):
    return norm(LV[c1].cross(LV[c2]))
gens = [lambda c: (-c[0], c[1]), lambda c: (c[0], -c[1]), lambda c: (c[1], c[0])]
maps = [dict((c, c) for c in CELLS)]
fr = [maps[0]]
seen = {tuple(sorted(maps[0].items()))}
while fr:
    new = []
    for m in fr:
        for g in gens:
            m2 = {c: g(m[c]) for c in CELLS}
            k = tuple(sorted(m2.items()))
            if k not in seen:
                seen.add(k); maps.append(m2); new.append(m2)
    fr = new
def canon(cf):
    return min(tuple(sorted(tuple(sorted(m[c] for c in odd)) for lab, P, odd in cf)) for m in maps)
out = {}
for P in TP:
    through = sorted(pts[P])
    rest = [c for c in CELLS if c not in through]
    def matchings(ls):
        if not ls:
            yield []
            return
        a = ls[0]
        for b in ls[1:]:
            Q = meet(a, b)
            if len(pts[Q]) == 2:
                for m in matchings([x for x in ls[1:] if x != b]):
                    yield [(a, b, Q)] + m
    for M in matchings(rest):
        cf = [('T', str(P), [list(c) for c in through])] + [('D', str(Q), [list(a), list(b)]) for a, b, Q in M]
        out.setdefault(canon([(l, p, [tuple(x) for x in o]) for l, p, o in cf]), cf)
print('configurations (up to D4):', len(out))
for cf in out.values():
    print('  ', cf)
json.dump({'note': 'Written by an AI model (g1c), not read by a person. Odd-point configurations (see configs_d5.py).', 'configs': list(out.values())}, open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'configs_d5.json'), 'w'))  # path: i20
