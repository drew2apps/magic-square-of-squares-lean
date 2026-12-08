# Written with Claude (an AI model). Tier D.
# Fibre data for the joint two-fibration test.  For a normalised tau = r + i s (r > s > 0, gcd 1, r - s odd):
#   s1 = r^2 - s^2, s2 = 2 r s, a = s1 + s2, b = s1 - s2, ab = a b, N = r^2 + s^2, W = s1^8 + 14 s1^4 s2^4 + s2^8.
#   A-side (Prop. L): unknown classes supported on primes of ab; conditions (x/p) = 1 at primes p = 1 mod 4 of s1 s2 N W.
#   B-side (Prop. L): unknowns = primes q = +-1 mod 8 of s1 s2; conditions (x/p) = 1 at primes p = 1 mod 4 of ab N W.
# Each fibre stores colA[q] (q | ab) and colB[q] (q in uB) = bitmask over its condition primes of [ (q/p) = -1 ].
# A class x (squarefree, a set of primes) satisfies a side iff XOR of its columns is 0 ("syndrome" 0).
# Two sources: compute() (independent, PARI factorisation, optional isprime certification) and from_json() (the
# push_lawAB files crit_*_nolaw5.json, produced by lawcrit.py); verify() compares them.
# Release 0.9.2 (R092): the normalised fibre data of the joint test (read by jtest.py, jenum.py). Supports the LEDGER
# row "Searches and censuses of W; Negative results (Conjecture J)" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import json
from math import gcd
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

LAW = '../../fibre_laws/'
JSONS = ['crit_2_150_nolaw5.json', 'crit_151_300_nolaw5.json', 'crit_301_500_nolaw5.json',
         'crit_501_700_nolaw5.json', 'crit_701_850_nolaw5.json', 'crit_851_1000_nolaw5.json']

def fac(n):
    n = abs(int(n))
    if n <= 1: return {}
    f = pari.factor(n)
    return {int(p): int(e) for p, e in zip(f[0], f[1])}

def nonres(a, p):  # 1 if a is a non-residue mod odd prime p (p does not divide a), else 0
    return 0 if pow(a % p, (p - 1) // 2, p) == 1 else 1

def vq(n, q):
    v = 0
    while n % q == 0: n //= q; v += 1
    return v

def basic(r, s):
    s1, s2 = r * r - s * s, 2 * r * s
    a, b = s1 + s2, s1 - s2
    return s1, s2, a, b, r * r + s * s, s1**8 + 14 * s1**4 * s2**4 + s2**8

class Fib:
    __slots__ = ('r', 's', 's1', 's2', 'ab', 's12', 'abP', 'cA', 'cB', 'uB', 'colA', 'colB', 'coreab', 'sigma', 'Tp',
                 'KB', 'KA', 'N', 'W')

def finish(F):
    """columns, T' flag, kernels (as frozensets of primes)."""
    F.colA = {}
    for q in F.abP:
        m = 0
        for j, p in enumerate(F.cA):
            if nonres(q, p): m |= 1 << j
        F.colA[q] = m
    F.colB = {}
    for q in F.uB:
        m = 0
        for j, p in enumerate(F.cB):
            if nonres(q, p): m |= 1 << j
        F.colB[q] = m
    F.coreab = frozenset(q for q, e in F.abP.items() if e % 2)
    sig = 0
    for q in F.coreab: sig ^= F.colA[q]
    F.sigma = sig                       # syndrome of core|ab| on the A-side
    F.Tp = (sig == 0)                   # tau in T'
    F.KB = kernel(F.uB, F.colB)
    F.KA = kernel(sorted(F.abP), F.colA)
    return F

def kernel(unk, col):
    """all subsets x of unk with XOR_{q in x} col[q] = 0 (as frozensets), via elimination; returns list incl. empty."""
    n = len(unk)
    piv = {}  # pivot bit -> (row value, combination mask)
    kers = []
    for j, q in enumerate(unk):
        v, comb = col[q], 1 << j
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                pv, pc = piv[hb]; v ^= pv; comb ^= pc
            else:
                piv[hb] = (v, comb); break
        if v == 0: kers.append(comb)
    # span of kers
    span = {0}
    for k in kers: span |= {x ^ k for x in span}
    return [frozenset(unk[j] for j in range(n) if (x >> j) & 1) for x in span]

def facW(s1, s2, N, W):
    """factor W via 4W = (N^4 + J1^2)(N^4 + J2^2), J1,2 = s1^2 -+ 2 s1 s2 - s2^2 (push_lawAB, Local lemmas)."""
    J1, J2 = s1 * s1 - 2 * s1 * s2 - s2 * s2, s1 * s1 + 2 * s1 * s2 - s2 * s2
    A, B = N**4 + J1 * J1, N**4 + J2 * J2
    assert A * B == 4 * W
    F = {}
    for d in (fac(A), fac(B)):
        for p, e in d.items(): F[p] = F.get(p, 0) + e
    F[2] -= 2
    if F[2] == 0: del F[2]
    m = 1
    for p, e in F.items(): m *= p**e
    assert m == W
    return F

def compute(r, s, prove=False):
    s1, s2, a, b, N, W = basic(r, s)
    F = Fib(); F.r, F.s, F.s1, F.s2 = r, s, s1, s2
    F.ab, F.s12, F.N, F.W = abs(a * b), abs(s1 * s2), N, W
    F.abP = fac(a * b)
    Fs = fac(s1 * s2); FN = fac(N); FW = facW(s1, s2, N, W)
    if prove:
        for q in set(F.abP) | set(Fs) | set(FN) | set(FW): assert pari.isprime(q), q
    F.cA = sorted(p for p in set(Fs) | set(FN) | set(FW) if p % 4 == 1)
    F.cB = sorted(p for p in set(F.abP) | set(FN) | set(FW) if p % 4 == 1)
    F.uB = sorted(q for q in Fs if q % 8 in (1, 7))
    return finish(F)

def from_json_entry(key, C):
    r, s = map(int, key.split(','))
    s1, s2, a, b, N, W = basic(r, s)
    assert (s1, s2) == (C['s1'], C['s2'])
    F = Fib(); F.r, F.s, F.s1, F.s2 = r, s, s1, s2
    F.ab, F.s12, F.N, F.W = abs(a * b), abs(s1 * s2), N, W
    F.abP = {q: vq(F.ab, q) for q in C['uA']}
    m = F.ab
    for q, e in F.abP.items(): m //= q**e
    assert m == 1, (key, 'ab not fully factored in json')
    F.cA, F.cB, F.uB = list(C['cA']), list(C['cB']), list(C['uB'])
    F = finish(F)
    assert len(F.KB) == 2**C['kB'] and len(F.KA) == 2**C['kA'], key
    return F

def load(R, Rmin=2):
    out = {}
    for fn in JSONS:
        lo, hi = int(fn.split('_')[1]), int(fn.split('_')[2])
        if lo > R or hi < Rmin: continue
        d = json.load(open(LAW + fn))
        for key, C in d.items():
            r, s = map(int, key.split(','))
            if Rmin <= r <= R: out[(r, s)] = from_json_entry(key, C)
    return out

def same(F, G):
    return (F.abP == G.abP and F.cA == G.cA and F.cB == G.cB and F.uB == G.uB and F.Tp == G.Tp
            and set(F.KB) == set(G.KB) and set(F.KA) == set(G.KA))
