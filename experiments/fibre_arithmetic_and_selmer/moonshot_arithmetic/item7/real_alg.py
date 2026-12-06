# Written by an AI model (ms), not read by a person.
# The real place: (c, F)_infinity = -1 iff c < 0 and F < 0. Sample real points of V (all nine cells of one sign),
# random root signs, record the signs of F = L_g L_g' for the c = -1 and c = -2 families.
import random, math
random.seed(5)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
GRID = {'col0': [(-1,0),(0,0),(1,0)], 'row0': [(0,-1),(0,0),(0,1)], 'diag': [(-1,-1),(0,0),(1,1)], 'anti': [(-1,1),(0,0),(1,-1)]}
PAIRS = [('col0','row0'), ('col0','diag'), ('col0','anti'), ('diag','anti')]
signs = {pr: set() for pr in PAIRS}; n = 0
for _ in range(200000):
    E, a, b = 1.0, random.uniform(-1, 1), random.uniform(-1, 1)
    cells = {c: E + c[0]*a + c[1]*b for c in CELLS}
    if min(cells.values()) <= 0: continue
    n += 1
    z = {c: math.sqrt(v) * random.choice((1, -1)) for c, v in cells.items()}
    L = {g: z[cs[0]] + z[cs[2]] - 2*z[cs[1]] for g, cs in GRID.items()}
    for g, h in PAIRS:
        f = L[g]*L[h]
        if abs(f) > 1e-9: signs[(g, h)].add(1 if f > 0 else -1)
print("real points sampled:", n, {"%s*%s" % k: sorted(v) for k, v in signs.items()})
