"""Written by an AI model (g1c), not read by a person.

The double cover Z -> V branched exactly at the 256 nodes (used by g1_degree_bound.py), via a finite quotient H of
the orbifold fundamental group pi_1^orb(P^2, (1/2) sum of the nine cell lines).

Construction.  Affine chart E = 1: the eight non-central cell lines are affine lines; the centre line is the line at
infinity.  W = F_2^8 with basis e_l (l = the eight affine lines).  omega(e_l, e_l') = 1 iff l, l' pass through a
common triple point of the projective arrangement (an affine triple point, or a parallel pair = a triple point at
infinity), else 0.  beta = the upper-triangular bilinear form with beta + beta^T = omega (beta(e_l, e_l) = 0).
H = W x Z/2 with (w, s)(w', s') = (w + w', s + s' + beta(w, w')); g_l = (e_l, 0); g_centre = (g_1 ... g_8)^-1.
H is nilpotent of class <= 2, so a meridian map pi_1(P^2 - A) -> H, gamma_l -> g_l, exists iff the relations of the
second nilpotent quotient hold: at every multiple point S and l in S, g_l commutes with prod_{j in S} g_j (Randell's
presentation of a complexified real arrangement / combinatorial determination of G/Gamma_3 G; quoted from memory).
Checked here: those relations; g^2 = 1 for every meridian image (so it factors through the orbifold group); the
image of the local orbifold group at each triple point has order 16 (= the local group G(4,2,2), so injective), at
each double point order 4, on each line order 2; the central element (0,1) lies in the image exactly at the triple
points; H = <g_l> has order 512.  Hence the H-cover Z of P^2 is smooth, and Z -> V = Z/<(0,1)> is a double cover
branched exactly over the 256 nodes.
"""
import itertools
import sympy as sp
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
AFF = [c for c in CELLS if c != (0, 0)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def norm(v):
    lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(norm(LV[c1].cross(LV[c2])), set()).update({c1, c2})
MULT = [frozenset(s) for s in pts.values()]
TRIPLE = [s for s in MULT if len(s) == 3]
idx = {c: k for k, c in enumerate(AFF)}
n = 8
omega = [[0] * n for _ in range(n)]
for S in TRIPLE:
    for l1, l2 in itertools.combinations(S, 2):
        if (0, 0) not in (l1, l2):
            omega[idx[l1]][idx[l2]] = omega[idx[l2]][idx[l1]] = 1
beta = [[omega[i][j] if i < j else 0 for j in range(n)] for i in range(n)]
def bil(B, w1, w2):
    return sum(B[i][j] for i in range(n) if w1 >> i & 1 for j in range(n) if w2 >> j & 1) % 2
def mul(x, y):
    return (x[0] ^ y[0], (x[1] + y[1] + bil(beta, x[0], y[0])) % 2)
def inv(x):
    # (w,s)^-1 = (w, s + beta(w,w))
    return (x[0], (x[1] + bil(beta, x[0], x[0])) % 2)
ONE = (0, 0)
g = {c: (1 << idx[c], 0) for c in AFF}
prod = ONE
for c in AFF:
    prod = mul(prod, g[c])
g[(0, 0)] = inv(prod)
ok = True
lines = []
# 1. involutions
for c in CELLS:
    ok &= mul(g[c], g[c]) == ONE
lines.append('1. g_l^2 = 1 for all nine lines: %s' % ok)
# 2. local relations at every multiple point (both orders of the product, all cyclic rotations)
def comm(x, y):
    return mul(mul(x, y), mul(inv(x), inv(y)))
rel_ok = True
for S in MULT:
    for perm in itertools.permutations(S):
        P = ONE
        for c in perm:
            P = mul(P, g[c])
        for c in S:
            rel_ok &= comm(g[c], P) == ONE
ok &= rel_ok
lines.append('2. at all 20 multiple points, each g_l (l in S) commutes with every ordered product over S: %s' % rel_ok)
# product of all nine (any order) is central; in the order AFF + centre it is 1
P = ONE
for c in AFF + [(0, 0)]:
    P = mul(P, g[c])
lines.append('   product over the nine lines (affine order, then centre) = %s' % (P,))
ok &= P == ONE
# 3. local images
def gen_group(gens):
    G = {ONE}
    frontier = [ONE]
    while frontier:
        new = []
        for x in frontier:
            for h in gens:
                y = mul(x, h)
                if y not in G:
                    G.add(y); new.append(y)
        frontier = new
    return G
loc = []
for S in MULT:
    Gs = gen_group([g[c] for c in S])
    loc.append((len(S), len(Gs), (0, 1) in Gs))
ok &= all((k == 3 and o == 16 and z) or (k == 2 and o == 4 and not z) for k, o, z in loc)
lines.append('3. local images: triple points %s; double points %s'
             % (sorted({(o, z) for k, o, z in loc if k == 3}), sorted({(o, z) for k, o, z in loc if k == 2})))
for c in CELLS:
    ok &= len(gen_group([g[c]])) == 2 and g[c] != (0, 1)
Hall = gen_group([g[c] for c in CELLS])
lines.append('4. |H| = %d; centre element (0,1) in H: %s' % (len(Hall), (0, 1) in Hall))
ok &= len(Hall) == 512
rk = sp.Matrix(omega).rank(iszerofunc=lambda x: x % 2 == 0)
M2 = sp.Matrix(omega)
# rank over F_2
def rank2(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows]
    r = 0
    for bit in reversed(range(n)):
        piv = next((i for i in range(r, len(rows)) if rows[i] >> bit & 1), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1:
                rows[i] ^= rows[r]
        r += 1
    return r
lines.append('5. omega (affine lines in order %s):' % AFF)
for row in omega:
    lines.append('      ' + ''.join(map(str, row)))
lines.append('   rank of omega over F_2: %d' % rank2(omega))
lines.append('6. Z: degree 512 over P^2; Z -> V double cover branched at the 256 nodes; K_Z^2 = 2*576 = 1152, '
             'e(Z) = 2*e(V) - 256 = 768, chi(O_Z) = 160.')
lines.append('OK' if ok else 'FAILED')
print('\n'.join(lines))
