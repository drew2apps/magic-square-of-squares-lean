"""Independent check of Computation 5.2 (Table 3 of G1E): for each special line, b, r, components, genus.
Exact rational arithmetic on the nine forms l_c = E + i*alpha + j*beta restricted to the line."""
from fractions import Fraction as F
from itertools import product

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]

def form(c):
    i, j = c
    return (1, i, j)   # coefficients of (E, alpha, beta)

def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])

def rank2(vecs, n):
    rows = [int(''.join(map(str, v)), 2) for v in vecs]
    r = 0
    for bit in reversed(range(n)):
        piv = next((x for x in rows if x >> bit & 1), None)
        if piv is None:
            continue
        rows.remove(piv)
        rows = [x ^ piv if x >> bit & 1 else x for x in rows]
        r += 1
    return r

def analyse(line):
    # line: coefficients (a, b, c) of a E + b alpha + c beta = 0
    on = [c for c in CELLS if cross(form(c), line) == (0, 0, 0)]   # cell lines equal to this line
    others = [c for c in CELLS if c not in on]
    n = len(others)
    pts = {}
    for idx, c in enumerate(others):
        P = cross(form(c), line)          # intersection point of L_c and the line
        # normalise projective point
        k = next(x for x in P if x != 0)
        P = tuple(F(x, k) for x in P)
        pts.setdefault(P, set()).add(idx)
    vecs = [[1 if i in s else 0 for i in range(n)] for s in pts.values()]
    b = len(vecs)
    r = rank2(vecs + [[1]*n], n) - 1
    comps = 2 ** (n - 1 - r)
    genus = 1 + F(2) ** (r - 2) * (b - 4)
    return n, b, r, comps, genus

# special lines in (E, alpha, beta): cell lines l_c, centre E=0 is l_(0,0); alpha=0; beta=0; alpha=beta; alpha=-beta
special = {f'cell {c}': form(c) for c in CELLS}
special.update({'alpha=0': (0, 1, 0), 'beta=0': (0, 0, 1), 'alpha=beta': (0, 1, -1), 'alpha=-beta': (0, 1, 1)})
for name, l in special.items():
    print(f'{name:14s} n,b,r,components,genus =', analyse(l))
