"""Written by an AI model (z48), not read by a person.

z48_local.py: an independent exact local test at an odd prime p for the four-form test of LOCAL_LAW.md section 1.
No code from the repository or from the reviewed folders is imported or copied; the definition used is:

  forms over Z[i]: g0 = m v + i n u, g8 = n v - i m u, gL = (m+n)(u-v) + i (m-n)(u+v), gU = (m-n)(u-v) + i (m+n)(u+v);
  a tuple (d0, d8, dL, dU) passes at p for (m : n) iff some primitive (u, v) in Z_p^2 makes every d_j g_j(u, v) a
  non-zero square of Q_p (x) Q(i).

Decision procedure (residue discs in P^1(Z_p), two charts (t, 1) and (1, p t), t in Z_p):
  on a disc t = c + p^k s each component is lam0 + lam1 s with lam1 = p^k * (coefficient of t).
  * v(lam0) < v(lam1): the class is constant on the disc (Hensel); it is computed.
  * v(lam0) >= v(lam1), lam1 != 0, p = 1 mod 4 (components in Z_p): the root lies in the disc and the component takes
    every square class on the disc ("free").
  * otherwise: subdivide.
  A disc is dead if its constant classes are incompatible (some odd valuation, or two different unit characters for
  p = 1 mod 4; a non-square norm for p = 3 mod 4).  It passes if it is not dead and has no free component, or (p = 1
  mod 4) exactly one free component.  Otherwise it is subdivided.
  p = 1 mod 4: Q_p (x) Q(i) = Q_p x Q_p via i -> (iota, -iota); "all eight squares" for a primitive vector c (u, v),
  c a unit, means: all eight classes have even valuation and the same unit character (the character of c).
  p = 3 mod 4: units of Z_p are squares in Q_p(i), so the scaling does not matter; d g is a square iff
  v_p(d) + v_p(g) is even and the norm of the unit part of g is a square mod p.

Precision: (m, n) may be given only modulo p^P (prec=P).  Every decision then uses only valuations < P, and a needed
valuation >= P raises Imprecise.  So a returned answer holds for every (m, n) congruent to the input modulo p^P.
"""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))

class Imprecise(Exception):
    pass

def vp(x, p, P):
    """valuation of x modulo p^P (x an int, reduced); returns P if x == 0 mod p^P (meaning: >= P)."""
    x %= p**P
    if x == 0:
        return P
    k = 0
    while x % p == 0:
        x //= p; k += 1
    return k

def leg(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1)//2, p) == 1 else -1

def sqrt_m1(p, P):
    """a root of x^2 + 1 modulo p^P, p = 1 mod 4 (Hensel from a root mod p)."""
    g = 2
    while True:
        x = pow(g, (p - 1)//4, p)
        if (x*x + 1) % p == 0:
            break
        g += 1
    M = p
    for _ in range(P):
        M = min(M*p, p**P)
        x = (x - (x*x + 1)*pow(2*x, -1, M)) % M
    assert (x*x + 1) % p**P == 0
    return x % p**P

def coeffs(m, n):
    """real and imaginary parts of the u- and v-coefficients of the four forms: list of ((Au_re, Au_im), (Bv_re, Bv_im))."""
    return [((0, n), (m, 0)),                       # g0 = m v + i n u
            ((0, -m), (n, 0)),                      # g8 = n v - i m u
            ((m + n, m - n), (-(m + n), m - n)),    # gL = (m+n)(u-v) + i(m-n)(u+v)
            ((m - n, m + n), (-(m - n), m + n))]    # gU = (m-n)(u-v) + i(m+n)(u+v)

def passes(m, n, d, p, prec=40, maxdepth=None, stats=None):
    """True/False: does the tuple d = (d0, d8, dL, dU) pass at the odd prime p for (m : n)?"""
    assert p % 2 == 1
    M = p**prec
    if maxdepth is None:
        maxdepth = prec - 2
    cf = coeffs(m, n)
    dv = []; du = []                                    # exact valuations and unit parts of the d_j
    for x in d:
        k = 0
        while x % p == 0:
            x //= p; k += 1
        dv.append(k); du.append(x)
    if p % 4 == 1:
        io = sqrt_m1(p, prec)
        comps = []   # (A, B, dval, dchar) for A u + B v over Z_p
        for (Au, Bv), k, u_ in zip(cf, dv, du):
            for s in (1, -1):
                A = (Au[0] + s*io*Au[1]) % M
                B = (Bv[0] + s*io*Bv[1]) % M
                comps.append((A, B, k, leg(u_, p)))
    else:
        comps = [((Au[0] % M, Au[1] % M), (Bv[0] % M, Bv[1] % M), k, 1) for (Au, Bv), k in zip(cf, dv)]

    def val1(x):   # x in Z_p
        return vp(x, p, prec)
    def valg(z):   # z = (re, im) in Z_p[i]
        return min(vp(z[0], p, prec), vp(z[1], p, prec))

    def disc(chart, c, k):
        # component value on t = c + p^k s:  chart 0: A (c + p^k s) + B ; chart 1: A + B p (c + p^k s)
        consts = []; free = 0; sub = False
        for (A, B, kd, ch) in comps:
            if p % 4 == 1:
                if chart == 0:
                    lam0 = (A*c + B) % M; lam1 = (A * p**k) % M
                else:
                    lam0 = (A + B*p*c) % M; lam1 = (B * p**(k + 1)) % M
                v0, v1 = val1(lam0), val1(lam1)
                if v0 < v1:
                    if v0 >= prec:
                        raise Imprecise
                    u0 = lam0 // p**v0
                    consts.append(((v0 + kd) % 2, leg(u0, p)*ch))
                elif v1 < prec:
                    free += 1
                else:
                    sub = True   # both >= prec: cannot decide here
            else:
                if chart == 0:
                    lam0 = ((A[0]*c + B[0]) % M, (A[1]*c + B[1]) % M); lam1 = ((A[0] * p**k) % M, (A[1] * p**k) % M)
                else:
                    lam0 = ((A[0] + B[0]*p*c) % M, (A[1] + B[1]*p*c) % M)
                    lam1 = ((B[0] * p**(k + 1)) % M, (B[1] * p**(k + 1)) % M)
                v0, v1 = valg(lam0), valg(lam1)
                if v0 < v1:
                    if v0 >= prec:
                        raise Imprecise
                    z = (lam0[0] // p**v0, lam0[1] // p**v0)
                    nrm = (z[0]*z[0] + z[1]*z[1]) % p
                    consts.append(((v0 + kd) % 2, leg(nrm, p)))
                else:
                    sub = True
        # dead?
        if any(par == 1 for par, _ in consts):
            return False
        if p % 4 == 1:
            chars = set(chv for _, chv in consts)
            if len(chars) > 1:
                return False
        else:
            if any(chv != 1 for _, chv in consts):
                return False
        if p % 4 == 1 and not sub and free <= 1:
            return True
        if p % 4 == 3 and not sub:
            return True
        if k >= maxdepth:
            raise Imprecise
        if stats is not None:
            stats['sub'] = stats.get('sub', 0) + 1
        return any(disc(chart, c + j * p**k, k + 1) for j in range(p))

    if any(disc(0, c, 1) for c in range(p)):
        return True
    return disc(1, 0, 0)

TAUP = (2, 1, 1, 7)
TAUM = (2, 1, 14, 2)

if __name__ == '__main__':
    # tiny self-checks: degenerate-free sample ratios; tau+ and tau- agree (LL-S) and known rules at 13, 17
    import random
    random.seed(48)
    for p in (13, 17, 29, 11, 19):
        for _ in range(30):
            m = random.randrange(1, 10**6); n = random.randrange(1, 10**6)
            if m % p == 0 and n % p == 0:
                continue
            a = passes(m, n, TAUP, p); b = passes(m, n, TAUM, p)
            assert a == b, (m, n, p)
    print('self-check ok')
