#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Item 5: a full 2-descent for y^2 = (x - e1) g(x), e1 in Z, g monic quadratic over Z with roots in Q(sqrt 2)
(cubic algebra A = Q x Q(sqrt 2)), exact, own code.  Kummer map P -> (x - e1, x - theta) in Q*/Q*^2 x F*/F*^2,
F = Q(sqrt 2), theta a root of g.  Local images W_v at the places of S = {2, bad primes} and R spanned by images of
actual local points (x rational, f(x) a square in Q_p, exact test) until |W_p| = |E(Q_p)[2]| |2|_p^{-1} (and
|E(R)[2]|/2); the Selmer group is the kernel of the localisation map on Q(S,2) x F(S,2) (F has class number 1:
generators -1, 1 + sqrt 2, and one generator per prime above S, found by PARI's bnfisprincipal and checked here by
its exact norm); the norm condition is implied by the local conditions (2 in S).

Square classes in F_v:
  p = +-1 mod 8 (split): the two embeddings sqrt 2 -> rho, -rho in Z_p (rho by Hensel to high precision), each a
                         class of Q_p*/Q_p*^2;
  p = +-3 mod 8 (inert): (v mod 2, Legendre(N(unit), p)) (a unit of the residue field F_{p^2} is a square iff its
                         norm is a square in F_p);
  p = 2 (ramified, pi = sqrt 2): (v_pi mod 2, class of the unit u in O*/O*^2 = (O/pi^5)*/squares, since
                         1 + pi^5 O consists of squares);
  R: the signs under sqrt 2 -> +-1.414...
"""
import random
from fractions import Fraction as Fr
from math import isqrt
import descent as D
import cypari2
pari = cypari2.Pari()

# ---- F = Q(sqrt 2): elements (a, b) = a + b sqrt 2, a, b Fractions
def fmul(x, y): return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def fnorm(x): return x[0]*x[0] - 2*x[1]*x[1]

def sign_emb(x, e):
    """sign of a + e b sqrt 2 (e = +-1), exact."""
    a, b = Fr(x[0]), Fr(x[1])*e
    if b == 0: return 1 if a > 0 else -1
    if a == 0: return 1 if b > 0 else -1
    if (a > 0) == (b > 0): return 1 if a > 0 else -1
    # opposite signs: compare a^2 and 2 b^2
    if a*a > 2*b*b: return 1 if a > 0 else -1
    return 1 if b > 0 else -1

def sqrt2_padic(p, N):
    r = None
    for c in range(p):
        if (c*c - 2) % p == 0: r = c; break
    assert r is not None
    M = p
    while M < p**N:
        M = M*M
        r = (r - (r*r - 2)*pow(2*r, -1, M)) % M
    M = p**N; r %= M
    assert (r*r - 2) % M == 0
    return r

def class_split(x, p, e, N=60):
    """class in Q_p*/Q_p*^2 of the image of x under sqrt 2 -> e*rho."""
    while True:
        rho = sqrt2_padic(p, N); M = p**N
        a, b = Fr(x[0]), Fr(x[1])
        den = a.denominator*b.denominator
        A_ = a*den; B_ = b*den
        val = (int(A_) + e*int(B_)*rho) % M
        if val != 0 and D.vp(val, p) < N - 4 - D.vp(den, p):
            v = D.vp(val, p) - D.vp(den, p)
            unit = (val // p**D.vp(val, p)) * pow(den // p**D.vp(den, p), -1, p) % p
            return (v % 2, 0 if pow(unit, (p - 1)//2, p) == 1 else 1)
        N *= 2

def class_inert(x, p):
    n = fnorm(x)
    v2 = D.vp(n.numerator, p) - D.vp(n.denominator, p)
    assert v2 % 2 == 0
    v = v2 // 2
    u = n / Fr(p)**(2*v)
    un = u.numerator * pow(u.denominator, -1, p) % p
    return (v % 2, 0 if pow(un, (p - 1)//2, p) == 1 else 1)

# 2-adic: units mod pi^5 <-> (a mod 8, b mod 4) with a odd
def _unit_tables():
    units = [(a, b) for a in (1, 3, 5, 7) for b in range(4)]
    def mul(x, y): return ((x[0]*y[0] + 2*x[1]*y[1]) % 8, (x[0]*y[1] + x[1]*y[0]) % 4)
    sq = set(mul(u, u) for u in units)
    # cosets
    cos = {}
    reps = []
    for u in units:
        c = frozenset(mul(u, s) for s in sq)
        if c not in cos: cos[c] = len(reps); reps.append(u)
    assert len(reps) == 8
    # choose 3 generators and build a bit labelling
    lab = {}
    import itertools
    for g in itertools.combinations(reps, 3):
        table = {}
        for bits in itertools.product((0, 1), repeat=3):
            z = (1, 0)
            for bt, gg in zip(bits, g):
                if bt: z = mul(z, gg)
            c = frozenset(mul(z, s) for s in sq)
            table[c] = bits
        if len(table) == 8: lab = table; break
    assert lab
    def label(u):
        c = frozenset(mul((u[0] % 8, u[1] % 4), s) for s in sq)
        return lab[c]
    return label
_label2 = _unit_tables()

def class_2(x):
    a, b = Fr(x[0]), Fr(x[1])
    va = 2*(D.vp(a.numerator, 2) - D.vp(a.denominator, 2)) if a else 10**9
    vb = 2*(D.vp(b.numerator, 2) - D.vp(b.denominator, 2)) + 1 if b else 10**9
    k = min(va, vb)
    j = k // 2
    if k % 2 == 0: u = (a / Fr(2)**j, b / Fr(2)**j)
    else:            # u = x sqrt 2 / 2^(j+1)
        u = (2*b / Fr(2)**(j + 1), a / Fr(2)**(j + 1))
    ua, ub = u
    assert ua.denominator % 2 == 1 and ub.denominator % 2 == 1
    A_ = ua.numerator*pow(ua.denominator, -1, 8) % 8; B_ = ub.numerator*pow(ub.denominator, -1, 4) % 4
    assert A_ % 2 == 1
    return (k % 2,) + _label2((A_, B_))

def fclass(x, p):
    if p == 0: return (0 if sign_emb(x, 1) > 0 else 1, 0 if sign_emb(x, -1) > 0 else 1)
    if p == 2: return class_2(x)
    if p % 8 in (1, 7): return class_split(x, p, 1) + class_split(x, p, -1)
    return class_inert(x, p)

def fbits(p):
    if p == 0: return 2
    if p == 2: return 4
    return 4 if p % 8 in (1, 7) else 2

# ---- the curve y^2 = (x - e1)(x^2 + g1 x + g0), theta = (-g1 + c sqrt 2)/2 with g1^2 - 4 g0 = 2 c^2
def setup(e1, g1, g0):
    dg = g1*g1 - 4*g0
    assert dg % 2 == 0 and isqrt(dg // 2)**2 == dg // 2, 'disc of g is not 2 c^2'
    c = isqrt(dg // 2)
    theta = (Fr(-g1, 2), Fr(c, 2))
    return theta

def kummer(x, e1, g1, g0, theta):
    x = Fr(x)
    A = x - e1 if x != e1 else Fr(e1*e1 + g1*e1 + g0)
    B = (x - theta[0], -theta[1])
    return A, B

def is_point_padic(x, e1, g1, g0, p):
    x = Fr(x); val = (x - e1)*(x*x + g1*x + g0)
    if val == 0: return True
    return D.qp_square(val, p)

def loc(A, B, p):
    return D.loc_vec(A, p) + fclass(B, p)

def local_image(e1, g1, g0, theta, p, rng, target):
    basis = {}; pts = []
    def tryx(x):
        if is_point_padic(x, e1, g1, g0, p):
            A, B = kummer(x, e1, g1, g0, theta)
            v = D.bits_to_int(loc(A, B, p))
            if D.span_add(basis, v): pts.append(x)
    tryx(Fr(e1))
    q = p if p else 2
    tries = 0
    while len(basis) < target:
        tries += 1
        if tries > 300000: raise RuntimeError('local image not reached at %d (%d of %d)' % (p, len(basis), target))
        j = rng.randint(0, 14); w = rng.randint(-q**5, q**5)
        k = rng.random()
        if k < 0.3: x = Fr(e1) + Fr(w)*Fr(q)**j
        elif k < 0.55: x = Fr(w)/Fr(q)**(2*j) if w else Fr(1)
        elif k < 0.8: x = Fr(rng.randint(-10**8, 10**8))*Fr(q)**rng.randint(-6, 6)
        else:
            # near theta in Q_p when p splits: x = rational approximation of theta_p
            if p and p != 2 and p % 8 in (1, 7):
                rho = sqrt2_padic(p, 40); M = p**40
                th = (Fr(-g1, 2) + rng.choice((1, -1))*theta[1]*rho)
                x = Fr(th.numerator % M * pow(th.denominator, -1, M) % M) + Fr(w)*Fr(p)**rng.randint(0, 30)
            else:
                x = Fr(rng.randint(-10**12, 10**12), q**rng.randint(0, 8))
        tryx(x)
    vecs = [0]
    for b in basis.values(): vecs = vecs + [v ^ b for v in vecs]
    return set(vecs), pts

def prime_gens(p):
    """generators (a, b) of the primes of Z[sqrt 2] above p, norm checked exactly."""
    K = pari.bnfinit('y^2-2', 1)
    out = []
    for P in pari.idealprimedec(K, p):
        r = pari.bnfisprincipal(K, P, 1)
        assert all(int(c) == 0 for c in r[0])
        g = pari.nfbasistoalg(K, r[1]); g = pari.lift(g)
        a = Fr(str(pari.polcoef(g, 0, 'y'))); b = Fr(str(pari.polcoef(g, 1, 'y')))
        N = fnorm((a, b))
        f = int(P[3])
        assert abs(N) == p**f, (p, a, b, N)
        out.append((a, b))
    return out

def selmer(e1, g1, g0, seed=1):
    theta = setup(e1, g1, g0)
    rng = random.Random(seed)
    disc_cubic = (g1*g1 - 4*g0) * (e1*e1 + g1*e1 + g0)**2
    S = sorted(set(D.primes_of(2*disc_cubic)))
    places = S + [0]
    W = {}
    for p in places:
        if p == 0:
            target = 1   # three real roots (sqrt 2 real): E(R)[2] has 4 points, E(R)/2E(R) has 2
        else:
            n2 = 2 if (p != 2 and D.qp_square(Fr(2), p)) else 1   # roots of g in Q_p
            tors = 1 + n2
            size = (tors + (1 if tors == 3 else 0))   # |E(Q_p)[2]| = 2 or 4
            size = 2 if n2 == 1 else 4
            if p == 2: size *= 2
            target = size.bit_length() - 1
        Wp, pts = local_image(e1, g1, g0, theta, p, rng, target)
        W[p] = (Wp, target)
    # global generators
    qgens = [Fr(-1)] + [Fr(p) for p in S]
    fgens = [(Fr(-1), Fr(0)), (Fr(1), Fr(1))]
    for p in S: fgens += prime_gens(p)
    gens = [('Q', g) for g in qgens] + [('F', g) for g in fgens]
    # functionals: annihilators of W_p in F2^(qbits + fbits)
    funcs = []
    for p in places:
        Wp, _ = W[p]
        nb = (1 if p == 0 else (3 if p == 2 else 2)) + fbits(p)
        basis = {}
        for a in range(1, 1 << nb):
            if all(bin(a & w).count('1') % 2 == 0 for w in Wp):
                if D.span_add(basis, a): funcs.append((p, a, nb))
    cols = []
    for kind, g in gens:
        col = 0
        for r, (p, a, nb) in enumerate(funcs):
            qb = 1 if p == 0 else (3 if p == 2 else 2)
            if kind == 'Q': vec = D.bits_to_int(D.loc_vec(g, p))
            else: vec = D.bits_to_int(fclass(g, p)) << qb
            if bin(a & vec).count('1') % 2: col |= 1 << r
        cols.append(col)
    basis = {}; kernel = []
    for idx, col in enumerate(cols):
        vec, comb = col, 1 << idx
        for piv in sorted(basis, reverse=True):
            if vec >> piv & 1: vec ^= basis[piv][0]; comb ^= basis[piv][1]
        if vec == 0: kernel.append(comb)
        else: basis[vec.bit_length() - 1] = (vec, comb)
    # recheck every kernel basis element at every place directly
    for comb in kernel:
        A = Fr(1); B = (Fr(1), Fr(0))
        for idx in range(len(gens)):
            if comb >> idx & 1:
                kind, g = gens[idx]
                if kind == 'Q': A *= g
                else: B = fmul(B, g)
        for p in places:
            assert D.bits_to_int(loc(A, B, p)) in W[p][0]
    return dict(S=S, dim=len(kernel), places={p: W[p][1] for p in places})

if __name__ == '__main__':
    import sys
    print(selmer(*map(int, sys.argv[1:4])))
