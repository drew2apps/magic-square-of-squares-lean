# Written with Claude (an AI model). Tier D.
# The joint test of a pair (T, S) of normalised fibres (see fibdata.py), re-derived from the brief:
#   G1 = gcd(|ab_T|, |s1 s2|_S), g = core G1, h = core(|ab_T| / G1);  G2 = gcd(|s1 s2|_T, |ab_S|), g' = core G2,
#   h' = core(|ab_S| / G2).  At a W-point: e_T = g = f_S, f_T = g' = e_S (gcd form), and Prop. L says
#   h in K_A(T), g in K_B(S)  (c1),   g' in K_B(T), h' in K_A(S)  (c2).
# The support conditions of the B-side (primes of g are +-1 mod 8 and divide s1 s2 of S) hold automatically:
# g | ab_T, whose primes are +-1 mod 8 (a^2 + b^2 = 2 N^2), and g | G1 | (s1 s2)_S.  We assert this anyway.
# Release 0.9.2 (R092): the joint test of a pair (T, S) of fibres: the bad-prime symbols of Proposition L at both
# fibres. Supports the LEDGER row "Negative results (Conjecture J); Searches and censuses of W" (section "The surface
# W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
from math import gcd

def split(Fab_P, ab, G):
    """for the primes q of ab: (core of G, core of ab/G) as frozensets."""
    g, h = [], []
    for q, e in Fab_P.items():
        v = 0; GG = G
        while GG % q == 0: GG //= q; v += 1
        if v % 2: g.append(q)
        if (e - v) % 2: h.append(q)
    return frozenset(g), frozenset(h)

def synd(col, x):
    m = 0
    for q in x: m ^= col[q]
    return m

def jtest(T, S):
    """returns (pass_c1, pass_c2, g, h, g2, h2)"""
    G1 = gcd(T.ab, S.s12); G2 = gcd(T.s12, S.ab)
    g, h = split(T.abP, T.ab, G1)
    g2, h2 = split(S.abP, S.ab, G2)
    assert all(q in S.colB for q in g) and all(q in T.colB for q in g2)
    c1 = synd(T.colA, h) == 0 and synd(S.colB, g) == 0
    c2 = synd(T.colB, g2) == 0 and synd(S.colA, h2) == 0
    return c1, c2, g, h, g2, h2

def prod(x):
    m = 1
    for q in x: m *= q
    return m
