# Written by an AI model (ms), not read by a person.
# The 400 known curves on V~ (256 exceptional curves E_n, 64 + 64 conics, 16 centre curves), their incidences,
# the Gram matrix, and the action of Gal(Q(zeta8)/Q) = <a: i -> -i, b: sqrt2 -> -sqrt2>.
# Model: points of V are (x, z), z_ij^2 = l_ij(x) = E + i alpha + j beta, z up to a common scalar.
# Square roots r(q) of rationals q are canonical: r(q) = sqrt|q| (q > 0), i*sqrt|q| (q < 0); classes d in {1,-1,2,-2}.
# A curve through a node n over the triple point p_g meets E_n (= the conic C_g of the grid line g, coordinates
# (z_a : z_b : z_c)) at the limit direction of (z_a : z_b : z_c); conics give the points (e_a : 1 : e_c), centre curves
# the points with z_b = 0 and z_a/z_c = +-i; distinct curves through a node meet E_n at distinct points (checked below).
import itertools
from fractions import Fraction as Fr
from math import isqrt
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def l(cell, x):
    E, a, b = x; i, j = cell; return E + i*a + j*b
def sqclass(q):
    q = Fr(q); s = -1 if q < 0 else 1; n, d = abs(q.numerator), q.denominator
    m = n * d   # same class as n/d
    core = 1; f = 2
    while f*f <= m:
        while m % (f*f) == 0: m //= f*f
        f += 1
    return s * m
TP = {}   # name -> (x, grid line cells in order a, b, c)
for j0 in (-1, 0, 1): TP['col%+d' % j0] = ((-j0, 0, 1), [(-1, j0), (0, j0), (1, j0)])
for i0 in (-1, 0, 1): TP['row%+d' % i0] = ((-i0, 1, 0), [(i0, -1), (i0, 0), (i0, 1)])
TP['diag'] = ((0, 1, -1), [(-1, -1), (0, 0), (1, 1)])
TP['anti'] = ((0, 1, 1), [(-1, 1), (0, 0), (1, -1)])
for name, (x, g) in TP.items():
    zero = [c for c in CELLS if l(c, x) == 0]
    assert sorted(zero) == sorted(g), (name, zero)
    for c in CELLS:
        if c not in g: assert sqclass(l(c, x)) in (1, -1, 2, -2), (name, c, l(c, x))
GAL = {'a': lambda d: -1 if d < 0 else 1, 'b': lambda d: -1 if d in (2, -2) else 1}

curves = []   # dicts: type, data
# nodes: (tp name, sign tuple s over the 6 non-vanishing cells, normalised so that the first sign is +1)
for name, (x, g) in TP.items():
    nz = [c for c in CELLS if c not in g]
    for s in itertools.product((1, -1), repeat=6):
        if s[0] != 1: continue
        curves.append({'type': 'E', 'tp': name, 's': dict(zip(nz, s))})
assert len(curves) == 256
for eps in itertools.product((1, -1), repeat=6):      # alpha-conics: z_ij = eps_ij w_j, eps_0j = 1
    e = {}; k = 0
    for i in (-1, 1):
        for j in (-1, 0, 1): e[(i, j)] = eps[k]; k += 1
    for j in (-1, 0, 1): e[(0, j)] = 1
    curves.append({'type': 'Ca', 'e': e})
for eta in itertools.product((1, -1), repeat=6):      # beta-conics: z_ij = eta_ij y_i, eta_i0 = 1
    e = {}; k = 0
    for j in (-1, 1):
        for i in (-1, 0, 1): e[(i, j)] = eta[k]; k += 1
    for i in (-1, 0, 1): e[(i, 0)] = 1
    curves.append({'type': 'Cb', 'e': e})
PAIRS = [((-1, 0), (1, 0)), ((0, -1), (0, 1)), ((-1, -1), (1, 1)), ((-1, 1), (1, -1))]   # z_P0 = tau i z_P1
for tau in itertools.product((1, -1), repeat=4):
    curves.append({'type': 'G', 'tau': tau})
assert len(curves) == 400

def r_ratio(q_num, q_den):
    """r(q_num) / (i * r(q_den)) for q_num = -q_den (so the ratio is +-1)."""
    assert q_num == -q_den
    return 1 if q_den > 0 else -1     # q_den>0: r(-q)= i sqrt q, i r(q) = i sqrt q -> 1; q_den<0: sqrt|q| / (i*i sqrt|q|) = -1

def node_point_on(nd, cv):
    """None if the node is not on the curve; else a hashable label of the point of E_n where the curve passes."""
    name = nd['tp']; x, g = TP[name]; s = nd['s']
    if cv['type'] in ('Ca', 'Cb'):
        if cv['type'] == 'Ca' and not name.startswith('col'): return None
        if cv['type'] == 'Cb' and not name.startswith('row'): return None
        e = cv['e']
        # z_ij = e_ij w_j (Ca): cells in the same column share the value l, so r equal; condition s_ij s_0j = e_ij e_0j
        for c in s:
            ref = (0, c[1]) if cv['type'] == 'Ca' else (c[0], 0)
            if s[c] * s[ref] != e[c] * e[ref]: return None
        return ('real', tuple(e[c] * e[g[1]] for c in g))
    if cv['type'] == 'G':
        if x[0] != 0: return None
        tau = cv['tau']
        lab = None
        for k, (P0, P1) in enumerate(PAIRS):
            if P0 in s:
                q1 = l(P1, x); q0 = l(P0, x)
                if s[P0] * s[P1] != tau[k] * r_ratio(q0, q1): return None
            else:
                lab = ('imag', k, tau[k])        # the vanishing pair: direction z_P0/z_P1 = tau_k i
        return lab
    return None

def gram():
    n = len(curves); M = [[0]*n for _ in range(n)]
    diag = {'E': -2, 'Ca': -8, 'Cb': -8, 'G': -12}
    for u in range(n): M[u][u] = diag[curves[u]['type']]
    nodes = [u for u in range(n) if curves[u]['type'] == 'E']
    others = [u for u in range(n) if curves[u]['type'] != 'E']
    for u in nodes:
        pts = {}
        for v in others:
            lab = node_point_on(curves[u], curves[v])
            if lab is not None:
                M[u][v] = M[v][u] = 1
                pts.setdefault(lab, []).append(v)
        for lab, vs in pts.items():
            assert len(vs) == 1, ("two curves through one point of E_n", curves[u]['tp'], lab, vs)
    # alpha-conic . beta-conic: common points over (1:0:0) (all cells 1): z_ij = e_ij w_j = s * f_ij y_i
    A = [u for u in range(n) if curves[u]['type'] == 'Ca']; B = [u for u in range(n) if curves[u]['type'] == 'Cb']
    for u in A:
        ptsA = set()
        e = curves[u]['e']
        for w in itertools.product((1, -1), repeat=3):
            z = tuple(e[c] * w[c[1] + 1] for c in CELLS)
            ptsA.add(min(z, tuple(-t for t in z)))
        for v in B:
            f = curves[v]['e']; ptsB = set()
            for y in itertools.product((1, -1), repeat=3):
                z = tuple(f[c] * y[c[0] + 1] for c in CELLS)
                ptsB.add(min(z, tuple(-t for t in z)))
            M[u][v] = M[v][u] = len(ptsA & ptsB)
    return M

def galois_perm(sigma):
    chi = GAL[sigma]; key = {}
    for u, cv in enumerate(curves):
        if cv['type'] == 'E': k = ('E', cv['tp'], tuple(sorted(cv['s'].items())))
        elif cv['type'] in ('Ca', 'Cb'): k = (cv['type'], tuple(sorted(cv['e'].items())))
        else: k = ('G', cv['tau'])
        key[k] = u
    perm = []
    for u, cv in enumerate(curves):
        if cv['type'] == 'E':
            x, g = TP[cv['tp']]
            s2 = {c: v * chi(sqclass(l(c, x))) for c, v in cv['s'].items()}
            first = sorted(s2)[0] if False else None
            nz = [c for c in CELLS if c not in g]
            if s2[nz[0]] == -1: s2 = {c: -v for c, v in s2.items()}
            perm.append(key[('E', cv['tp'], tuple(sorted(s2.items())))])
        elif cv['type'] in ('Ca', 'Cb'): perm.append(u)
        else:
            t2 = tuple(-t for t in cv['tau']) if sigma == 'a' else cv['tau']
            perm.append(key[('G', t2)])
    return perm
