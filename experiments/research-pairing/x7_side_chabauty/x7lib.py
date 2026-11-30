"""Written by an AI model (X7), not read by a person.

Exact helpers: the side-family form U(X) = X^{4K} + Xbar^{4K} + e3 X^{2(K+m)} Xbar^{2(K-m)} (e1 = +1, cos-sin type,
the families with twist mu = +-3) as a binary form in (x, y), X = x + i y, with Gaussian-integer coefficients.
Gaussian integers are pairs of Python ints. No floating point.
"""
from math import comb


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gscale(a, s):
    return (a[0] * s, a[1] * s)


IPOW = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def form_X(n, conj=False):
    """Coefficients c[j] of x^{n-j} y^j in X^n (or Xbar^n)."""
    out = []
    for j in range(n + 1):
        u = IPOW[(j * (3 if conj else 1)) % 4]
        out.append(gscale(u, comb(n, j)))
    return out


def form_mul(f, g):
    out = [(0, 0)] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a == (0, 0):
            continue
        for j, b in enumerate(g):
            out[i + j] = gadd(out[i + j], gmul(a, b))
    return out


def U_form(K, m, e3, e1=1):
    """Binary form U(x, y) of degree 4K: coefficient list c[j] of x^{4K-j} y^j."""
    a = form_X(4 * K)
    b = form_X(4 * K, conj=True)
    c = form_mul(form_X(2 * (K + m)), form_X(2 * (K - m), conj=True))
    return [gadd(gadd(gscale(a[j], e1), b[j]), gscale(c[j], e3)) for j in range(4 * K + 1)]


def form_eval(f, x, y):
    n = len(f) - 1
    s = (0, 0)
    for j, c in enumerate(f):
        s = gadd(s, gscale(c, x ** (n - j) * y ** j))
    return s


def gpow(a, n):
    r = (1, 0)
    b = a
    while n:
        if n & 1:
            r = gmul(r, b)
        b = gmul(b, b)
        n >>= 1
    return r


def gconj(a):
    return (a[0], -a[1])


def U_direct(K, m, e3, X, e1=1):
    """U evaluated directly from its definition at a Gaussian integer X."""
    Xb = gconj(X)
    t1 = gscale(gpow(X, 4 * K), e1)
    t2 = gpow(Xb, 4 * K)
    t3 = gscale(gmul(gpow(X, 2 * (K + m)), gpow(Xb, 2 * (K - m))), e3)
    return gadd(gadd(t1, t2), t3)
