"""Written by an AI model, not read by a person.

Small exact Gaussian-integer helpers shared by the sunit_r2 scripts. Gaussian integers are pairs (re, im) of
Python integers. Nothing here depends on PARI.
"""


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gconj(a):
    return (a[0], -a[1])


def gpow(a, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, a)
    return r


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def gauss_prime(p):
    """The Gaussian prime m + n i above p = 1 (mod 4) with m > n > 0."""
    m = 1
    while m * m < p:
        n2 = p - m * m
        n = int(round(n2 ** 0.5))
        if n * n == n2 and m > n > 0:
            return (m, n)
        m += 1
    raise ValueError(p)


def primes_1mod4(bound):
    return [p for p in range(5, bound + 1, 4) if is_prime(p)]


def half_plane(k, l):
    """Representatives of the non-zero vectors (alpha, beta), |alpha| <= k, |beta| <= l, modulo sign."""
    out = []
    for al in range(0, k + 1):
        for be in range(-l, l + 1):
            if al == 0 and be <= 0:
                continue
            out.append((al, be))
    return out


def x_table(xi, eta, k, l):
    """Dictionary (alpha, beta) -> Im( xi^{2(k+alpha)} xibar^{2(k-alpha)} eta^{2(l+beta)} etabar^{2(l-beta)} ).

    This integer equals N(xi)^{2k} N(eta)^{2l} * Im(z^alpha w^beta), z = (xi/xibar)^2, w = (eta/etabar)^2.
    """
    xi2, xb2 = gmul(xi, xi), gmul(gconj(xi), gconj(xi))
    et2, eb2 = gmul(eta, eta), gmul(gconj(eta), gconj(eta))
    px = [(1, 0)]
    pxb = [(1, 0)]
    for _ in range(2 * k):
        px.append(gmul(px[-1], xi2))
        pxb.append(gmul(pxb[-1], xb2))
    pe = [(1, 0)]
    peb = [(1, 0)]
    for _ in range(2 * l):
        pe.append(gmul(pe[-1], et2))
        peb.append(gmul(peb[-1], eb2))
    tab = {}
    for (al, be) in half_plane(k, l):
        g = gmul(gmul(px[k + al], pxb[k - al]), gmul(pe[l + be], peb[l - be]))
        tab[(al, be)] = g[1]
    return tab
