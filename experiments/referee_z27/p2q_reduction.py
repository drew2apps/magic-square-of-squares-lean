"""Written by an AI model (z27), not read by a person.

Review z27: the support (2,1), (2,-1), (1,1) of e = p^2 q, both sign types, rederived from (E) with sympy.
(E): eps_a sin(2t + f) + eps_b sin(2t - f) + eps_c sin(t + f) = 0, e^{it} = pi^4/p^2, e^{if} = sigma^4/q^2.
Type sin-cos (eps_a = eps_b):  2 sin 2t cos f = E sin(t + f)      (E = +-1)
Type cos-sin (eps_a = -eps_b): 2 cos 2t sin f = E sin(t + f)
Cleared of denominators both are linear homogeneous in (Y1, Y2) = (Re sigma^4, Im sigma^4); solve, compare with
the coordinator's S = s pi^8 + pi^2 pibar^6 - s pibar^8 and with T = pi^8 + pibar^8 - E pi^2 pibar^6, and compute
the gcd of the two coordinates (exactly, over all Gaussian primes pi of norm < 20000).
"""
from math import gcd, isqrt
from sympy import symbols, I, expand, re, im, simplify, Matrix

x, y, Y1, Y2 = symbols('x y Y1 Y2', real=True)
pi = x + I * y
pb = x - I * y
p = x * x + y * y
X = expand(pi ** 4)
x1, x2 = re(X), im(X)
pi8 = expand(pi ** 8)
sig4 = Y1 + I * Y2
ok = True
for E in (1, -1):
    # sin 2t = Im(pi^8)/p^4, cos f = Y1/q^2, sin(t + f) = Im(pi^4 sigma^4)/(p^2 q^2); multiply by p^4 q^2
    eq_sc = expand(2 * im(pi8) * Y1 - E * p ** 2 * im(expand(pi ** 4 * sig4)))
    eq_cs = expand(2 * re(pi8) * Y2 - E * p ** 2 * im(expand(pi ** 4 * sig4)))
    for name, eq, cand in (("sin-cos", eq_sc, expand(E * pi ** 8 + pi ** 2 * pb ** 6 - E * pb ** 8)),
                           ("cos-sin", eq_cs, expand(pi ** 8 + pb ** 8 - E * pi ** 2 * pb ** 6))):
        A = Matrix([[eq.coeff(Y1), eq.coeff(Y2)]])
        # the equation a*Y1 + b*Y2 = 0; the candidate (Re c, Im c) must satisfy it identically
        det = simplify(expand(A[0] * re(cand) + A[1] * im(cand)))
        nonzero = simplify(A[0]) != 0 or simplify(A[1]) != 0
        print("E = %+d, %s: candidate satisfies the equation identically: %s; equation not identically 0: %s"
              % (E, name, det == 0, nonzero))
        ok &= (det == 0) and nonzero
# the cos-sin direction stated in SUNIT_R2.md (d): (2(x1^2 - x2^2) -+ x1 p^2) + i x2 p^2, with the sign E
for E in (1, -1):
    eq_cs = expand(2 * re(pi8) * Y2 - E * p ** 2 * im(expand(pi ** 4 * sig4)))
    stated = (2 * (x1 ** 2 - x2 ** 2) - E * x1 * p ** 2, x2 * p ** 2)
    val = simplify(expand(eq_cs.subs({Y1: stated[0], Y2: stated[1]})))
    print("E = %+d: the direction as printed in S2(d), (2(x1^2-x2^2) - E x1 p^2) + i x2 p^2, solves cos-sin: %s"
          % (E, val == 0))


# exact gcds over Gaussian primes
def primes(n):
    s = bytearray([1]) * (n + 1)
    s[:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


cnt = 0
g_sc = set()
g_cs = {}
for P in primes(20000):
    if P % 4 != 1:
        continue
    a = next(a for a in range(1, isqrt(P) + 1) if isqrt(P - a * a) ** 2 == P - a * a)
    b = isqrt(P - a * a)
    for (m, n) in ((a, b), (b, a)):           # both Gaussian primes above P (conjugate up to a unit)
        u = (m, n)
        u2 = mul(u, u)
        u4 = mul(u2, u2)
        u8 = mul(u4, u4)
        ub = (m, -n)
        ub2 = mul(ub, ub)
        ub4 = mul(ub2, ub2)
        ub6 = mul(ub4, ub2)
        ub8 = mul(ub4, ub4)
        a26 = mul(u2, ub6)
        X1, X2 = u4
        for E in (1, -1):
            S = (E * u8[0] + a26[0] - E * ub8[0], E * u8[1] + a26[1] - E * ub8[1])
            T = (u8[0] + ub8[0] - E * a26[0], u8[1] + ub8[1] - E * a26[1])
            g_sc.add(gcd(*S))
            d = gcd(*T)
            pred = 3 if (X1 - (-E)) % 3 == 0 else 1
            g_cs[d] = g_cs.get(d, 0) + 1
            if d != pred:
                ok = False
                print("gcd prediction fails", P, m, n, E, d)
            # the closed forms of S and T in x1, x2
            if S != (P * P * X1, X2 * (4 * E * X1 - P * P)):
                ok = False
            if T != (2 * (X1 * X1 - X2 * X2) - E * P * P * X1, E * P * P * X2):
                ok = False
        cnt += 1
print("exact: %d Gaussian primes pi (norm < 20000, both of each conjugate pair), both signs:" % cnt)
print("  gcd(Re S, Im S) values: %s  (sin-cos: S primitive, so sigma^4 = +-S)" % sorted(g_sc))
print("  gcd(Re T, Im T) values with counts: %s; equals 3 exactly when x1 = -E (mod 3), as predicted"
      % sorted(g_cs.items()))
ok &= g_sc == {1}
print("# matches" if ok else "# DIFFERS")
