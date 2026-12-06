"""Written by an AI model (z23), not read by a person.

Independent implementation (from the prose of PAIRING_CONJECTURE.md C2 and my own derivation, not from famlib.py) of
Cand(m, n) of Theorem E, the partner map, H2, and the tuple (d0, d8, dL, dU) of an actual point by Lemma S1.
Uses sympy only (no PARI, no repository code)."""
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.environ.get('Z23_REPO') or (_os.path.abspath(_os.path.join(HERE, '..', '..', '..'))
        if _os.path.isdir(_os.path.join(HERE, '..', '..', '..', 'MagicSquareOfSquares')) else _os.path.join(_os.environ.get('MSS_WORKSPACE', '<workspace>'), 'int13'))
import math
from functools import lru_cache
from sympy import factorint


@lru_cache(maxsize=None)
def fac(x):
    x = abs(int(x))
    return {} if x <= 1 else dict(factorint(x))


def sqf(x):
    x = abs(int(x))
    return math.prod(p for p, e in fac(x).items() if e % 2)


def legendre(a, q):
    a %= q
    if a == 0:
        return 0
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def h2(m, n):
    if (m * n) % 2 == 0:
        return (m * n) % 4 == 0
    return (m - n) % 8 == 0 or (m + n) % 8 == 0


def exceptional(m, n):
    C = m * m + n * n
    return math.isqrt(C) ** 2 == C or math.isqrt(2 * C) ** 2 == 2 * C


def partner(m, n):
    M, N = m + n, m - n
    if M % 2 == 0:
        M, N = M // 2, N // 2
    return M, N


def cand(m, n, mutate=None):
    """Cand(m, n): squarefree delta > 0 allowed for delta08 = sqf(mn d0 d8) by the local laws (i)-(iv).
    mutate: None, or a name of a deliberately wrong variant (for power tests)."""
    assert m > n > 0 and math.gcd(m, n) == 1 and h2(m, n)
    opp = (m * n) % 2 == 0
    f = fac(m * n)
    base = 1
    free = []
    for p, e in f.items():
        if p == 2:
            continue
        if p % 8 in (3, 5):
            if e % 2:
                base *= p
        else:
            free.append(p)
    if opp:
        v2 = f.get(2, 0)
        want_v2 = (v2 + 1) % 2          # (iii): v2(delta) = v2(mn) + 1 mod 2
        if mutate == 'v2flip':
            want_v2 ^= 1
        if want_v2:
            base *= 2
    if mutate == 'free35':               # wrong: treat +-3 primes as free too
        free += [p for p in f if p > 2 and p % 8 in (3, 5)]
        base = 2 if (opp and base % 2 == 0) else 1
    qs = [q for q in fac(m ** 4 - n ** 4) if q % 4 == 1 or (mutate == 'q3' and q > 2)]
    out = []
    for mask in range(1 << len(free)):
        d = base
        for j, p in enumerate(free):
            if mask >> j & 1:
                d *= p
        if not opp:
            ok8 = d % 8 in (1, 7)
            if mutate == 'mod8plus':
                ok8 = d % 8 == 1
            if not ok8:
                continue
        if mutate == 'noq':
            out.append(d)
            continue
        if all(legendre(d, q) == 1 for q in qs):
            out.append(d)
    return sorted(out)


def theorem_E(m, n, mutate=None):
    """True if Theorem E excludes the ratio (Cand empty on the ratio or on its partner)."""
    return not cand(m, n, mutate) or not cand(*partner(m, n), mutate)


# ---------- tuples of actual points (Lemma S1) ----------
def gforms(m, n, u, v):
    """The four Gaussian linear forms (as (re, im)) of PAIRING_CONJECTURE A1 / LAST_PAIR s11."""
    g0 = (m * v, n * u)
    g8 = (n * v, -m * u)
    gL = ((m + n) * (u - v), (m - n) * (u + v))
    gU = ((m - n) * (u - v), (m + n) * (u + v))
    return g0, g8, gL, gU


def rclass(z):
    """Squarefree d > 0 with d*z a square in Q(i), for z = x + iy with x^2 + y^2 a nonzero square (Lemma S1)."""
    x, y = z
    N = x * x + y * y
    s = math.isqrt(N)
    assert s * s == N and N > 0
    r = 2 * (x + s)
    if r == 0:
        r = 2 * (x - s)
    return sqf(r)


def tuple_of_point(m, n, u, v):
    return tuple(rclass(z) for z in gforms(m, n, u, v))


def is_square(x):
    return x >= 0 and math.isqrt(x) ** 2 == x


def four_forms(m, n, u, v):
    C = m * m + n * n
    F0 = m * m * v * v + n * n * u * u
    F8 = n * n * v * v + m * m * u * u
    L = 2 * C * (u * u + v * v) - 8 * m * n * u * v
    U = 2 * C * (u * u + v * v) + 8 * m * n * u * v
    return F0, F8, L, U


def delta08(m, n, t):
    d0, d8, dL, dU = t
    return sqf(m * n * d0 * d8)
