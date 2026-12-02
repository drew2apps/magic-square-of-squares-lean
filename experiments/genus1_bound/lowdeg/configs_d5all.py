"""Written by an AI model (g1c; canon() fixed by g1f, 2 Dec 2026), not read by a person.
All odd-point configurations for a rational plane QUINTIC carrying a curve of genus 1 (b = 4): every cell line has
an odd number (1 or 3) of odd points with odd order (degree 5 is odd); types as in configs_d4.py (T: three lines odd at
a triple point, T2: two of them, T1: one of them, D: both lines at a double point, D1: one of them, S: a simple point of one line).
Two odd points with the same type and image are allowed (a singular point of Gamma).  Up to D4.  -> configs_d5all.json
"""
import itertools, json
from collections import Counter
import sympy as sp
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def norm(v):
    v = sp.Matrix(v); lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(norm(LV[c1].cross(LV[c2])), set()).update({c1, c2})
types = []
for P, s in pts.items():
    L = sorted(s)
    if len(L) == 3:
        types.append(('T', P, frozenset(L)))
        for two in itertools.combinations(L, 2):
            types.append(('T2', P, frozenset(two)))
        for one in L:
            types.append(('T1', P, frozenset([one])))
    else:
        types.append(('D', P, frozenset(L)))
        for one in L:
            types.append(('D1', P, frozenset([one])))
for c in CELLS:
    types.append(('S', c, frozenset([c])))
gens = [lambda c: (-c[0], c[1]), lambda c: (c[0], -c[1]), lambda c: (c[1], c[0])]
maps = [dict((c, c) for c in CELLS)]
fr = [maps[0]]; seen = {tuple(sorted(maps[0].items()))}
while fr:
    new = []
    for m in fr:
        for g in gens:
            m2 = {c: g(m[c]) for c in CELLS}
            k = tuple(sorted(m2.items()))
            if k not in seen:
                seen.add(k); maps.append(m2); new.append(m2)
    fr = new
def through(lab, P, odd):
    # the cell lines through the image point: for S (a simple point of one line) the line itself
    return frozenset(odd) if lab == 'S' else frozenset(pts[P])
def canon(cf):
    # Fix of REFG1B finding M1 (g1f, 2 Dec 2026): the key of an odd point is (label, image of its point, image of its
    # odd set).  The point is represented by the set of cell lines through it (a special point is the intersection of
    # those lines, so this is D4-equivariant).  The old key (label, odd set) did not see the point: a T1 or D1 point
    # (one odd line) at two different special points of the same line got the same key, and 9 of 48 classes were lost.
    return min(tuple(sorted((lab, tuple(sorted(m[c] for c in through(lab, P, odd))), tuple(sorted(m[c] for c in odd)))
                            for lab, P, odd in cf)) for m in maps)
out = {}
for conf in itertools.combinations_with_replacement(range(len(types)), 4):
    cf = [types[k] for k in conf]
    cnt = Counter(c for t_ in cf for c in t_[2])
    if any(cnt[c] % 2 == 0 for c in CELLS):
        continue
    key = canon(cf)
    if key not in out:
        out[key] = cf
print('quintic configurations up to D4:', len(out))
print('  by number of S-type points:', Counter(sum(1 for t_ in cf if t_[0] == 'S') for cf in out.values()))
res = []
for cf in out.values():
    row = []
    for lab, P, odd in cf:
        row.append([lab, str(P), [list(c) for c in sorted(odd)]])
    res.append(row)
json.dump({'note': 'Written by an AI model (g1c; canon() fixed by g1f), not read by a person. Odd-point configurations (see configs_d5all.py).', 'configs': res}, open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'configs_d5all_v3.json'), 'w'))  # path: i20
print('written configs_d5all_v3.json (all classes, fixed key).  History: the Magma runs of g1c (requests g1c_v0..v38)')
print('used configs_d5all_v2.json (39 classes, old key); configs_d5all.json (35 classes, no T1) only for the first')
print('quintic requests (configurations 0-2, the same classes with the same indices in both lists).  Cross-reference:')
print('d5_crossref.py.')
