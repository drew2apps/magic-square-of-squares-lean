"""Written by an AI model, not read by a person.

m1_lib.py: functions shared by the m1_*.py scripts of this folder (no output of its own).

Conventions (those of scripts/census/cover_descent/tuple_descent.py and reviews/checks/z16/z16_five.py):
  gamma0 = m v + i n u,  gamma8 = n v - i m u,  gammaL = (m+n)(u-v) + i (m-n)(u+v),
  gammaU = (m-n)(u-v) + i (m+n)(u+v),  gamma4 = (1+i)(m+in)(u+iv);   norms F0, F8, GL, GU, F4 = 2(m^2+n^2)(u^2+v^2).
A tuple is (d0, d8, dL, dU) or (d0, d8, dL, dU, d4), squarefree positive integers; it is locally soluble at p when some
primitive (u, v) in Z_p^2 makes every d_j gamma_j(u, v) a square in Q_p (x) Q(i).
"""
from math import gcd, isqrt


def gmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def forms5(m, n):
    """The five linear forms as pairs (coefficient of u, coefficient of v), Gaussian integers as (re, im)."""
    c = gmul((1, 1), (m, n))
    return [((0, n), (m, 0)), ((0, -m), (n, 0)),
            ((m + n, m - n), (-(m + n), m - n)), ((m - n, m + n), (-(m - n), m + n)),
            (c, gmul(c, (0, 1)))]


def ev(form, u, v): return (form[0][0]*u + form[1][0]*v, form[0][1]*u + form[1][1]*v)


def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1)//2, p) == 1 else -1)


def vp(x, p):
    if x == 0: return None
    k = 0
    while x % p == 0: x //= p; k += 1
    return k


_IOTA = {}


def sqrtm1_padic(p, prec):
    """A root of -1 modulo p^prec (p = 1 mod 4); cached."""
    if (p, prec) in _IOTA: return _IOTA[(p, prec)]
    g = 2
    while pow(g, (p - 1)//2, p) != p - 1: g += 1
    r = pow(g, (p - 1)//4, p); M = p**prec
    for _ in range(prec.bit_length() + 2): r = (r - (r*r + 1)*pow(2*r, -1, M)) % M
    assert (r*r + 1) % M == 0
    _IOTA[(p, prec)] = r
    return r


_SQ8 = None


def _squares8():
    global _SQ8
    if _SQ8 is None:
        _SQ8 = set()
        for a in range(8):
            for b in range(8):
                if (a + b) % 2 == 1:
                    s = ((a*a - b*b) % 8, (2*a*b) % 8); _SQ8.add(s); _SQ8.add(((s[0] + 4) % 8, (s[1] + 4) % 8))
    return _SQ8


def is_local_square(z, p, prec=40):
    """Is the non-zero Gaussian integer z = (x, y) a square in Q_p (x) Q(i)?  Exact (raises if prec is too small)."""
    x, y = z
    assert (x, y) != (0, 0)
    if p == 2:
        w = 0
        while (x + y) % 2 == 0: x, y = (x + y)//2, (y - x)//2; w += 1        # divide by 1 + i
        if w % 2: return False
        return (x % 8, y % 8) in _squares8()        # a unit is a square iff it is a square modulo (1+i)^5; 8 = (1+i)^6 up to a unit
    if p % 4 == 3:
        v = min(k for k in (vp(x, p), vp(y, p)) if k is not None)
        if v % 2: return False
        a, b = x//p**v, y//p**v
        return leg(a*a + b*b, p) == 1
    io = sqrtm1_padic(p, prec); M = p**prec
    for s in (1, -1):
        w = (x + s*io*y) % M; v = vp(w, p)
        if v is None or v > prec - 3: raise OverflowError('precision')
        if v % 2 or leg(w//p**v, p) != 1: return False
    return True


def cls_of(z):
    """The squarefree positive integer d with d z a square in Q(i), for a Gaussian integer z of square norm (trial division)."""
    x, y = z; g = gcd(x, y); x, y = x//g, y//g
    w = 0
    while (x + y) % 2 == 0: x, y = (x + y)//2, (y - x)//2; w += 1
    assert w % 2 == 0
    for unit, val in (((1, 0), 1), ((-1, 0), 1), ((0, 1), 2), ((0, -1), 2)):
        zz = gmul((x, y), (unit[0], -unit[1])); r = complex(zz[0], zz[1])**0.5; rr = (round(r.real), round(r.imag))
        if gmul(rr, rr) == zz:
            return sqf(g*val)        # (1+i)^w = (2i)^(w/2) and 2i = (1+i)^2: a square; the class of i is the class of 2
    raise ValueError('not a unit times a square')


def sqf(x):
    x = abs(x); d = 1; q = 2
    while q*q <= x:
        e = 0
        while x % q == 0: x //= q; e += 1
        if e % 2: d *= q
        q += 1
    return d*x


def Q1(m, n): return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n): return m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4


def primes_upto(N):
    s = bytearray([1])*(N + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(N) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [p for p in range(N + 1) if s[p]]


def degenerate(m, n):
    S = m*m + n*n
    return isqrt(S)**2 == S or isqrt(2*S)**2 == 2*S


def base_tuples(m0, n0):
    """The degenerate points of a degenerate ratio and their five-class tuples: list of ((u0, v0), (d0, d8, dL, dU, d4))."""
    S = m0*m0 + n0*n0; pts = []
    if isqrt(S)**2 == S: pts += [(1, 1), (-1, 1)]
    if isqrt(2*S)**2 == 2*S: pts += [(0, 1), (1, 0)]
    F = forms5(m0, n0)
    return [(pt, tuple(cls_of(ev(f, *pt)) for f in F)) for pt in pts]
