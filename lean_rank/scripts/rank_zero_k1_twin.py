#!/usr/bin/env python3
"""Python twins of the run-16 rank-0 certificates (K1), in Lean's evaluation order.

Written by an AI model (k1, run 16); not read by a person.  Untrusted: Lean re-checks everything
(`decide +kernel`); this script only predicts that the checks pass and how much they cost.

    python3 rank_zero_k1_twin.py

1. `LeanRank.RankZero223.c223` (`Cert2`, `RankZeroTwist.lean`): every class of
   `C0 : y^2 = x(x + 37241*13^4)(x + 37241*15^4)` outside the four good ones is excluded, by the real place,
   a table of squares (`excludedAt`), the Euler twist test `twEPass` at 167, 223, or the valuation test `v1`
   at 13; controls: removing a good class or a needed test makes some class survive.
2. `LeanRank.RankZero719.cE`, `cF` (`ICert`, `RankZeroIsog.lean`): the 2-isogeny descent on
   `y^2 = x(x^2 - 179676x + 408405464644)` and its isogenous curve; controls as above.
3. `LeanRank.RankZero991.c991` (`Cert3`, `RankZeroTwist2.lean`): `y^2 = x(x - 42978642333)(x + 43697445792)`,
   2^17 classes; tests twE at 3, 11, 19, m1E at 991, x2 at 263, m0E at 7, 13, m2E at 29, tables mod 16, 32.
"""
import sys


def prods(S):
    if not S:
        return [1]
    rest = prods(S[1:])
    return rest + [S[0] * v for v in rest]


def classesOf(S):
    P = prods(S)
    return P + [-v for v in P]


def sqtable(M):
    return sorted(set((k * k) % M for k in range(M)))


def tdiv(b, d):
    """Lean's Int `/` (rounds so that the remainder is >= 0); exact in every use here."""
    q = b // d
    if b - d * q < 0:
        q += 1 if d < 0 else -1
    return q


class Cost:
    def __init__(self):
        self.n = 0


# ---------- RankZeroGen / RankZeroTwist ----------
def excludedAt(e2, e3, d1, d2, p, M, L, C):
    for s in L:
        for q in L:
            C.n += 1
            if (d1 * s) % p == 0 and q % p == 0:
                continue
            ok = False
            for r in L:
                C.n += 1
                if (d1 * s - e2 * q - d2 * r) % M == 0:
                    ok = True
                    break
            if not ok:
                continue
            for r in L:
                C.n += 1
                if (d1 * d2 * (d1 * s - e3 * q) - r) % M == 0:
                    return False
    return True


def realExcluded(e2, e3, d1, d2):
    c = [(0, 0 < d1), (e2, 0 < d2), (e3, 0 < d1 * d2)]
    return any(u[1] and not v[1] and v[0] <= u[0] for u in c for v in c)


def qr(p, z, C):
    C.n += (p - 1) // 2
    return pow(z % p, (p - 1) // 2) % p == 1


def twEPass(p, e2p, e3p, d1, d2, C):
    if d1 % p == 0:
        de1 = tdiv(d1, p)
        if d2 % p == 0:
            de2 = tdiv(d2, p)
            return d1 % (p * p) == 0 or d2 % (p * p) == 0 or (qr(p, de1 * e3p, C) and qr(p, de2 * (e3p - e2p), C))
        return qr(p, de1 * e2p, C) and qr(p, de1 * d2 * (e2p - e3p), C)
    if d2 % p == 0:
        de2 = tdiv(d2, p)
        return qr(p, -e2p * de2, C) and qr(p, -(d1 * de2 * e3p), C)
    return qr(p, d2, C) and qr(p, d1 * d2, C)


def v1excl(p, d1, d2, e3):
    return d1 % p == 0 and d1 % (p * p) != 0 and d2 % p != 0 and e3 % p != 0


def cert2_check(e2, e3, S1, S2, good, tests):
    C = Cost()
    fails = []
    for d1 in classesOf(S1):
        for d2 in classesOf(S2):
            if (d1, d2) in good or realExcluded(e2, e3, d1, d2):
                continue
            ok = False
            for t in tests:
                if t[0] == 'tab':
                    ex = excludedAt(e2, e3, d1, d2, t[1], t[2], sqtable(t[2]), C)
                elif t[0] == 'twE':
                    ex = not twEPass(t[1], tdiv(e2, t[1]), tdiv(e3, t[1]), d1, d2, C)
                else:
                    ex = v1excl(t[1], d1, d2, e3)
                if ex:
                    ok = True
                    break
            if not ok:
                fails.append((d1, d2))
    return fails, C.n


# ---------- RankZeroIsog ----------
def iexcl(a, B, d, p, M, L, C):
    for s in L:
        for q in L:
            C.n += 1
            if s % p == 0 and q % p == 0:
                continue
            for r in L:
                C.n += 1
                if (d * (s * s) + a * (s * q) + B * (q * q) - r) % M == 0:
                    return False
    return True


def itest(T, a, b, d, C):
    if T[0] == 'tab':
        return iexcl(a, tdiv(b, d), d, T[1], T[2], sqtable(T[2]), C)
    p = T[1]
    if T[0] == 'eulD':
        D = a * a - 4 * b
        return D % p == 0 and D % (p * p) != 0 and (2 * d) % p != 0 and not qr(p, d, C)
    B = tdiv(b, d)
    return (d % p == 0 and d % (p * p) != 0 and B % p == 0 and B % (p * p) != 0 and a % p != 0
            and not qr(p, a, C))


def icert_check(a, b, S, good, tests):
    C = Cost()
    fails = []
    for d in classesOf(S):
        if b % d != 0:
            fails.append(('b % d', d))
            continue
        if d in good or (d < 0 and a * a < 4 * b):
            continue
        if not any(itest(T, a, b, d, C) for T in tests):
            fails.append(d)
    return fails, C.n


# ---------- RankZeroTwist2 ----------
def chi(p, z, C):
    return qr(p, z, C)


def m1EPass(p, e3, d1, d2, C):
    if d1 % p == 0:
        if d2 % p == 0:
            return d1 % (p * p) == 0 or d2 % (p * p) == 0 or chi(p, -e3 * tdiv(d1, p) * tdiv(d2, p), C)
        return d1 % (p * p) == 0
    if d2 % p == 0:
        return d2 % (p * p) == 0
    return chi(p, d1 * d2, C)


def m0EPass(p, e2, d1, d2, C):
    if d2 % p == 0:
        return d2 % (p * p) == 0
    if d1 % p == 0:
        return d1 % (p * p) == 0 or (chi(p, -e2 * d2, C) and chi(p, d2, C))
    return chi(p, d2, C) or chi(p, -e2 * d2, C)


def x2Pass(p, al, be, d1, d2, C):
    if d1 % p == 0:
        if d2 % p == 0:
            return (d1 % (p * p) == 0 or d2 % (p * p) == 0 or
                    (chi(p, tdiv(d1, p) * tdiv(d2, p), C) and chi(p, be * tdiv(d1, p), C)))
        return d1 % (p * p) == 0 or (chi(p, -al * d2, C) and chi(p, -be * tdiv(d1, p) * d2, C))
    if d2 % p == 0:
        return d2 % (p * p) == 0 or (chi(p, al * d1, C) and chi(p, -be * d1 * tdiv(d2, p), C))
    return chi(p, d2, C) and chi(p, d1 * d2, C)


def m2EPass(p, e2, d1, d2, C):
    if d1 % p == 0:
        return d1 % (p * p) == 0
    if d2 % p == 0:
        return d2 % (p * p) == 0 or (chi(p, d1 * e2, C) and chi(p, d1, C))
    return True


def cert3_check(e2, e3, S1, S2, good, tests):
    C = Cost()
    fails = []
    for d1 in classesOf(S1):
        for d2 in classesOf(S2):
            if (d1, d2) in good or realExcluded(e2, e3, d1, d2):
                continue
            ok = False
            for t in tests:
                k, p = t[0], t[1]
                if k == 'tab':
                    ex = excludedAt(e2, e3, d1, d2, p, t[2], sqtable(t[2]), C)
                elif k == 'twE':
                    ex = not twEPass(p, tdiv(e2, p), tdiv(e3, p), d1, d2, C)
                elif k == 'm1E':
                    ex = not m1EPass(p, e3, d1, d2, C)
                elif k == 'm0E':
                    ex = not m0EPass(p, e2, d1, d2, C)
                elif k == 'x2':
                    ex = not x2Pass(p, tdiv(e2, p * p), tdiv(e3, p), d1, d2, C)
                else:
                    ex = not m2EPass(p, e2, d1, d2, C)
                if ex:
                    ok = True
                    break
            if not ok:
                fails.append((d1, d2))
    return fails, C.n


def main991():
    e2, e3 = 42978642333, -43697445792
    S1, S2 = [2, 3, 7, 11, 13, 19, 263, 991], [3, 5, 11, 19, 29, 263, 991]
    good = [(1, 1), (621357, 260633), (-521266, -621357), (-329802, -164901)]
    tests = [('twE', 3), ('twE', 11), ('twE', 19), ('m1E', 991), ('x2', 263), ('m0E', 7), ('m0E', 13),
             ('m2E', 29), ('tab', 2, 16), ('tab', 2, 32)]
    ok = True
    f, n = cert3_check(e2, e3, S1, S2, good, tests)
    print('c991: surviving classes', f, 'cost', n)
    ok &= f == []
    for i, t in enumerate(tests):
        f, _ = cert3_check(e2, e3, S1, S2, good, tests[:i] + tests[i + 1:])
        print('c991 without', t, ': survivors', len(f))
    return ok


if __name__ == '__main__':
    ok = True
    e2, e3 = -1063640201, -1885325625
    S1, S2 = [3, 5, 13, 167, 223], [2, 7, 13, 167, 197, 223]
    good = [(1, 1), (1, 37241), (-37241, -1379), (-37241, -51355339)]
    tests = [('tab', 3, 3), ('tab', 5, 5), ('twE', 167), ('twE', 223), ('v1', 13), ('tab', 2, 8), ('tab', 7, 7),
             ('tab', 2, 16), ('tab', 13, 13), ('tab', 2, 32), ('tab', 2, 64), ('tab', 2, 128), ('tab', 7, 49)]
    f, n = cert2_check(e2, e3, S1, S2, good, tests)
    print('c223: surviving classes', f, 'cost', n)
    ok &= f == []
    f, _ = cert2_check(e2, e3, S1, S2, [g for g in good if g != (1, 37241)], tests)
    print('c223 without the good class (1, 37241): survivors', f[:3])
    ok &= f != []
    for i, t in enumerate(tests):
        f, _ = cert2_check(e2, e3, S1, S2, good, tests[:i] + tests[i + 1:])
        print('c223 without', t, ': survivors', len(f))
    a, b = -179676, 408405464644
    f, n = icert_check(a, b, [2, 157, 241, 2698453], [1, 102101366161], [('tab', 2, 16), ('tab', 2, 32), ('tab', 11, 11)])
    print('cE: surviving classes', f, 'cost', n)
    ok &= f == []
    tF = [('tab', 5, 25), ('eulD', 157), ('eulD', 241), ('eulV', 719)]
    f, n = icert_check(-2 * a, a * a - 4 * b, [2, 5, 11, 719], [1, -1], tF)
    print('cF: surviving classes', f, 'cost', n)
    ok &= f == []
    for i, t in enumerate(tF):
        f, _ = icert_check(-2 * a, a * a - 4 * b, [2, 5, 11, 719], [1, -1], tF[:i] + tF[i + 1:])
        print('cF without', t, ': survivors', f)
        ok &= f != []
    ok &= main991()
    print('# twins OK' if ok else '# TWIN FAILURE')
    sys.exit(0 if ok else 1)
