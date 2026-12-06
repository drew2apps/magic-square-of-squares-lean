# Written by an AI model (m3p), not read by a person.
# Second cross-check of the plane model against Auel-Singer (Prop. 3.7 as read): components of split hyperplane
# sections x_P^2 = -c x_Q^2, i.e. the plane lines cell_P + c*cell_Q = 0 (c = 1, 2, 1/2).
# Prints genus, number of components, degree in P^8 (= 2^(r-1): a component has degree 2^r over the line and
# the plane O(1) pulls back to 2H) for each line, grouped.
import itertools, sympy as sp
from collections import Counter
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
vec = {c: sp.Matrix([1, c[0], c[1]]) for c in cells}
def data(L):
    # L: coefficient vector of a plane line; parametrise it
    ns = sp.Matrix([list(L)]).nullspace(); P, Q = ns[0], ns[1]; s = sp.symbols('s')
    pts = {}
    for c in cells:
        f = sp.expand((vec[c].T * (P + s*Q))[0])
        if f == 0: return None  # L is a cell line
        key = sp.nsimplify(sp.solve(f, s)[0]) if sp.degree(f, s) == 1 else 'inf'
        pts.setdefault(key, [0]*9)[cells.index(c)] ^= 1
    vv = [v for v in pts.values() if any(v) and not all(v)]
    b = len(vv); basis = []
    for x in [int(''.join(map(str, v)), 2) for v in vv] + [511]:
        for bb in basis: x = min(x, x ^ bb)
        if x: basis.append(x)
    r = len(basis) - 1
    return (b, r, 1 + sp.Rational(2)**(r-2)*(b-4), 2**(8-r), 2**(r-1))
cnt = Counter(); seen = set()
for P, Q in itertools.permutations(cells, 2):
    for c in (1, 2):
        L = tuple(vec[P] + c*vec[Q])
        k = next(x for x in L if x != 0); L = tuple(sp.nsimplify(x/k) for x in L)
        if L in seen: continue
        seen.add(L)
        d = data(L)
        if d is None: continue
        ctr = 'centre' if (0, 0) in (P, Q) else ''
        kind = tuple(sorted(['corner' if abs(x[0]) + abs(x[1]) == 1 else ('centre' if x == (0, 0) else 'edge') for x in (P, Q)]))
        cnt[(kind, c, d)] += 1
for k, v in sorted(cnt.items(), key=str):
    print(k, 'lines:', v, '-> total components', v * k[2][3])

print('--- without de-duplication: centre M with c = 2, and every pair with c = 1 (type by |i|+|j|) ---')
cnt2 = Counter()
typ = lambda x: 'centre' if x == (0, 0) else ('|i|+|j|=1' if abs(x[0]) + abs(x[1]) == 1 else '|i|+|j|=2')
for Q in cells:
    if Q == (0, 0): continue
    d = data(tuple(vec[Q] + 2*vec[(0, 0)])); cnt2[('x_Q^2 = -2 x_M^2', typ(Q), d)] += 1
for P, Q in itertools.combinations(cells, 2):
    d = data(tuple(vec[P] + vec[Q]))
    if d is None: continue
    cnt2[('x_P^2 = -x_Q^2', tuple(sorted((typ(P), typ(Q)))), d)] += 1
for k, v in sorted(cnt2.items(), key=str):
    print(k, '(b, r, genus, components, degree); lines:', v, '-> components', v * k[2][3])
