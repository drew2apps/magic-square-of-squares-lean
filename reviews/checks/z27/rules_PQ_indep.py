"""Written by an AI model (z27), not read by a person.

Review z27: exact tests of the 2-adic statements of rule P and of the gcd claim of rule Q (SUNIT_R2.md section 2),
written from the prose, wider ranges than s2_rule_checks.py. Tests, not proofs.
"""
from math import gcd, isqrt
from fractions import Fraction


def primes(n):
    s = bytearray([1]) * (n + 1)
    s[:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gp(p):
    a = next(a for a in range(1, isqrt(p) + 1) if isqrt(p - a * a) ** 2 == p - a * a)
    return (a, isqrt(p - a * a))


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


ok = True
P = [p for p in primes(2000) if p % 4 == 1]
NMAX = 40
pows = {}
for p in P:
    pi = gp(p)
    u = mul(mul(pi, pi), mul(pi, pi))
    L = [(1, 0)]
    for _ in range(NMAX):
        L.append(mul(L[-1], u))
    pows[p] = L
n_i = n_iii = n_iv = 0
for p in P:
    L = pows[p]
    x1, x2 = L[1]
    lam = v2(x2)
    n_i += 1
    if not (x1 % 8 == 1 and lam >= 3 and (x1 - p * p) % 2 ** (2 * lam - 1) == 0 and (x1 - p * p) % 32 == 0):
        ok = False
        print("P (i)/(ii) fails", p)
    for n in range(1, NMAX + 1):
        n_iii += 1
        lead = n * x1 ** (n - 1) * x2
        if v2(L[n][1] - lead) < v2(n) + 3 * lam if L[n][1] != lead else False:
            ok = False
            print("P (iii) fails", p, n)
        n_iv += 1
        if (L[n][0] - p ** (2 * n)) % 32:
            ok = False
            print("P (iv) fails", p, n)
print("rule P: %d primes p < 2000: pi^4 = 1 (mod 8), v_2(x2) >= 3, x1 = p^2 (mod 2^(2 lambda - 1)): %s" % (n_i, ok))
print("        Im(pi^4n) = n x1^(n-1) x2 (1 + 2^(2 lambda) rho), n <= %d: %d cases; Re(pi^4n) = p^2n (mod 32): %d cases"
      % (NMAX, n_iii, n_iv))
# consequence: R = 2 Im(pi^4k) Re(sigma^4l) p^2a / (Im(pi^4a) p^2k q^2l) equals (2k/a)(1 + 32 rho')
P3 = [p for p in P if p < 300]
n_v = 0
n_unit = 0
for p in P3:
    for q in P3:
        if p == q:
            continue
        for k in range(2, 31):
            for a in range(1, k):
                for l in range(1, 7):
                    R = Fraction(2 * pows[p][k][1] * pows[q][l][0] * p ** (2 * a),
                                 pows[p][a][1] * p ** (2 * k) * q ** (2 * l))
                    t = R / Fraction(2 * k, a)
                    n_v += 1
                    if t.numerator % 2 == 0 or t.denominator % 2 == 0 or (t.numerator - t.denominator) % 32:
                        ok = False
                        print("P (v) fails", p, q, k, a, l)
                    if abs(R) == 1:
                        print("R = +-1 (a solution of the sin-cos axis case!)", p, q, k, a, l)
                        ok = False
print("        R / (2k/alpha) = 1 (mod 32) 2-adically: %d cases (p != q < 300, k <= 30, alpha < k, l <= 6): %s"
      % (n_v, ok))
# rule Q
nq = nq_even = nq_even_bad = 0
for p in P:
    L = pows[p]
    for k in range(2, 21):
        for a in range(1, k):
            g = gcd(L[k][0], L[a][1])
            if (a // gcd(k, a)) % 2 == 1:
                nq += 1
                if g != 1:
                    ok = False
                    print("Q fails", p, k, a, g)
            else:
                nq_even += 1
                nq_even_bad += g != 1
print("rule Q: gcd(Re pi^4k, Im pi^4a) = 1 whenever a/gcd(k, a) is odd: %d cases (p < 2000, a < k <= 20): %s;"
      " with a/gcd even, gcd > 1 in %d of %d cases" % (nq, ok, nq_even_bad, nq_even))
print("# matches" if ok else "# DIFFERS")
