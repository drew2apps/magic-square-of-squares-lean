#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

The curves and ranks behind the "last pair" (627,364), (991,263).  Experiment, not counted; nothing here is "proved".

    python3 -I experiments/census/last_pair_ranks/lp_ranks.py            (from the repository root, about 1 minute)

For each ratio (m, n) and the class d = 521266:
  Q13 = q+ (m - n s)(n + m s),  Q24 = q+ (m + n s)(n - m s),  Q14 = q+ (m - n s)(n - m s),  Q23 = q+ (m + n s)(n + m s),
  q+ = S s^2 - 2(m^2 - n^2) s + S,  S = m^2 + n^2;  E(key, e) = Jac(Y^2 = e Q_key(s)), e = d or -d.
  E1 = E(13, d), E2 = E(13, -d) (LAST_PAIR.md section 2);  at (991,263) the same recipe gives E1', E2'.

What is printed (only facts that do not depend on PARI's choice of points or bases):
  (1) minimal models, conductors with factorisation, torsion, root numbers, isogeny classes           computed (PARI)
  (2) which curves of (991,263) are curves of (627,364)                                                exact comparison
  (3) upper bounds: (i) PARI ellrank (effort 1), least upper bound over the isogeny class             computed (PARI)
                    (ii) the repository's exact descent via 2-isogeny, second descent and the
                         Cassels-Tate pairing between the open cosets (scripts/census/g1_full/rank_second.py,
                         analyse_general; conic points are hints found by PARI and checked there)      computed (exact)
  (4) lower bounds: the points given by the degenerate solutions, built here in exact arithmetic over Q(i)
      (traces and anti-traces), checked on the curve, of infinite order (torsion is Z/2 and y != 0);
      independence by PARI's height pairing (floating point: a guide)                                  exact + PARI
Not done here: analytic ranks or L-values (conductors 10^28 to 10^42: out of reach), Fisher's Theta_4.
"""
import sys, pathlib
from fractions import Fraction as Fr
from math import gcd, isqrt
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts' / 'census' / 'g1_full'))
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9, silent=True)
import rank_indep as RI, rank_second as RS

D0 = 521266
OK = True
def check(c, msg):
    global OK
    if not c: OK = False; print('  CHECK FAILED:', msg)

# ------------------------------------------------------------------ Gaussian rationals as pairs of fractions
class Gz:
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): o = G(o); return Gz(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return Gz(-s.a, -s.b)
    def __sub__(s, o): return s + (-G(o))
    def __rsub__(s, o): return G(o) - s
    def __mul__(s, o): o = G(o); return Gz(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def inv(s): n = s.a * s.a + s.b * s.b; return Gz(s.a / n, -s.b / n)
    def __truediv__(s, o): return s * G(o).inv()
    def __rtruediv__(s, o): return G(o) * s.inv()
    def __eq__(s, o): o = G(o); return s.a == o.a and s.b == o.b
    def conj(s): return Gz(s.a, -s.b)
    def __repr__(s): return '(%s + %s i)' % (s.a, s.b)
def G(x): return x if isinstance(x, Gz) else Gz(x)
I = Gz(0, 1)
def qsqrt(x):
    x = Fr(x)
    if x < 0: return None
    n, d = isqrt(x.numerator), isqrt(x.denominator)
    return Fr(n, d) if n * n == x.numerator and d * d == x.denominator else None
def gsqrt(z):
    """A square root in Q(i), or None."""
    if z.b == 0:
        r = qsqrt(z.a)
        if r is not None: return Gz(r)
        r = qsqrt(-z.a)
        return Gz(0, r) if r is not None else None
    w = qsqrt(z.a * z.a + z.b * z.b)
    if w is None: return None
    for sg in (1, -1):
        x = qsqrt((z.a + sg * w) / 2)
        if x is not None and x != 0:
            r = Gz(x, z.b / (2 * x)); assert r * r == z
            return r
    return None

# ------------------------------------------------------------------ the quartics and their Weierstrass models
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def peval(p, x):
    v = 0
    for c in reversed(p): v = v * x + c
    return v
def quartic(m, n, key):
    S, D = m * m + n * n, m * m - n * n
    L = {1: ([m, -n], Fr(m, n)), 2: ([m, n], Fr(-m, n)), 3: ([n, m], Fr(-n, m)), 4: ([n, -m], Fr(n, m))}
    Q = [S, -2 * D, S]
    for k in key: Q = pmul(Q, L[k][0])
    return Q, L[key[0]][1]
def weier(Q, r):
    """Y^2 = Q(s), Q(r) = 0, s = r + A/x:  y^2 = x^3 + B x^2 + A C x + A^2 E  (LAST_PAIR.md section 2)."""
    def der(p): return [i * c for i, c in enumerate(p)][1:]
    d1 = der(Q); d2 = der(d1); d3 = der(d2); d4 = der(d3)
    assert peval(Q, r) == 0
    A, B, C, E = peval(d1, r), peval(d2, r) / 2, peval(d3, r) / 6, peval(d4, r) / 24
    return (B, A * C, A * A * E), A
def fval(co, x): return x * x * x + co[0] * x * x + co[1] * x + co[2]
def add(co, P, Q_):
    """Chord and tangent on y^2 = x^3 + a2 x^2 + a4 x + a6 over Q(i); None is O."""
    if P is None: return Q_
    if Q_ is None: return P
    (x1, y1), (x2, y2) = P, Q_
    if x1 == x2:
        if y1 == -y2: return None
        lam = (3 * x1 * x1 + 2 * co[0] * x1 + co[1]) / (2 * y1)
    else: lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - co[0] - x1 - x2
    return (x3, lam * (x1 - x3) - y1)
def neg(P): return None if P is None else (P[0], -P[1])
def sig(P): return None if P is None else (P[0].conj(), P[1].conj())

def pcurve(co): return pari.ellinit([0, pari(str(co[0])), 0, pari(str(co[1])), pari(str(co[2]))])
def minimal(E):
    ch = pari('(E)->my(v);ellminimalmodel(E,&v);v')(E)      # the change of variables [u, r, s, t]
    return pari.ellinit(pari.ellchangecurve(E, ch)), ch
def ainv(E): return [int(E[i]) for i in range(5)]

def describe(name, co):
    E = pcurve(co); Em, ch = minimal(E)
    N = pari.ellglobalred(Em)[0]; fa = pari.factor(N)
    fac = ' * '.join('%s^%s' % (fa[i, 0], fa[i, 1]) if int(fa[i, 1]) > 1 else str(fa[i, 0]) for i in range(int(pari.matsize(fa)[0])))
    tors = [int(x) for x in pari.elltors(Em)[1]]
    w = int(pari.ellrootno(Em))
    iso = pari.ellisomat(Em, 0, 1)[0]
    cls = sorted(tuple(int(x) for x in pari.elltors(pari.ellinit(F))[1]) for F in iso)
    g = 0
    for p in pari.primes(60):
        p = int(p)
        if int(N) % p and p > 3: g = gcd(g, int(pari.ellcard(Em, p)))
    hi = min(int(pari.ellrank(pari.ellinit(F), 1)[1]) for F in iso)
    print('%s: minimal model %s' % (name, ainv(Em)))
    print('    conductor %s = %s  (about 10^%d)' % (N, fac, len(str(N)) - 1))
    print('    torsion %s (gcd of #E(F_p), good p in 5..59: %d); root number %+d; isogeny class: %d curves, torsion %s'
          % (tors, g, w, len(iso), [list(c) for c in cls]))
    print('    PARI ellrank (effort 1), least upper bound over the class: %d' % hi)
    return dict(E=Em, ch=ch, N=int(N), w=w, tors=tors, hi=hi, ai=ainv(Em), g=g)

def exact_bound(name, ai):
    e, a, b = RI.shift_to_two_torsion(ai[1], ai[3], ai[4])
    lines = []
    old = RS.say; RS.say = lambda s='': lines.append(s)
    try: res = RS.analyse_general(name, a, b, [], [])
    finally: RS.say = old
    R = RI.first_descent(a, b)
    print('    exact descent: shifted model y^2 = x(x^2 + a x + b), a = %d, b = %d' % (a, b))
    print('      first descent |Sel(phi)| <= %d, |Sel(phi^)| <= %d; after the second descent: rank <= %d; rank of the'
          ' Cassels-Tate matrix between the open cosets: %d; rank <= %d' % (len(R['S']), len(R['Sp']), res['bound'], res['rho'], res['new']))
    return res['new']

def to_min(info, P):
    """A rational point (Fractions) of the model built here, on the minimal model (PARI point)."""
    return pari.ellchangepoint([pari(str(P[0])), pari(str(P[1]))], info['ch'])

def lower(name, info, pts):
    E = info['E']; good = []
    for P in pts:
        check(bool(pari.ellisoncurve(E, P)), name + ': point not on the curve')
        if info['g'] == 2 and len(info['tors']) == 1 and P[1] * 2 + E[0] * P[0] + E[2] != 0: good.append(P)   # not of order <= 2, torsion is Z/2
    if not good: print('    natural points of infinite order: none'); return 0
    M = pari.ellheightmatrix(E, good)
    hs = sorted(round(float(pari.ellheight(E, P)), 4) for P in good)
    rk = 1
    if len(good) >= 2:
        for i in range(len(good)):
            for j in range(i + 1, len(good)):
                det = float(M[i, i] * M[j, j] - M[i, j] * M[j, i])
                if abs(det) > 1e-6: rk = 2
    print('    natural points of infinite order (exact: on the curve, torsion Z/2, y != 0): %d, heights %s; independent'
          ' (PARI height pairing, floating point): %d  => rank >= %d' % (len(good), hs, rk, rk))
    return rk

def main():
    out = {}
    for (m, n) in ((627, 364), (991, 263)):
        S = m * m + n * n; sq = isqrt(S) ** 2 == S
        print('=== ratio (%d,%d), S = %d (%s), d = %d' % (m, n, S, 'a square' if sq else 'twice a square', D0))
        for key, nm in (((1, 3), '13'), ((1, 4), '14'), ((2, 3), '23')):
            Q, r = quartic(m, n, key)
            for e in (D0, -D0):
                name = 'E(%s,%s%s)[%d,%d]' % (nm, '+' if e > 0 else '-', 'd', m, n)
                co, A = weier([e * c for c in Q], r)
                info = describe(name, co)
                pts = []
                if nm == '13':
                    info['exact'] = exact_bound(name, info['ai'])
                    check(info['exact'] == info['hi'], name + ': the two upper bounds differ')
                    print('    the two upper bounds %s' % ('agree' if info['exact'] == info['hi'] else 'DIFFER'))
                    # natural points.  Square type: s = -i (t = 1).  Twice a square: s = 0 and s = infinity.
                    if sq:
                        Qd = [D0 * c for c in Q]                     # always the curve of +d over K; e = -d is its twist
                        co1, A1 = weier(Qd, r)
                        s0 = -1 * I; Y = gsqrt(G(peval([G(c) for c in Qd], s0)))
                        check(Y is not None, 'd Q(-i) is not a square in Q(i)')
                        w = 1 / (s0 - r); P = (A1 * w, A1 * Y * w * w)
                        check(P[1] * P[1] == fval(co1, P[0]), 'P not on the curve')
                        Tr = add(co1, P, sig(P)); An = add(co1, P, neg(sig(P)))
                        if e > 0:
                            check(Tr[0].b == 0 and Tr[1].b == 0, 'trace not rational')
                            pts.append(to_min(info, (Tr[0].a, Tr[1].a)))
                        else:
                            # anti-trace: x rational, y in iQ; (x, i y') on E(+d)  <->  (-x, y') on E(-d): y'^2 = -f(x) = f_tw(-x)
                            check(An[0].b == 0 and An[1].a == 0, 'anti-trace not of the form (x, i y)')
                            Pt = (-An[0].a, An[1].b); check(Pt[1] ** 2 == fval(co, Pt[0]), 'anti-trace not on the twist')
                            pts.append(to_min(info, Pt))
                        # the same from the other quartic Q24 (LAST_PAIR.md: R on E2 = Jac(d Q24), the twist of E1)
                        Q2, r2 = quartic(m, n, (2, 4)); Q2d = [D0 * c for c in Q2]; co2, A2 = weier(Q2d, r2)
                        Y2 = gsqrt(G(peval([G(c) for c in Q2d], s0))); check(Y2 is not None, 'd Q24(-i) not a square')
                        w2 = 1 / (s0 - r2); R = (A2 * w2, A2 * Y2 * w2 * w2)
                        Tr2 = add(co2, R, sig(R)); An2 = add(co2, R, neg(sig(R)))
                        E24 = pcurve(co2); E24m, ch24 = minimal(E24)
                        E24t = pcurve((-co2[0], co2[1], -co2[2])); E24tm, ch24t = minimal(E24t)
                        if e < 0:   # E(13,-d) = E(24,+d) as minimal models: the trace of R is a point of it
                            check(ainv(E24m) == info['ai'], 'E(24,d) is not E(13,-d)')
                            if Tr2 is not None: pts.append(pari.ellchangepoint([pari(str(Tr2[0].a)), pari(str(Tr2[1].a))], ch24))
                        else:       # E(13,d) = E(24,-d): the anti-trace of R
                            check(ainv(E24tm) == info['ai'], 'E(24,-d) is not E(13,d)')
                            if An2 is not None: pts.append(pari.ellchangepoint([pari(str(-An2[0].a)), pari(str(An2[1].b))], ch24t))
                    else:
                        # s = infinity: x = 0, y^2 = a6;  s = 0: x = -A/r, y^2 = f(x) = e Q(0) A^2 / r^4
                        for x in (Fr(0), -A / r):
                            y = qsqrt(fval(co, x))
                            if y is not None: pts.append(to_min(info, (x, y)))
                    info['lo'] = lower(name, info, pts)
                out[(m, n, nm, e > 0)] = info
        print()
    # ---------------------------------------------------------------- identifications between the two ratios
    print('=== identifications (equality of minimal models)')
    names = {k: 'E(%s,%sd)[%d,%d]' % (k[2], '+' if k[3] else '-', k[0], k[1]) for k in out}
    for k in out:
        if k[0] == 991:
            same = [names[j] for j in out if j[0] == 627 and out[j]['ai'] == out[k]['ai']]
            print('  %s = %s' % (names[k], ', '.join(same) if same else 'none of the six curves of (627,364)'))
    # ---------------------------------------------------------------- summary of the four ranks
    print('=== the four ranks (lower bound from points; upper bound by two methods)')
    exp = {(627, 364, '13', True): (1, 1), (627, 364, '13', False): (1, 2), (991, 263, '13', True): (1, 2), (991, 263, '13', False): (1, 2)}
    for k, (lo, hi) in exp.items():
        i = out[k]
        print('  %s: %d <= rank <= %d (PARI %d, exact descent %d); root number %+d%s'
              % (names[k], i['lo'], i['hi'], i['hi'], i['exact'], i['w'],
                 '' if (i['hi'] - i['lo']) == 0 else '; rank = %d unless Sha[2^infinity] is infinite (parity of the 2-Selmer corank)' % i['hi']))
        check((i['lo'], i['hi'], i['exact']) == (lo, hi, hi), 'unexpected bounds for ' + names[k])
        check((i['w'] == 1) == (i['hi'] % 2 == 0), 'root number and upper bound of different parity')
    print('  rank E1(Q(i)) = rank E1(Q) + rank E2(Q) >= %d at (627,364); rank E1\'(Q(i)) >= %d at (991,263)'
          % (out[(627, 364, '13', True)]['lo'] + out[(627, 364, '13', False)]['lo'],
             out[(991, 263, '13', True)]['lo'] + out[(991, 263, '13', False)]['lo']))
    print('# matches' if OK else '# DIFFERS')

main()
