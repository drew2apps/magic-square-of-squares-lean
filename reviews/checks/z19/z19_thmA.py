"""z19 (AI model; not read by a person).  Theorem A of LAW_B_AND_FAMILY.md tested with my own local code at odd primes
(not exact_local): genuine Z_p points (u, v) (integers, primitive at p) at which F0, F8, FL, FU are nonzero squares in
Q_p; there the rational classes d_j with d_j gamma_j a square in Q_p (x) Q(i) are: split p: the class of the
component gamma_j(iota); inert p: p^w(gamma_j) up to sign.  Counts each implication's hypothesis and violations,
and (teeth) how often the forbidden configuration occurs at primes where Theorem A allows it."""
import math, random, collections, sys
from sympy import factorint, sqrt_mod, isprime
K = 14
def vp(x, p):
    if x == 0: return 99
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def unit(x, p): return x // p**vp(x, p)
def leg(x, p): return pow(x % p, (p - 1)//2, p) == 1
def issq(x, p): return x != 0 and vp(x, p) % 2 == 0 and leg(unit(x, p), p)
def gam(m, n, u, v):
    return [(m*v, n*u), (n*v, -m*u), ((m + n)*(u - v), (m - n)*(u + v)), ((m - n)*(u - v), (m + n)*(u + v))]
def dclass(g, p, io):
    """(valuation parity, Legendre of unit part or None for inert)"""
    a, b = g
    if p % 4 == 3: return (min(vp(a, p), vp(b, p)) % 2, None)
    c = (a + io*b) % p**K; v = vp(c, p); assert v < K - 2
    return (v % 2, leg(unit(c, p), p))
def pmsq(c, p):          # product class is +- a square
    if c[0] % 2: return False
    return True if p % 4 == 3 else c[1]
def prod(c1, c2): return ((c1[0] + c2[0]) % 2, None if c1[1] is None else (c1[1] == c2[1]))
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 2811)
st = collections.Counter(); bad = []
ratios = set()
while len(ratios) < 300:
    m = rng.randrange(3, 6000); n = rng.randrange(1, m)
    if math.gcd(m, n) == 1: ratios.add((m, n))
for (m, n) in sorted(ratios):
    X, Y = m*n, m*m - n*n
    for p in sorted(set(factorint(X)) | set(factorint(Y))):
        if p == 2 or p > 3000: continue
        io = int(sqrt_mod(-1, p**K)) if p % 4 == 1 else None
        special = [(0, 1), (1, 0), (1, 1), (1, -1)] + ([(io, 1), (-io, 1)] if io else [])
        npts = 0
        for it in range(600):
            if it % 2: u, v = rng.randrange(p**4), rng.randrange(p**4)
            else:
                u0, v0 = rng.choice(special); k = rng.randrange(1, 5)
                u, v = u0 + p**k*rng.randrange(p**3), v0 + p**k*rng.randrange(p**3)
            if u % p == 0 and v % p == 0: continue
            F = [a*a + b*b for a, b in gam(m, n, u, v)]
            if not all(issq(f, p) for f in F): continue
            if any(vp(f, p) > K - 4 for f in F): continue
            npts += 1
            d = [dclass(g, p, io) for g in gam(m, n, u, v)]
            d08, dLU = prod(d[0], d[1]), prod(d[2], d[3])
            pm = p % 8 in (1, 7)
            if vp(X, p) % 2:
                st['a1 hyp (v_p(mn) odd)'] += 1
                if d08[0]: st['a1: v_p(d0d8) odd, p=+-1 mod 8 (allowed)' if pm else 'a1 VIOLATION'] += 1
                if not pm and d08[0]: bad.append(('a1', m, n, p, u, v))
            if vp(Y, p) % 2:
                st['a2 hyp (v_p(m^2-n^2) odd)'] += 1
                if dLU[0]: st['a2: v_p(dLdU) odd, p=+-1 mod 8 (allowed)' if pm else 'a2 VIOLATION'] += 1
                if not pm and dLU[0]: bad.append(('a2', m, n, p, u, v))
            if Y % p == 0:
                st['b1 hyp (p | m^2-n^2)'] += 1
                if not pmsq(d08, p): st['b1 VIOLATION'] += 1; bad.append(('b1', m, n, p, u, v))
                st['   (teeth) dLdU not +-square at p | m^2-n^2'] += not pmsq(dLU, p)
            if X % p == 0:
                st['b2 hyp (p | mn)'] += 1
                if not pmsq(dLU, p): st['b2 VIOLATION'] += 1; bad.append(('b2', m, n, p, u, v))
                st['   (teeth) d0d8 not +-square at p | mn'] += not pmsq(d08, p)
        st['(ratio, prime) cases with a point'] += npts > 0; st['points'] += npts
for k in sorted(st): print('   %-50s %d' % (k, st[k]))
print('violations:', len(bad), bad[:5])
print('# matches' if not bad else '# DIFFERS')
