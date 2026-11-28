"""Written by an AI model (z18), not read by a person.  Own square classes of Q_p and Hilbert symbols (exact, no
PARI), shared by the reviewer's scripts check_B_class.py, selmer_own.py, images.py, hensel_recheck.py."""
from fractions import Fraction as Fr
# ---- my own Q_p square classes and Hilbert symbols (independent of the repository) ----
def vp(n, p):
    n = abs(n); v = 0
    while n % p == 0: n //= p; v += 1
    return v
def cls_of(x, p):
    """class of a non-zero rational x in Q_p*/Q_p*^2 as (v mod 2, u) with u = Legendre bit (p odd) or u mod 8 (p=2)."""
    x = Fr(x); v = vp(x.numerator, p) - vp(x.denominator, p)
    num = x.numerator // p ** vp(x.numerator, p); den = x.denominator // p ** vp(x.denominator, p)
    if p == 2:
        u = (num * den) % 8          # num/den = num*den/den^2, den odd
        return (v % 2, u)
    u = (num * den) % p
    return (v % 2, 0 if pow(u, (p - 1) // 2, p) == 1 else 1)
def is_sq(x, p):
    k = cls_of(x, p)
    return k == ((0, 1) if p == 2 else (0, 0))
def hilb(k1, k2, p):
    (a, u), (b, w) = k1, k2
    if p == 2:
        eps = lambda t: ((t - 1) // 2) % 2
        om = lambda t: ((t * t - 1) // 8) % 2
        s = (eps(u) * eps(w) + a * om(w) + b * om(u)) % 2
    else:
        s = (a * b * (((p - 1) // 2) % 2) + b * u + a * w) % 2
    return -1 if s else 1
def mul(k1, k2, p):
    if p == 2: return ((k1[0] + k2[0]) % 2, (k1[1] * k2[1]) % 8)
    return ((k1[0] + k2[0]) % 2, (k1[1] + k2[1]) % 2)

ROOTS = [-25921, 0, 516961]
def isog_target(j):
    """E_j' = E1/<T_j>: shift T_j to 0, y^2 = x(x^2 + a0 x + b0); E_j': Y^2 = X(X^2 - 2 a0 X + a0^2 - 4 b0)."""
    e = ROOTS[j]; o = [r for r in ROOTS if r != e]
    a0, b0 = 2 * e - o[0] - o[1], (e - o[0]) * (e - o[1])
    return -2 * a0, a0 * a0 - 4 * b0
