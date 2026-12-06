"""Written by an AI model, not read by a person.

m4lib.py -- helper for lane M4: an explicit-witness test, independent of the disc refinement of tuple_descent.py.

A tuple (d0, d8, dL, dU) (optionally d4 for the centre) is "locally soluble at p" for the ratio m:n when there is a
primitive pair (u, v) of p-adic integers such that every d_j * gamma_j(u, v) is a non-zero square in Q_p (x) Q(i).
Forms (exactly those of tuple_descent.magic): gamma0 = m v + i n u, gamma8 = n v - i m u,
gammaL = (m+n)(u-v) + i(m-n)(u+v), gammaU = (m-n)(u-v) + i(m+n)(u+v),
and, as an optional fifth form, the centre gamma4 = (1+i)(m + i n)(u + i v) of norm F4 = 2(m^2+n^2)(u^2+v^2).
A witness is an INTEGER pair (u, v), gcd 1; the square test at p is exact:
  p = 3 mod 4: z = p^e z', e even, N(z') a non-zero square modulo p   (Hensel in the unramified extension);
  p = 1 mod 4: with iota^2 = -1 modulo p^E, E > v_p(N z): both x +- iota y have even valuation and unit part a residue;
  p = 2: valuation at 1+i even and unit part congruent to a square modulo 8 (function key2 of tuple_descent.py).
Finding a witness proves solubility at p; failing to find one proves nothing.
"""
import sys, pathlib
from math import gcd
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'cover_descent'))
from tuple_descent import key2, gmul

ONE2 = key2((1, 0))

def forms_at(m, n, u, v, five=False):
    g0 = (m*v, n*u); g8 = (n*v, -m*u)
    gL = ((m + n)*(u - v), (m - n)*(u + v))
    gU = ((m - n)*(u - v), (m + n)*(u + v))
    out = [g0, g8, gL, gU]
    if five: out.append(gmul(gmul((1, 1), (m, n)), (u, v)))
    return out

def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v

_IOTA = {}
def iota_mod(p, E):
    """A square root of -1 modulo p^E (p = 1 mod 4), cached; the same root for every E (Newton lifts of one root)."""
    if (p, E) not in _IOTA:
        if (p, 1) not in _IOTA:
            g = next(x for x in range(2, p) if pow(x, (p - 1)//2, p) == p - 1)
            _IOTA[(p, 1)] = min(pow(g, (p - 1)//4, p), p - pow(g, (p - 1)//4, p))
        r = _IOTA[(p, 1)]; M = p**E
        for _ in range(E.bit_length() + 2): r = (r - (r*r + 1)*pow(2*r, -1, M)) % M
        assert (r*r + 1) % M == 0
        _IOTA[(p, E)] = r
    return _IOTA[(p, E)]

def is_square_at(z, p):
    """Is the non-zero Gaussian integer z a square in Q_p (x) Q(i)?  Exact."""
    x, y = z
    if x == 0 and y == 0: return False
    if p == 2:
        return key2(z)[1] == ONE2[1]              # (valuation parity, unit class)
    if p % 4 == 3:
        g = gcd(x, y); e = vp(g, p)
        if e % 2: return False
        x //= p**e; y //= p**e
        return pow((x*x + y*y) % p, (p - 1)//2, p) == 1
    N = x*x + y*y; E = vp(N, p) + 2; M = p**E; io = iota_mod(p, E)
    for s in (1, -1):
        w = (x + s*io*y) % M
        if w == 0: return False                      # cannot happen: v_p(w) <= v_p(N) < E
        e = vp(w, p)
        if e % 2: return False
        if pow((w // p**e) % p, (p - 1)//2, p) != 1: return False
    return True

def is_witness(m, n, tup, u, v, p):
    five = len(tup) == 5
    return all(is_square_at((d*z[0], d*z[1]), p) for d, z in zip(tup, forms_at(m, n, u, v, five)))

def find_witness(m, n, tup, p, box=40):
    """Search an integer witness (u, v) at p.  Returns (u, v) or None (None proves nothing)."""
    if p > 40:
        # points (c t, c) and (c, 0), with c = 1 or the least non-residue: primitive over Z_p (c is a p-adic unit)
        c = next(x for x in range(2, p) if pow(x, (p - 1)//2, p) == p - 1)
        for t in range(0, p):
            for cc in (1, c):
                if is_witness(m, n, tup, cc*t, cc, p): return (cc*t, cc)
        for cc in (1, c):
            if is_witness(m, n, tup, cc, 0, p): return (cc, 0)
        if p % 4 == 1:
            # points near a zero of one of the linear forms x + iota y or x - iota y: t = t* + p^2 l, where the form
            # has valuation exactly 2 and its unit part varies with l
            M = p**4; io = iota_mod(p, 4)
            # coefficients (of u, of v) of the forms, read off from their values at (1, 0) and (0, 1)
            cu = forms_at(m, n, 1, 0, len(tup) == 5); cv = forms_at(m, n, 0, 1, len(tup) == 5)
            for (au, av) in zip(cu, cv):
                for sg in (1, -1):
                    a = (au[0] + sg*io*au[1]) % M; b = (av[0] + sg*io*av[1]) % M
                    if a % p == 0 or b % p == 0: continue          # zero at 0 or infinity modulo p: left to the box
                    ts = (-b*pow(a, -1, M)) % M
                    for l in range(1, 40):
                        for cc in (1, c):
                            u, v = cc*((ts + p*p*l) % M), cc
                            if is_witness(m, n, tup, u, v, p): return (u, v)
    # a box of integer pairs (at small primes, and at bad primes where a point of the first kind may not exist)
    for u in range(-box, box + 1):
        for v in range(0, box + 1):
            if gcd(u, v) != 1: continue
            if is_witness(m, n, tup, u, v, p): return (u, v)
    return None
