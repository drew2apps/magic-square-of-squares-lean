# Written with Claude (an AI model), 6 December 2026 (UTC), as an independent check (release 0.9.1).
# Own recomputation (not using g1e_lib) of Table 1 of the G1E paper (papers/genus-one/) at the reference slope c* = -2 (line y = -2x + 9):
# contents and Newton chains of M_0, M_1, M_2 at the special points x=0, x=1, x+y=0, alpha=0 and at infinity.
# Usage: python3 -I -B g1e_chains.py <new24_exact.json>
import sys, json, random, time
from fractions import Fraction as Fr
import flint
t0 = time.time()
txt = open(sys.argv[1]).read(); txt = txt[txt.index('{'):]
T = json.loads(txt)['tensors']
names = ['pp_%d' % i for i in range(1, 10)]
C3 = flint.fmpz_mpoly_ctx.get(('x', 'y', 'u'), 'lex'); x, y, u = C3.gens()
X3 = x**3 - x; Y3 = y**3 - y
N = []
for nm in names:
    tot = C3.from_dict({})
    for k, Q in T[nm].items():
        k = int(k)
        q = C3.from_dict({(int(e.split(',')[0]), int(e.split(',')[1]), 0): int(c) for e, c in Q.items()})
        W = X3**(12 - k // 2) * Y3**(12 - (24 - k) // 2)
        tot += W * q * u**(24 - k)
    N.append(tot)
a = [n.derivative('x') + u * n.derivative('y') for n in N]
b = [n.derivative('u') for n in N]
C2 = flint.fmpz_mpoly_ctx.get(('x', 'u'), 'lex'); X, U = C2.gens()
cstar = -2
restrict = lambda p: p.compose(X, cstar * (X - 2) + 5, U, ctx=C2)
rows = [[restrict(p) for p in R] for R in (N, a, b)]
rnd = random.Random(20261202)
Cs = [[[rnd.randrange(-9, 10) for _ in range(3)] for _ in range(9)] for _ in range(3)]
M = []
for Cm in Cs:
    G = [[sum((Cm[i][c] * rows[r][i] for i in range(9) if Cm[i][c]), C2.from_dict({})) for c in range(3)] for r in range(3)]
    M.append(G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1]) - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
             + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
print('minors built in %.1f s; degrees (x,u):' % (time.time() - t0), [m.degrees() for m in M])
L2 = flint.fmpz_mpoly_ctx.get(('e', 't'), 'lex'); E, Tt = L2.gens()
def chain(pts):
    # lower convex hull (vertices) of a finite set of exponents, from the t-axis side to the e-axis side
    pts = sorted(set(pts))
    hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][0] - hull[-2][0]) * (p[1] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) <= 0:
            hull.pop()
        hull.append(p)
    # keep the decreasing part (lower-left boundary): from min e to the point with min t
    out = []; best_t = None
    for p in hull:
        if best_t is None or p[1] < best_t:
            out.append(p); best_t = p[1]
    return out
def twocovol(v):
    s = Fr(0)
    for (a1, b1), (a2, b2) in zip(v, v[1:]): s += Fr((b1 + b2) * (a2 - a1), 2)
    return int(2 * s)
def local(Mj, x0, centre):
    # local expansion in e = x - x0 and t = u - u0 (or t = 1/u for the centre at infinity)
    if centre == 'inf':
        d = Mj.compose(E + x0, U, ctx=C2) if False else None
        F = Mj.compose(E + x0, Tt, ctx=L2)          # u -> t, then reverse t-degree to 71
        dd = F.to_dict(); return {(ea, 71 - eu): c for (ea, eu), c in dd.items()}
    F = Mj.compose(E + x0, Tt + centre, ctx=L2)
    return F.to_dict()
def at_infinity(Mj):
    # xi^233 M(1/xi, u) with u = c + (5 - 2c) xi + t
    H = {}
    for (ea, eu), c in Mj.to_dict().items(): H[(233 - ea, eu)] = c
    Hp = L2.from_dict(H)        # variables (e = xi, t = u)
    F = Hp.compose(E, cstar + (5 - 2 * cstar) * E + Tt, ctx=L2)
    return F.to_dict()
pts = [('x=0', 0, 'inf'), ('x=1', 1, 'inf'), ('x=-1', -1, 'inf'), ('x+y=0', 9, -1), ('x+y=0', 9, 1), ('alpha=0', 3, 1), ('alpha=0', 3, -1)]
res = {}
for nm, x0, cen in pts + [('beta=0 (infinity)', None, 'G')]:
    out = []
    for j, Mj in enumerate(M):
        d = at_infinity(Mj) if cen == 'G' else local(Mj, x0, cen)
        g = int(min(int(ea) for ea, et in d))
        ch = chain([(int(ea) - int(g), int(et)) for (ea, et) in d])
        out.append((g, ch, twocovol(ch)))
    same = all(o == out[0] for o in out)
    print('%-18s centre %-5s: content %s  chain %s  2covol %s  (M0,M1,M2 identical: %s)' % (nm, cen, out[0][0], out[0][1], out[0][2], same))
print('total time %.1f s' % (time.time() - t0))
