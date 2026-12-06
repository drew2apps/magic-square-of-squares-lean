# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# Root numbers of E_08, E_LU and E' (the last when 4 | mn), written from root_numbers/PROOF.md;
# independent of the repository's formula.gp and parity_barrier_check_*.py.
#
# (A) closed forms: Theorems 1-3 of PROOF.md.
# (B) a generic local computation on explicit full-2-torsion models
#        E_08 : y^2 = x(x - a^2)(x - b^2)          (Step 1)
#        E_LU : y^2 = x(x + a^2)(x + b^2)          (= L^(-1), Step 1)
#        E'   : y^2 = x(x + 2ab m^2)(x - 2ab n^2)  (= D^(2ab), Step 1)
#     which knows nothing of the case analysis of PROOF.md: at an odd p it scales the roots
#     to a semistable curve F and a twist by p^k (k = min valuation of root differences),
#     reads good / multiplicative from the valuations, decides split / non-split from the
#     tangent cone (and, for p < 3000, also by counting points mod p); at p = 2 it searches
#     all eight twist classes d, all choices of the root put at 0 and all scalings for a
#     model of the Frey shape (F1), verifies integrality, Delta and c4 of the resulting
#     Weierstrass model exactly, counts its points over F_2, and applies the local rules
#     (R1)-(R4) of PROOF.md (Rohrlich 1993). It returns None where no semistable twist is found.
# (C) the closed forms of the repository's PARITY_NOTE.md Result 1, implemented from its prose
#     (not from formula.gp), to show that Theorems 1-3 are the statements that the committed
#     PARI runs (chkf.out, bigchk.out, loc2.out) compared with ellrootno.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fractions import Fraction
from math import gcd
from arith import factor, legendre, val, hilbert, is_local_square

PC_LIMIT = 3000   # point counting mod p is done for p < PC_LIMIT (set by the driver)


# ---------------------------------------------------------------- (A) closed forms
def odd_primes(z):
    return [p for p in factor(z) if p != 2] if abs(z) > 1 else []


def A_w08(m, n):
    a, b, mn = m * m - n * n, m * m + n * n, m * n
    w2 = 1 if val(mn, 2) == 1 else -1
    w = -w2
    for p in odd_primes(mn):
        w *= -1
    for p in odd_primes(b):
        w *= -1
    for p in odd_primes(a):
        w *= -legendre(-1, p)
    return w


def A_wLU(m, n):
    a, b, mn = m * m - n * n, m * m + n * n, m * n
    w = 1                       # = w_inf * w_2 = (-1)(-1)
    for p in odd_primes(a):
        w *= -1
    for p in odd_primes(b):
        w *= -1
    for p in odd_primes(mn):
        w *= -legendre(-1, p)
    return w


def A_wEp(m, n):
    a, b, mn = m * m - n * n, m * m + n * n, m * n
    assert mn % 4 == 0
    w = -1                      # = w_inf * w_2 = (-1)(+1)
    for p in odd_primes(mn):
        w *= -legendre(2, p)
    fa = factor(a)
    for p, e in fa.items():
        if e % 2:
            w *= legendre(-1, p)
    fb = factor(b)
    for p, e in fb.items():
        if e % 2 == 0:
            bp = b // p ** e
            w *= -legendre(bp, p)
    return w


# ---------------------------------------------------------------- (B) generic local computation
def count_points_mod_p(e, p):
    """#{(x,y) in F_p^2 : y^2 = (x-e1)(x-e2)(x-e3)} + 1, p odd, e integers."""
    tot = 1
    for xx in range(p):
        f = (xx - e[0]) * (xx - e[1]) * (xx - e[2]) % p
        tot += 1 if f == 0 else (2 if legendre(f, p) == 1 else 0)
    return tot


def w_odd(e, p, stats):
    """Local root number at an odd prime p of y^2 = (x-e1)(x-e2)(x-e3), e_i integers."""
    k = min(val(e[i] - e[j], p) for i in range(3) for j in range(i + 1, 3))
    # x = e3 + p^k X: y^2 = p^(3k) X (X - e1')(X - e2'), e_i' = (e_i - e3)/p^k in Z_p
    ep = [Fraction(e[i] - e[2], p ** k) for i in range(2)] + [Fraction(0)]
    vs = [(i, j, val(ep[i] - ep[j], p)) for i in range(3) for j in range(i + 1, 3)]
    pos = [(i, j) for i, j, vv in vs if vv > 0]
    assert len(pos) <= 1
    twisted = (k % 2 == 1)      # E = F^(p) over Q_p when k is odd, E = F when k is even
    if not pos:                 # F good at p
        stats["types"]["good->" + ("twist" if twisted else "good")] += 1
        return hilbert(p, -1, p) if twisted else 1           # (R4) / (R2)
    i, j = pos[0]
    l = 3 - i - j
    # F multiplicative; node at x0 = e_i' (= e_j' mod p); tangent cone y^2 = (x0 - e_l')(x - x0)^2
    tc = (ep[i] - ep[l])
    num = tc.numerator * tc.denominator
    split = legendre(num, p) == 1
    if p < PC_LIMIT:   # second, independent decision: a_p = p + 1 - #F~(F_p) is +1 (split) or -1
        ei = [int(z.numerator * pow(z.denominator, -1, p)) % p for z in ep]
        ap = p + 1 - count_points_mod_p(ei, p)
        assert ap in (1, -1), (e, p, ap)
        stats["pointcounts"] += 1
        if (ap == 1) != split:
            stats["pointcount_disagree"].append((e, p))
    if twisted:                 # additive, potentially multiplicative: (R3) with d = p * unit
        stats["types"]["mult->twist"] += 1
        return hilbert(p, -1, p)
    stats["types"]["mult"] += 1
    return -1 if split else 1   # (R3)


def ainv_weierstrass(a1, a2, a3, a4, a6):
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    D = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return c4, D


def two_integral(z):
    return Fraction(z).denominator % 2 == 1


TWIST_REPS = [1, -1, 5, -5, 2, -2, 10, -10]   # representatives of Q_2^*/Q_2^*2


def w_two(e, stats):
    """Local root number at 2 by search for a semistable twist of Frey shape; None if none."""
    for d in TWIST_REPS:
        r = [d * z for z in e]
        for k0 in range(3):
            others = [r[i] - r[k0] for i in range(3) if i != k0]
            for jscale in range(0, 12):
                rr = [Fraction(z, 4 ** jscale) for z in others]
                if not all(two_integral(z) for z in rr):
                    break
                for al, mbe in (rr, rr[::-1]):
                    be = -mbe
                    # Frey shape (F1): al = 3 mod 4, 16 | be, both 2-adic integers
                    if not (two_integral(al) and two_integral(be)):
                        continue
                    alu = al.numerator * al.denominator
                    if alu % 4 != 3 or val(be, 2) < 4:
                        continue
                    a1, a2, a3, a4, a6 = 1, (be - al - 1) / 4, 0, -al * be / 16, 0
                    if not all(two_integral(z) for z in (a2, a4)):
                        continue
                    c4, D = ainv_weierstrass(a1, a2, a3, a4, a6)
                    if val(D, 2) == 0:
                        typ = "good"
                    elif val(c4, 2) == 0:
                        typ = "mult"
                    else:
                        continue
                    wG = 1
                    if typ == "mult":
                        # count points over F_2 on Y^2 + a1 XY + a3 Y = X^3 + a2 X^2 + a4 X + a6
                        A2 = int(a2.numerator * a2.denominator) % 2
                        A4 = int(Fraction(a4).numerator * Fraction(a4).denominator) % 2
                        cnt = 1
                        for X in (0, 1):
                            for Y in (0, 1):
                                if (Y * Y + X * Y - X ** 3 - A2 * X * X - A4 * X) % 2 == 0:
                                    cnt += 1
                        ap = 2 + 1 - cnt
                        assert ap in (1, -1)
                        wG = -1 if ap == 1 else 1
                    # E = G^(d) with G := E^(d) semistable at 2
                    ramified = d not in (1, 5)
                    if ramified:
                        w = hilbert(d, -1, 2)                 # (R3)/(R4)
                        stats["types2"][typ + "->ramified twist"] += 1
                    elif d == 1:
                        w = wG
                        stats["types2"][typ] += 1
                    else:                                     # d = 5, unramified non-square
                        w = 1 if typ == "good" else -wG
                        stats["types2"][typ + "->unramified twist"] += 1
                    return w
    return None


def primes_dividing(D, hints):
    """Primes dividing the integer D != 0. hints: candidate primes (each re-checked prime);
    they are divided out first and the cofactor is factored generically (exact either way:
    the result is a complete factorisation of D)."""
    from arith import is_prime
    D = abs(D)
    out = set()
    for p in sorted(set(hints)):
        assert is_prime(p)
        if D % p == 0:
            out.add(p)
            while D % p == 0:
                D //= p
    if D > 1:
        out |= set(factor(D))
    return sorted(out)


def B_root_number(e, stats, hints=()):
    e = [int(z) for z in e]
    D = (e[0] - e[1]) * (e[0] - e[2]) * (e[1] - e[2])
    w = -1                                                   # (R1): w_inf = -1
    for p in primes_dividing(D, hints):
        if p == 2:
            continue
        w *= w_odd(e, p, stats)
    w2 = w_two(e, stats)
    if w2 is None:
        return None, None
    return w * w2, w2


def models(m, n):
    a, b = m * m - n * n, m * m + n * n
    return {"E08": (0, a * a, b * b),
            "ELU": (0, -a * a, -b * b),
            "Ep": (0, -2 * a * b * m * m, 2 * a * b * n * n)}


# ---------------------------------------------------------------- (C) PARITY_NOTE Result 1, from its prose
def C_forms(m, n):
    a, b, mn = m * m - n * n, m * m + n * n, m * n
    w2 = 1 if val(mn, 2) == 1 else -1
    s08 = -w2
    for p in odd_primes(mn): s08 *= -1
    for p in odd_primes(b): s08 *= -1
    for p in odd_primes(a): s08 *= -legendre(-1, p)
    sLU = 1
    for p in odd_primes(a): sLU *= -1
    for p in odd_primes(b): sLU *= -1
    for p in odd_primes(mn): sLU *= -legendre(-1, p)
    # w(E') = - prod_{odd p|mn} (-(2/p)) * prod_{p|a, v_p(a) odd} (-1/p) * B(m,n,1),
    # B(m,n,t) = prod_{p|b, v_p(b) even} -(t b_p / p)
    sp = -1
    for p in odd_primes(mn): sp *= -legendre(2, p)
    for p in odd_primes(a):
        if val(a, p) % 2: sp *= legendre(-1, p)
    for p in odd_primes(b):
        v = val(b, p)
        if v % 2 == 0: sp *= -legendre(b // p ** v, p)
    return {"E08": s08, "ELU": sLU, "Ep": sp}
