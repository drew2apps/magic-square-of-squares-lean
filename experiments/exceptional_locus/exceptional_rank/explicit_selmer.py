#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.

The 2-Selmer group of E = E(a, b): y^2 = x (x + a^2)(x - b^2), a, b odd, coprime, a^2 + b^2 = 2 k^2,
written as square classes cut out by Legendre symbols (coordinates (d1, d2) = (x - e1, x - e2),
e1 = 0, e2 = -a^2, e3 = b^2):

  Sel(E) = { (d1, d2) in Q(S,2)^2 :  d2 > 0;
             p | b            : d2 is a square in Q_p   (W_p = {(x, 1, x)}, split node e1 = e3)
             p | k            : d1 is a square in Q_p   (W_p = {(1, x, x)}, split node e2 = e3)
             p | a, p = 1 (8) : d1 d2 is a square in Q_p (W_p = {(x, x, 1)}, split node e1 = e2)
             p | a, p = 7 (8) : d1, d2 units at p       (W_p unramified, non-split node)
             (d1, d2) in W_2 }
The local images at odd p are derived by hand (report x8.md); W_2 is computed here from local points
(the image has order 8 = #E(Q_2)/2E(Q_2) for a curve over Q_2 with full 2-torsion).
`explicit_dim(a, b, k)` returns dim_F2 Sel(E).  Compared against indep_rank.full_two_descent.
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, random
from fractions import Fraction
sys.path.insert(0, str(_I16A_ROOT)+"/scripts/census/second_descent")
import indep_rank as IR

def cls2(q):
    """class of q in Q_2*/Q_2*^2 as a 3-bit int: (v mod 2, u = 3 mod 4, u = +-3 mod 8)"""
    return IR.bits_to_int(IR.qp_class(q, 2))

_W2cache = {}
def W2(a, b, N=7, seed=1):
    """F2-basis (row-reduced ints, 6 bits = cls2(d1) << 3 | cls2(d2)) of the 2-adic image of
    y^2 = x(x + a^2)(x - b^2); depends on (a mod 2^N, b mod 2^N) (checked separately)."""
    key = (a % 2 ** N, b % 2 ** N)
    if key in _W2cache:
        return _W2cache[key]
    A2, B2 = a * a, b * b
    e1, e2, e3 = 0, -A2, B2
    f = lambda x: (x - e1) * (x - e2) * (x - e3)
    def kap(x):
        if x == e1:
            return ((e1 - e2) * (e1 - e3), e1 - e2)
        if x == e2:
            return (e2 - e1, (e2 - e1) * (e2 - e3))
        return (x - e1, x - e2)
    imgs = []
    for x in (e1, e2, e3):
        d1, d2 = kap(x)
        imgs.append((cls2(d1) << 3) | cls2(d2))
    span = IR.f2_span(imgs)
    rnd = random.Random(seed)
    tries = 0
    while len(span) < 3:
        tries += 1
        assert tries < 10 ** 6
        k = rnd.randint(0, 12)
        base = rnd.choice([e1, e2, e3, 0])
        t = rnd.randint(-10 ** 6, 10 ** 6)
        if rnd.random() < 0.7:
            x = Fraction(base) + Fraction(t) * Fraction(2) ** k
        else:
            x = Fraction(t, 2 ** (2 * rnd.randint(1, 4)))
        fx = f(x)
        if fx == 0 or x in (e1, e2):
            continue
        if not IR.is_local_square(fx, 2):
            continue
        d1, d2 = kap(x)
        span = IR.f2_span(span + [(cls2(d1) << 3) | cls2(d2)])
    assert len(span) == 3
    _W2cache[key] = span
    return span

def legendre(x, p):
    return IR.legendre(x, p)

def explicit_dim(a, b, k):
    fa = IR.factor_proved(a) if a > 1 else {}
    fb = IR.factor_proved(b) if b > 1 else {}
    fk = IR.factor_proved(k) if k > 1 else {}
    for p in fa: assert p % 8 in (1, 7)
    for p in fb: assert p % 8 in (1, 7)
    for p in fk: assert p % 4 == 1
    primes = sorted(set(fa) | set(fb) | set(fk))
    gens = [-1, 2] + primes
    n = len(gens)
    # unknowns: exponent vectors e (for d1) and f (for d2), 2n bits.  Build linear conditions.
    rows = []   # each row: (coeff vector as int over 2n bits, rhs = 0)
    def vec_d1(i): return 1 << i
    def vec_d2(i): return 1 << (n + i)
    # infinity: d2 > 0  <=>  exponent of -1 in d2 is 0
    rows.append(vec_d2(0))
    for p in primes:
        ip = gens.index(p)
        # additive Legendre symbol of each generator at p (for generators prime to p)
        def chi(g):
            return 0 if legendre(g, p) == 1 else 1
        if p in fb:
            # d2 square in Q_p: v_p(d2) = 0 and (d2 / p) = 1
            rows.append(vec_d2(ip))
            row = 0
            for i, g in enumerate(gens):
                if g != p and chi(g): row |= vec_d2(i)
            rows.append(row)
            # d1 arbitrary (d3 = d1 d2 = d1)
        elif p in fk:
            rows.append(vec_d1(ip))
            row = 0
            for i, g in enumerate(gens):
                if g != p and chi(g): row |= vec_d1(i)
            rows.append(row)
        else:  # p | a
            if p % 8 == 1:
                # d1 d2 square at p: v_p(d1) = v_p(d2) and (unit part of d1 d2 / p) = 1
                rows.append(vec_d1(ip) | vec_d2(ip))
                row = 0
                for i, g in enumerate(gens):
                    if g != p and chi(g): row |= vec_d1(i) | vec_d2(i)
                # the p-parts: d1 d2 contains p^(2 v) -> square, no symbol
                rows.append(row)
            else:
                rows.append(vec_d1(ip))
                rows.append(vec_d2(ip))
    # 2-adic: (cls2(d1), cls2(d2)) in W_2.  cls2 is a homomorphism; image of each generator.
    span = W2(a, b)
    # complement: linear functionals vanishing on span -> conditions.  Compute dual basis.
    # find all 6-bit functionals phi with phi(w) = 0 for w in span
    funcs = [phi for phi in range(64) if all(bin(phi & w).count("1") % 2 == 0 for w in span)]
    fb_ = IR.f2_span(funcs)
    assert len(fb_) == 3
    g2 = [cls2(g) for g in gens]
    for phi in fb_:
        row = 0
        for i in range(n):
            v1 = (g2[i] << 3)
            v2 = g2[i]
            if bin(phi & v1).count("1") % 2: row |= vec_d1(i)
            if bin(phi & v2).count("1") % 2: row |= vec_d2(i)
        rows.append(row)
    rank = len(IR.f2_span(rows))
    return 2 * n - rank

if __name__ == "__main__":
    import json
    bad = 0; tot = 0
    for l in open(sys.argv[1]):
        if not l.startswith("{"): continue
        d = json.loads(l)
        a, b, k = d["a"], d["b"], d["k"]
        dE = explicit_dim(a, b, k) - 2
        dT = explicit_dim(b, a, k) - 2     # E^(-1)(a, b) = E(b, a)
        tot += 1
        if (dE, dT) != (d["selE"], d["selT"]):
            bad += 1
            print("MISMATCH", d["r"], d["s"], (dE, dT), (d["selE"], d["selT"]))
    print("compared", tot, "mismatches", bad)
