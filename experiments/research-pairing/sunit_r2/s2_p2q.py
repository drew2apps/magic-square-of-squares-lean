"""Written by an AI model, not read by a person.

The one support left open for e = p^2 q (and, with the primes exchanged, e = p q^2):
(2, 1), (2, -1), (1, 1), i.e.  sin(2 theta + phi) +- sin(2 theta - phi) = +- sin(theta + phi).
Run from the repository root (a few seconds):  python3 -I experiments/research-pairing/sunit_r2/s2_p2q.py

With xi = m + n i, X = xi^4 = x1 + i x2, P = (m^2 + n^2)^2 the equation determines the direction of eta^4:
  sin-cos type:  eta^4 is proportional to  P x1 + i x2 (4 x1 -+ P),
  cos-sin type:  eta^4 is proportional to  (2 (x1^2 - x2^2) -+ x1 P) + i x2 P   (up to the signs of the two parts).
A necessary condition is that the norm of that vector is a perfect square (then (c, v) = (x1/P, .) is a rational
point of the genus-one curve E21a or E21b of s2_rule_checks.py), and a solution needs more: the primitive part
of the vector must be, up to a unit, the fourth power of a Gaussian integer eta.
The script tests all coprime m > n > 0 of opposite parity with m <= 1500 (xi need not be prime) and prints how
many pass the square test and how many of those pass the fourth-power test.
"""
import sys
from math import gcd, isqrt

ok = True
BOUND = 1500
n_pairs = 0
n_square = 0
n_fourth = 0
examples = []


def is_fourth_power_direction(a, b):
    """Is the primitive part of a + b i equal to a unit times eta^4 for a Gaussian integer eta?  Brute force on eta."""
    g = gcd(a, b)
    a, b = abs(a) // g, abs(b) // g
    N = a * a + b * b
    r = isqrt(N)
    if r * r != N:
        return False
    q2 = isqrt(r)
    if q2 * q2 != r:
        return False
    q = isqrt(q2)
    if q * q != q2:      # N must be an eighth power q^8, eta of norm q^2 ... N(eta^4) = N(eta)^4, |eta^4|^2 = N
        pass
    # N(eta)^4 = N, so N(eta) = isqrt(isqrt(N))
    ne = isqrt(isqrt(N))
    if ne ** 4 != N:
        return False
    s = 0
    while s * s <= ne:
        t2 = ne - s * s
        t = isqrt(t2)
        if t * t == t2:
            re = s ** 4 - 6 * s * s * t * t + t ** 4
            im = 4 * s * t * (s * s - t * t)
            if {abs(re), abs(im)} == {a, b}:
                return True
        s += 1
    return False


for m in range(2, BOUND + 1):
    for n in range(1, m):
        if (m + n) % 2 == 0 or gcd(m, n) != 1 or m == n:
            continue
        n_pairs += 1
        x1 = m ** 4 - 6 * m * m * n * n + n ** 4
        x2 = 4 * m * n * (m * m - n * n)
        P = (m * m + n * n) ** 2
        for sgn in (1, -1):
            cands = [(P * x1, x2 * (4 * x1 - sgn * P)), (2 * (x1 * x1 - x2 * x2) - sgn * x1 * P, x2 * P)]
            for (a, b) in cands:
                N = a * a + b * b
                r = isqrt(N)
                if r * r == N:
                    n_square += 1
                    if len(examples) < 6:
                        examples.append((m, n, sgn, cands.index((a, b))))
                    if is_fourth_power_direction(a, b):
                        n_fourth += 1
                        print("FOURTH POWER DIRECTION:", m, n, sgn, a, b)
if n_fourth:
    ok = False
print("%d Gaussian integers xi = m + n i (m <= %d); 4 vectors each; norm a perfect square: %d cases; "
      "of these, direction of a fourth power: %d" % (n_pairs, BOUND, n_square, n_fourth))
print("first cases passing the square test (m, n, sign, type 0 = sin-cos / 1 = cos-sin):", examples)
print("# matches" if ok else "# DIFFERS")
