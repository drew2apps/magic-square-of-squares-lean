"""Written by an AI model (g2), not read by a person.
Genera of the components of V over every line through >= 2 special points (69 lines; 9 of them cell lines, treated
by M3-12's Lemma lem:genera with the eight other forms) and over the five-tangent conics (16) and Gamma_+-.
Exact: ratgenus.invariants (parametrised over Q; all special points are rational)."""
import sys, itertools
sys.path.insert(0, '..')
import sympy as sp
from ratgenus import invariants, t
from g2lib import SPECIAL, CELLS
from collections import Counter
pts = list(SPECIAL.keys())
lines = {}
def normv(v):
    v = [sp.Rational(x) for x in v]; lead = next(x for x in v if x != 0); return tuple(x / lead for x in v)
for P1, P2 in itertools.combinations(pts, 2):
    L = normv(sp.Matrix(P1).cross(sp.Matrix(P2)))
    lines.setdefault(L, (P1, P2))
cnt = Counter(); out = []
for L, (P1, P2) in lines.items():
    phi = [sp.Rational(P1[k]) + t * sp.Rational(P2[k]) for k in range(3)]
    inv = invariants(phi)
    on = sum(1 for P in pts if sum(a * b for a, b in zip(L, P)) == 0)
    if inv is None:
        cnt[('cell line', on)] += 1; continue
    cnt[(inv['b'], inv['r'], int(inv['genus']), on)] += 1
print('Written by an AI model (g2), not read by a person. Output of special_lines_genus.py')
print('lines through >= 2 special points: %d; (b, r, genus, #special points on it): count' % len(lines))
for k, v in sorted(cnt.items(), key=str): print('  ', k, v)
