"""Written by an AI model (z22), not read by a person.
Independent search (exact integer arithmetic) for seven-square configurations c, c±a, c±b, c±(a+b), c = e^2,
a, b, a+b non-zero, by Gaussian-integer enumeration of the representations 2e^2 = s^2 + t^2 (not the bundle's
brute force).  Also: per e, checks step 1 (primitive => e odd, all primes of e = 1 mod 4) on every configuration
found, and counts e <= 400 with >= 3 representations (a <= b) to compare with the bundle's '160'.
Usage: python3 -I indep_search.py N"""
import sys
from math import isqrt, gcd
from sympy import factorint

def gauss_prime(p):
    # p = 1 mod 4: return (u, v) with u^2 + v^2 = p
    for u in range(1, isqrt(p) + 1):
        v2 = p - u*u; v = isqrt(v2)
        if v*v == v2: return (u, v)
    raise ValueError(p)

def gmul(z, w): return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
def gpow(z, k):
    r = (1, 0)
    for _ in range(k): r = gmul(r, z)
    return r

def reps2e2(e):
    """all (s, t) with 0 <= s <= t, s^2 + t^2 = 2 e^2, from Gaussian factorisation"""
    f = factorint(e)
    base = [(1, 1)]  # 1 + i
    cands = [(1, 0)]
    for p, k in f.items():
        if p == 2:
            new = [gmul(z, gpow((1, 1), 2*k)) for z in cands]
        elif p % 4 == 3:
            new = [gmul(z, (p**k, 0)) for z in cands]
        else:
            u, v = gauss_prime(p); pi = (u, v); pib = (u, -v)
            new = []
            for z in cands:
                for al in range(2*k + 1):
                    new.append(gmul(z, gmul(gpow(pi, al), gpow(pib, 2*k - al))))
        cands = new
    out = set()
    for z in cands:
        g = gmul(z, (1, 1))
        t, s = abs(g[0]), abs(g[1])
        assert s*s + t*t == 2*e*e
        out.add((min(s, t), max(s, t)))
    return sorted(out)

def brute(e):
    N = 2*e*e; out = []
    for s in range(0, isqrt(N//2) + 1):
        t2 = N - s*s; t = isqrt(t2)
        if t*t == t2: out.append((s, t))
    return out

N = int(sys.argv[1])
# cross-check the enumeration against brute force for small e
for e in range(1, 1501):
    assert reps2e2(e) == brute(e), e
print('enumeration = brute force for e <= 1500')
cnt160 = sum(len(brute(e)) for e in range(1, 401) if len(brute(e)) >= 3)
print('representations over e <= 400 with >= 3 representations:', cnt160)
found = []; found_prim = []
for e in range(1, N + 1):
    R = reps2e2(e)
    if len(R) < 3: continue          # need 3 distinct |x| (x1 = x2 allowed only with 2: checked below)
    X = sorted({e*e - s*s for s, t in R if s != t})
    XS = set(X)
    for i, x1 in enumerate(X):
        for x2 in X[i:]:
            if x1 + x2 in XS:
                found.append((e, x1, x2))
for e in range(1, N + 1):   # also the case of exactly 2 representations with x1 = x2 (would be 5 squares in AP)
    R = reps2e2(e)
    if len(R) == 2:
        X = [e*e - s*s for s, t in R if s != t]
        for x1 in X:
            if 2*x1 in X: found.append((e, x1, x1))
print('seven-square configurations with e <=', N, ':', len(found), found[:10])
for (e, x1, x2) in found:
    c = e*e; vals = [c, c-x1, c+x1, c-x2, c+x2, c-x1-x2, c+x1+x2]
    g = 0
    for v in vals: g = gcd(g, v)
    print(' e=%d x1=%d x2=%d gcd=%d factor(e)=%s' % (e, x1, x2, g, factorint(e)))
