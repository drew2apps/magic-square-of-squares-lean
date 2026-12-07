# Written with Claude (an AI model), 6 December 2026 (UTC), as an independent check (release 0.9.1).
# Own recomputation of all rows of Table 1 of the G1E paper (papers/genus-one/) (contents, Newton chains, lambda, sum 27184) at chosen
# integer slopes c, from the pinned tensor file, without the repository's code.
# Usage: python3 -I -B g1e_table1.py <new24_exact.json> c1 c2 ...
import sys, json, random, time
from fractions import Fraction as Fr
import flint
t0 = time.time()
txt = open(sys.argv[1]).read(); txt = txt[txt.index('{'):]
T = json.loads(txt)['tensors']
C3 = flint.fmpz_mpoly_ctx.get(('x', 'y', 'u'), 'lex'); x, y, u = C3.gens()
X3 = x**3 - x; Y3 = y**3 - y
N = []
for i in range(1, 10):
    tot = C3.from_dict({})
    for k, Q in T['pp_%d' % i].items():
        k = int(k)
        q = C3.from_dict({(int(e.split(',')[0]), int(e.split(',')[1]), 0): int(c) for e, c in Q.items()})
        tot += X3**(12 - k // 2) * Y3**(12 - (24 - k) // 2) * q * u**(24 - k)
    N.append(tot)
A = [n.derivative('x') + u * n.derivative('y') for n in N]
B = [n.derivative('u') for n in N]
rnd = random.Random(20261202)
Cs = [[[rnd.randrange(-9, 10) for _ in range(3)] for _ in range(9)] for _ in range(3)]
C2 = flint.fmpz_mpoly_ctx.get(('x', 'u'), 'lex'); X, U = C2.gens()
C4 = flint.fmpz_mpoly_ctx.get(('X', 'Z', 'U', 'W'), 'lex')
L2 = flint.fmpz_mpoly_ctx.get(('e', 't'), 'lex'); E, Tt = L2.gens()
one = L2.from_dict({(0, 0): 1})
def minors(c):
    rows = [[p.compose(X, c * (X - 2) + 5, U, ctx=C2) for p in R] for R in (N, A, B)]
    out = []
    for Cm in Cs:
        G = [[sum((Cm[i][k] * rows[r][i] for i in range(9) if Cm[i][k]), C2.from_dict({})) for k in range(3)] for r in range(3)]
        out.append(G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1]) - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
                   + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
    return out
def homog(Mj):
    return C4.from_dict({(int(a), 233 - int(a), int(i), 71 - int(i)): int(cf) for (a, i), cf in Mj.to_dict().items()})
def chain(pts):
    pts = sorted(set(pts)); hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][0] - hull[-2][0]) * (p[1] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) <= 0:
            hull.pop()
        hull.append(p)
    out = []; bt = None
    for p in hull:
        if bt is None or p[1] < bt: out.append(p); bt = p[1]
    return out
def twocovol(v):
    return int(sum(Fr((b1 + b2) * (a2 - a1), 2) for (a1, b1), (a2, b2) in zip(v, v[1:])) * 2)
def expand(H, s, cen):
    # s = Fraction or 'inf'; cen = Fraction, 'inf', or ('G', c)
    if s == 'inf':
        c = cen[1]
        return H.compose(one, E, c * one + (5 - 2 * c) * E + Tt, one, ctx=L2)     # X=1, Z=xi, U=u(xi,t), W=1
    P, Q = s.numerator, s.denominator
    if cen == 'inf':
        return H.compose(P * one + Q * E, Q * one, one, Tt, ctx=L2)              # U=1, W=t
    R, S = cen.numerator, cen.denominator
    return H.compose(P * one + Q * E, Q * one, R * one + S * Tt, S * one, ctx=L2)
def layout(c):
    c = Fr(c)
    return [('x=0', Fr(0), ['inf']), ('x=1', Fr(1), ['inf']), ('x=-1', Fr(-1), ['inf']),
            ('y=0', (2*c-5)/c, [Fr(0)]), ('y=1', (2*c-4)/c, [Fr(0)]), ('y=-1', (2*c-6)/c, [Fr(0)]),
            ('x+y=2', (2*c-3)/(c+1), [Fr(-1)]), ('x+y=-2', (2*c-7)/(c+1), [Fr(-1)]),
            ('x+y=0', (2*c-5)/(c+1), [Fr(-1), Fr(1)]), ('alpha=0', (2*c-5)/(c-1), [Fr(1), Fr(-1)]),
            ('alpha=beta', (2*c-3)/(c-1), [Fr(1), (5*c-6)/(c-2)]), ('alpha=-beta', (2*c-7)/(c-1), [Fr(1), (c+4)/(8-3*c)]),
            ('beta=0', 'inf', [('G', int(c))])]
expected = {'x=0': (12, [1105]), 'x=1': (3, [2113]), 'x=-1': (3, [2113]), 'y=0': (12, [1105]), 'y=1': (3, [2113]),
            'y=-1': (3, [2113]), 'x+y=2': (12, [1105]), 'x+y=-2': (12, [1105]), 'x+y=0': (3, [2138, 1]),
            'alpha=0': (0, [291, 4]), 'alpha=beta': (0, [1, 4]), 'alpha=-beta': (0, [1, 4]), 'beta=0': (0, [2922])}
for c in map(int, sys.argv[2:]):
    Ms = minors(c); Hs = [homog(m) for m in Ms]
    total = 0; ok = True; rowsout = []
    for nm, s, cens in layout(c):
        lam = None
        for j in range(3):
            g = None; covs = []
            for cen in cens:
                d = expand(Hs[j], s, cen).to_dict()
                gg = min(int(a) for a, t in d)
                g = gg if g is None else g
                assert g == gg
                covs.append(twocovol(chain([(int(a) - gg, int(t)) for a, t in d])))
            lj = 142 * g + sum(covs)
            if (g, covs) != expected[nm]: ok = False; rowsout.append((nm, j, g, covs))
            lam = lj if lam is None else min(lam, lj)
        total += lam
    print('c = %5d: all 13 rows equal Table 1 for M0, M1, M2: %s; sum of lambda = %d %s  (%.0f s)' % (c, ok, total, rowsout[:3], time.time() - t0))
