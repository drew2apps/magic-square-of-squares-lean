# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# Exact integer helpers (Python 3 standard library only): primality, factorisation,
# Jacobi symbol, valuations, Hilbert symbols, local square classes.
# Independent of the repository's scripts.
from fractions import Fraction
from math import gcd
import random

_SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]


def is_prime(n):
    """Deterministic Miller-Rabin for n < 3.3e24 (bases = first 13 primes)."""
    if n < 2:
        return False
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _SMALL:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n)
        f = lambda x: (x * x + c) % n
        x = y = rng.randrange(2, n)
        d = 1
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def factor(n):
    """Prime factorisation of |n| (n != 0) as a dict {p: e}. Exact: every
    returned p passes the deterministic primality test above."""
    n = abs(n)
    assert n != 0
    out = {}
    for p in range(2, 1000):
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out[p] = out.get(p, 0) + e
        if p * p > n:
            break
    stack = [n] if n > 1 else []
    while stack:
        k = stack.pop()
        if k == 1:
            continue
        if is_prime(k):
            out[k] = out.get(k, 0) + 1
            continue
        d = _rho(k)
        stack += [d, k // d]
    # sanity: product check
    prod = 1
    for p, e in out.items():
        assert is_prime(p)
        prod *= p ** e
    return out


def primes_of(n):
    return sorted(factor(n)) if n not in (0, 1, -1) else []


def jacobi(a, n):
    """Jacobi symbol (a/n), n odd positive."""
    assert n > 0 and n % 2 == 1
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def legendre(a, p):
    """Legendre symbol for odd prime p (0 if p | a)."""
    return jacobi(a, p)


def val(x, p):
    """p-adic valuation of a nonzero integer or Fraction."""
    x = Fraction(x)
    assert x != 0
    v = 0
    a, b = x.numerator, x.denominator
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def unit_part(x, p):
    """(v, u_num, u_den) with x = p^v * u_num/u_den, p not dividing u_num, u_den."""
    x = Fraction(x)
    v = val(x, p)
    y = x / Fraction(p) ** v
    return v, y.numerator, y.denominator


def sqclass(x, p):
    """Class of nonzero rational x in Q_p^*/Q_p^*2 as a tuple of bits.
    p odd: (v mod 2, 1 if unit part is a non-residue mod p).
    p = 2: (v mod 2, s, t) with unit part = (-1)^s 5^t * (square), i.e.
           s = 1 iff u = 3 mod 4, t = 1 iff u = 3 or 5 mod 8.
    p = 0 (the real place): (1 if x < 0,)."""
    x = Fraction(x)
    assert x != 0
    if p == 0:
        return (1 if x < 0 else 0,)
    v, a, b = unit_part(x, p)
    if p == 2:
        u = (a * b) % 8          # b is odd, b*b = 1 mod 8, so a/b = a*b mod 8
        s = 1 if u % 4 == 3 else 0
        t = 1 if u in (3, 5) else 0
        return (v % 2, s, t)
    return (v % 2, 0 if legendre(a * b, p) == 1 else 1)


def is_local_square(x, p):
    """x nonzero rational; exact test x in Q_p^*2 (p prime) or x > 0 (p = 0).
    Odd p: Hensel's lemma (unit square iff square mod p). p = 2: unit square iff
    unit = 1 mod 8 (Hensel for 2-adic squares)."""
    return not any(sqclass(x, p))


def hilbert(a, b, p):
    """Hilbert symbol (a, b)_p for nonzero rationals a, b; p prime, or p = 0 for R.
    Formulas of Serre, A Course in Arithmetic, Ch. III, Thm. 1."""
    a, b = Fraction(a), Fraction(b)
    if p == 0:
        return -1 if (a < 0 and b < 0) else 1
    al, ua, da = unit_part(a, p)
    be, ub, db = unit_part(b, p)
    if p == 2:
        u = (ua * da) % 8
        w = (ub * db) % 8
        eps = lambda z: ((z - 1) // 2) % 2
        om = lambda z: ((z * z - 1) // 8) % 2
        e = (eps(u) * eps(w) + al * om(w) + be * om(u)) % 2
        return -1 if e else 1
    u = ua * da
    w = ub * db
    sign = (-1) ** ((al * be * ((p - 1) // 2)) % 2)
    r = sign * (legendre(u, p) ** (be % 2)) * (legendre(w, p) ** (al % 2))
    return r
