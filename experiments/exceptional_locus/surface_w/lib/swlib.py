# Written with Claude (an AI model), R092, release 0.9.2 (8 December 2026, UTC).
"""Shared helpers of the surface W programs (experiments/exceptional_locus/surface_w/).

The research of 7-8 December 2026 copied these small functions into many programs; release 0.9.2 keeps one copy
here, with the same arithmetic, and every released program imports them from this module. Gaussian integers are
pairs (x, y) for x + iy. Supports every row of LEDGER.md's section "The surface W" through the programs that import
it; it computes nothing by itself. A program finds this folder from its own place:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))   # one level down
Plain Python 3 (numpy only for issq_np, cypari2 only for core)."""
import math


def issq(n):
    """n is the square of an integer (exact)."""
    return n >= 0 and math.isqrt(n) ** 2 == n


def issq_np(v):
    """Vectorised square test on an int64 numpy array (a float square root corrected by +-1, as the searches did)."""
    import numpy as np
    w = np.sqrt(v.astype(np.float64)).astype(np.int64)
    return (v >= 0) & ((w * w == v) | ((w + 1) * (w + 1) == v) | ((w - 1) * (w - 1) == v))


def gmul(x, y):
    """The product of two Gaussian integers."""
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


_PARI = None


def core(n):
    """The squarefree part of |n| (PARI's core), through the one PARI instance of the process."""
    global _PARI
    if _PARI is None:
        import cypari2
        _PARI = cypari2.Pari()
    return int(_PARI.core(abs(int(n))))


def w_exact(rr, ss, p, q):
    """Exact test that (tau, sigma) = (rr + i ss, p + i q) is a non-degenerate point of W: the four corners
    4N^2 +- 2(I1 +- I2) are squares, I1, I2 != 0 and I1 != +-I2 (the test of search_W3.py and its control)."""
    x, y = rr * p - ss * q, rr * q + ss * p
    x2, y2 = rr * p + ss * q, ss * p - rr * q
    N = (rr * rr + ss * ss) * (p * p + q * q)
    I1 = 4 * x * y * (x * x - y * y); I2 = 4 * x2 * y2 * (x2 * x2 - y2 * y2)
    if I1 == 0 or I2 == 0 or I1 == I2 or I1 == -I2:
        return False
    return all(issq(v) for v in (4 * N * N + 2 * (I1 + I2), 4 * N * N - 2 * (I1 + I2),
                                 4 * N * N + 2 * (I1 - I2), 4 * N * N - 2 * (I1 - I2)))
