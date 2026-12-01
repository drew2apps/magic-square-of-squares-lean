"""Written by an AI model, not read by a person.

check_gt.py (hostile review of G2B "generic rank" claims; own code).
(a) Gusic-Tadic criterion (arXiv:1409.7189 Thm 1.1 full 2-torsion, Thm 1.3 one point of order 2; statements read on
    ar5iv on 30 Nov 2026, first part of the page only) at the specialisations the note names:
    V (7,4), W (6,1), E+ (6,1), E- (7,4), D (7,6), E_mix (7,6) and (12,1).
    The test: the classes modulo squares of the values at T0 of the irreducible factors, together with -1 and
    every prime of the contents (and 2), are F_2-independent with respect to the factors: no non-empty product of
    factor values is (+-1)(content primes) times a square.  Done by brute force over subsets.
(b) is the lower bound of PARI's ellrank reproducible?  Same curve, different random seeds.
(c) E_mix: PARI bounds at (7,6), (12,1); are the three sections t = 1, -1, m/n sections over Q(T)?  (F0 L at these t
    is a square in Q(T): checked symbolically in PARI.)
"""
import sys
from itertools import combinations
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(800 * 10**6, silent=True)
print('Written by an AI model, not read by a person.')
T = pari('T'); x = pari('x')
ok = True
k = T**2 + 1

def fam(name):
    if name in ('V', 'D', 'Mix'):
        m, n = T**2 - 1, 2*T
    else:
        m, n = T**2 + 2*T - 1, T**2 - 2*T - 1
    if name == 'E-':
        m, n = n, m
    S = m*m + n*n
    if name in ('V', 'W', 'Mix'):
        if name == 'V': e = [0*T, -2*m*m, -2*n*n]
        if name == 'W': e = [0*T, -m*m, -n*n]
        if name == 'Mix':
            A, B, C = m*m - n*n, 2*m*n, S
            e = [0*T, 2*(C*C - A*B), 2*(C*C + A*B)]
        return 'full', e, [(e[0]-e[1])*(e[0]-e[2]), (e[1]-e[0])*(e[1]-e[2]), (e[2]-e[0])*(e[2]-e[1])]
    if name in ('E+', 'E-'):
        e1 = -k**4*m*m; a = 2*n*n*(k**4 - 2*m*m*n*n); b = k**8*n**4
        f = (x - e1)*(x**2 + a*x + b)
    else:
        h = pari('h')
        q = 2*(n*n*x + m*m)*(x + 1)*(S*S*x**2 + (2*S*S - 16*m*m*n*n)*x + S*S)
        P = pari.subst(q, x, h - 1)
        c = [pari.polcoef(P, i, h) for i in range(5)]
        f = x**3 + c[2]*x**2 + c[1]*c[3]*x + c[1]**2*c[4]
        e1 = c[1]/(1 - m*m/(n*n))
        assert pari.subst(f, x, e1) == 0 and pari.denominator(e1) == 1
        quad = f/(x - e1)
        a = pari.polcoef(quad, 1, x); b = pari.polcoef(quad, 0, x)
    disc = a*a - 4*b
    assert not pari.issquare(disc), 'the quadratic splits over Q(T)'
    return 'one', [e1], [e1*e1 + a*e1 + b, disc]

def crit(name, r, s):
    kind, e, polys = fam(name)
    facs = {}; cprimes = {2}
    for f in polys:
        c = pari.content(f)
        for p in pari.factor(abs(c))[0]:
            if p > 1: cprimes.add(int(p))
        fa = pari.factor(f/c)
        for i in range(len(fa[0])):
            if pari.poldegree(fa[0][i], T) > 0: facs[str(fa[0][i])] = fa[0][i]
    t0 = pari(r)/s
    vals = [pari.subst(g, T, t0) for g in facs.values()]
    if any(v == 0 for v in vals): return None, len(vals)
    cl = [pari.core(pari.numerator(v)*pari.denominator(v)) for v in vals]               # squarefree parts with sign
    consts = [1]
    for p in sorted(cprimes): consts += [c*p for c in consts]
    consts += [-c for c in consts]
    bad = 0
    for kk in range(1, len(cl) + 1):
        for sub in combinations(cl, kk):
            h = pari(1)
            for v in sub: h = h*v
            if any(pari.issquare(c*h) for c in consts): bad += 1
    return bad == 0, len(vals)

for (name, r, s) in (('V', 7, 4), ('W', 6, 1), ('E+', 6, 1), ('E-', 7, 4), ('D', 7, 6), ('Mix', 7, 6), ('Mix', 12, 1)):
    res, nf = crit(name, r, s)
    print('(a) %-3s at T0 = %d/%d: %d irreducible factors; criterion holds: %s' % (name, r, s, nf, res))
    ok = ok and bool(res)

# (b) reproducibility of ellrank's lower bound: E+ at (61,54)
def ratio_tw(r, s):
    m, n = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s); g = gcd(m, n); m //= g; n //= g
    return max(m, n), min(m, n)
from math import isqrt
m, n = ratio_tw(61, 54); kk = isqrt((m*m + n*n)//2)
e = kk**4*m*m; a = 2*n*n*(kk**4 - 2*m*m*n*n); b = kk**8*n**4
E = pari.ellinit(pari.ellminimalmodel(pari.ellinit([0, e + a, 0, e*a + b, e*b])))
seen = set()
for seed in (1, 2, 3, 4, 5, 6):
    pari.setrand(seed)
    rk = pari.ellrank(E, 1)
    seen.add((int(rk[0]), int(rk[1])))
print('(b) E+ at (61,54): ellrank(E, 1) [lo, hi] over 6 random seeds: %s  (lower bound reproducible: %s)' % (sorted(seen), len(seen) == 1))

# (c) E_mix
def emix(r, s):
    m, n = r*r - s*s, 2*r*s
    A, B, C = m*m - n*n, 2*m*n, m*m + n*n
    return pari.ellinit(pari.ellminimalmodel(pari.ellinit([0, -(2*(C*C - A*B) + 2*(C*C + A*B)), 0, 4*(C*C - A*B)*(C*C + A*B), 0])))
for (r, s) in ((7, 6), (12, 1)):
    E = emix(r, s)
    his = set(); los = set()
    for seed in (1, 2, 3):
        pari.setrand(seed)
        rk = pari.ellrank(E, 1); los.add(int(rk[0])); his.add(int(rk[1]))
    print('(c) E_mix at (%d,%d): ellrank upper bound %s, lower bounds over 3 seeds %s, torsion %s, root number %d' % (r, s, sorted(his), sorted(los), pari.elltors(E)[1], pari.ellrootno(E)))
    ok = ok and his == {3}
m, n = T**2 - 1, 2*T; S = m*m + n*n
tt = pari('t')
F0L = (m*m + n*n*tt**2)*2*(S*tt**2 - 4*m*n*tt + S)
for (lab, t0) in (('t = 1', pari(1)), ('t = -1', pari(-1)), ('t = m/n', m/n), ('t = (m+n)/(m-n)', (m + n)/(m - n))):
    v = pari.subst(F0L, tt, t0)
    print('(c) F0 L at %s is a square in Q(T): %s' % (lab, bool(pari.issquare(v))))
    ok = ok and bool(pari.issquare(v))
print('# matches' if ok else '# DIFFERS')
