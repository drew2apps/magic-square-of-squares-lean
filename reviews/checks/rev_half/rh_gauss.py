# Written with Claude (an AI model) for this project: program of the separate AI review REV_HALF, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# Written with Claude (an AI model)
# REV_HALF helpers: Gaussian integers as (re, im) python ints
from math import isqrt
def primes_1mod4(lo, hi):
    out = []
    sieve = bytearray([1]) * (hi + 1)
    for n in range(2, hi + 1):
        if sieve[n]:
            for k in range(n * n, hi + 1, n):
                sieve[k] = 0
            if n % 4 == 1 and n >= lo:
                out.append(n)
    return out
def two_squares(p):
    for x in range(1, isqrt(p) + 1):
        y2 = p - x * x
        y = isqrt(y2)
        if y * y == y2:
            return (x, y)
    raise ValueError(p)
def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gconj(a): return (a[0], -a[1])
def gpow(a, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, a)
    return r
def gnorm(a): return a[0] * a[0] + a[1] * a[1]
def gdivisible(g, pi, l):
    """pi^l | g in Z[i], pi a Gaussian prime of norm p: g * conj(pi)^l divisible by p^l"""
    p = gnorm(pi)
    h = gmul(g, gpow(gconj(pi), l))
    q = p ** l
    return h[0] % q == 0 and h[1] % q == 0
def alpha(K, x, pis):
    """alpha_x = prod pi_j^(1+k) conj(pi_j)^(1-k), k = K[j][x];  n_x = Im(alpha_x^2) = M^2 Im(Z_x)"""
    a = (1, 0)
    for j in range(3):
        k = K[j][x]
        a = gmul(a, gmul(gpow(pis[j], 1 + k), gpow(gconj(pis[j]), 1 - k)))
    return a
def nvals(K, pis):
    return [gmul(a, a)[1] for a in (alpha(K, x, pis) for x in range(4))]
def Bof(m, pis):
    """B = prod beta_i^|m_i|, beta_i = pi_i (m_i > 0) or conj pi_i (m_i < 0); prod u_i^m_i = B^2/conj(B)^2"""
    B = (1, 0)
    for i in range(3):
        if m[i]:
            B = gmul(B, gpow(pis[i] if m[i] > 0 else gconj(pis[i]), abs(m[i])))
    return B
def Gof(m, kappa, pis):
    """Gaussian integer G with:  prod u^m = kappa (mod pi_j^l)  <=>  pi_j^l | G.   kappa = a/b:  G = b B^2 - a conj(B)^2"""
    from fractions import Fraction as Fr
    k = Fr(kappa)
    B = Bof(m, pis)
    B2 = gmul(B, B); C2 = gconj(B2)
    return (k.denominator * B2[0] - k.numerator * C2[0], k.denominator * B2[1] - k.numerator * C2[1]), B
def root_i(pi, l):
    """r mod p^l with r^2 = -1 and pi = x + r y = 0 mod p  (the map Z[i] -> Z[i]/pi^l = Z/p^l)"""
    x, y = pi
    p = x * x + y * y
    r = (-x * pow(y, -1, p)) % p
    mod = p
    for _ in range(l - 1):
        mod *= p
        r = (r - (r * r + 1) * pow(2 * r, -1, mod)) % mod      # Newton
    assert (r * r + 1) % (p ** l) == 0 and (x + r * y) % p == 0
    return r
def u_res(pi_i, r, mod):
    """residue of u_i = (pi_i/conj pi_i)^2 under i -> r"""
    x, y = pi_i
    a = (x + r * y) % mod; b = (x - r * y) % mod
    q = a * pow(b, -1, mod) % mod
    return q * q % mod
