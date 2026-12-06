"""Written by an AI model, not read by a person.

Library for the pairing test on the FIVE-form problem (centre F4 = 2(m^2+n^2)(u^2+v^2) added).  Tier D, experiment.

Forms (Gaussian linear forms in (u, v), exactly those of scripts/census/cover_descent/tuple_descent.magic and of
reviews/checks/z16/z16_five.gamma4): g0, g8, gL, gU, g4; F_j = N(g_j); a 5-tuple (d0,d8,dL,dU,d4) are the classes
of g_j(u, v) in Q(i)*/squares (rational squarefree representatives).

PAIR CURVE C_jk: y^2 = G = F_j F_k (binary quartic).  Its three factorisations into two quadratics,
   r: {F_j, F_k},   *: {h, conj h}, h = g_j g_k = P + iQ,   ': {h', conj h'}, h' = g_j conj(g_k) = P' + iQ',
give the three points of order 2 of the Jacobian  E_jk: Y^2 = (X - e_r)(X - e_*)(X - e_'),
   e(factorisation {q1, q2}) = -(A1 C2 + A2 C1),  q_i = A_i u^2 + B_i uv + C_i v^2   (= -a(alpha1 alpha2 + alpha3 alpha4)).
Functions on C_jk with divisor twice a divisor in the class of the 2-torsion point:  F_j,  y - P,  y - P'
(y^2 - P^2 = Q^2; (y + h)^2 = 2h(y + P)).  So for two rational points R, R0 of C_jk the class of [R - R0] in
E(Q)/2E(Q) is (F_j(R)F_j(R0), (y-P)(R)(y-P)(R0), (y-P')(R)(y-P')(R0)) at (e_r, e_*, e_').
At a point with g_j g_k = D z^2 (D = d_j d_k > 0) and y > 0:  y - P = 2D (Im z)^2,  F_j = square.  Hence
   class of a tuple = (kr, 2 D k*, 2 D k'),   kr = F_j(R0), k* = (y - P)(R0), k' = (y - P')(R0),
for a rational BASE POINT R0 of C_jk (the other sign of y changes the class by that of the rational point
[R0 - iota R0]; tested).  Base points used (they exist for every ratio):
   04, 84: t = 1 (F0 = F8 = C, F4 = 4C);   L4, U4: t = 0 (FL = FU = F4 = 2C);
   08, LU: t = 0;   0L: t = m/n;  0U: t = -m/n;  8L: t = n/m;  8U: t = -n/m   (old curves, used as a cross-check).

Selmer groups and the Cassels pairing: the engine of experiments/local_laws_and_pairings/explore4 (cassels.py, sel.py),
unchanged, imported from there.  The class Curve below is the one of explore4/pipeline.py (copied, because
pipeline.py cannot be imported: it has absolute paths), with the roots sorted so that e1 < e2 < e3 (the engine's
real place assumes that).
The two tier-A filters are those of reviews/checks/z16/z16_ghost.py (in484, bad5), copied verbatim for the same
reason (that script runs on import)."""
import sys, os, random, collections
from math import isqrt, gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
os.environ['MSS_REPO'] = str(REPO)
for q in (REPO/'experiments'/'local_laws_and_pairings'/'explore4', REPO/'reviews'/'checks'/'z16',
          REPO/'experiments'/'census_extended'/'stress_test_and_degenerate_types'/'g1'):
    if str(q) not in sys.path: sys.path.insert(0, str(q))
# conductor, run 13 (review z19): explore4's cassels.py and sel.py put /tmp/t10 and /tmp/mix at the front of sys.path;
# refuse to run if such a folder exists, and drop those entries after the two imports
assert not any(os.path.exists(_p) for _p in ('/tmp/t10', '/tmp/mix', '/tmp/rn')), 'a folder named by explore4 exists'
_KEEP = list(sys.path)
import cassels as CA                     # explore4/cassels.py (must be imported before sel)
import sel as SE                         # explore4/sel.py
sys.path[:] = _KEEP
import z16_five as Z                     # the reviewer's five-form residual tuples
TD = Z.TD
from cassels import cassels, triple, primes_of
from sel import local_image, nullspace, cls2, inspan
pari = CA.pari

def sqf(x):
    x = int(x); s = 1 if x > 0 else -1; r = 1
    for q, e in Z.fact(abs(x)).items():
        if e % 2: r *= q
    return s*r

# ---- the two tier-A filters (z16_ghost.py) -------------------------------------------------------------------
CL = collections.defaultdict(set)
for l in open(REPO/'scripts'/'census'/'g1_full'/'modp_classes.txt'):
    p, r = map(int, l.split()); CL[p].add(r)
def in484(m, n):
    return sorted(p for p in CL if n % p and (m * pow(n, -1, p)) % p in CL[p])
def bad5(m, n): return sorted(q for q, e in Z.fact(m*m + n*n).items() if q % 8 == 5 and e % 2)
def tierA_pass(m, n): return not in484(m, n) and not bad5(m, n)
def degenerate(m, n):
    C = m*m + n*n; return isqrt(C)**2 == C or isqrt(2*C)**2 == 2*C

# ---- Gaussian forms -------------------------------------------------------------------------------------------
gmul = lambda a, b: (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
gadd = lambda a, b: (a[0] + b[0], a[1] + b[1])
gconj = lambda a: (a[0], -a[1])
def lin_mul(f, g): return (gmul(f[0], g[0]), gadd(gmul(f[0], g[1]), gmul(f[1], g[0])), gmul(f[1], g[1]))
def lconj(f): return (gconj(f[0]), gconj(f[1]))
def norm_form(f):
    h = lin_mul(f, lconj(f)); assert all(c[1] == 0 for c in h); return tuple(c[0] for c in h)
def ev(q, u, v): return q[0]*u*u + q[1]*u*v + q[2]*v*v
IDX = {'0': 0, '8': 1, 'L': 2, 'U': 3, '4': 4}
def forms5(m, n): return TD.magic(m, n)[0] + [Z.gamma4(m, n)]
def base_point(cv, m, n):
    return {'04': (1, 1), '84': (1, 1), 'L4': (0, 1), 'U4': (0, 1), '08': (0, 1), 'LU': (0, 1),
            '0L': (m, n), '0U': (-m, n), '8L': (n, m), '8U': (-n, m)}[cv]

class Pair:
    """the pair curve C_jk of a ratio: model of the Jacobian, the three functions, the base point constants"""
    def __init__(s, cv, m, n):
        F = forms5(m, n); s.cv = cv; s.j, s.k = IDX[cv[0]], IDX[cv[1]]
        fj, fk = F[s.j], F[s.k]
        s.g1, s.g2 = norm_form(fj), norm_form(fk)
        h = lin_mul(fj, fk); hp = lin_mul(fj, lconj(fk))
        s.P = tuple(c[0] for c in h); s.Pp = tuple(c[0] for c in hp)
        s.Q = tuple(c[1] for c in h); s.Qp = tuple(c[1] for c in hp)
        e_r = -(s.g1[0]*s.g2[2] + s.g2[0]*s.g1[2])
        e_s = -2*gmul(h[0], gconj(h[2]))[0]
        e_p = -2*gmul(hp[0], gconj(hp[2]))[0]
        s.e = (e_r, e_s, e_p)
        s.t0 = base_point(cv, m, n); u, v = s.t0
        G0 = ev(s.g1, u, v)*ev(s.g2, u, v); y0 = isqrt(G0); assert y0*y0 == G0, 'base point not on the curve'
        for sg in (1, -1):
            ks, kp = sg*y0 - ev(s.P, u, v), sg*y0 - ev(s.Pp, u, v)
            if ks and kp: break
        else: raise ValueError('base point is a zero of y - P for both signs')
        s.y0 = sg*y0; s.kappa = (ev(s.g1, u, v), ks, kp)
        assert sqf(s.kappa[0]*ks*kp) == 1, 'the three constants do not multiply to a square'
    def G(s, u, v): return ev(s.g1, u, v)*ev(s.g2, u, v)
    def cls_tuple(s, t, sign=1):
        """class at (e_r, e_*, e_') of a tuple (any length >= 5 for the new curves); sign = -1: the other sign of y"""
        D = t[s.j]*t[s.k]
        return (sqf(s.kappa[0]), sqf(2*sign*D*s.kappa[1]), sqf(2*sign*D*s.kappa[2]))
    def cls_point(s, u, v, y):
        """class of [R - R0] for a rational point R = (u : v, y) of C_jk (exact; y integer, y^2 = G(u, v))"""
        assert y*y == s.G(u, v)
        a = (ev(s.g1, u, v)*s.kappa[0], (y - ev(s.P, u, v))*s.kappa[1], (y - ev(s.Pp, u, v))*s.kappa[2])
        if 0 in a: return None
        return tuple(sqf(x) for x in a)

class Curve:
    """Sel^2 and the pairing on Y^2 = (X-e1)(X-e2)(X-e3), any order of the roots (sorted inside).
    Body: explore4/pipeline.py's class Curve."""
    def __init__(s, e, seed=7):
        s.perm = sorted(range(3), key=lambda i: e[i]); s.e = tuple(e[i] for i in s.perm); e = s.e
        assert e[0] < e[1] < e[2]
        rng = random.Random(seed)
        s.S = sorted({2} | set().union(*[primes_of(abs(e[i] - e[j])) for i in range(3) for j in range(i)]))
        s.LI = {p: local_image(e, p, rng) for p in s.S}
        g2 = [-1] + s.S; gp = [(g, 1) for g in g2] + [(1, g) for g in g2]
        def t(x): return [(s.LI[p], cls2(x[0], x[1], p)) for p in s.S] + [([], 1 if x[0] < 0 else 0)]
        s.basis = []
        for k in nullspace(gp, t):
            c1 = c2 = 1
            for i, x in enumerate(gp):
                if k >> i & 1: c1 *= x[0]; c2 *= x[1]
            s.basis.append((CA.sqf(c1), CA.sqf(c2)))
        s.cache = {}
    def sort(s, c3): return (c3[s.perm[0]], c3[s.perm[1]])
    def insel(s, c): return c[0] > 0 and all(inspan(s.LI[p], cls2(c[0], c[1], p)) for p in s.S)
    def killed(s, c):
        """c = (class at e1, class at e2) for the SORTED roots.  True / False / 'outside'"""
        c = (CA.sqf(c[0]), CA.sqf(c[1]))
        if c not in s.cache:
            if not s.insel(c): s.cache[c] = 'outside'
            else: s.cache[c] = any(cassels(s.e, triple(c), triple(b), seed=3)[0] == -1 for b in s.basis)
        return s.cache[c]
    def killed3(s, c3): return s.killed(s.sort(c3))

NEW = ('04', '84', 'L4', 'U4'); OLD = ('08', 'LU', '0L', '8U', '0U', '8L')

def old_curves(m, n):
    """explore4/pipeline.py's curves(m, n), verbatim: curve and class (at e1, e2) of a 4-tuple"""
    A, B, C = m*m - n*n, 2*m*n, m*m + n*n; Rp, Rm = C*C + A*B, C*C - A*B; k = CA.sqf(m*n*(m*m - n*n))
    EA = Curve((0, A*A, C*C)); EB = Curve((0, B*B, C*C)); EM = Curve((0, 2*Rm, 2*Rp))
    return {'08': (EA, lambda t: (1, m*n*t[0]*t[1])), 'LU': (EB, lambda t: (2*C, 2*t[2]*t[3])),
            '0L': (EM, lambda t: (2, k*t[0]*t[2])), '8U': (EM, lambda t: (2, k*t[1]*t[3])),
            '0U': (EM, lambda t: (2, 2*k*t[0]*t[3])), '8L': (EM, lambda t: (2, 2*k*t[1]*t[2]))}

def recipe_curves(m, n, which):
    """the curves by the general recipe of this file: {cv: (Pair, Curve)}; equal models share one Curve"""
    out = {}; cache = {}
    for cv in which:
        pr = Pair(cv, m, n); key = tuple(sorted(pr.e))
        if key not in cache: cache[key] = Curve(key)
        E = Curve.__new__(Curve); E.__dict__ = dict(cache[key].__dict__)      # same data, own permutation
        E.perm = sorted(range(3), key=lambda i: pr.e[i])
        out[cv] = (pr, E)
    return out
