"""Written by an AI model, not read by a person.

Library for seven_goal_cones (round 13).  Seven squares with centre root p^k q^l; lines (m, n); the oriented
Gaussian integers G(m, n) = pi^(k+m) conj(pi)^(k-m) sigma^(l+n) conj(sigma)^(l-n), so that
G^2 = p^(2(k-|m|)) q^(2(l-|n|)) Pi_m Sigma_n, deviation x = Im G^2, and y = Re G^2 (y^2 + x^2 = e^4).
The four integers of statement 7G-W:  T0 = e1 y1 + e2 y2 + e3 y3,  T_a = T0 - 2 e_a y_a.
Imports hgfix (round 11) and cyc7 (round 12) without editing them.
"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_prime_power'))
sys.path.insert(0, str(HERE.parent / 'seven_cyclotomic'))
import hgfix
from hgfix import gmul, gconj, gpow, gauss_prime

def powers(g, n):
    pw = [(1, 0)]
    for _ in range(n): pw.append(gmul(pw[-1], g))
    return pw

def G(pw, sw, k, l, m, n):
    """pi^(k+m) conj(pi)^(k-m) sigma^(l+n) conj(sigma)^(l-n)  (pw, sw: lists of powers of pi, sigma)."""
    return gmul(gmul(pw[k+m], gconj(pw[k-m])), gmul(sw[l+n], gconj(sw[l-n])))

def G2(pw, sw, k, l, m, n):
    g = G(pw, sw, k, l, m, n)
    return gmul(g, g)

def four_integers(pw, sw, k, l, lines, eps, weights=(1, 1, 1)):
    """(I, T0, [T1, T2, T3], xs, ys) with integer weights on the three lines (weights (1,1,1) = the problem)."""
    g2 = [G2(pw, sw, k, l, m, n) for (m, n) in lines]
    X = [eps[a]*weights[a]*g2[a][1] for a in range(3)]
    Y = [eps[a]*weights[a]*g2[a][0] for a in range(3)]
    T0 = sum(Y)
    return sum(X), T0, [T0 - 2*Y[a] for a in range(3)], X, Y

def oriented_sum(pw, sw, k, l, lines, eps, prime, weights=(1, 1, 1)):
    """S_p (prime = 'p') or S_q (prime = 'q'): sum of e_a * weight_a * sgn_a * Re(G_a^2), sgn_a = -1 for the lines
    whose exponent at that prime is negative (the line is then replaced by its conjugate: x -> -x, y -> y)."""
    tot = 0
    for a, (m, n) in enumerate(lines):
        s = -1 if ((m if prime == 'p' else n) < 0) else 1
        tot += s*eps[a]*weights[a]*G2(pw, sw, k, l, m, n)[0]
    return tot

def depth(k, l, lines):
    """(j, h): the largest k - |m| and l - |n| over the three lines (two lines are full at each prime)."""
    return max(k - abs(m) for m, n in lines), max(l - abs(n) for m, n in lines)

PRIMES = [r for r in range(5, 400, 4) if all(r % d for d in range(2, int(r**0.5) + 1))]
