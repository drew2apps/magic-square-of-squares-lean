"""Written by an AI model, not read by a person.
Shared helpers for the review scripts of nine_two_primes_check (review of NINE_TWO_PRIMES_ALL.md, "Theorem T2").
Exact integer arithmetic only.  Gaussian integers are pairs (re, im).

A *configuration* is: k, l >= 1; four named vectors X1 = (k, l), X2 = (k, -l), S1 = (k, beta), S2 = (alpha, eps*l);
a role in 'abcd' for each name; a sign s = +-1 for each name.  The deviation of a name is
    x = s * Im(G^2),  G^2 = pi^(2(k+al)) pibar^(2(k-al)) sigma^(2(l+be)) sigmabar^(2(l-be))      (N9, section 1.2)
and the four relations are R1: c - a - b, R2: d - a + b, R3: c + d - 2a, R4: c - d - 2b  (values, zero at a solution).
"""
import itertools
from math import gcd

# ---------------------------------------------------------------- Gaussian integers
def gmul(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def gpow(u, n):
    r = (1, 0)
    while n:
        if n & 1: r = gmul(r, u)
        u = gmul(u, u); n >>= 1
    return r
def gadd(*a): return (sum(x[0] for x in a), sum(x[1] for x in a))
def gsc(c, u): return (c*u[0], c*u[1])
def gsub(u, v): return (u[0] - v[0], u[1] - v[1])
def conj(u): return (u[0], -u[1])
def norm(u): return u[0]*u[0] + u[1]*u[1]
def divides(d, u):
    n = norm(d); w = gmul(u, conj(d)); return w[0] % n == 0 and w[1] % n == 0
def val(u, pi):
    """pi-adic valuation of u != 0 (pi a Gaussian prime)."""
    assert u != (0, 0)
    n = norm(pi); v = 0
    while True:
        w = gmul(u, conj(pi))
        if w[0] % n or w[1] % n: return v
        u = (w[0] // n, w[1] // n); v += 1
I2 = (0, 2)   # 2i

# Gaussian primes above the primes = 1 mod 4 below 120
GPRIMES = [(2, 1), (3, 2), (4, 1), (5, 2), (6, 1), (5, 4), (7, 2), (6, 5), (8, 3), (8, 5), (9, 4), (10, 1), (10, 3),
           (8, 7), (10, 7)]   # norms 5 13 17 29 37 41 53 61 73 89 97 101 109 113 149

# ---------------------------------------------------------------- N9's enumeration (nine2.py / uniform.py `cases`)
REL = {'R1': {'c': 1, 'a': -1, 'b': -1}, 'R2': {'d': 1, 'a': -1, 'b': 1},
       'R3': {'c': 1, 'd': 1, 'a': -2}, 'R4': {'c': 1, 'd': -1, 'b': -2}}
NAMES = ('X1', 'X2', 'S1', 'S2')

def cases(k, l):
    """Exactly the enumeration of N9's nine2.cases: support, permutation (va, vb, vc, vd), signs (sb, sc, sd)."""
    X1, X2 = (k, l), (k, -l)
    S1s = [(k, b) for b in range(-l + 1, l)]
    S2s = [(a, l) for a in range(0, k)] + [(a, -l) for a in range(1, k)]
    for S1 in S1s:
        for S2 in S2s:
            for perm in itertools.permutations([X1, X2, S1, S2]):
                for sb, sc, sd in itertools.product((1, -1), repeat=3):
                    yield S1, S2, perm, (sb, sc, sd)

def config(k, l, S1, S2, perm, signs):
    """dict: k, l, vec[name], role[name], s[name]  (s_a = 1, as in N9 section 1.5)."""
    vec = {'X1': (k, l), 'X2': (k, -l), 'S1': S1, 'S2': S2}
    sg = {'a': 1, 'b': signs[0], 'c': signs[1], 'd': signs[2]}
    role = {n: 'abcd'[perm.index(vec[n])] for n in NAMES}
    return dict(k=k, l=l, vec=vec, role=role, s={n: sg[role[n]] for n in NAMES})

def mirror(cf):
    """Exchange the two coordinates (the two primes) and renormalise by (v, s) ~ (-v, -s) to first coordinate >= 0."""
    k, l = cf['k'], cf['l']; vec = cf['vec']; s = cf['s']; role = cf['role']
    def nrm(v, sg):
        v = (v[1], v[0])
        if v[0] < 0 or (v[0] == 0 and v[1] < 0): return (-v[0], -v[1]), -sg
        return v, sg
    newname = {'X1': 'X1', 'X2': 'X2', 'S1': 'S2', 'S2': 'S1'}
    nv, ns, nr = {}, {}, {}
    for n in NAMES:
        v, sg = nrm(vec[n], s[n]); nv[newname[n]] = v; ns[newname[n]] = sg; nr[newname[n]] = role[n]
    assert nv['X1'] == (l, k) and nv['X2'] == (l, -k) and nv['S1'][0] == l and abs(nv['S1'][1]) < k
    assert 0 <= nv['S2'][0] < l and abs(nv['S2'][1]) == k and (nv['S2'][0] > 0 or nv['S2'][1] == k)
    return dict(k=l, l=k, vec=nv, role=nr, s=ns)

def pattern(cf):
    r1, r2 = cf['role']['S1'], cf['role']['S2']
    if {r1, r2} == {'a', 'b'}: return 'AA'
    if {r1, r2} == {'c', 'd'}: return 'BB'
    return 'mixed-pi' if r2 in 'ab' else 'mixed-sigma'

def rel_on(cf, names):
    """The unique relation among the roles of the three given names: (name of relation, {name: coefficient})."""
    roles = {cf['role'][n] for n in names}
    hit = [R for R, d in REL.items() if set(d) == roles]
    assert len(hit) == 1
    inv = {cf['role'][n]: n for n in names}
    return hit[0], {inv[r]: c for r, c in REL[hit[0]].items()}

# ---------------------------------------------------------------- numbers attached to a configuration
def G2(v, k, l, pi, si):
    al, be = v
    return gmul(gmul(gpow(pi, 2*(k + al)), gpow(conj(pi), 2*(k - al))),
                gmul(gpow(si, 2*(l + be)), gpow(conj(si), 2*(l - be))))

def deviations(cf, pi, si):
    return {n: cf['s'][n] * G2(cf['vec'][n], cf['k'], cf['l'], pi, si)[1] for n in NAMES}

def rel_value(cf, coef, x): return sum(c * x[n] for n, c in coef.items())

def T_value(cf, coef, si):
    """T of Lemma X(i) for a relation on X1, X2, S1 (coef: {name: c})."""
    l = cf['l']
    return gadd(*[gsc(c * cf['s'][n], gmul(gpow(si, 2*(l + cf['vec'][n][1])), gpow(conj(si), 2*(l - cf['vec'][n][1]))))
                  for n, c in coef.items()])

def U_value(cf, coef, pi):
    """U of Lemma X(ii) for a relation on X1, X2, S2."""
    k, l = cf['k'], cf['l']; out = []
    for n, c in coef.items():
        al, be = cf['vec'][n]
        if be == -l: out.append(gsc(c * cf['s'][n], gmul(gpow(pi, 2*(k + al)), gpow(conj(pi), 2*(k - al)))))
        else:
            assert be == l
            out.append(gsc(-c * cf['s'][n], gmul(gpow(pi, 2*(k - al)), gpow(conj(pi), 2*(k + al)))))
    return gadd(*out)

# ---------------------------------------------------------------- Lemma H: the coefficients, from the definitions
def lemma_h_data(cf):
    """For a configuration: is Lemma H applicable at pi (relation on X1, X2, S2 with coefficients +-1; relation on
    X1, X2, S1 with coefficient +-1 on S1)?  If so, for every admissible orientation of U return
    dict(orient, B, e1, e2, sig1, c1, c2, c3, m, k0, k1, g, h, relU, relT).  Otherwise return []."""
    k, l = cf['k'], cf['l']; vec = cf['vec']; s = cf['s']
    RU, cu = rel_on(cf, ('X1', 'X2', 'S2')); RT, ct = rel_on(cf, ('X1', 'X2', 'S1'))
    if not all(abs(c) == 1 for c in cu.values()): return []
    if abs(ct['S1']) != 1: return []
    al, be2 = vec['S2']; eps = 1 if be2 == l else -1; g = k - al
    be = vec['S1'][1]; h = l - abs(be)
    uc = {n: cu[n] * s[n] for n in cu}; tc = {n: ct[n] * s[n] for n in ct}
    # U = -uc[X1] pibar^{4k} + uc[X2] pi^{4k} + (eps = -1: +uc[S2] pi^{2(k+al)} pibar^{2(k-al)};
    #                                            eps = +1: -uc[S2] pi^{2(k-al)} pibar^{2(k+al)})
    orients = []
    if eps == -1 or al == 0: orients.append('U')        # the middle monomial of U has pi-valuation 2(k+al) = 4k-2g
    if eps == +1 or al == 0: orients.append('Ubar')     # the middle monomial of Ubar has
    out = []
    for o in orients:
        C = uc['S2'] if eps == -1 else -uc['S2']
        if o == 'U': A, B = uc['X2'], -uc['X1']
        else: A, B = -uc['X1'], uc['X2']
        e1, e2 = A * B, C * B                             # V' = B*V = e1 pi^{4k} + pibar^{4k} + e2 pi^{4k-2g} pibar^{2g}
        sig1 = 'sigmabar' if o == 'U' else 'sigma'        # Vbar'/V' = (sig1/sig1bar)^{4l}
        ex = (lambda b: l + b) if sig1 == 'sigmabar' else (lambda b: l - b)   # omega-exponent of the term of Tbar
        e = {n: ex(vec[n][1]) for n in tc}
        assert {e['X1'], e['X2']} == {0, 2*l}
        c1 = tc['X1'] if e['X1'] == 2*l else tc['X2']
        c2 = tc['X1'] if e['X1'] == 0 else tc['X2']
        c3 = tc['S1']; m = e['S1']
        out.append(dict(orient=o, B=B, e1=e1, e2=e2, sig1=sig1, c1=c1, c2=c2, c3=c3, m=m, k0=c1*e1 + c2, k1=c1*e2,
                        g=g, h=h, relU=RU, relT=RT, cu=cu, ct=ct))
    return out

def lemma_h_numbers(cf, d, pi, si):
    """The Gaussian integers V', R_U, Tbar, M, M2 of Lemma H for data (pi, si), not necessarily a solution."""
    k, l = cf['k'], cf['l']; g, m = d['g'], d['m']; pb = conj(pi)
    U = U_value(cf, d['cu'], pi); T = T_value(cf, d['ct'], si)
    V = U if d['orient'] == 'U' else conj(U)
    Vn = gsc(d['B'], V)
    s1 = si if d['sig1'] == 'sigma' else conj(si); s1b = conj(s1)
    RU = gsub(gmul(gpow(s1, 4*l), Vn), gmul(gpow(s1b, 4*l), conj(Vn)))
    Tb = conj(T)
    M = gadd(gsc(d['c3'], gmul(gpow(s1, 2*m), gpow(pb, 2*g))),
             gmul(gpow(s1b, 2*m), gadd(gsc(d['k0'], gpow(pb, 2*g)), gsc(d['k1'], gpow(pi, 2*g)))))
    j = 2*l - m; n = d['e1'] * d['e2']
    M2 = gadd(gsc(d['c3'] * d['e1'], gmul(gpow(s1b, 2*j), gadd(gpow(pb, 2*g), gsc(n, gpow(pi, 2*g))))),
              gmul(gpow(s1, 2*j), gadd(gsc(d['k0'], gpow(pb, 2*g)), gsc(d['k1'], gpow(pi, 2*g)))))
    return dict(U=U, T=T, Vn=Vn, RU=RU, Tb=Tb, M=M, M2=M2, s1=s1, s1b=s1b)
