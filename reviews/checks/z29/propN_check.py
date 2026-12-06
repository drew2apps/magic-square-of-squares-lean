# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person.

Independent check of Proposition N (GOOD_PRIME.md s3.1), from the definitions; no repository code imported.

Definitions used (GOOD_PRIME.md header, tuple_descent.py docstring):
  gamma0 = m v + i n u, gamma8 = n v - i m u, gammaL = (m+n)(u-v) + i(m-n)(u+v), gammaU = (m-n)(u-v) + i(m+n)(u+v).
  The class of a Gaussian integer z of square norm: the squarefree d > 0 with d z a square in Q(i)
  (equivalently in Z[i], Z[i] being integrally closed).
  A tuple (d0, d8, dL, dU) is locally soluble at p if some primitive (u, v) in Z_p^2 makes every d_j gamma_j(u, v)
  a non-zero square in Q_p (x) Q(i).

A: the tuples of t = 1, -1 at 4:3 (exact Gaussian square roots).
B: for ratios (4,3) + M_P (a, b), the point (1,1) (resp. (-1,1)) makes d_j gamma_j a square at every p <= P:
   exact test of squares in Q_p (x) Q(i) (own code: p = 1 mod 4 by the two components, p = 3 mod 4 by the norm of the
   unit part, p = 2 by the unit part modulo (1+i)^5).  Controls: mutated tuples and mutated moduli must fail somewhere.
C: kills at good p = 1 (mod 4), P < p < 3000, by an own exact decision at good primes (enumeration of P^1(F_p),
   a vanishing component counts as adjustable, common unit class c in {1, non-residue}); compared with crt_check.txt.
"""
import math, random, sys
import numpy as np
from sympy import primerange, factorint

def gsqrt(z):
    """Exact square root in Z[i] or None."""
    X, Y = z
    R2 = X*X + Y*Y; R = math.isqrt(R2)
    if R*R != R2: return None
    if (R + X) % 2: return None
    a2, b2 = (R + X)//2, (R - X)//2
    a, b = math.isqrt(a2), math.isqrt(b2)
    if a*a != a2 or b*b != b2: return None
    for sa in (1, -1):
        for sb in (1, -1):
            w = (sa*a, sb*b)
            if (w[0]**2 - w[1]**2, 2*w[0]*w[1]) == (X, Y): return w
    return None

def sqfree_divisors(N):
    ps = list(factorint(abs(N)).keys()); out = [1]
    for p in ps: out += [x*p for x in out]
    return sorted(out)

def gclass(z):
    X, Y = z; N = X*X + Y*Y
    for d in sqfree_divisors(2*N):
        if gsqrt((d*X, d*Y)) is not None: return d
    raise ValueError('no class')

def forms_at(m, n, u, v):
    return [(m*v, n*u), (n*v, -m*u), ((m + n)*(u - v), (m - n)*(u + v)), ((m - n)*(u - v), (m + n)*(u + v))]

def vp(x, p):
    if x == 0: return 10**9
    k = 0
    while x % p == 0: x //= p; k += 1
    return k

def is_local_square(z, p):
    """Is the non-zero Gaussian integer z = X + iY a square in Q_p (x) Q(i)?"""
    X, Y = z
    assert (X, Y) != (0, 0)
    if p == 2:
        w = 0
        while (X + Y) % 2 == 0:                       # divide by 1 + i
            X, Y = (X + Y)//2, (Y - X)//2; w += 1
        if w % 2: return False
        # unit part: square iff congruent to a unit square modulo (1+i)^5 = -4(1+i); compare modulo 8 Z[i] subset? no:
        # test membership of X + iY in {s^2 (1 + (1+i)^5 k)}: enumerate s mod 8 and k mod 8 (Z[i]/(8) has 64 classes
        # and (1+i)^5 Z[i] contains 8 Z[i]).
        target = (X % 8, Y % 8)
        for s0 in range(8):
            for s1 in range(8):
                if (s0 + s1) % 2 == 0: continue
                sq = ((s0*s0 - s1*s1) % 8, (2*s0*s1) % 8)
                for k0 in range(8):
                    for k1 in range(8):
                        # (1+i)^5 = -4 - 4i;  (-4-4i)(k0 + i k1) = (-4k0 + 4k1) + i(-4k0 - 4k1)
                        e = (1 + (-4*k0 + 4*k1), (-4*k0 - 4*k1))
                        val = ((sq[0]*e[0] - sq[1]*e[1]) % 8, (sq[0]*e[1] + sq[1]*e[0]) % 8)
                        if val == target: return True
        return False
    if p % 4 == 3:
        v = min(vp(X, p), vp(Y, p))
        if v % 2: return False
        X, Y = X//p**v, Y//p**v
        return pow((X*X + Y*Y) % p, (p - 1)//2, p) == 1
    # p = 1 mod 4: the two components X +- iota Y in Z_p; precision beyond the valuation of the norm
    N = X*X + Y*Y; K = vp(N, p) + 2; Mod = p**K
    r = next(x for x in range(2, p) if (x*x + 1) % p == 0)
    for _ in range(K + 3): r = (r - (r*r + 1)*pow(2*r, -1, Mod)) % Mod
    assert (r*r + 1) % Mod == 0
    for s in (1, -1):
        c = (X + s*r*Y) % Mod
        v = vp(c, p)
        assert v < K
        if v % 2: return False
        if pow((c//p**v) % p, (p - 1)//2, p) != 1: return False
    return True

def point_ok(m, n, tau, uv, p):
    u, v = uv
    for d, z in zip(tau, forms_at(m, n, u, v)):
        if z == (0, 0): return False
        if not is_local_square((d*z[0], d*z[1]), p): return False
    return True

def M_of(P, e2=3, e5=3, e7=2):
    return 2**e2 * 5**e5 * 7**e7 * math.prod(p for p in primerange(2, P + 1) if p not in (2, 5, 7))

def nondeg(m, n):
    C = m*m + n*n
    return math.gcd(m, n) == 1 and m > n > 0 and math.isqrt(C)**2 != C and math.isqrt(2*C)**2 != 2*C

def good(m, n, p):
    return all(x % p for x in (2*m*n*(m*m - n*n), m*m + n*n, m**8 + 14*m**4*n**4 + n**8))

def allowed_good(m, n, tau, p):
    """Exact local solubility of tau at a good prime p = 1 (mod 4), by enumeration of P^1(F_p)."""
    iota = next(x for x in range(2, p) if (x*x + 1) % p == 0)
    g = next(x for x in range(2, p) if pow(x, (p - 1)//2, p) == p - 1)
    chi = np.full(p, -1, dtype=np.int8); chi[(np.arange(1, p, dtype=np.int64)**2) % p] = 1; chi[0] = 0
    t = np.arange(p + 1, dtype=np.int64)
    u = np.where(t < p, t, 1); v = np.where(t < p, 1, 0)
    mm, nn = m % p, n % p
    # alpha (coefficient of u), beta (coefficient of v) of each gamma, as Gaussian (re, im)
    coef = [((0, nn), (mm, 0)), ((0, -mm), (nn, 0)), ((mm + nn, mm - nn), (-(mm + nn), mm - nn)), ((mm - nn, mm + nn), (-(mm - nn), mm + nn))]
    res = []
    for c in (1, g):
        ok = np.ones(p + 1, dtype=bool)
        for d, (al, be) in zip(tau, coef):
            for s in (1, -1):
                a = (al[0] + s*iota*al[1]) % p; b = (be[0] + s*iota*be[1]) % p
                val = (a*u + b*v) % p
                ch = chi[(val*(c*d % p)) % p]
                ok &= (ch == 1) | (val == 0)
        res.append(bool(ok.any()))
    return any(res)

def main():
    good_all = True
    # A
    t43 = []
    for uv in ((1, 1), (-1, 1)):
        t43.append(tuple(gclass(z) for z in forms_at(4, 3, *uv)))
    print('A: tuples at 4:3 from the definition: (1,1) -> %s, (-1,1) -> %s' % tuple(t43))
    good_all &= t43 == [(2, 1, 1, 7), (2, 1, 14, 2)]
    taus = {(1, 1): (2, 1, 1, 7), (-1, 1): (2, 1, 14, 2)}
    # B
    rnd = random.Random(29)
    for P in (61, 101):
        M = M_of(P); primes = list(primerange(2, P + 1))
        pairs = [(a, b) for a in range(1, 8) for b in range(0, 8) if b <= a and nondeg(4 + M*a, 3 + M*b)][:20]
        pairs += [(a, b) for a, b in ((rnd.randrange(1, 10**6), rnd.randrange(0, 10**6)) for _ in range(200)) if b <= a and nondeg(4 + M*a, 3 + M*b)][:20]
        cases = ok = 0
        for a, b in pairs:
            m, n = 4 + M*a, 3 + M*b
            assert (m + n) % 7 == 0 and (m + n) % 49 != 0
            for p in primes:
                for uv, tau in taus.items():
                    cases += 1; ok += point_ok(m, n, tau, uv, p)
        print('B: P = %d, M has %d digits, %d ratios: %d of %d (ratio, prime, tuple) cases soluble at the point (+-1, 1)' % (P, len(str(M)), len(pairs), ok, cases))
        good_all &= ok == cases
    # controls: mutated tuples and mutated moduli
    M = M_of(61); m, n = 4 + 2*M, 3 + M
    fails = []
    for tau in ((1, 1, 1, 7), (2, 1, 1, 1), (2, 2, 1, 7), (2, 1, 1, 14), (2, 3, 1, 7)):
        bad = [p for p in primerange(2, 62) if not point_ok(m, n, tau, (1, 1), p)]
        fails.append((tau, bad))
    print('controls (mutated tuples at the point (1,1), ratio (4,3)+M(2,1)): primes where the point fails: %s' % fails)
    good_all &= all(bad for tau, bad in fails)
    for name, Mx in (('5^1', M_of(61, e5=1)), ('2^2', M_of(61, e2=2)), ('7^1', M_of(61, e7=1))):
        bads = set()
        for a, b in ((1, 0), (2, 1), (3, 1), (5, 2), (7, 3)):
            mx, nx = 4 + Mx*a, 3 + Mx*b
            if not nondeg(mx, nx): continue
            for p in (2, 5, 7):
                if not point_ok(mx, nx, taus[(1, 1)], (1, 1), p): bads.add(p)
        print('control: modulus with %s in place of the stated power: the point (1,1) fails for tau+ at %s (some of 5 ratios)' % (name, sorted(bads)))
    # C: kills at good p = 1 (4), 61 < p < 3000, at crt_check's 20 ratios
    M = M_of(61)
    pairs = [(a, b) for a in range(1, 8) for b in range(0, 8) if b <= a and nondeg(4 + M*a, 3 + M*b)][:20]
    nk = []; first = {}
    for a, b in pairs:
        m, n = 4 + M*a, 3 + M*b
        for tau in taus.values():
            kills = [p for p in primerange(62, 3000) if p % 4 == 1 and good(m, n, p) and not allowed_good(m, n, tau, p)]
            nk.append(len(kills)); first[kills[0]] = first.get(kills[0], 0) + 1
    print('C: kills at good p = 1 (4), 61 < p < 3000: between %d and %d per (ratio, tuple), mean %.1f; first kill: %s' % (
        min(nk), max(nk), sum(nk)/len(nk), ' '.join('%d:%d' % kv for kv in sorted(first.items()))))
    good_all &= (min(nk), max(nk), round(sum(nk)/len(nk), 1)) == (8, 21, 16.4) and first == {73: 20, 89: 16, 101: 2, 173: 2}
    print('# matches' if good_all else '# DIFFERS')

if __name__ == '__main__':
    main()
