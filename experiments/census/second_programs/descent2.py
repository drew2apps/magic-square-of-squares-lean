#!/usr/bin/env python3
"""Written by an AI model (h18, run 18), not read by a person.

An own exact full 2-descent (no PARI, no Sage, no Magma) on the 60 census closures by "rank 0, PARI ellrank alone":
for each pair, its closing curve(s) from scripts/census/g1_full/closing_curves_192.tsv, the whole class of curves 2-power
isogenous to it (exact Velu formulas, breadth-first, curves compared up to Q-isomorphism by c4, c6), and dim Sel^2 of
every curve of the class with full rational 2-torsion.  The question it answers: does any curve of the class have a
2-descent certificate of rank 0 (dim Sel^2 = 2, the input that K7's generator lean_rank/scripts/
gen_census_closure_rows.py turns into a Lean proof through RankZeroRows / RankZeroNode, or through RankZeroMaps for an
isogenous curve)?

The 2-descent.  E : y^2 = x(x - e2)(x - e3).  Kummer map P = (x, y) -> (x, x - e2) in (Q*/Q*^2)^2 (x = 0: (e2 e3,
-e2); x = e2: (e2, e2 (e2 - e3)); O: (1, 1)).  S = {2, infinity} and the primes of e2 e3 (e2 - e3).  Sel^2 = {z in
Q(S,2)^2 : loc_v(z) in W_v for v in S}, W_v the image of E(Q_v), computed exactly from below: the classes of the
points of order 2 and of points (x, y) of E(Q_v) with x rational (f(x) a non-zero square in Q_v, decided exactly:
valuation even and unit part a square mod p, or 1 mod 8 at p = 2); the sampling stops when the group generated has
the known order #E(Q_v)/2E(Q_v) = #E(Q_v)[2] |2|_v^-1 = 4 (odd p), 8 (p = 2), 2 (v = infinity, three real roots),
so W_v is exact (the program asserts that the order is reached).  Then the F_2-linear conditions "loc_v(z) is
annihilated by every functional that vanishes on W_v", and dim Sel^2 = 2k - rank.  rank E(Q) <= dim Sel^2 - 2.

Controls (in the output): (4,3) and (7,1), w*f0*f8, rank 0 with a 2-descent certificate (in Lean, CensusClosureMSS):
dim 2; (15,8) w*f0*f8, rank 1 (PARI): dim 3; (49,31) w*f0*f8: dim 4, the 2-Selmer group of order 16 that Magma's
TwoSelmerGroup gives (magma_h18_raw.txt, requests of 18:19 and 18:20 UTC).

usage: python3 -I -B descent2.py [--write]     (writes rank0_selmer.txt; without --write compares with it)
"""
import os
import random
import sys
import math
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(HERE, 'rank0_selmer.txt')


def factor(N):
    N = abs(N); out = []; p = 2
    while p * p <= N:
        if N % p == 0:
            out.append(p)
            while N % p == 0: N //= p
        p += 1 if p == 2 else 2
    if N > 1: out.append(N)
    return out


def val(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v


def cls(q, v):
    """class of the non-zero rational q in Q_v*/Q_v*^2, as a tuple of bits"""
    q = Fr(q); assert q != 0
    if v == 0:                                     # v = infinity
        return (1 if q < 0 else 0,)
    a, b = q.numerator, q.denominator
    e = val(a, v) - val(b, v)
    a //= v ** val(a, v); b //= v ** val(b, v)
    if v == 2:
        u = (a * b) % 8                            # a/b and a*b have the same class (b^2 is a square unit)
        return (e % 2, 1 if u in (3, 7) else 0, 1 if u in (5, 7) else 0)   # u = (-1)^s 5^t
    u = (a * b) % v
    return (e % 2, 0 if pow(u, (v - 1) // 2, v) == 1 else 1)


def is_sq_local(q, v):
    q = Fr(q)
    if q == 0: return False
    c = cls(q, v)
    return not any(c)


def kummer(x, e2, e3):
    x = Fr(x)
    if x == 0: return (Fr(e2 * e3), Fr(-e2))
    if x == e2: return (Fr(e2), Fr(e2 * (e2 - e3)))
    return (x, x - e2)


def span(vecs):
    """row-reduce a list of int bitmasks; returns the basis (dict pivot -> vector)"""
    basis = {}
    for w in vecs:
        for piv in sorted(basis, reverse=True):
            if w >> piv & 1: w ^= basis[piv]
        if w:
            piv = w.bit_length() - 1
            for k in list(basis):
                if basis[k] >> piv & 1: basis[k] ^= w
            basis[piv] = w
    return basis


def tobits(t):
    r = 0
    for i, b in enumerate(t): r |= b << i
    return r


def local_image(e2, e3, v, rng, tries=200000):
    """exact W_v as a list of bitmask vectors (pairs of local classes), and its order"""
    want = {0: 2, 2: 8}.get(v, 4)
    w = len(cls(1, v))
    def vec(pt):
        a, b = kummer(pt, e2, e3)
        return tobits(cls(a, v)) | (tobits(cls(b, v)) << w)
    gens = [vec(0), vec(e2), vec(e3)]
    B = span(gens)
    f = lambda x: x * (x - e2) * (x - e3)
    for k in range(tries):
        if 2 ** len(B) >= want: break
        if v == 0:
            x = Fr(rng.randint(-10 ** 6, 10 ** 6), rng.randint(1, 1000))
        else:
            base = rng.choice([0, e2, e3, 0, 1])
            x = base + Fr(rng.randint(-v ** 4, v ** 4) or 1) * Fr(v) ** rng.randint(-6, 12)
        fx = f(x)
        if fx != 0 and is_sq_local(fx, v) and x not in (0, e2, e3):
            B = span(list(B.values()) + [vec(x)])
    assert 2 ** len(B) == want, ('local image not reached', e2, e3, v, 2 ** len(B), want)
    return list(B.values()), w


def selmer_dim(e2, e3, seed=1):
    assert e2 != 0 and e3 != 0 and e2 != e3
    rng = random.Random(seed)
    S = sorted(set(factor(2 * e2 * e3 * (e2 - e3))))
    gens = [-1] + S                                   # basis of Q(S,2)
    k = len(gens)
    rows = []                                         # linear conditions on z in F_2^(2k)
    for v in [0] + S:
        Wb, w = local_image(e2, e3, v, rng)
        # the annihilator of W_v in the dual of F_2^(2w): all functionals phi (bitmasks) with phi . W = 0
        ann = [phi for phi in range(1, 1 << (2 * w)) if all(bin(phi & x).count('1') % 2 == 0 for x in Wb)]
        annb = list(span(ann).values())
        assert 2 ** len(annb) == 2 ** (2 * w) // 2 ** len(Wb)
        # L_v on the basis vectors of Q(S,2)^2
        L = []
        for j in range(2 * k):
            g = gens[j % k]
            c = tobits(cls(g, v))
            L.append(c if j < k else c << w)
        for phi in annb:
            rows.append(sum((bin(phi & L[j]).count('1') % 2) << j for j in range(2 * k)))
    return 2 * k - len(span(rows)), S




# ---------------------------------------------------------------- the 2-power isogeny class (exact)
def c46(a, b):
    """c4, c6 of y^2 = x^3 + a x^2 + b x"""
    return 16 * a * a - 48 * b, -64 * a ** 3 + 288 * a * b


def isom(E1, E2):
    (c4, c6), (d4, d6) = c46(*E1), c46(*E2)
    assert c4 and c6 and d4 and d6
    s = Fr(d6 * c4, c6 * d4)
    if s <= 0:
        return False
    r = (math.isqrt(s.numerator), math.isqrt(s.denominator))
    return r[0] ** 2 == s.numerator and r[1] ** 2 == s.denominator and d4 == s * s * c4 and d6 == s ** 3 * c6


def roots(a, b):
    """the rational roots of x(x^2 + a x + b)"""
    D = a * a - 4 * b; rs = [0]
    if D >= 0 and math.isqrt(D) ** 2 == D:
        d = math.isqrt(D)
        assert (-a + d) % 2 == 0
        rs += [(-a + d) // 2, (-a - d) // 2]
    return sorted(set(rs))


def two_isogenous(E):
    """Velu: for each rational root r, move (r, 0) to (0, 0) and take y^2 = x(x^2 - 2a' x + a'^2 - 4b')"""
    a, b = E; out = []
    for r in roots(a, b):
        a1 = 3 * r + a; b1 = 3 * r * r + 2 * a * r + b
        out.append((-2 * a1, a1 * a1 - 4 * b1))
    return out


def scale_down(E):
    """the same curve with x -> u^2 x for the largest u (by trial division up to 10^4) with u^2 | a, u^4 | b"""
    a, b = E
    for p in range(2, 10 ** 4):
        while a % (p * p) == 0 and b % p ** 4 == 0:
            a //= p * p; b //= p ** 4
    return (a, b)


def isogeny_class(E0):
    C = [E0]; frontier = [E0]
    while frontier:
        nxt = []
        for E in frontier:
            for F in two_isogenous(E):
                F = scale_down(F)
                if not any(isom(F, G) for G in C):
                    C.append(F); nxt.append(F)
        frontier = nxt
    return C


def rank0_rows():
    rows = []
    for l in open(os.path.join(ROOT, 'scripts', 'census', 'g1_full', 'closing_curves_192.tsv')):
        f = l.rstrip('\n').split('\t')
        if len(f) > 3 and f[3] == 'rank 0 (ellrank)':
            a = [int(x) for x in f[6].strip('[]').split(',')]
            assert a[0] == a[2] == a[4] == 0
            rows.append(((int(f[1]), int(f[2])), f[5], (a[1], a[3])))
    return rows


def report():
    L = ['# Written by an AI model (h18, run 18), not read by a person. Output of descent2.py (own exact full 2-descent,',
         '# no PARI): for each closing curve of the 60 rank-0 closures by PARI ellrank alone, its 2-power isogeny class',
         '# (exact Velu), and dim Sel^2 of each curve of the class with full rational 2-torsion, y^2 = x(x - e2)(x - e3).',
         '# A rank-0 2-descent certificate needs dim Sel^2 = 2 on one of them.']
    L.append('controls:')
    for (m, n, want) in [(4, 3, 2), (7, 1, 2), (15, 8, 3), (49, 31, 4)]:
        d, S = selmer_dim(-m ** 4, -n ** 4)
        L.append('  (%d,%d) w*f0*f8 y^2 = x(x + %d)(x + %d): dim Sel^2 = %d (%s)' % (m, n, m ** 4, n ** 4, d,
                 'as expected' if d == want else 'UNEXPECTED, wanted %d' % want))
    nmin = None; cert = 0; npairs = set()
    for (p, name, E) in rank0_rows():
        C = isogeny_class(E)
        dims = []
        for F in C:
            rs = roots(*F)
            if len(rs) == 3:
                e2, e3 = [r for r in rs if r != 0]
                d, S = selmer_dim(e2, e3)
                dims.append((e2, e3, d))
        mn = min(d for _, _, d in dims)
        nmin = mn if nmin is None else min(nmin, mn)
        cert += any(d == 2 for _, _, d in dims)
        npairs.add(p)
        L.append('%d,%d %s [0,%d,0,%d,0]: class of %d curves, %d with full 2-torsion: %s; certificate: %s' % (
            p[0], p[1], name, E[0], E[1], len(C), len(dims),
            ', '.join('(e2, e3) = (%d, %d) dim %d' % t for t in dims), 'yes' if any(d == 2 for _, _, d in dims) else 'none'))
    L.append('summary: %d pairs, %d closing curves; smallest dim Sel^2 over all full-2-torsion curves of all classes: %d; '
             'closing curves with a rank-0 2-descent certificate on some curve of the class: %d' % (
                 len(npairs), len(rank0_rows()), nmin, cert))
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    text = report()
    if '--write' in sys.argv:
        open(OUT, 'w').write(text); print(text.split('\n')[-2])
    else:
        old = open(OUT).read()
        if old != text:
            sys.exit('descent2: the output differs from rank0_selmer.txt')
        print('descent2: OK (' + text.split('\n')[-2] + ')')
