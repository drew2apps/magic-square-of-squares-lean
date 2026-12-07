# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item2/cassels_own.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Item 2: an independent implementation of Cassels' pairing <(1,2b,2b), s> on E' (conic method).
AI-written (Claude), unreviewed. Uses PARI only for qfsolve (a rational point on each conic) and nothing
from the repository. Hilbert symbols, p-adic square roots and local points are computed here.

E': y^2 = (x-e1)(x-e2)(x-e3), e1=-2b m^2n^2, e2=-2b m^4, e3=-2b n^4 (the repository's E_a).
Shift x -> x + e1: y^2 = x(x-al)(x-ga), al = e2-e1 = -2b m^2 a, ga = e3-e1 = 2b n^2 a, a = m^2-n^2.
Class c = (1, d, d), d = sqf(2b) (components for x-e1, x-e2, x-e3).
Covering D_c: u^2 = x, d*um^2 = u^2 - al, d*us^2 = u^2 - ga  (homogenised with w).
Conics: Q_s (omits us): u^2 - d um^2 - al w^2 = 0;  Q_m (omits um): u^2 - d us^2 - ga w^2 = 0;
        Q_r (omits u):  d um^2 - d us^2 - (ga-al) w^2 = 0.
Pairing (Cassels 1998 as stated in Fisher-Schaefer-Stoll 2010 S3; the assignment of DES-12's T1):
  <c, s> = prod_v (l_s(P_v), s3)_v (l_m(P_v), s2)_v (l_r(P_v), s1)_v,  s = (s1, s2, s3), P_v in D_c(Q_v),
l_j = tangent form of the conic omitting u_j at a rational point of it.
"""
import sys, math, random
from fractions import Fraction as Fr
import cypari2
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from witness import local_X
pari = cypari2.Pari()

_FC = {}
def factor(x):
    """factorisation of |x| (trial division below 10^6, PARI's factor above)."""
    x = abs(int(x))
    if x in _FC: return dict(_FC[x])
    y = x; f = {}; d = 2
    while d*d <= y and d < 10**4:
        while y % d == 0: f[d] = f.get(d, 0)+1; y //= d
        d += 1 if d == 2 else 2
    if y > 1:
        if d*d > y: f[y] = f.get(y, 0)+1
        else:
            F = pari.factor(y)
            for p, e in zip(F[0], F[1]): f[int(p)] = f.get(int(p), 0) + int(e)
    _FC[x] = dict(f)
    return f
def sqf(x):
    s = -1 if x < 0 else 1
    for p, e in factor(x).items():
        if e % 2: s *= p
    return s
def vp(x, p):
    if x == 0: return 10**9
    x = Fr(x); n, d = x.numerator, x.denominator; v = 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v

# ---- Hilbert symbol (own implementation; Serre, A Course in Arithmetic, III.1.2) ----
def hilbert(a, b, p):
    a = Fr(a); b = Fr(b)
    if p == 0:   # real place
        return -1 if (a < 0 and b < 0) else 1
    # reduce to integers
    a = a.numerator * a.denominator; b = b.numerator * b.denominator
    al = vp(a, p); be = vp(b, p); u = a // p**al; v = b // p**be
    if p != 2:
        def leg(x): 
            r = pow(x % p, (p-1)//2, p); return 1 if r == 1 else -1
        s = (-1) ** (al*be*((p-1)//2) % 2)
        return s * (leg(u) ** be) * (leg(v) ** al)
    eps = lambda x: ((x - 1)//2) % 2
    om = lambda x: ((x*x - 1)//8) % 2
    e = (eps(u)*eps(v) + al*om(v) + be*om(u)) % 2
    return -1 if e else 1

def hilbert_selftest():
    import itertools
    # bilinearity and (a,-a)=1, (a,1-a)=1 on random samples
    rng = random.Random(1)
    for p in (0, 2, 3, 5, 7, 13):
        for _ in range(300):
            a = rng.choice([-1, 1]) * rng.randint(1, 10**4); b = rng.choice([-1, 1]) * rng.randint(1, 10**4)
            c = rng.choice([-1, 1]) * rng.randint(1, 10**4)
            assert hilbert(a, -a, p) == 1
            if a != 1: assert hilbert(a, 1 - a, p) == 1
            assert hilbert(a, b*c, p) == hilbert(a, b, p) * hilbert(a, c, p)
    # product formula
    for _ in range(300):
        a = rng.choice([-1, 1]) * rng.randint(1, 3000); b = rng.choice([-1, 1]) * rng.randint(1, 3000)
        ps = set(factor(a)) | set(factor(b)) | {2}
        pr = hilbert(a, b, 0)
        for p in ps: pr *= hilbert(a, b, p)
        assert pr == 1
    return True

# ---- p-adic square roots to precision N (absolute, of a p-adic unit times p^even) ----
def padic_sqrt(x, p, N):
    """x a nonzero rational that is a square in Q_p; return y (rational) with y^2 = x (mod p^(v(x)+N)) relatively."""
    x = Fr(x); v = vp(x, p); assert v % 2 == 0
    u = x / Fr(p)**v
    mod = p**(N + 3)
    un = (u.numerator * pow(u.denominator, -1, mod)) % mod
    if p == 2:
        assert un % 8 == 1
        y = 1; k = 3
        while k < N + 3:
            # y^2 = un mod 2^k ; lift to mod 2^(k+1)
            if (y*y - un) % 2**(k+1): y += 2**(k-1)
            k += 1
        y %= mod
    else:
        r = None
        for t in range(1, p):
            if (t*t - un) % p == 0: r = t; break
        if r is None: raise ValueError('not a square')
        y = r; k = 1
        while k < N + 3:
            k = min(2*k, N + 3)
            m_ = p**k
            y = (y - (y*y - un) * pow(2*y, -1, m_)) % m_
    return Fr(y) * Fr(p)**(v//2)

def sqclass(x, p):
    v = vp(x, p); x = Fr(x) / Fr(p)**v
    if p == 2: return (v % 2, (x.numerator * pow(x.denominator, -1, 8)) % 8)
    u = (x.numerator * pow(x.denominator, -1, p)) % p
    return (v % 2, 1 if pow(u, (p-1)//2, p) == 1 else -1)
def is_square_p(x, p):
    if x == 0: return True
    c = sqclass(x, p); return c[0] == 0 and c[1] == 1

# ---- curve data ----
class Setup:
    def __init__(self, m, n):
        self.m, self.n = m, n
        b = m*m + n*n; a = m*m - n*n
        self.b, self.a = b, a
        self.e = (-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4)
        self.al = self.e[1] - self.e[0]; self.ga = self.e[2] - self.e[0]
        self.d = sqf(2*b)
        d, al, ga = self.d, self.al, self.ga
        # rational points on the three conics (PARI qfsolve on diagonal ternary forms)
        def solve(c):
            M = pari.matdiagonal(c)
            s = pari.qfsolve(M)
            if str(pari.type(s)).strip('"') != 't_COL': return None
            return [Fr(int(t)) for t in s]
        self.Ps = solve([1, -d, -al])          # (u, um, w)
        self.Pm = solve([1, -d, -ga])          # (u, us, w)
        self.Pr = solve([d, -d, -(ga - al)])   # (um, us, w)
        self.ok = all(P is not None for P in (self.Ps, self.Pm, self.Pr))
    # tangent forms, evaluated at (u, um, us, w)
    def l_s(self, u, um, us, w):
        U, M, W = self.Ps; return U*u - self.d*M*um - self.al*W*w
    def l_m(self, u, um, us, w):
        U, S, W = self.Pm; return U*u - self.d*S*us - self.ga*W*w
    def l_r(self, u, um, us, w):
        M, S, W = self.Pr; return self.d*M*um - self.d*S*us - (self.ga - self.al)*W*w
    def point_from_x(self, x, p, N):
        """local point of D_c over Q_p (p prime) with abscissa x (shifted model), or None."""
        al, ga, d = self.al, self.ga, self.d
        q = [Fr(x), (Fr(x) - al) / d, (Fr(x) - ga) / d]
        if any(t == 0 for t in q): return None
        if not all(is_square_p(t, p) for t in q): return None
        u, um, us = (padic_sqrt(t, p, N) for t in q)
        return (u, um, us, Fr(1))

def local_points(S, p, rng, want=2, N=40, tries=4000):
    """random search for x in Q_p with x, (x-al)/d, (x-ga)/d all nonzero squares (no point at infinity needed)."""
    pts = []
    al, ga = S.al, S.ga
    cands = []
    # structured candidates: near 0, al, ga and generic; scales p^k
    for _ in range(tries):
        k = rng.randint(-8, 12)
        base = rng.choice([0, al, ga, 0, 0])
        x = Fr(base) + Fr(p)**k * rng.randint(1, p**6)
        if rng.random() < 0.3: x = Fr(base) + Fr(p)**k * rng.randint(1, p**6) * (rng.choice([1, -1]))
        P = S.point_from_x(x, p, N)
        if P is not None:
            pts.append(P)
            if len(pts) >= want: break
    return pts

def local_term(S, s, p, P, N):
    s1, s2, s3 = s
    vals = (S.l_s(*P), S.l_m(*P), S.l_r(*P))
    if p == 0:
        return hilbert(vals[0], s3, 0) * hilbert(vals[1], s2, 0) * hilbert(vals[2], s1, 0), True
    # precision check: each value must be known to relative precision >= 3
    for v in vals:
        if v == 0 or vp(v, p) > N - 6: return None, False
    return hilbert(vals[0], s3, p) * hilbert(vals[1], s2, p) * hilbert(vals[2], s1, p), True

def real_point(S):
    al, ga, d = S.al, S.ga, S.d
    x = Fr(abs(al) + abs(ga) + 1) * 4
    # need x, (x-al)/d, (x-ga)/d > 0: d > 0 always (2b > 0)
    import math as _m
    return (Fr(_m.isqrt(int(x*10**0))), None)

_SC = {}
_PC = {}
def _local_point(S, p, seed, attempt, N):
    """the attempt-th local point of D_c over Q_p for this seed (cached: local points do not depend on s)."""
    key = (S.m, S.n, p, seed, attempt, N)
    if key not in _PC:
        rng = random.Random(seed * 1000003 + p * 101 + attempt)
        P = None
        X = local_X(S.m, S.n, p, rng)
        if X is not None:
            x = 2*S.b*S.m*S.m*S.n*S.n*(X + 1)          # abscissa on the shifted model
            P = S.point_from_x(x, p, N)
        _PC[key] = P
    return _PC[key]
def pairing(m, n, s, seed=1, N=40, places=None):
    """s = (s1, s2) squarefree components for x-e1, x-e2; s3 = sqf(s1 s2). Returns +1/-1 or None."""
    if (m, n) not in _SC: _SC[(m, n)] = Setup(m, n)
    S = _SC[(m, n)]
    if not S.ok: return None
    s1, s2 = s; s3 = sqf(s1*s2)
    s = (s1, s2, s3)
    rng = random.Random(seed)
    # places: infinity, small primes, primes of 2mnab, of s, of conic data
    ps = set(range(2, 60)); ps = {p for p in ps if all(p % q for q in range(2, int(p**0.5)+1))}
    for x in [S.m, S.n, S.a, S.b, s1, s2] + [Fr(t).numerator * Fr(t).denominator for P in (S.Ps, S.Pm, S.Pr) for t in P if t != 0] + [S.d]:
        if x: ps |= set(factor(int(x)))
    total = 1
    # real place: choose x real large; signs: u,um,us > 0 real roots; evaluate sign via floats
    xr = 4.0 * (abs(S.al) + abs(S.ga) + 1)
    u = math.sqrt(xr); um = math.sqrt((xr - S.al)/S.d); us = math.sqrt((xr - S.ga)/S.d)
    def fl(P): return [float(t) for t in P]
    U, M, W = fl(S.Ps); ls = U*u - S.d*M*um - float(S.al)*W
    U, Sx, W = fl(S.Pm); lm = U*u - S.d*Sx*us - float(S.ga)*W
    M, Sx, W = fl(S.Pr); lr = S.d*M*um - S.d*Sx*us - float(S.ga - S.al)*W
    tr = 1
    for val, comp in ((ls, s3), (lm, s2), (lr, s1)):
        if val < 0 and comp < 0: tr = -tr
    total *= tr
    for p in sorted(ps):
        t = None
        for attempt in range(6):
            P = _local_point(S, p, seed, attempt, N)
            if P is None: continue
            t, ok = local_term(S, s, p, P, N)
            if ok: break
        if t is None: return None
        total *= t
    return total

if __name__ == '__main__':
    print('hilbert selftest', hilbert_selftest())
