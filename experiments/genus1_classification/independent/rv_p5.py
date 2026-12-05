"""Written by an AI model (REV25-A), not read by a person.
REV25-A's own count for P5 (H1.md Prop. 2.2): for a line l of P^2 = {(E : al : be)}, the forms are the nine cell
forms l_(i,j) = E + i al + j be (the eight others if l is a cell line); v_P = forms vanishing at P in l; b = number of P
with v_P non-empty; r = dim of the span of the v_P in F_2^n / <1>; components 2^(n-1-r), genus 1 + 2^(r-2) (b - 4).
Exact rational arithmetic; lines given by coefficient vectors (A, B, C) of A E + B al + C be = 0."""
from fractions import Fraction as Fr
from itertools import product
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def norm(p):
    for c in p:
        if c != 0:
            return tuple(Fr(x, 1) / c for x in p)
def rank_f2(vecs):
    rows = [int(''.join(map(str, v)), 2) for v in vecs]; r = 0
    for bit in reversed(range(max(len(v) for v in vecs))):
        piv = next((x for x in rows if (x >> bit) & 1), None)
        if piv is None: continue
        rows = [x ^ piv if (x >> bit) & 1 and x != piv else x for x in rows if x != piv]; r += 1
    return r
def data(line):
    forms = [c for c in CELLS if norm((1, c[0], c[1])) != norm(line)]
    n = len(forms)
    pts = {}
    for c in forms:
        P = norm(cross(line, (1, c[0], c[1])))
        pts.setdefault(P, set()).add(c)
    vs = [[1 if c in S else 0 for c in forms] for S in pts.values()]
    r = rank_f2(vs + [[1]*n]) - 1
    b = len(pts)
    return n, b, r, 2 ** (n - 1 - r), 1 + Fr(2) ** (r - 2) * (b - 4)
LINES = {'corner l(1,0) [x+y=-2? see chart]': (1, 1, 0), 'corner l(0,1)': (1, 0, 1), 'corner l(-1,0)': (1, -1, 0),
         'corner l(0,-1)': (1, 0, -1), 'edge l(1,1)': (1, 1, 1), 'edge l(1,-1)': (1, 1, -1), 'edge l(-1,1)': (1, -1, 1),
         'edge l(-1,-1)': (1, -1, -1), 'centre E=0': (1, 0, 0), 'alpha=0': (0, 1, 0), 'beta=0': (0, 0, 1),
         'alpha=beta': (0, 1, -1), 'alpha=-beta': (0, 1, 1), 'control E+2al+7be': (1, 2, 7),
         'control E+2al+5be': (1, 2, 5)}
for name, L in LINES.items():
    n, b, r, comps, g = data(L)
    print('%-34s forms %d  b %d  r %d  components %3d  genus %s' % (name, n, b, r, comps, g))
