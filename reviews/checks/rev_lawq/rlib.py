# Written with Claude (an AI model). rev_lawq: small helpers (own code).
import math
from sympy import factorint, sqrt_mod

def gmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])

def gprime(p):
    """Gaussian prime c + d i over p = 1 mod 4, normalised: c odd, d even (for p = 1 mod 8: 4 | d)."""
    x = int(sqrt_mod(-1, p)); a, b = p, x
    # Cornacchia-style: Euclid on (p, x) until remainder < sqrt(p)
    r = math.isqrt(p)
    while b > r: a, b = b, a % b
    c = b; d = math.isqrt(p - c*c); assert c*c + d*d == p
    if c % 2 == 0: c, d = d, c
    return (c, d)

def gauss_pi(k):
    pi = (1, 0)
    for p in sorted(factorint(k)):
        pi = gmul(pi, gprime(p))
    return pi

def prim(T):
    g = math.gcd(T[0], T[1]); return (T[0]//g, T[1]//g)

def leg(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p-1)//2, p) == 1 else -1

def quart(a, p):
    """rational quartic symbol (a/p)_4 for p = 1 mod 4 and (a/p) = 1"""
    v = pow(a % p, (p-1)//4, p)
    assert v in (1, p-1), (a, p)
    return 1 if v == 1 else -1

def core(n):
    s = -1 if n < 0 else 1; n = abs(n); r = 1
    for p, e in factorint(n).items():
        if e % 2: r *= p
    return s*r

def sign_k(k):
    s = 1
    for p in factorint(k): s *= quart(2, p)
    return s

import cypari2 as _cp
pari = _cp.Pari()
def is_lsq(n, l):
    if n == 0: return False
    v = 0
    while n % l == 0: n //= l; v += 1
    if v % 2: return False
    if l == 2: return n % 8 == 1
    return pow(n % l, (l-1)//2, l) == 1

def fclass(X, CC, l, M=40):
    """class of 2(w + X), w = l-adic sqrt of CC (CC an l-adic square); returns (v mod 2, unit class) with unit class
    in {1, nonres} for odd l (as +1/-1) and in Z/8 units mod +-1 (1 or 3) for l = 2"""
    w = pari('sqrt(%d + O(%d^%d))' % (CC, l, M))
    z = 2*(w + X)
    if z == 0:
        z = 2*(-w + X)
    v = int(pari.valuation(z, l))
    u = z / pari(l)**v
    ui = int(pari.lift(u)) if l != 2 else int(pari.lift(u)) % 8
    if l == 2:
        cl = ui % 8
        cl = 1 if cl in (1, 7) else 3      # mod +-1: {1,7} ~ 1, {3,5} ~ 3
        return (v % 2, cl)
    if l % 4 == 3: return (v % 2, 1)
    return (v % 2, 1 if pow(ui % l, (l-1)//2, l) == 1 else -1)

def fclass_of_int(f, l):
    v = 0; n = f
    while n % l == 0: n //= l; v += 1
    if l == 2:
        cl = n % 8; return (v % 2, 1 if cl in (1, 7) else 3)
    if l % 4 == 3: return (v % 2, 1)
    return (v % 2, 1 if pow(n % l, (l-1)//2, l) == 1 else -1)

