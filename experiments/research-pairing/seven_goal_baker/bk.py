# Written by an AI model, not read by a person.
"""Library for the folder seven_goal_baker (round 13, theorem names 7G-B...).

Exact Gaussian-integer helpers on top of ../hourglass_fixed_prime_power/hgfix.py (used as a library):
  * valuation of a Gaussian integer at a Gaussian prime,
  * the "sigma-heavy half-sum" S_q and the "pi-heavy half-sum" S_p of a configuration (7G-B1 in BAKER.md),
  * the order D and the level nu of w = sigma/conj(sigma) modulo pi (7G-B2 in BAKER.md).
A Gaussian integer is a pair (re, im) of Python integers.  Nothing here uses floating point.
"""
import sys
from pathlib import Path
_here = Path(__file__).resolve().parent
sys.path.insert(0, str(_here.parent / "hourglass_fixed_prime_power"))
import hgfix
from hgfix import gmul, gconj, gadd, gscale, gnorm, gauss_prime

def gpowers(g, n):
    out = [(1, 0)]
    for _ in range(n):
        out.append(gmul(out[-1], g))
    return out

def gdivides(pr, x):
    """Is the Gaussian prime pr (odd norm) a divisor of x?  Returns (True, x/pr) or (False, None)."""
    n = gnorm(pr)
    y = gmul(x, gconj(pr))
    if y[0] % n == 0 and y[1] % n == 0:
        return True, (y[0] // n, y[1] // n)
    return False, None

def gval(x, pr, cap=10**6):
    """Valuation of x != 0 at the Gaussian prime pr."""
    assert x != (0, 0)
    v = 0
    while v < cap:
        ok, y = gdivides(pr, x)
        if not ok:
            return v
        x = y; v += 1
    return v

def vint(n, p):
    assert n != 0
    v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

def W(p, k, pw, m):
    """p^(2(k-|m|)) * pi^(4m)  (conj(pi)^(4|m|) for m < 0): norm p^(4k).  pw = powers of pi."""
    return gscale(p**(2*(k-abs(m))), hgfix.Pi(pw, m))

def oriented_q(lines, eps):
    """Orient every line so that n >= 0 ((m, n) and (-m, -n) are the same line, deviations opposite);
    a line with n = 0 is oriented with m >= 0."""
    out = []
    for (m, n), e in zip(lines, eps):
        if n < 0 or (n == 0 and m < 0):
            out.append(((-m, -n), -e))
        else:
            out.append(((m, n), e))
    return out

def oriented_p(lines, eps):
    out = []
    for (m, n), e in zip(lines, eps):
        if m < 0 or (m == 0 and n < 0):
            out.append(((-m, -n), -e))
        else:
            out.append(((m, n), e))
    return out

def half_sum(p, k, pw, q, l, sw, lines, eps, wts, side):
    """side = 'q': S_q = sum_i wt_i e_i W(m_i) V(n_i) over the lines oriented with n_i >= 0;
    side = 'p': S_p, lines oriented with m_i >= 0.  The (weighted) relation is Im S = 0 (BAKER.md, 7G-B1).
    Returns (S as a Gaussian integer, list of the three terms)."""
    ori = oriented_q(lines, eps) if side == 'q' else oriented_p(lines, eps)
    terms = []
    for ((m, n), e), wt in zip(ori, wts):
        t = gmul(W(p, k, pw, m), W(q, l, sw, n))
        terms.append(gscale(wt*e, t))
    S = (sum(t[0] for t in terms), sum(t[1] for t in terms))
    return S, terms

def order_level(pi, p, sg, cap=None):
    """w = sg/conj(sg) is a unit at pi.  D = least D >= 1 with pi | sg^D - conj(sg)^D (the order of w modulo pi),
    nu = v_pi(sg^D - conj(sg)^D) = v_pi(w^D - 1).  Returns (D, nu, |Im sg^D|)."""
    x = sg; D = 1
    while True:
        d = (0, 2*x[1])            # sg^D - conj(sg^D) = 2i Im(sg^D)
        ok, _ = gdivides(pi, d)
        if ok:
            return D, gval(d, pi), abs(x[1])
        x = gmul(x, sg); D += 1
        assert D <= p
