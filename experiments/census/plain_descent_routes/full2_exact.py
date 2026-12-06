#!/usr/bin/env python3
"""X9: exact full 2-descent on y^2 = x(x - e2)(x - e3) over Q (own code, no PARI ellrank).

The 2-Selmer group is the set of classes (d1, d2) (d1 over signed products of primes of e2 e3, d2 of e2 (e2 - e3);
the same parametrisation as lean_rank's RankZeroGen) such that at every bad place there is x in Q_v, x not in
{0, e2, e3}, with  x in d1 Q_v*^2,  x - e2 in d2 Q_v*^2,  x - e3 in d1 d2 Q_v*^2.  (Points of order 2 have the images
given by continuity; they are limits of other points, so leaving them out does not change the local image.)
Local test at p: x = d1 u^2, u = p^j w (w a unit); for j outside a window the two values are p-adically constant
(handled by the window with margin); inside, a refinement on w mod p^k with two simultaneous square conditions;
an undecided branch at the depth cap counts as soluble, so the Selmer bound can only come out too large.
Real place: sign conditions.  Output: the Selmer classes and, for each excluded class, the place that excludes it.

Written by an AI model (X9), not read by a person.

usage: python3 full2_exact.py e2 e3
"""
import sys, itertools, json, time
from sympy import factorint, legendre_symbol

def val(x, p):
    if x == 0: return 10**9
    v = 0
    while x % p == 0:
        x //= p; v += 1
    return v

def is_sq_Qp(c, p):
    if c == 0: return False
    v = val(c, p)
    if v % 2: return False
    u = c // p ** v
    if p == 2: return u % 8 == 1
    return legendre_symbol(u % p, p) == 1

def classes(S):
    out = []
    for k in range(len(S) + 1):
        for c in itertools.combinations(S, k):
            d = 1
            for p in c: d *= p
            out.append(d)
    return out + [-d for d in out]

MAXK = 30
undec = [0]

def poly_shift(coeffs, w0, p, k):
    # coeffs of g(z) = sum coeffs[i] (w0 + p^k z)^i for i = 0..2 (quadratics in w)
    c0, c1, c2 = coeffs
    return [c0 + c1 * w0 + c2 * w0 * w0, (c1 + 2 * c2 * w0) * p ** k, c2 * p ** (2 * k)]

def status(g, p):
    """For g(z) on z in Z_p: 'sq' if g(0) is a nonzero square (witness), 'non' if g(z) has constant nonsquare class
    on the whole class, 'zero' if g(0) == 0, else None (refine)."""
    c0 = g[0]
    if c0 == 0: return 'zero'
    if is_sq_Qp(c0, p): s0 = 'sq'
    else: s0 = 'non'
    v0 = val(c0, p)
    mu = min((val(c, p) for c in g[1:] if c != 0), default=10**9)
    if v0 < mu and (p != 2 or mu - v0 >= 3):
        return 'const-' + s0
    return s0 if s0 == 'sq' else None

def search(G1, G2, p, w0, k):
    """exists w = w0 + p^k z (z in Z_p), w a unit, with G1(w), G2(w) both nonzero squares in Q_p?"""
    g1 = poly_shift(G1, w0, p, k); g2 = poly_shift(G2, w0, p, k)
    if k >= 1 and w0 % p == 0: return False          # w must be a unit
    s1, s2 = status(g1, p), status(g2, p)
    if s1 in ('sq', 'const-sq') and s2 in ('sq', 'const-sq') and k >= 1:
        return True
    if s1 == 'const-non' or s2 == 'const-non':
        return False
    if k >= MAXK:
        undec[0] += 1; return True
    return any(search(G1, G2, p, w0 + j * p ** k, k + 1) for j in range(p))

def qp_class(c, p):
    """class of a nonzero rational integer c in Q_p*/Q_p*^2 for odd p: (v mod 2, Legendre symbol of the unit part)"""
    v = val(c, p); u = c // p ** v
    return (v % 2, legendre_symbol(u % p, p))

def mulcls(a, b, p):
    return ((a[0] + b[0]) % 2, a[1] * b[1])

FAST = [0]
def local_ok(e2, e3, d1, d2, p):
    if p != 2:
        # For odd p, #E(Q_p)/2E(Q_p) = #E(Q_p)[2] = 4.  If the images of the four 2-torsion points are four different
        # classes, they are the whole local image (exact).
        imgs = {(qp_class(1, p), qp_class(1, p)), (qp_class(e2 * e3, p), qp_class(-e2, p)),
                (qp_class(e2, p), qp_class(e2 * (e2 - e3), p)), (qp_class(e3, p), qp_class(e3 - e2, p))}
        if len(imgs) == 4:
            FAST[0] += 1
            return (qp_class(d1, p), qp_class(d2, p)) in imgs
        if p > 2000:
            undec[0] += 1; return True
    return local_ok_search(e2, e3, d1, d2, p)

def local_ok_search(e2, e3, d1, d2, p):
    J = max(val(e2, p), val(e3, p), val(e2 - e3, p)) + 4
    for j in range(-J, J + 1):
        # x = d1 p^{2j} w^2.  Multiply by p^{2J'} (a square) to make it integral: X = d1 p^{2j+2J} w^2, E_i p^{2J}
        sc = 2 * J
        a = d1 * p ** (2 * j + sc)
        G1 = [-d2 * e2 * p ** sc, 0, d2 * a]          # d2 (x - e2) p^{2J}  must be a square
        G2 = [-d1 * d2 * e3 * p ** sc, 0, d1 * d2 * a]  # d1 d2 (x - e3) p^{2J} must be a square
        if search(G1, G2, p, 0, 0):
            return True
    # |j| > J: x - e_i has the class of x (j << 0) or of -e_i (j >> 0); x itself has class d1 by construction
    big = is_sq_Qp(d2 * d1, p) and is_sq_Qp(d1 * d2 * d1, p)
    small = is_sq_Qp(-d2 * e2, p) and is_sq_Qp(-d1 * d2 * e3, p)
    return big or small

def real_ok(e2, e3, d1, d2):
    # exists real x not in {0,e2,e3} with sign(x) = sign(d1), sign(x - e2) = sign(d2), sign(x - e3) = sign(d1 d2)
    pts = sorted({0, e2, e3})
    tests = [pts[0] - 1] + [(pts[i] + pts[i + 1]) / 2 for i in range(len(pts) - 1)] + [pts[-1] + 1]
    for x in tests:
        if (x > 0) == (d1 > 0) and (x - e2 > 0) == (d2 > 0) and (x - e3 > 0) == (d1 * d2 > 0):
            return True
    return False

def selmer(e2, e3, verbose=True):
    S1 = sorted(factorint(abs(e2 * e3))); S2 = sorted(factorint(abs(e2 * (e2 - e3))))
    places = sorted(set(S1) | set(S2) | {2})
    sel, excl = [], {}
    t0 = time.time()
    # order places by cost (small primes first)
    for d1 in classes(S1):
        for d2 in classes(S2):
            if not real_ok(e2, e3, d1, d2):
                excl[(d1, d2)] = 'inf'; continue
            bad = None
            for p in places:
                if not local_ok(e2, e3, d1, d2, p):
                    bad = p; break
            if bad is None: sel.append((d1, d2))
            else: excl[(d1, d2)] = bad
    if verbose:
        by = {}
        for v in excl.values(): by[str(v)] = by.get(str(v), 0) + 1
        print('e2=%d e3=%d: classes %d, Selmer %d: %s; excluded by place: %s; undecided branches %d; %.1fs' % (
            e2, e3, len(sel) + len(excl), len(sel), sel, by, undec[0], time.time() - t0), flush=True)
    return sel, excl

if __name__ == '__main__':
    if sys.argv[1] == '--test':
        import random, cypari2
        pari = cypari2.Pari(); random.seed(3); agree = 0; n = 0
        for _ in range(40):
            e2 = random.randint(-80, 80); e3 = random.randint(-80, 80)
            if e2 == 0 or e3 == 0 or e2 == e3: continue
            sel, _ = selmer(e2, e3, verbose=False)
            E = pari.ellinit([0, -(e2 + e3), 0, e2 * e3, 0]); rk = pari.ellrank(E)
            dimsel = len(sel).bit_length() - 1
            n += 1; agree += (dimsel - 2 == int(rk[1]) + int(rk[2]))
            if dimsel - 2 < int(rk[0]): print('BELOW RANK', e2, e3, sel, rk)
        print('test: %d curves, own dim Sel2 - 2 == PARI R+s on %d' % (n, agree))
        sys.exit(0)
    e2, e3 = int(sys.argv[1]), int(sys.argv[2])
    sel, excl = selmer(e2, e3)
    print(json.dumps(dict(e2=e2, e3=e3, selmer=sel, excluded={'%d,%d' % k: v for k, v in excl.items()})))
