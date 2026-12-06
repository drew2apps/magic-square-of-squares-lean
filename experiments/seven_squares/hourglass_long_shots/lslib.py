"""Written by an AI model, not read by a person.

Exact helpers for the hourglass_long_shots scripts (no PARI, no floating point): Gaussian integers as pairs of
Python integers, formal polynomials in (pi, pibar, sigma, sigmabar) as dictionaries, the parser of the round-10
residual lists, and the normal form of a side support (the logic of `side_normal_form` in the round-10 script
seven_rules.py, rewritten here because that folder is not in this repository copy).
"""
import re
from math import gcd, isqrt


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gconj(a):
    return (a[0], -a[1])


def gpow(a, n):
    r = (1, 0)
    b = a
    while n:
        if n & 1:
            r = gmul(r, b)
        b = gmul(b, b)
        n >>= 1
    return r


def gnorm(a):
    return a[0] * a[0] + a[1] * a[1]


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
    """Primes p = 1 (mod 4), p <= bound, by a sieve."""
    if bound < 5:
        return []
    sieve = bytearray([1]) * (bound + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(bound) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, bound + 1, i)))
    return [p for p in range(5, bound + 1, 4) if sieve[p]]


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


def iroot(n, r):
    """Largest integer x with x^r <= n (n >= 0)."""
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + r - 1) // r)
    while True:
        y = ((r - 1) * x + n // x ** (r - 1)) // r
        if y >= x:
            return x
        x = y


def prime_power(n):
    """(q, e) with n = q^e, q prime, e >= 1; or None."""
    if n < 2:
        return None
    for e in range(n.bit_length(), 0, -1):
        r = iroot(n, e)
        if r ** e == n:
            # e is the largest exponent with n a perfect e-th power; r is then not a perfect power
            return (r, e) if is_prime_big(r) else None
    return None


def is_prime_big(n):
    """Deterministic Miller-Rabin for n < 3.3e24 (bases 2..37); trial division below 10^6."""
    if n < 10 ** 6:
        return is_prime(n)
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    assert n < 3317044064679887385961981, "outside the proved range of the Miller-Rabin bases"
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


# ---- the form U of a side family ----
def U_value(K, AL, e1, e3, X):
    """U = e1 X^{4K} + Xbar^{4K} + e3 X^{2(K+AL)} Xbar^{2(K-AL)} for a Gaussian integer X."""
    Xb = gconj(X)
    a = gpow(X, 4 * K)
    b = gpow(Xb, 4 * K)
    c = gmul(gpow(X, 2 * (K + AL)), gpow(Xb, 2 * (K - AL)))
    return (e1 * a[0] + b[0] + e3 * c[0], e1 * a[1] + b[1] + e3 * c[1])


def solution_test(U):
    """Is the Gaussian integer U of the form mu * unit * sigma^{4l} (mu a rational integer, sigma a Gaussian
    prime above a prime q = 1 mod 4, l >= 1)?  Necessary: the primitive part of U has norm q^{4l}.
    Returns (content, None) or (content, (q, l))."""
    c = gcd(abs(U[0]), abs(U[1]))
    N = (U[0] // c) ** 2 + (U[1] // c) ** 2
    r = iroot(N, 4)
    if r ** 4 != N or r < 2:
        return c, None
    pp = prime_power(r)
    if pp is None or pp[0] % 4 != 1:
        return c, None
    return c, pp


# ---- formal polynomials in (pi, pibar, sigma, sigmabar) ----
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
    return {(k[1], k[0], k[3], k[2]): v for k, v in p.items()}


def relation(k, l, vecs, eps):
    """T6 = sum_x eps_x (G_x^2 - conj G_x^2) as a formal polynomial."""
    out = {}
    for (al, be), e in zip(vecs, eps):
        g = {(2 * (k + al), 2 * (k - al), 2 * (l + be), 2 * (l - be)): 1}
        out = padd(out, pscale(e, g), pscale(-e, pconj(g)))
    return out


def side_normal_form(k, l, vecs, eps):
    """For a side support: (which, K, AL, e1, e3, swap, cs) such that, with (X, Y) = (pi, sigma) if which = 1
    (sigma-side, K = k) and (X, Y) = (sigma, pi) if which = 0 (pi-side, K = l), and X' = Xbar if swap else X,
        T6 = cs * (Ybar^{4L} * U(X') - Y^{4L} * conj U(X')),   U(X) = e1 X^{4K} + Xbar^{4K} + e3 X^{2(K+AL)} Xbar^{2(K-AL)},
    where L is the other exponent.  The formal identity is verified here; None if not a side support."""
    ts = []
    for (al, be), e in zip(vecs, eps):
        ts.append((e, (2 * (k + al), 2 * (k - al), 2 * (l + be), 2 * (l - be))))
        ts.append((-e, (2 * (k - al), 2 * (k + al), 2 * (l - be), 2 * (l + be))))
    for which in (0, 1):
        vi = 0 if which == 0 else 2          # index of the variable whose exponent is 0 in three terms
        oth = (2, 3) if which == 0 else (0, 1)
        L0 = [t for t in ts if t[1][vi] == 0]
        if len(L0) != 3:
            continue
        K = l if which == 0 else k
        Lo = k if which == 0 else l
        pure1 = [t for t in L0 if t[1][oth[0]] == 4 * K]
        pure2 = [t for t in L0 if t[1][oth[1]] == 4 * K]
        mixed = [t for t in L0 if t not in pure1 and t not in pure2]
        assert len(pure1) == 1 and len(pure2) == 1 and len(mixed) == 1
        a, b = mixed[0][1][oth[0]], mixed[0][1][oth[1]]
        assert a + b == 4 * K and a != b and (a - b) % 4 == 0
        swap = a < b
        if not swap:
            cf, cs = pure1[0][0], pure2[0][0]
        else:
            cf, cs = pure2[0][0], pure1[0][0]
        AL = abs(a - b) // 4
        e1, e3 = cf * cs, mixed[0][0] * cs
        # formal check of the identity
        def mono(ex_x, ex_xb, ex_y, ex_yb):
            if which == 1:
                return (ex_x, ex_xb, ex_y, ex_yb)
            return (ex_y, ex_yb, ex_x, ex_xb)

        def Uform(conj_it):
            trip = [(e1, 4 * K, 0), (1, 0, 4 * K), (e3, 2 * (K + AL), 2 * (K - AL))]
            out = {}
            for c, ex, exb in trip:
                if swap:
                    ex, exb = exb, ex
                if conj_it:
                    ex, exb = exb, ex
                out = padd(out, {mono(ex, exb, 0, 0): c})
            return out
        Y = {mono(0, 0, 4 * Lo, 0): 1}
        Yb = {mono(0, 0, 0, 4 * Lo): 1}
        rhs = pscale(cs, padd(pmul(Yb, Uform(False)), pscale(-1, pmul(Y, Uform(True)))))
        assert rhs == relation(k, l, vecs, eps), "formal identity fails"
        return which, K, AL, e1, e3, swap, cs
    return None


LINE = re.compile(r"^(\d+) (\d+) \| \((-?\d+), (-?\d+)\) \((-?\d+), (-?\d+)\) \((-?\d+), (-?\d+)\) \| ([^|]+) \| (.*)$")
PAT = re.compile(r"\((-?1), (-?1), (-?1)\):([^;]+)")


def read_residual(path):
    """List of (k, l, vecs, family, {eps: status})."""
    out = []
    for line in path.read_text().splitlines():
        m = LINE.match(line)
        if not m:
            continue
        g = m.groups()
        k, l = int(g[0]), int(g[1])
        vecs = [(int(g[2]), int(g[3])), (int(g[4]), int(g[5])), (int(g[6]), int(g[7]))]
        st = {}
        for mm in PAT.finditer(g[9]):
            st[(int(mm.group(1)), int(mm.group(2)), int(mm.group(3)))] = mm.group(4).strip()
        assert len(st) == 4
        out.append((k, l, vecs, g[8].strip(), st))
    return out
