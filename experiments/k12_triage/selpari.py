# Written by an AI model (k12), not read by a person.
"""Glue: PARI (untrusted) for isogeny classes and K(S,2) generators; sel2.py (exact) for the Selmer bound."""
import math, sys, os
sys.set_int_max_str_digits(0)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import cypari2
import sel2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)

def sqfree(D):
    s = 1 if D > 0 else -1
    n = abs(D); f = 1
    fac = pari.factor(n)
    D0 = s
    for i in range(len(fac[0])):
        p, e = int(fac[0][i]), int(fac[1][i])
        f *= p ** (e // 2)
        if e % 2: D0 *= p
    return D0, f

def xform(ai):
    """a short model y^2 = x(x^2 + a x + b) of the curve [a1,a2,a3,a4,a6] (2-torsion point moved to 0), all rational roots"""
    a1, a2, a3, a4, a6 = [int(t) for t in ai]
    b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
    P = pari(f'x^3 + {b2}*x^2 + {8*b4}*x + {16*b6}')
    roots = [int(r) for r in pari.nfroots(pari('x'), P)] if False else [int(-pari.polcoef(fct, 0)) for fct in pari.factor(P)[0] if pari.poldegree(fct) == 1]
    out = []
    for e in roots:
        a = 3 * e + b2; b = 3 * e * e + 2 * b2 * e + 8 * b4
        out.append((a, b))
    return out

def kgens(a, b):
    """generators of a group containing K(S,2), S = primes of 2bD (PARI's S-units, S enlarged until Cl_S is odd)"""
    D = a * a - 4 * b
    S = sel2.primes_of(2 * b * D)
    if sel2.is_square_int(D):
        r0 = math.isqrt(D)
        G = []
        for q in [-1] + S:
            for (u1, u2) in ((q, 1), (1, q)):
                G.append((Fr(u1 + u2, 2), Fr(u1 - u2, 2 * r0)))
        return G, []
    D0, f = sqfree(D)
    bnf = pari.bnfinit(pari(f'y^2 - ({D0})'), 1)
    extra = []
    q = 3
    while True:
        ideals = []
        for p in S + extra:
            for P in pari.idealprimedec(bnf, p): ideals.append(P)
        su = pari.bnfsunit(bnf, ideals)
        cyc = [int(c) for c in su[4][1]]
        if all(c % 2 for c in cyc): break
        while q in S or q in extra: q = int(pari.nextprime(q + 1))
        extra.append(q); q = int(pari.nextprime(q + 1))
    elts = list(su[0]) + list(bnf.bnf_get_fu()) + [bnf.bnf_get_tu()[1]]
    G = []
    for el in elts:
        pol = pari.lift(pari.nfbasistoalg(bnf, el)) if not str(el).startswith('Mod') else pari.lift(el)
        c0 = Fr(str(pari.polcoef(pol, 0, 'y'))); c1 = Fr(str(pari.polcoef(pol, 1, 'y')))
        # y = sqrt(D0) = w / f
        G.append((c0, c1 / f))
    return G, extra

def sel_dim(a, b, seed=1):
    G, extra = kgens(a, b)
    d, ker, places = sel2.selmer(a, b, G, extra, seed)
    D = a * a - 4 * b
    t2 = 2 if sel2.is_square_int(D) else 1
    return d, t2, len(G), places

if __name__ == '__main__':
    for A, B in [(2289517201409088004, 1384466520307932706250913766056326404), (3729952748, 286616173619549764)]:
        print(sel_dim(A, B))
