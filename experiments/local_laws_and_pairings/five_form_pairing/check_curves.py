"""Written by an AI model, not read by a person.

Checks of the pair curves with the centre (five.py).  Run from the repository root:
    python3 -I experiments/local_laws_and_pairings/five_form_pairing/check_curves.py > .../check_curves.txt
1. SYMBOLIC (sympy, general m, n): for C_04, C_84, C_L4, C_U4 the roots (e_r, e_*, e_') of five.Pair are
   04, 84:  (-2C^2, -+2CB)   i.e. E_c1: Y^2 = X (X - 2C(m-n)^2)(X - 2C(m+n)^2)  after X -> X - 2C^2,
   L4, U4:  (-8C^2, +-8CA)   i.e. E_c2: Y^2 = X (X - 16C n^2)(X - 16C m^2)      after X -> X - 8C^2
            (isomorphic to Y^2 = X (X - C n^2)(X - C m^2)),
   and Y^2 = prod (X - e_i) has the invariants of the Jacobian Y^2 = X^3 - 27 I X - 27 J of the quartic
   (I, J the invariants of F_j F_4), with the scaling X -> 9X.
2. LOCAL: for random Q_p-points R of C_j4 (also near the roots of the quartic when p = 1 mod 4) the triple
   (F_j(R) kr, (y-P)(R) k*, (y-P')(R) k') lies in the image of E(Q_p)/2 computed independently by sel.local_image
   from abscissas of E; and it does NOT in general when e_* and e_' are exchanged (reported: how often it fails).
3. GLOBAL: rational points of C_j4 found by PARI's hyperellratpoints (a finder; each point is checked exactly):
   their classes are in Sel^2 and pair to +1 with every basis element.
4. DEGENERATE: at degenerate ratios the class of the tuple of each degenerate solution, computed from the tuple by
   the formula (kr, 2 D k*, 2 D k'), equals the class of the point computed from the functions (exactly, with the
   sign of y); and both signs of y are in Sel^2 and not killed.
Nothing printed depends on PARI's choice of basis or points, except the NUMBER of rational points found in 3."""
import sys, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import five as V
from five import Pair, Curve, NEW, pari, CA, cls2, inspan
import sympy as sp
ok = True
def say(s, good=True):
    global ok
    ok = ok and bool(good); print(s + ('' if good else '   <-- FAILS'))

# ---- 1. symbolic --------------------------------------------------------------------------------------------
m, n, t = sp.symbols('m n t')
A, B, C = m*m - n*n, 2*m*n, m*m + n*n
al = lambda z: V.gmul((1, 1), z)
F = [((0, n), (m, 0)), ((0, -m), (n, 0)), (al((m, -n)), al((-n, m))), (al((m, n)), al((n, m)))]
c = al((m, n)); F.append((c, V.gmul(c, (0, 1))))
ex = sp.expand
def nform(f):
    h = V.lin_mul(f, V.lconj(f)); assert all(ex(x[1]) == 0 for x in h); return [ex(x[0]) for x in h]
want = {'04': (-2*C*C, -2*C*B, 2*C*B), '84': (-2*C*C, 2*C*B, -2*C*B), 'L4': (-8*C*C, 8*C*A, -8*C*A), 'U4': (-8*C*C, 8*C*A, -8*C*A)}
for cv in NEW:
    fj, fk = F[V.IDX[cv[0]]], F[4]; g1, g2 = nform(fj), nform(fk)
    h = V.lin_mul(fj, fk); hp = V.lin_mul(fj, V.lconj(fk))
    e = [ex(-(g1[0]*g2[2] + g2[0]*g1[2])), ex(-2*V.gmul(h[0], V.gconj(h[2]))[0]), ex(-2*V.gmul(hp[0], V.gconj(hp[2]))[0])]
    say('1. %s: roots (e_r, e_*, e_\') = %s' % (cv, [sp.factor(x) for x in e]), all(ex(a - b) == 0 for a, b in zip(e, want[cv])))
    G = sp.Poly(ex((g1[0]*t*t + g1[1]*t + g1[2])*(g2[0]*t*t + g2[1]*t + g2[2])), t); a4, a3, a2, a1, a0 = G.all_coeffs()
    I = ex(12*a4*a0 - 3*a3*a1 + a2**2); J = ex(72*a4*a2*a0 + 9*a3*a2*a1 - 27*a4*a1**2 - 27*a0*a3**2 - 2*a2**3)
    s = sum(e)/3; d = [x - s for x in e]
    p = ex(d[0]*d[1] + d[0]*d[2] + d[1]*d[2]); q = ex(-d[0]*d[1]*d[2])
    say('   %s: the model has the invariants of the Jacobian of the quartic (X -> 9X): %s'
        % (cv, ex(81*p + 27*I) == 0 and ex(729*q + 27*J) == 0), ex(81*p + 27*I) == 0 and ex(729*q + 27*J) == 0)
say('   E_c1 (04, 84): Y^2 = X(X - 2C(m-n)^2)(X - 2C(m+n)^2);  E_c2 (L4, U4): Y^2 = X(X - 16Cn^2)(X - 16Cm^2)',
    ex(2*C*C - 2*C*B - 2*C*(m - n)**2) == 0 and ex(8*C*C - 8*C*A - 16*C*n*n) == 0 and ex(8*C*C + 8*C*A - 16*C*m*m) == 0)

# ---- 2. local ------------------------------------------------------------------------------------------------
def pint(x, p):
    """integer with the class of the nonzero p-adic number x"""
    v = int(pari.valuation(x, p)); w = int(pari.lift(x * pari(p)**(-v)))
    return w * p**(v % 2)
def local_points(pr, p, rng, want_n):
    N = 60 if p == 2 else 24; out = []; tries = 0
    roots = []
    if p % 4 == 1:
        r = int(pari.lift(pari('sqrt(-1+O(%d^10))' % p)))
        for f in (V.forms5(*pr.mn)[pr.j], V.forms5(*pr.mn)[pr.k]):
            for ii in (r, -r): roots.append((-(f[1][0] + ii*f[1][1]), f[0][0] + ii*f[0][1]))
    while len(out) < want_n and tries < 40*want_n:
        tries += 1
        if roots and rng.random() < 0.5:
            u0, v0 = rng.choice(roots); j = rng.randint(1, 4)
            u, v = u0 + p**j*rng.randrange(1, p*p), v0 + p**j*rng.randrange(0, p*p)
        else:
            u, v = rng.randrange(-p**3 - 50, p**3 + 50), rng.randrange(1, p**3 + 50)
        G = pr.G(u, v)
        if G == 0 or not CA.issq_int(G, p): continue
        y = pari('sqrt(%d+O(%d^%d))' % (G, p, N + CA.vp(G, p)))*rng.choice([1, -1])
        vals = [pari(V.ev(pr.g1, u, v)*pr.kappa[0]), (y - V.ev(pr.P, u, v))*pr.kappa[1], (y - V.ev(pr.Pp, u, v))*pr.kappa[2]]
        if any(x == 0 for x in vals): continue
        if any(int(x.padicprec(p)) - int(pari.valuation(x, p)) < 5 for x in vals[1:]): continue
        vals[0] = vals[0] + pari('O(%d^%d)' % (p, N + 40))
        out.append(tuple(pint(x, p) for x in vals))
    return out
rng = random.Random(20261127)
RAT = [(4, 3), (12, 5), (21, 20), (7, 1), (17, 7), (41, 1), (2, 1), (5, 2), (8, 3), (511, 260), (771, 251), (1063, 260), (6497, 3168)]
tot = bad = swapbad = 0; nloc = 0
curves = {}
for mn in RAT:
    for cv in NEW:
        pr = Pair(cv, *mn); pr.mn = mn; E = Curve(pr.e); curves[(mn, cv)] = (pr, E)
        for p in sorted(set(E.S) | {3, 5, 7, 13, 17}):
            if p > 10**7: continue
            LI = E.LI[p] if p in E.LI else V.local_image(E.e, p, random.Random(5))
            pts = local_points(pr, p, rng, 12); nloc += 1
            for c3 in pts:
                tot += 1
                c = E.sort(c3); bad += not inspan(LI, cls2(c[0], c[1], p))
                c = E.sort((c3[0], c3[2], c3[1])); swapbad += not inspan(LI, cls2(c[0], c[1], p))
say('2. local: %d ratios x 4 curves, %d (curve, prime) cases, %d Q_p-points: classes outside the local image: %d'
    % (len(RAT), nloc, tot, bad), bad == 0 and tot > 3000)
say('   the same points with e_* and e_\' exchanged: outside the local image at %d of %d (so the test can see the assignment): %s'
    % (swapbad, tot, swapbad > 0), swapbad > 0)

# ---- 3. global points ----------------------------------------------------------------------------------------
npts = nbad = 0
for (mn, cv), (pr, E) in curves.items():
    if mn[0] > 100: continue
    g = '(%d*x^2+%d*x+%d)*(%d*x^2+%d*x+%d)' % (pr.g1 + pr.g2)
    for pt in pari.hyperellratpoints(pari(g), 400):
        tq = pt[0]; u, v = int(pari.numerator(tq)), int(pari.denominator(tq)); y = int(pt[1]*v*v)
        if y*y != pr.G(u, v): nbad += 1; continue
        c3 = pr.cls_point(u, v, y)
        if c3 is None: continue
        npts += 1; r = E.killed3(c3)
        if r is not False: nbad += 1
say('3. global: rational points of C_j4 (height <= 400, ratios with m <= 100): %s found; classes outside Sel^2 or killed: %d'
    % ('more than 100' if npts > 100 else npts, nbad), nbad == 0 and npts > 100)

# ---- 4. degenerate solutions ---------------------------------------------------------------------------------
from math import isqrt
nd = ndbad = 0
for mn in RAT:
    Cc = mn[0]**2 + mn[1]**2
    pts = ([(1, 1), (-1, 1)] if isqrt(Cc)**2 == Cc else []) + ([(0, 1), (1, 0)] if isqrt(2*Cc)**2 == 2*Cc else [])
    F5 = V.forms5(*mn)
    for u, v in pts:
        tup = tuple(V.TD.cls_of((a[0]*u + b[0]*v, a[1]*u + b[1]*v)) for a, b in F5)
        for cv in NEW:
            pr, E = curves[(mn, cv)]; y = isqrt(pr.G(u, v))
            for sg in (1, -1):
                cp = pr.cls_point(u, v, sg*y); ct = pr.cls_tuple(tup, sg)
                if cp is None: continue
                nd += 1
                if cp != ct or E.killed3(ct) is not False: ndbad += 1
say('4. degenerate: %d (ratio, solution, curve, sign of y) cases: tuple formula differs from the point class, or outside Sel^2, or killed: %d'
    % (nd, ndbad), ndbad == 0 and nd >= 40)
print('# matches' if ok else '# DIFFERS')
