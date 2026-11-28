"""Written by an AI model, not read by a person.

Numerical checks of the algebra used by the closing rules of SUNIT_R2.md (tests, not proofs).
Run from the repository root (a few seconds):  python3 -I experiments/research-pairing/sunit_r2/s2_rule_checks.py

1. Rule L: the four product formulas for sin s +- sin t +- sin(s + t), at 2000 random real points (fixed seed).
2. Rule Q: gcd( Re(pi^{4A}), Im(pi^{4a}) ) = 1 whenever a/gcd(A, a) is odd (all p < 200, 1 <= a < A <= 8);
   and the same gcd is > 1 in at least one case with a/gcd(A, a) even (so the hypothesis is needed).
3. Rule P: 2-adic statement  v_2(Im pi^{4n}) = v_2(n) + v_2(Im pi^4)  and
   n' Im(pi^{4n}) p^{2n'} = n Im(pi^{4n'}) p^{2n}  modulo 2^{5 + v}, v = v_2(n n' Im pi^4)   (all p < 200, n, n' <= 8);
   Re(pi^{4n}) = p^{2n} (mod 32).
4. Rule E and the curves of the case e = p^2 q (PARI through cypari2): ranks, torsion orders, and a search for
   rational points c = r/s with |r|, s <= 2000.
"""
import sys
import math
import random
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from s2lib import gpow, gauss_prime, primes_1mod4  # noqa: E402

ok = True


def v2(n):
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


# 1
rnd = random.Random(20261127)
worst = 0.0
for _ in range(2000):
    s, t = rnd.uniform(-7, 7), rnd.uniform(-7, 7)
    S, C = math.sin, math.cos
    d = [S(s) + S(t) + S(s + t) - 4 * C(s / 2) * C(t / 2) * S((s + t) / 2),
         S(s) + S(t) - S(s + t) - 4 * S(s / 2) * S(t / 2) * S((s + t) / 2),
         S(s) - S(t) + S(s + t) - 4 * S(s / 2) * C(t / 2) * C((s + t) / 2),
         -S(s) + S(t) + S(s + t) - 4 * C(s / 2) * S(t / 2) * C((s + t) / 2)]
    worst = max(worst, max(abs(x) for x in d))
if worst > 1e-12:
    ok = False
print("1. product formulas: 2000 random points, largest defect %.1e" % worst)

# 2 and 3
ps = primes_1mod4(200)
n_q = 0
n_q_even_bad = 0
n_p = 0
for p in ps:
    pi = gauss_prime(p)
    pw = [gpow(pi, 4 * n) for n in range(0, 9)]
    lam = v2(pw[1][1])
    for A in range(1, 9):
        if v2(pw[A][1]) != v2(A) + lam or (pw[A][0] - p ** (2 * A)) % 32 != 0:
            ok = False
            print("rule P valuation FAILS", p, A)
        for a in range(1, A):
            g = gcd(pw[A][0], pw[a][1])
            if (a // gcd(A, a)) % 2 == 1:
                n_q += 1
                if g != 1:
                    ok = False
                    print("rule Q FAILS", p, A, a)
            elif g != 1:
                n_q_even_bad += 1
        for a in range(1, 9):
            n_p += 1
            v = v2(A * a * pw[1][1])
            if (a * pw[A][1] * p ** (2 * a) - A * pw[a][1] * p ** (2 * A)) % 2 ** (5 + v) != 0:
                ok = False
                print("rule P congruence FAILS", p, A, a)
print("2. rule Q: %d cases (p, A, a) with a/gcd(A,a) odd, gcd = 1 in all: %s; cases with a/gcd(A,a) even and gcd > 1: %d"
      % (n_q, ok, n_q_even_bad))
if n_q_even_bad == 0:
    ok = False
print("3. rule P: %d primes, %d pairs (p, n, n') checked: %s" % (len(ps), n_p, ok))

# 4
import cypari2  # noqa: E402
pari = cypari2.Pari()


def jac(a, b, c, d, e):
    I = 12 * a * e - 3 * b * d + c * c
    J = 72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * e * b * b - 2 * c ** 3
    return pari.ellminimalmodel(pari.ellinit([0, 0, 0, -27 * I, -27 * J]))


def points(co, bound):
    a, b, c, d, e = co
    found = set()
    for s in range(1, bound + 1):
        for r in range(-bound, bound + 1):
            if gcd(r, s) != 1:
                continue
            val = a * r ** 4 + b * r ** 3 * s + c * r * r * s * s + d * r * s ** 3 + e * s ** 4
            if val >= 0 and math.isqrt(val) ** 2 == val:
                found.add((r, s))
    return sorted(found)


curves = [("E   v^2 = 16c^4 - 23c^2 + 8            (k=3, c=(2,0), cos-sin type)", (16, 0, -23, 0, 8), 0, 2000),
          ("E21a v^2 = -16c^4 + 8c^3 + 16c^2 - 8c + 1 (e = p^2 q, sin-cos type)", (-16, 8, 16, -8, 1), 2, 300),
          ("E21b v^2 = 16c^4 - 8c^3 - 16c^2 + 4c + 5  (e = p^2 q, cos-sin type)", (16, -8, -16, 4, 5), 2, 300)]
for name, co, expect, bound in curves:
    E = jac(*co)
    rk = pari.ellrank(E)
    lo, hi = int(rk[0]), int(rk[1])
    tors = int(pari.elltors(E)[0])
    cond = int(pari.ellglobalred(E)[0])
    pts = points(co, bound)
    print("4. %s: conductor %d, torsion order %d, rank between %d and %d; rational c = r/s with |r|, s <= %d: %s"
          % (name, cond, tors, lo, hi, bound, pts if len(pts) <= 12 else "%d points, first %s" % (len(pts), pts[:8])))
    if (lo, hi) != (expect, expect):
        ok = False
    if expect == 0 and (tors != 6 or pts != [(-1, 1), (1, 1)]):
        ok = False
print("# matches" if ok else "# DIFFERS")
