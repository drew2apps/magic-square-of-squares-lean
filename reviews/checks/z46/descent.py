#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Own 2-descents, exact arithmetic (Python integers / Fractions), written for review z46 without reading X9's
isog.py / full2_*.py.  PARI (cypari2) is used only to factor integers (each prime then checked with isprime) and,
in the tests, for comparison (ellrank).

1. qp_square(q, p): is the nonzero rational q a square in Q_p (p prime) / in R (p = 0)?
2. soluble(f, p): does y^2 = f(x) (f an integer binary quartic, given as [f0, f1, f2, f3, f4], f(x) = sum f_i x^i,
   the point at infinity included as the form's value (1, 0)) have a Q_p-point?  Disc refinement: on
   x0 + p^k Z_p write f(x0 + p^k t) = sum_j c_j p^{jk} t^j (c_j = f^(j)(x0)/j! in Z); if c_0 = 0 or c_0 is a
   p-adic square: soluble; if v(c_0) > 2 v(c_1) and v(c_0) - v(c_1) >= k: a root in the disc (Hensel): soluble;
   if v(c_j) + jk >= v(c_0) + e for all j >= 1 (e = 1 for odd p, 3 for p = 2), f/c_0 is in 1 + p^e Z_p on the
   disc, so the square class is constant: insoluble on the disc (c_0 not a square); otherwise split the disc.
   x outside Z_p: z = 1/x in pZ_p with the reversed form.  Real place: lc > 0, or a real root, or insoluble.
3. isogeny_selmer(a, b): Sel^phi for E: y^2 = x(x^2 + a x + b): the squarefree d | b (signed) with
   N^2 = d M^4 + a M^2 e^2 + (b/d) e^4 soluble at every p | 2 b (a^2 - 4b) and at R.  Returns the list of d,
   with, for every excluded d, the first place that excludes it.
4. full_selmer(e1, e2, e3): the 2-Selmer group of y^2 = (x - e1)(x - e2)(x - e3) as a subgroup of
   (Q*/Q*^2)^2 via P -> (x - e1, x - e2): local images W_p at p in S = {primes of 2 (ei - ej)} and R spanned by the
   images of actual local points (x rational, f(x) a square in Q_p, exact test) until W_p has its known order
   (4 at odd p, 8 at 2, 2 at R with three real roots); then F_2 linear algebra.
"""
import random, sys
from fractions import Fraction as Fr
from math import isqrt
import cypari2
pari = cypari2.Pari()
pari.allocatemem(10**9)


def vp(n, p):
    n = abs(n); assert n != 0
    k = 0
    while n % p == 0: n //= p; k += 1
    return k


def qp_square(q, p):
    q = Fr(q); assert q != 0
    if p == 0: return q > 0
    num, den = q.numerator, q.denominator
    v = vp(num, p) - vp(den, p)
    if v % 2: return False
    u = Fr(num, p**vp(num, p)) / Fr(den, p**vp(den, p))   # unit
    un, ud = u.numerator, u.denominator
    if p == 2:
        return (un * pow(ud, -1, 8)) % 8 == 1
    return pow((un * pow(ud, -1, p)) % p, (p - 1)//2, p) == 1


def primes_of(n):
    n = abs(int(n))
    if n <= 1: return []
    f = pari.factor(n)
    ps = [int(x) for x in f[0]]
    for p in ps: assert pari.isprime(p)
    return ps


def taylor(f, x0):
    """coefficients c_j of f(x0 + h) in h, f integer list low-first; exact integers."""
    c = []
    cur = list(f)
    j = 0
    while cur:
        val = 0
        for a in reversed(cur): val = val*x0 + a
        c.append(val)
        j += 1
        cur = [i*cur[i] for i in range(1, len(cur))]
    # c[j] = f^(j)(x0); divide by j!
    out = []
    fact = 1
    for j, val in enumerate(c):
        if j > 0: fact *= j
        assert val % fact == 0
        out.append(val // fact)
    return out


INF = 10**9


def v_(n, p):
    return INF if n == 0 else vp(n, p)


def disc_soluble(f, p, x0, k, depth=0):
    if depth > 400: raise RuntimeError('no termination')
    c = taylor(f, x0)
    c0 = c[0]
    if c0 == 0: return ('root', x0, k)
    if qp_square(c0, p): return ('square', x0, k)
    lam = vp(c0, p)
    mu = v_(c[1], p) if len(c) > 1 else INF
    if mu < INF and lam > 2*mu and lam - mu >= k: return ('hensel', x0, k)
    e = 1 if p != 2 else 3
    if all(v_(c[j], p) + j*k >= lam + e for j in range(1, len(c))):
        return None
    for j in range(p):
        r = disc_soluble(f, p, x0 + j*p**k, k + 1, depth + 1)
        if r: return r
    return None


def soluble(f, p):
    """f = [f0, f1, f2, f3, f4] integer binary quartic (f4 may be 0), y^2 = f(x, 1)."""
    f = [int(a) for a in f]
    assert len(f) == 5
    if p == 0:
        if f[4] > 0: return ('lc>0',)
        if f[4] == 0: return ('root at inf',)
        import sympy as sp
        X = sp.symbols('X')
        P = sp.Poly(sum(f[i]*X**i for i in range(5)), X)
        if P.count_roots() > 0: return ('real root',)
        return None
    r = disc_soluble(f, p, 0, 0)
    if r: return r
    F = list(reversed(f))           # z^4 f(1/z)
    r = disc_soluble(F, p, 0, 1)
    if r: return ('inf',) + r
    return None


def squarefree_divisors_signed(ps):
    out = []
    for mask in range(1 << len(ps)):
        d = 1
        for i, p in enumerate(ps):
            if mask >> i & 1: d *= p
        out += [d, -d]
    return out


def isogeny_selmer(a, b, verbose=False):
    a, b = int(a), int(b)
    disc = a*a - 4*b
    assert b != 0 and disc != 0
    pb = primes_of(b)
    places = sorted(set(primes_of(2*b*disc))) + [0]
    sel, excl = [], {}
    for d in squarefree_divisors_signed(pb):
        assert b % d == 0
        f = [b // d, 0, a, 0, d]
        bad = None
        for p in places:
            if not soluble(f, p):
                bad = p; break
        if bad is None: sel.append(d)
        else: excl[d] = bad
    return sel, excl


# ---------------------------------------------------------------- full 2-descent by local images
def loc_vec(q, p):
    """class of q in Q_p*/Q_p*^2 as a tuple of bits."""
    q = Fr(q); assert q != 0
    if p == 0: return (1 if q < 0 else 0,)
    num, den = q.numerator, q.denominator
    v = vp(num, p) - vp(den, p)
    u = Fr(num, p**vp(num, p)) / Fr(den, p**vp(den, p))
    un = (u.numerator * pow(u.denominator, -1, 8 if p == 2 else p))
    if p == 2:
        un %= 8
        return (v % 2, 1 if un % 4 == 3 else 0, 1 if un in (3, 5) else 0)
    un %= p
    return (v % 2, 0 if pow(un, (p - 1)//2, p) == 1 else 1)


def kummer(x, e):
    e1, e2, e3 = e
    x = Fr(x)
    A = x - e1 if x != e1 else Fr((e1 - e2)*(e1 - e3))
    B = x - e2 if x != e2 else Fr((e2 - e1)*(e2 - e3))
    return A, B


def span_add(basis, vec):
    """basis: dict pivot -> int vector (F2, as python int).  Returns True if vec was new."""
    for piv in sorted(basis, reverse=True):
        if vec >> piv & 1: vec ^= basis[piv]
    if vec == 0: return False
    basis[vec.bit_length() - 1] = vec
    return True


def bits_to_int(bits):
    x = 0
    for i, b in enumerate(bits): x |= b << i
    return x


def local_image(e, p, rng, target):
    """W_p as a set of F2 vectors (ints) of length 2*k_p; generated by images of Q_p-points with rational x."""
    e1, e2, e3 = e
    f = lambda x: (x - e1)*(x - e2)*(x - e3)
    basis = {}
    pts = []
    def try_x(x):
        x = Fr(x)
        if x in (e1, e2, e3):
            ok = True
        else:
            val = f(x)
            ok = qp_square(val, p)
        if ok:
            A, B = kummer(x, e)
            vec = bits_to_int(loc_vec(A, p) + loc_vec(B, p))
            if span_add(basis, vec): pts.append(x)
    for x in (e1, e2, e3): try_x(x)
    tries = 0
    q = p if p else 2
    while len(basis) < target:
        tries += 1
        if tries > 200000: raise RuntimeError('local image not reached at %s' % p)
        kind = rng.random()
        j = rng.randint(0, 12)
        w = rng.randint(-q**6, q**6)
        if kind < 0.3:
            x = Fr(rng.choice((e1, e2, e3))) + Fr(w) * Fr(q)**j
        elif kind < 0.6:
            x = Fr(w, 1) / Fr(q)**(2*j) if w else Fr(1)
        else:
            x = Fr(rng.randint(-10**6, 10**6)) * Fr(q)**rng.randint(-4, 4) + rng.choice((e1, e2, e3))
        try_x(x)
    # the full subgroup spanned
    vecs = [0]
    for piv, b in basis.items():
        vecs = vecs + [v ^ b for v in vecs]
    return set(vecs), pts


def full_selmer(e1, e2, e3, seed=1):
    e = (int(e1), int(e2), int(e3))
    rng = random.Random(seed)
    S = sorted(set(primes_of(2*(e[0] - e[1])*(e[0] - e[2])*(e[1] - e[2]))))
    places = S + [0]
    gens = [-1] + S               # generators of Q(S,2)
    # global group G = Q(S,2)^2; basis vectors: (g, 1) and (1, g)
    images = {}
    for p in places:
        k = 1 if p == 0 else (3 if p == 2 else 2)
        target = 1 if p == 0 else (3 if p == 2 else 2)
        W, pts = local_image(e, p, rng, target)
        assert len(W) == 2**target
        images[p] = (k, W, pts)
    # brute force over G is 2^(2 len(gens)); use linear algebra: condition loc_p(g) in W_p
    # represent the quotient map: for each p choose a complement; simpler: test membership via a basis of
    # the annihilator.  Build for each p a list of linear functionals (ints) whose common kernel is W_p.
    def annihilator(W, dim):
        out = []
        for a in range(1, 1 << dim):
            if all(bin(a & w).count('1') % 2 == 0 for w in W): out.append(a)
        # keep a basis
        basis = {}
        res = []
        for a in out:
            if span_add(basis, a): res.append(a)
        return res
    functionals = []          # (p, functional on the 2k_p local bits)
    for p in places:
        k, W, _ = images[p]
        for a in annihilator(W, 2*k): functionals.append((p, a))
    ngen = 2*len(gens)
    # matrix: rows = functionals, columns = global generators
    def gvec(idx):
        g = gens[idx % len(gens)]
        first = idx < len(gens)
        return g, first
    cols = []
    for idx in range(ngen):
        g, first = gvec(idx)
        col = 0
        for r, (p, a) in enumerate(functionals):
            k = 1 if p == 0 else (3 if p == 2 else 2)
            lv = bits_to_int(loc_vec(g, p))
            vec = lv if first else lv << k
            if bin(a & vec).count('1') % 2: col |= 1 << r
        cols.append(col)
    # kernel of the map F2^ngen -> F2^rows
    # Gaussian elimination on columns
    kernel = []
    basis = {}   # pivot -> (colvec, combination)
    for idx in range(ngen):
        vec, comb = cols[idx], 1 << idx
        for piv in sorted(basis, reverse=True):
            if vec >> piv & 1:
                vec ^= basis[piv][0]; comb ^= basis[piv][1]
        if vec == 0: kernel.append(comb)
        else: basis[vec.bit_length() - 1] = (vec, comb)
    def elt(comb):
        d1 = d2 = 1
        for idx in range(ngen):
            if comb >> idx & 1:
                g, first = gvec(idx)
                if first: d1 *= g
                else: d2 *= g
        return d1, d2
    sel = [(1, 1)]
    for kv in kernel:
        sel = sel + [(a*elt(kv)[0], b*elt(kv)[1]) for (a, b) in sel]
    def sqf(x):
        sg = -1 if x < 0 else 1; x = abs(x)
        out = 1
        for p in primes_of(x):
            if vp(x, p) % 2: out *= p
        return sg*out
    sel = sorted(set((sqf(a), sqf(b)) for a, b in sel))
    # independent re-verification of every Selmer element at every place, directly from W_p
    for (d1, d2) in sel:
        for p in places:
            k, W, _ = images[p]
            assert bits_to_int(loc_vec(d1, p) + loc_vec(d2, p)) in W
    return dict(S=S, dim=len(kernel), sel=sel, local_points={p: [str(x) for x in images[p][2]] for p in places})


def torsion_images(e1, e2, e3):
    e = (e1, e2, e3)
    out = [(1, 1)]
    for x in e:
        A, B = kummer(x, e)
        out.append((A, B))
    return out


if __name__ == '__main__':
    pass
