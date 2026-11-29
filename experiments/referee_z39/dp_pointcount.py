#!/usr/bin/env python3
"""Written by an AI model (z39), not read by a person.

Own check (not dplib, not a_identities.py) of FOUR_FORMS.md §2: for D_P: w1^2 = d(Q1^2 + Q2^2), w2^2 = A Q1^2 + B Q2^2,
w3^2 = B Q1^2 + A Q2^2 in P^4, A, B = N(P) +- 4 P1 P2, d = squarefree part of N(P), compare
#D_P(F_l) with l + 1 - 2 a_l(E1) - a_l(E3) - 2 a_l(E4) for
E1: Y^2 = X(X + dA)(X + dB),  E3: Y^2 = X(X + A^2)(X + B^2),  E4: Y^2 = (X + dAB)(X + dA^2)(X + dB^2),
at every odd prime l < LMAX not dividing 6 d A B (A - B)(A + B) (then the six branch points are distinct mod l).
Also over F_{l^2} for l < 60 (a second, independent coefficient of the zeta function), by brute force.
"""
import sys
from sympy import factorint, primerange


def sqfree(n):
    f = factorint(n)
    r = 1
    for p, e in f.items():
        if e % 2:
            r *= p
    return r


def chi(x, l):
    x %= l
    if x == 0:
        return 0
    return 1 if pow(x, (l - 1) // 2, l) == 1 else -1


def count_D(A, B, d, l):
    tot = 0
    for (q1, q2) in [(1, 0)] + [(x, 1) for x in range(l)]:
        g = [d * (q1 * q1 + q2 * q2), A * q1 * q1 + B * q2 * q2, B * q1 * q1 + A * q2 * q2]
        prod = 1
        for gj in g:
            prod *= 1 + chi(gj, l)
        tot += prod
    return tot


def a_l(roots, l):
    # E: Y^2 = (X - r1)(X - r2)(X - r3)
    s = 0
    for x in range(l):
        s += chi((x - roots[0]) * (x - roots[1]) * (x - roots[2]), l)
    return -s


# F_{l^2} arithmetic for l = 3 mod 4: F_l[i]; for l = 1 mod 4 use a non-residue n: F_l[sqrt n]
def fq2(l):
    n = next(k for k in range(2, l) if chi(k, l) == -1)
    elems = [(a, b) for a in range(l) for b in range(l)]
    def mul(x, y):
        return ((x[0] * y[0] + n * x[1] * y[1]) % l, (x[0] * y[1] + x[1] * y[0]) % l)
    sq = {}
    for x in elems:
        s = mul(x, x)
        sq[s] = sq.get(s, 0) + 1
    return elems, mul, sq


def count_D2(A, B, d, l):
    elems, mul, sq = fq2(l)
    def add(x, y):
        return ((x[0] + y[0]) % l, (x[1] + y[1]) % l)
    def sc(c, x):
        return ((c * x[0]) % l, (c * x[1]) % l)
    tot = 0
    for (q1, q2) in [((1, 0), (0, 0))] + [(x, (1, 0)) for x in elems]:
        a2, b2 = mul(q1, q1), mul(q2, q2)
        g = [sc(d, add(a2, b2)), add(sc(A, a2), sc(B, b2)), add(sc(B, a2), sc(A, b2))]
        prod = 1
        for gj in g:
            prod *= sq.get(gj, 0)
        tot += prod
    return tot


def count_E2(roots, l):
    elems, mul, sq = fq2(l)
    tot = 1  # point at infinity
    for x in elems:
        v = (1, 0)
        for r in roots:
            v = mul(v, ((x[0] - r) % l, x[1]))
        tot += sq.get(v, 0)
    return tot


def main():
    LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    print("Written by an AI model (z39), not read by a person.  Output of dp_pointcount.py, LMAX =", LMAX)
    for (P1, P2) in [(3, 4), (4, 3), (-1, 7), (7, 17), (13, -5), (12, 5)]:
        NP = P1 * P1 + P2 * P2
        A, B = NP + 4 * P1 * P2, NP - 4 * P1 * P2
        d = sqfree(NP)
        E1, E3, E4 = (0, -d * A, -d * B), (0, -A * A, -B * B), (-d * A * B, -d * A * A, -d * B * B)
        bad = 6 * d * A * B * (A - B) * (A + B)
        n_ok = n_tot = 0
        fails = []
        for l in primerange(5, LMAX):
            if bad % l == 0:
                continue
            n_tot += 1
            lhs = count_D(A, B, d, l)
            rhs = l + 1 - 2 * a_l(E1, l) - a_l(E3, l) - 2 * a_l(E4, l)
            if lhs == rhs:
                n_ok += 1
            else:
                fails.append((l, lhs, rhs))
        # over F_{l^2}: #D(F_{l^2}) = l^2 + 1 - sum over factors of (alpha^2 + beta^2), and for an elliptic E,
        # alpha^2 + beta^2 = l^2 + 1 - #E(F_{l^2}); so #D(F_{l^2}) = l^2 + 1 - 2 t1 - t3 - 2 t4, t = l^2 + 1 - #E(F_{l^2})
        n2_ok = n2_tot = 0
        for l in primerange(5, 60):
            if bad % l == 0:
                continue
            n2_tot += 1
            q = l * l
            t = {k: q + 1 - count_E2(E, l) for k, E in (("1", E1), ("3", E3), ("4", E4))}
            if count_D2(A, B, d, l) == q + 1 - 2 * t["1"] - t["3"] - 2 * t["4"]:
                n2_ok += 1
        print(f"P = {P1}+{P2}i: N(P) = {NP}, d = {d}, A = {A}, B = {B}: over F_l agree {n_ok}/{n_tot} (l < {LMAX}); "
              f"over F_(l^2) agree {n2_ok}/{n2_tot} (l < 60); failures {fails[:3]}")


if __name__ == "__main__":
    main()
