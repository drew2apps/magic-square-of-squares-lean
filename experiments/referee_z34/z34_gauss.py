"""Written by an AI model (z34), not read by a person.
Own Gaussian-integer helpers and own configuration enumeration for review z34 of NINE_TWO_PRIMES_ALL.md.
Written from the mathematics (N9 section 1.2-1.4 and the note's definitions), not from the author's or checker's code.
Gaussian integers are pairs (re, im) of Python ints; all arithmetic exact."""
import itertools

def gm(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def gp(u, n):
    assert n >= 0
    r = (1, 0)
    while n:
        if n & 1: r = gm(r, u)
        u = gm(u, u); n >>= 1
    return r
def ga(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
def gs(c, u): return (c*u[0], c*u[1])
def gc(u): return (u[0], -u[1])
def gn(u): return u[0]*u[0] + u[1]*u[1]
def gdiv_exact(u, d):
    """u / d if d | u in Z[i], else None."""
    n = gn(d); w = gm(u, gc(d))
    if w[0] % n or w[1] % n: return None
    return (w[0]//n, w[1]//n)
def vpi(u, pi):
    """valuation of u at the Gaussian prime pi (u != 0)."""
    assert u != (0, 0)
    v = 0
    while True:
        w = gdiv_exact(u, pi)
        if w is None: return v
        u = w; v += 1

# relations: value = sum coef[role] * x_role ; zero at a magic square
REL = {'R1': {'c': 1, 'a': -1, 'b': -1}, 'R2': {'d': 1, 'a': -1, 'b': 1},
       'R3': {'c': 1, 'd': 1, 'a': -2}, 'R4': {'c': 1, 'd': -1, 'b': -2}}
NAMES = ('X1', 'X2', 'S1', 'S2')

def supports(k, l):
    """(S1, S2) for the support of N9 1.4: S1 = (k, be), |be| < l; S2 = (al, eps*l), 0 <= al < k, eps = 1 if al = 0."""
    for be in range(-(l - 1), l):
        for al in range(0, k):
            for eps in ((1,) if al == 0 else (1, -1)):
                yield (k, be), (al, eps*l)

def configs(k, l, all_signs=False):
    """Every configuration: vectors, role of each name (24 bijections), sign of each deviation.
    With all_signs=False the sign of the deviation with role a is +1 (N9's normalisation: negate all four)."""
    for S1, S2 in supports(k, l):
        vec = {'X1': (k, l), 'X2': (k, -l), 'S1': S1, 'S2': S2}
        for perm in itertools.permutations('abcd'):
            role = dict(zip(NAMES, perm))
            for sg in itertools.product((1, -1), repeat=4):
                s = dict(zip(NAMES, sg))
                if not all_signs and s[[n for n in NAMES if role[n] == 'a'][0]] != 1: continue
                yield dict(k=k, l=l, vec=vec, role=role, s=s)

def pattern(cf):
    r1, r2 = cf['role']['S1'], cf['role']['S2']
    if r1 in 'ab' and r2 in 'ab': return 'AA'
    if r1 in 'cd' and r2 in 'cd': return 'BB'
    if r2 in 'ab': return 'mixed-pi'     # S2 in {a,b}, S1 in {c,d}
    return 'mixed-sigma'

def relation_on(cf, names):
    """The relation whose three roles are those of `names`: (label, {name: coefficient})."""
    rs = {cf['role'][n] for n in names}
    hits = [R for R, co in REL.items() if set(co) == rs]
    assert len(hits) == 1
    R = hits[0]
    return R, {n: REL[R][cf['role'][n]] for n in names}

def mirror(cf):
    """Exchange the primes: (al, be) -> (be, al), renormalised by (v, s) ~ (-v, -s) to al >= 0 (be > 0 if al = 0).
    The names S1 and S2 exchange; X1, X2 keep their names (checked)."""
    k, l = cf['k'], cf['l']
    nv, ns, nr = {}, {}, {}
    for n in NAMES:
        a, b = cf['vec'][n]; v = (b, a); s = cf['s'][n]
        if v[0] < 0 or (v[0] == 0 and v[1] < 0): v = (-v[0], -v[1]); s = -s
        nn = {'S1': 'S2', 'S2': 'S1'}.get(n, n)
        nv[nn] = v; ns[nn] = s; nr[nn] = cf['role'][n]
    K, L = l, k
    assert nv['X1'] == (K, L) and nv['X2'] == (K, -L)
    assert nv['S1'][0] == K and abs(nv['S1'][1]) < L
    assert 0 <= nv['S2'][0] < K and abs(nv['S2'][1]) == L and (nv['S2'][0] > 0 or nv['S2'][1] == L)
    return dict(k=K, l=L, vec=nv, role=nr, s=ns)

def G2(v, k, l, pi, si):
    al, be = v
    return gm(gm(gp(pi, 2*(k + al)), gp(gc(pi), 2*(k - al))), gm(gp(si, 2*(l + be)), gp(gc(si), 2*(l - be))))

def deviation(cf, n, pi, si):
    """x = s * Im(G^2)  (N9 1.2)."""
    return cf['s'][n] * G2(cf['vec'][n], cf['k'], cf['l'], pi, si)[1]
