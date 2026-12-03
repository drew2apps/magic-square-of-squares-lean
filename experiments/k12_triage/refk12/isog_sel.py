# Written by an AI model (refk12), not read by a person.
"""Exact LOWER bound for dim_F2 Sel^2(E/Q), E : y^2 = x(x^2 + a x + b), through the 2-isogeny phi : E -> E',
E' : y^2 = x(x^2 + A x + B), A = -2a, B = a^2 - 4b.  No code shared with k12; no PARI (sympy only to factor).

Exact sequence (Galois cohomology of 0 -> E[phi] -> E[2] -> E'[phihat] -> 0, restricted to Selmer groups):
  0 -> E'(Q)[phihat]/phi(E(Q)[2]) -> Sel^phi(E) -> Sel^2(E) -> Sel^phihat(E'),
and the image of Sel^2(E) in Sel^phihat(E') contains delta(E(Q)) = alpha(E(Q)), alpha(x, y) = x (alpha(T) = b).
Hence  dim Sel^2(E) >= dim Sel^phi(E) - eps + dim alpha(E(Q)),  eps = 1 if E(Q)[2] = Z/2, 0 if (Z/2)^2.

Sel^phi(E) is the set of d in <-1, primes of B> (classes mod squares) such that at every place v the class of d
lies in the image of E'(Q_v) under x (and B for the point (0,0)).  We replace that local image by the span L_v of
SAMPLED classes x(P) of points P of E'(Q_v) (each certified by an exact square test of x(x^2+Ax+B) in Q_v); L_v is
a subgroup of the true local image, so {d : d in L_v for all v} is a subgroup of Sel^phi(E): a lower bound.
The places used: infinity and every prime of 2bB (at any other prime the condition holds for every d in the group).
alpha(E(Q)) is bounded below by the span of alpha of rational points that are checked on E exactly."""
import math, random, sys
from fractions import Fraction as Fr
import sympy

def vp(p, n):
    n = abs(n); v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

def is_sq_Qp(p, z):
    """exact: is the nonzero rational z a square in Q_p ?"""
    z = Fr(z)
    if z == 0: return False
    nu, de = z.numerator, z.denominator
    v = vp(p, nu) - vp(p, de)
    if v % 2: return False
    u = (nu // p ** vp(p, nu)) * (de // p ** vp(p, de))
    if p == 2: return u % 8 == 1
    return pow(u % p, (p - 1) // 2, p) == 1

def is_sq_R(z): return Fr(z) > 0

def primes_of(n):
    return sorted(sympy.factorint(abs(n)).keys()) if abs(n) > 1 else []

def sqfree_signed(z, S):
    """vector over F_2 of the class of the rational z in <-1, S> (None if a prime outside S has odd valuation)"""
    z = Fr(z)
    v = 1 if z < 0 else 0
    nu, de = abs(z.numerator), z.denominator
    for i, p in enumerate(S):
        e = vp(p, nu) - vp(p, de)
        if e % 2: v |= 1 << (i + 1)
        nu //= p ** vp(p, nu); de //= p ** vp(p, de)
    # remaining part must be a square for the class to lie in <-1,S>
    for t in (nu, de):
        r = math.isqrt(t)
        if r * r != t: return None
    return v

# ---- local square classes of Q_v as F_2 vectors ----
def loc_vec(v, z):
    """class of z != 0 in Q_v*/Q_v*^2 as a bit vector: v = 0 (R): [sign]; p odd: [val, unit nonres]; p = 2:
    [val, u = 3 mod 4, u = +-3 mod 8 (i.e. u mod 8 in {3,5})]"""
    z = Fr(z)
    if v == 0: return 1 if z < 0 else 0
    nu, de = z.numerator, z.denominator
    e = vp(v, nu) - vp(v, de)
    u = (nu // v ** vp(v, nu)) * (de // v ** vp(v, de))
    if v == 2:
        u8 = u % 8
        return (e & 1) | ((1 if u8 in (3, 7) else 0) << 1) | ((1 if u8 in (3, 5) else 0) << 2)
    nr = 0 if pow(u % v, (v - 1) // 2, v) == 1 else 1
    return (e & 1) | (nr << 1)

def span_add(basis, x):
    """basis: dict pivot -> vector (F_2 echelon); returns True if x was new"""
    for pb in sorted(basis, reverse=True):
        if x >> pb & 1: x ^= basis[pb]
    if x == 0: return False
    basis[x.bit_length() - 1] = x
    return True

def reduce_vec(basis, x):
    for pb in sorted(basis, reverse=True):
        if x >> pb & 1: x ^= basis[pb]
    return x

def local_sample(v, A, B, rng, tries):
    """span (echelon dict) of sampled classes x(P), P in E'(Q_v), E' : y^2 = x(x^2 + A x + B)"""
    full = 1 if v == 0 else (3 if v == 2 else 2)
    basis = {}
    span_add(basis, loc_vec(v, B))          # the point (0, 0) maps to B
    f = lambda x: x * (x * x + A * x + B)
    roots = []
    if v != 0:
        disc = A * A - 4 * B
        # approximate roots of x^2 + A x + B in Z_v (if disc is a v-adic square): Hensel-lifted
        if disc != 0 and is_sq_Qp(v, disc):
            k = vp(v, disc) // 2; u = disc // v ** (2 * k)
            N = 40
            if v == 2:
                r = 1
                for kk in range(3, N):
                    if (r * r - u) % (2 ** (kk + 1)): r += 2 ** (kk - 1)
            else:
                r = int(sympy.sqrt_mod(u % v, v)); pk = v
                while pk < v ** N:
                    pk = min(pk * pk, v ** N)
                    r = (r - (r * r - u) * pow(2 * r, -1, pk)) % pk
            s = v ** k * r
            for sg in (s, -s):
                roots.append(Fr(-A + sg, 2))
    for it in range(tries):
        if len(basis) >= full: break
        if v == 0:
            x = Fr(rng.randint(-10**9, 10**9), rng.randint(1, 10**3)) * Fr(10) ** rng.randint(-20, 40)
        else:
            m = rng.randint(1, v ** 8 if v < 1000 else 10**12)
            j = rng.randint(-10, 30)
            c = rng.random()
            if roots and c < 0.4:
                x = rng.choice(roots) + Fr(v) ** rng.randint(0, 35) * m
            elif c < 0.6:
                x = Fr(v) ** rng.randint(0, 40) * m
            else:
                x = Fr(m) * Fr(v) ** j
        fx = f(x)
        if fx == 0: continue
        ok = is_sq_R(fx) if v == 0 else is_sq_Qp(v, fx)
        if ok: span_add(basis, loc_vec(v, x))
    return basis

def sel_phi_lower(A, B, places, rng, tries=4000):
    """lower bound (a basis, as F_2 vectors over <-1, S>) for Sel^phi: d in <-1, primes(B)>, d in L_v for all v"""
    S = primes_of(B)
    gens = [-1] + S
    n = len(gens)
    # constraint matrix: for each place v, the map d -> class of d in Q_v*/Q_v*^2 modulo L_v
    cols = []
    for v in places:
        L = local_sample(v, A, B, rng, tries)
        cols.append((v, L))
    # kernel of d -> (reduce_vec(L_v, loc_vec(v, d)))_v over the generators
    rows = []
    for g in gens:
        row = 0; off = 0
        for v, L in cols:
            w = reduce_vec(L, loc_vec(v, g))
            row |= w << off; off += 4
        rows.append(row)
    # kernel over F_2 of the linear map given by rows (gens are independent mod Q*^2: distinct primes and -1)
    piv = []; ker = []
    for i, r in enumerate(rows):
        t = 1 << i
        for (pr, pt, pb) in piv:
            if r >> pb & 1: r ^= pr; t ^= pt
        if r == 0: ker.append(t)
        else: piv.append((r, t, r.bit_length() - 1))
    return len(ker), gens, cols

def torsion_alpha_dim(a, b, pts):
    """dim of the span of alpha(P) over the given points P = (x, y) of E (each checked on E exactly)"""
    S = primes_of(b) + [p for p in []]
    vecs = {}
    allS = set(primes_of(b))
    for (x, y) in pts:
        x, y = Fr(x), Fr(y)
        assert y * y == x * (x * x + a * x + b), 'not a point'
        z = b if x == 0 else x
        for p in primes_of(Fr(z).numerator) + primes_of(Fr(z).denominator): allS.add(p)
    S = sorted(allS)
    basis = {}
    for (x, y) in pts:
        z = b if Fr(x) == 0 else Fr(x)
        vec = sqfree_signed(z, S)
        assert vec is not None
        span_add(basis, vec)
    return len(basis)

def lower_bound(a, b, pts, seed=1, tries=4000):
    """returns (L, t2, dim Sel^phi lower, eps, dim alpha) with L <= dim Sel^2(E)"""
    rng = random.Random(seed)
    A, B = -2 * a, a * a - 4 * b
    full = B != 0 and B > 0 and math.isqrt(B) ** 2 == B
    t2 = 2 if full else 1
    eps = 0 if full else 1
    places = [0] + sorted(set(primes_of(2 * b * B)))
    dphi, gens, cols = sel_phi_lower(A, B, places, rng, tries)
    dal = torsion_alpha_dim(a, b, pts)
    return dphi - eps + dal, t2, dphi, eps, dal

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    print(lower_bound(a, b, [(0, 0)]))
