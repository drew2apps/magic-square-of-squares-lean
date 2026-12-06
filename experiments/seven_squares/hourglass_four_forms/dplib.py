"""Written by an AI model, not read by a person.

Library for the folder hourglass_four_forms (sub-agent `dp`, 28 Nov 2026).  The curve D_P of the brief:
    xi = t^2,  d(xi+1) = square,  A xi + B = square,  B xi + A = square,     t = Q1/Q2,
    A = N(P) + 2 Im(P^2),  B = N(P) - 2 Im(P^2),  d = squarefree part of N(P).
Elliptic quotients in the form y^2 = (x-e1)(x-e2)(x-e3) with integer roots (see FOUR_FORMS.md section 2):
    E1 = E2 :  roots (0, -dA, -dB)          X = dA*xi  (map 1)   or   X = dB*xi  (map 2)
    E3      :  roots (0, -A^2, -B^2)        X = AB*xi
    E4 = E5 :  roots (-dAB, -dA^2, -dB^2)   X = dAB*xi (map 4)   or   X = dAB/xi (map 5)
The class Curve (2-Selmer group with certified local images, Cassels-Tate pairing) is copied from
experiments/local_laws_and_pairings/explore4/pipeline.py; it imports cassels.py and sel.py of explore3 unchanged.
"""
import sys, pathlib, random
from fractions import Fraction as Fr
from math import gcd, isqrt
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'local_laws_and_pairings' / 'explore3'))
from cassels import cassels, triple, sqf, primes_of, pari, tors_image   # noqa: E402
from sel import local_image, nullspace, cls2, inspan, rank_reduce        # noqa: E402


# ---------------------------------------------------------------- Gaussian integers as pairs
def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def gconj(x): return (x[0], -x[1])
def gnorm(x): return x[0]*x[0]+x[1]*x[1]
def gpow(x, n):
    r = (1, 0)
    for _ in range(n): r = gmul(r, x)
    return r
def gprime(p):
    """a + bi with a > b > 0, a^2 + b^2 = p"""
    for b in range(1, isqrt(p)+1):
        a = isqrt(p-b*b)
        if a*a+b*b == p and a > b: return (a, b)
    raise ValueError(p)
def primes_1mod4(lim):
    return [p for p in range(5, lim+1, 4) if all(p % q for q in range(2, isqrt(p)+1))]
def issq(n): return n >= 0 and isqrt(n)**2 == n
def issq_q(x):
    x = Fr(x); return issq(x.numerator) and issq(x.denominator)


# ---------------------------------------------------------------- the data of D_P
def ABd(P):
    P1, P2 = P; N = P1*P1+P2*P2
    return N+4*P1*P2, N-4*P1*P2, sqf(N)

def curves(P):
    """name -> (roots, {root: prescribed class}, x-map from xi).  Classes are squarefree integers."""
    A, B, d = ABd(P)
    return {
        'E1': ((0, -d*A, -d*B), {0: sqf(d*A), -d*A: sqf(A), -d*B: d}, lambda xi: d*A*xi),
        'E2': ((0, -d*A, -d*B), {0: sqf(d*B), -d*B: sqf(B), -d*A: d}, lambda xi: d*B*xi),
        'E3': ((0, -A*A, -B*B), {0: sqf(A*B), -B*B: sqf(B), -A*A: sqf(A)}, lambda xi: A*B*xi),
        'E4': ((-d*A*B, -d*A*A, -d*B*B), {-d*A*B: sqf(A*B), -d*B*B: sqf(d*B), -d*A*A: sqf(d*A)}, lambda xi: d*A*B*xi),
        'E5': ((-d*A*B, -d*A*A, -d*B*B), {-d*A*B: sqf(A*B), -d*B*B: sqf(d*B), -d*A*A: sqf(d*A)}, lambda xi: d*A*B/Fr(xi)),
    }

def sorted_class(roots, cl):
    e = tuple(sorted(roots)); return e, (cl[e[0]], cl[e[1]])

def trivial_xi(P):
    """xi-values of the degenerate hourglasses on D_P: a = 0 or b = 0 (always), c = 0 (iff 2d is a square, d = 2)."""
    P1, P2 = P; A, B, d = ABd(P)
    out = [Fr(P1*P1, P2*P2), Fr(P2*P2, P1*P1)]
    if d == 2: out.append(Fr(1))
    return out

def on_DP(P, xi):
    A, B, d = ABd(P); xi = Fr(xi)
    return issq_q(xi) and issq_q(d*(xi+1)) and issq_q(A*xi+B) and issq_q(B*xi+A)


# ---------------------------------------------------------------- Selmer / Cassels-Tate engine (explore4/pipeline.py)
class Curve:
    """y^2 = (x-e1)(x-e2)(x-e3), e1 < e2 < e3 integers.  Classes: pairs (class of x-e1, class of x-e2)."""
    def __init__(s, e, seed=7):
        assert e[0] < e[1] < e[2]
        s.e = e; rng = random.Random(seed)
        s.S = sorted({2} | set().union(*[primes_of(abs(e[i]-e[j])) for i in range(3) for j in range(i)]))
        s.LI = {p: local_image(e, p, rng) for p in s.S}
        g2 = [-1]+s.S; gp = [(g, 1) for g in g2]+[(1, g) for g in g2]
        def t(x): return [(s.LI[p], cls2(x[0], x[1], p)) for p in s.S]+[([], 1 if x[0] < 0 else 0)]
        s.basis = []
        for k in nullspace(gp, t):
            c1 = c2 = 1
            for i, x in enumerate(gp):
                if k >> i & 1: c1 *= x[0]; c2 *= x[1]
            s.basis.append((sqf(c1), sqf(c2)))
        s.cache = {}
    def insel(s, c): return c[0] > 0 and all(inspan(s.LI[p], cls2(c[0], c[1], p)) for p in s.S)
    def pair(s, a, b): return cassels(s.e, triple(a), triple(b), seed=3)[0]
    def killed(s, c):
        c = (sqf(c[0]), sqf(c[1]))
        if c not in s.cache:
            if not s.insel(c): s.cache[c] = 'outside'
            else: s.cache[c] = any(s.pair(c, b) == -1 for b in s.basis)
        return s.cache[c]
    def tors_classes(s):
        return [tuple(tors_image(s.e, i)[:2]) for i in range(3)]
    def ct_rank(s):
        """rank over F_2 of the Cassels-Tate pairing matrix on the Selmer basis (None if a value failed)"""
        n = len(s.basis); rows = []
        for i in range(n):
            r = 0
            for j in range(n):
                v = s.pair(s.basis[i], s.basis[j])
                if v is None: return None
                r = (r << 1) | (1 if v == -1 else 0)
            rows.append(r)
        return len(rank_reduce(rows))


# ---------------------------------------------------------------- PARI helpers ("computed (PARI)")
def ell(e):
    """PARI curve y^2 = (x-e1)(x-e2)(x-e3)"""
    e1, e2, e3 = e
    return pari.ellinit([0, -(e1+e2+e3), 0, e1*e2+e1*e3+e2*e3, -e1*e2*e3])
def gen(x):
    x = Fr(x); return pari('%d/%d' % (x.numerator, x.denominator))
def point(E, x):
    y = pari.ellordinate(E, gen(x))
    return None if len(y) == 0 else [gen(x), y[0]]
def reg_rank(E, pts, eps=1e-6):
    """numerical rank of the height pairing matrix of the points (PARI ellheightmatrix), by pivoted elimination"""
    pts = [p for p in pts if p is not None]
    if not pts: return 0
    n = len(pts); M = pari.ellheightmatrix(E, pts)
    M = [[float(M[i][j]) for j in range(n)] for i in range(n)]
    r = 0; used = [False]*n
    for _ in range(n):
        best = max(((abs(M[i][i]), i) for i in range(n) if not used[i]), default=(0, -1))
        if best[0] < eps: break
        i = best[1]; used[i] = True; r += 1
        for a in range(n):
            if used[a]: continue
            f = M[a][i]/M[i][i]
            for b in range(n): M[a][b] -= f*M[i][b]
    return r
