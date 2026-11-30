# Written by an AI model (m3v), not read by a person.
# Item 4 over Q at small height: same meet-in-the-middle as v4_search.py, exact integer arithmetic.
# E = Y0^2, E + al = c Y^2, and the other seven cell forms must be (rational constant) * (square in Q[S,T]);
# Y0, Y primitive integer binary forms of degree e with coefficients in [-H, H]; c in a set of squarefree integers.
import itertools, sys, math
from fractions import Fraction

def mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g): out[i + j] += x * y
    return out

def isqrt_poly(f):
    """f integer coefficients (binary form, length 2n+1). Return True if f = c * Z^2 with c rational, Z in Q[S,T]."""
    if not any(f): return False
    g = 0
    for x in f: g = math.gcd(g, x)
    f = [x // g for x in f]
    # strip leading/trailing zeros (powers of T and S) -- they must have even multiplicity
    lo = next(i for i, x in enumerate(f) if x); hi = max(i for i, x in enumerate(f) if x)
    if lo % 2 or (len(f) - 1 - hi) % 2: return False
    h = f[lo:hi + 1]
    if h[0] < 0: h = [-x for x in h]
    # primitive h must be +- square of a primitive integer polynomial (Gauss): leading coefficient a square
    a0 = math.isqrt(h[0])
    if a0 * a0 != h[0]: return False
    n = (len(h) - 1) // 2
    z = [Fraction(a0)]
    for k in range(1, n + 1):
        s = sum(z[i] * z[k - i] for i in range(1, k))
        z.append((Fraction(h[k]) - s) / (2 * z[0]))
    sq = [Fraction(0)] * (2 * n + 1)
    for i in range(n + 1):
        for j in range(n + 1): sq[i + j] += z[i] * z[j]
    return all(sq[i] == h[i] for i in range(2 * n + 1))

def forms(e, H):
    out = []
    for c in itertools.product(range(-H, H + 1), repeat=e + 1):
        if not any(c): continue
        g = 0
        for x in c: g = math.gcd(g, x)
        if g != 1: continue
        first = next(x for x in c if x)
        if first < 0: continue
        out.append(list(c))
    return out

def rank3(E, al, be):
    from sympy import Matrix
    return Matrix([E, al, be]).rank()

def run(e, H, CS):
    Fm = forms(e, H)
    sq = [mul(y, y) for y in Fm]
    hits = {}
    nconst = 0
    for Y0 in Fm:
        E = mul(Y0, Y0)
        L = []
        for c in CS:
            for ysq in sq:
                G = [c * x for x in ysq]
                R = [2 * x - y for x, y in zip(E, G)]
                if isqrt_poly(R): L.append(G)
        for G1 in L:
            for G2 in L:
                f1 = [x + y - z for x, y, z in zip(G1, G2, E)]
                if not isqrt_poly(f1): continue
                f2 = [x - y + z for x, y, z in zip(G1, G2, E)]
                if not isqrt_poly(f2): continue
                f3 = [-x + y + z for x, y, z in zip(G1, G2, E)]
                if not isqrt_poly(f3): continue
                f4 = [3 * z - x - y for x, y, z in zip(G1, G2, E)]
                if not isqrt_poly(f4): continue
                al = [x - z for x, z in zip(G1, E)]; be = [y - z for y, z in zip(G2, E)]
                rk = rank3(E, al, be)
                if rk == 1: nconst += 1; continue
                if rk == 3: key = 'CURVE (rank 3) FLAG'
                elif not any(al): key = 'al=0'
                elif not any(be): key = 'be=0'
                else: key = 'OTHER LINE FLAG'
                hits.setdefault(key, []).append((E, al, be))
    return len(Fm), nconst, hits

if __name__ == '__main__':
    CS = [1, -1, 2, -2, 3, -3, 6, -6, 5, -5, 7, -7]
    for e, H in [(1, 6), (2, 3), (3, 2)]:
        n, nc, hits = run(e, H, CS)
        print(f'Q, e={e} (d={2*e}), |coeff|<={H}, c in {CS}: {n} forms Y0; constant maps {nc}')
        if not hits: print('   no non-constant hit')
        for k, v in hits.items(): print(f'   image {k}: {len(v)} hits, e.g. E,al,be = {v[0]}')
        sys.stdout.flush()
