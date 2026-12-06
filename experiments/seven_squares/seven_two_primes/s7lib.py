"""Written by an AI model, not read by a person.

Exact helpers for the seven_two_primes scripts: Gaussian integers as pairs of Python integers, polynomials in the
four formal variables (pi, pibar, sigma, sigmabar) as dictionaries exponent-tuple -> integer.  No PARI.
"""
from math import gcd, isqrt


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gconj(a):
    return (a[0], -a[1])


def gpow(a, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, a)
    return r


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gscale(c, a):
    return (c * a[0], c * a[1])


def gdivides(d, a):
    """Does the Gaussian integer d divide a?"""
    n = d[0] * d[0] + d[1] * d[1]
    t = gmul(a, gconj(d))
    return t[0] % n == 0 and t[1] % n == 0


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_1mod4(bound):
    return [p for p in range(5, bound + 1, 4) if is_prime(p)]


def gauss_prime(p):
    """The Gaussian prime m + n i above p = 1 (mod 4) with m > n > 0."""
    m = isqrt(p)
    while m > 0:
        n2 = p - m * m
        n = isqrt(n2)
        if n * n == n2 and m > n > 0:
            return (m, n)
        m -= 1
    raise ValueError(p)


def primitive_gauss(bound_m):
    """All m + n i, m > n > 0 coprime, m + n odd (norm odd, prime to the conjugate), m <= bound_m."""
    return [(m, n) for m in range(2, bound_m + 1) for n in range(1, m) if gcd(m, n) == 1 and (m + n) % 2 == 1]


def factor(n):
    n = abs(n)
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


# ---- formal polynomials in (pi, pibar, sigma, sigmabar) ----

def mono(a, b, c, d, coeff=1):
    return {(a, b, c, d): coeff}


def padd(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def pscale(c, p):
    return {k: c * v for k, v in p.items() if c * v != 0}


def pmul(p, q):
    out = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def pconj(p):
    """Formal conjugation: exchange pi <-> pibar and sigma <-> sigmabar (integer coefficients)."""
    return {(k[1], k[0], k[3], k[2]): v for k, v in p.items()}


def G2(k, l, al, be):
    """G_x^2 = pi^{2(k+al)} pibar^{2(k-al)} sigma^{2(l+be)} sigmabar^{2(l-be)}."""
    return mono(2 * (k + al), 2 * (k - al), 2 * (l + be), 2 * (l - be))


def relation(k, l, vecs, eps):
    """sum_x eps_x (G_x^2 - conj G_x^2): the relation (E) times 2 i e^2, as a formal polynomial."""
    out = {}
    for (al, be), e in zip(vecs, eps):
        g = G2(k, l, al, be)
        out = padd(out, pscale(e, g), pscale(-e, pconj(g)))
    return out


def peval(p, pi, sg):
    """Evaluate a formal polynomial at Gaussian integers pi, sigma."""
    pb, sb = gconj(pi), gconj(sg)
    tot = (0, 0)
    cache = {}

    def pw(base, name, n):
        key = (name, n)
        if key not in cache:
            cache[key] = gpow(base, n)
        return cache[key]
    for (a, b, c, d), v in p.items():
        t = gmul(gmul(pw(pi, 0, a), pw(pb, 1, b)), gmul(pw(sg, 2, c), pw(sb, 3, d)))
        tot = (tot[0] + v * t[0], tot[1] + v * t[1])
    return tot
