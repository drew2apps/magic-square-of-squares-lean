# Written by an AI model (h1), not read by a person.
"""H1 item 2, machine cross-check of the genera (Singular's genus via normalisation; not Riemann-Hurwitz):
for ONE special line (argument), an explicit affine model of ONE component of pi^{-1}(l):
    { (u, w_1..w_r) : w_i^2 = G_i(u) },   G_i(u) = (g u + h)^2 prod_{c in T_i} l_c(P(u))
where P(u) = point of l with parameter mu(u) = (a u + b)/(g u + h) (a random Moebius change, so that no branch point
is at u = infinity), T_i pairs of forms whose parity patterns are independent: its function field is
k(u)(sqrt(g) : g in H), the field of every component (H1.md Prop. 2.2).  Singular computes the geometric genus.
Usage: sage-python p5_singular.py 'cell (0, 0)'   (one line per process; run_singular.sh loops with a timeout)
"""
import json, time, sys, random
from itertools import combinations
from sage.all__sagemath_singular import PolynomialRing, QQ
from sage.libs.singular.function import singular_function, lib as singular_lib
singular_lib('normal.lib')
genus = singular_function('genus')

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
res = json.load(open('p5_genera.json'))
SPECIAL = {}
for c in CELLS:
    SPECIAL['cell %s' % (c,)] = ((1, c[0], c[1]), c)
SPECIAL['alpha=0'] = ((0, 1, 0), None)
SPECIAL['beta=0'] = ((0, 0, 1), None)
SPECIAL['alpha=beta'] = ((0, 1, -1), None)
SPECIAL['alpha=-beta'] = ((0, 1, 1), None)
SPECIAL['control E+2alpha+5beta'] = ((1, 2, 5), None)
SPECIAL['control E+2alpha+7beta'] = ((1, 2, 7), None)
EXP = {'control E+2alpha+5beta': 129, 'control E+2alpha+7beta': 321}


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


nm = sys.argv[1]
lam, own = SPECIAL[nm]
forms = [c for c in CELLS if c != own]
cands = [cross(lam, e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
cands = [c for c in cands if c != (0, 0, 0)]
P = cands[0]
Q = next(q for q in cands[1:] if cross(P, q) != (0, 0, 0))
R = PolynomialRing(QQ, 'u')
u = R.gen()
rnd = random.Random(7)
while True:
    a, b, g, h = (rnd.randint(-5, 5) for _ in range(4))
    if a * h - b * g == 0 or g == 0:
        continue
    # point s P + t Q with (s : t) = (a u + b : g u + h); l_c restricted = s l_c(P) + t l_c(Q)
    lin = {c: (P[0] + c[0] * P[1] + c[1] * P[2]) * (a * u + b) + (Q[0] + c[0] * Q[1] + c[1] * Q[2]) * (g * u + h)
           for c in forms}
    if all(lin[c].degree() == 1 for c in forms):
        break
for c in forms:
    assert lin[c].degree() == 1, (nm, c)      # every zero at finite u
zeros = {c: lin[c].roots(ring=QQ)[0][0] for c in forms}
pts = sorted(set(zeros.values()))


def pattern(T):
    v = [0] * len(pts)
    for c in T:
        v[pts.index(zeros[c])] ^= 1
    return int(''.join(map(str, v)), 2)


basis, rows = [], []
for T in combinations(forms, 2):
    w = pattern(T)
    for bb in rows:
        w = min(w, w ^ bb)
    if w:
        rows.append(w)
        basis.append(T)
r = len(basis)
S = PolynomialRing(QQ, ['u'] + ['w%d' % i for i in range(1, r + 1)], order='degrevlex')
uu = S.gen(0)
gens = []
for i, T in enumerate(basis):
    G = 1
    for c in T:
        G = G * lin[c](uu)
    gens.append(S.gen(i + 1) ** 2 - G)
t0 = time.time()
gg = genus(S.ideal(gens))
exp = res.get(nm, {}).get('genus', EXP.get(nm))
print('%-24s r = %d, branch points %d (all finite), Singular genus %s, expected %s: %s  (%.1f s)' % (
    nm, r, len(pts), gg, exp, 'AGREE' if int(gg) == exp else 'DIFFER', time.time() - t0), flush=True)
