"""Written by an AI model, not read by a person.

NR_lib.py: common code of experiments/research-pairing/nine_ratios_routes (round 14, agent "nine").
Everything here is an independent re-derivation from SECOND_DESCENT_CHAIN.md and the task summary; no code is
imported from scripts/second_descent.  Exact arithmetic (Python integers and Fractions).  No PARI in this file.

Contents
  family(m, n)            the 24 quartics in s = -i t (one per orbit of s -> -s), as coefficient lists, with a root
  mirror(key)             the key of Q(-1/s) s^4 up to s -> -s (the symmetry t -> 1/t of the five forms)
  weier(Q, r, d)          Weierstrass model [0, a2, 0, a4, a6] of Y^2 = d Q(s), and A with x = A/(s - r)
  local classes           Q_p^*/Q_p^*2 and L_p^*/L_p^*2 for L = Q(sqrt 2), as F_2-vectors (homomorphisms)
  two_isogeny(a, b)       descent via 2-isogeny on y^2 = x(x^2 + a x + b): local images from explicit local points,
                          exact by local duality (|im|.|im'| = 4, 8, 2 at odd p, 2, infinity)
  full_Q3(e1, e2, e3)     complete 2-descent, full rational 2-torsion
  full_Qsqrt2(e, a, b)    complete 2-descent on y^2 = (x - e)(x^2 + a x + b), a^2 - 4b = 2 * square
  tree_*                  the independent brute force: a Hensel-lifted search over residue discs that lists the
                          whole local image (or decides solubility of one quartic)
  step8(...)              the finite last step: for each rational torsion point T the polynomial for
                          sigma P = T - P, and the rational t among its roots
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, gcd, isqrt

# ----------------------------------------------------------------------------------------------------------------
# small arithmetic
# ----------------------------------------------------------------------------------------------------------------

def factor(N):
    """Trial division with a Pollard rho fallback; every prime returned is proved prime by trial division or by
    a deterministic Miller-Rabin (bases valid below 3.3e24)."""
    N = abs(int(N)); out = {}
    p = 2
    while p * p <= N and p < 200000:
        while N % p == 0:
            out[p] = out.get(p, 0) + 1; N //= p
        p += 1 if p == 2 else 2
    stack = [N] if N > 1 else []
    while stack:
        M = stack.pop()
        if M == 1: continue
        if is_prime(M): out[M] = out.get(M, 0) + 1; continue
        f = rho(M); stack += [f, M // f]
    return dict(sorted(out.items()))

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % q == 0: return n == q
    assert n < 3317044064679887385961981, 'beyond the deterministic Miller-Rabin range'
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def rho(n):
    if n % 2 == 0: return 2
    c = 1
    while True:
        x = y = 2; d = 1
        while d == 1:
            x = (x * x + c) % n; y = (y * y + c) % n; y = (y * y + c) % n; d = gcd(abs(x - y), n)
        if d != n: return d
        c += 1

def sqfree(q):
    """Squarefree positive integer in the class of |q| modulo squares (so: the class of q in K^*/K^*2, K = Q(i),
    for rational q, since -1 = i^2 and K^*2 meets Q^* in +-Q^*2)."""
    q = Fr(q); out = 1
    for p, e in factor(q.numerator * q.denominator).items():
        if e % 2: out *= p
    return out

def val(x, p):
    x = Fr(x); assert x != 0
    v = 0; a, b = x.numerator, x.denominator
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def unit_mod(x, p, v, M):
    """x / p^v modulo M (M a power of p), for rational x of valuation v."""
    x = Fr(x) / Fr(p) ** v
    return x.numerator * pow(x.denominator, -1, M) % M

def qp_class(x, p):
    """Class of the rational x != 0 in Q_p^*/Q_p^*2 as a tuple of bits (a homomorphism).  p = -1: the real place."""
    x = Fr(x); assert x != 0
    if p == -1: return (1 if x < 0 else 0,)
    v = val(x, p)
    if p == 2:
        u = unit_mod(x, 2, v, 8)
        return (v % 2, 1 if u % 4 == 3 else 0, 1 if u in (3, 5) else 0)
    return (v % 2, 0 if legendre(unit_mod(x, p, v, p), p) == 1 else 1)

def is_qp_square(x, p):
    return x != 0 and not any(qp_class(x, p))

def xor(a, b): return tuple(i ^ j for i, j in zip(a, b))

def span(gens):
    S = {tuple([0] * len(gens[0]))} if gens else set()
    for g in gens:
        S |= {xor(g, h) for h in S}
    return S

# ----------------------------------------------------------------------------------------------------------------
# the quartics
# ----------------------------------------------------------------------------------------------------------------

def polmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def poleval(c, x):
    r = 0
    for a in reversed(c): r = r * x + a
    return r

SWAP = {'1': '2', '2': '1', '3': '4', '4': '3', '5': '6', '6': '5', '+': '-', '-': '+'}
MIRR = {'1': '3', '3': '1', '2': '4', '4': '2', '5': '6', '6': '5', '+': '-', '-': '+'}   # s -> -1/s

def factors(m, n):
    D = m * m - n * n; S = m * m + n * n
    lin = {'1': ([m, -n], Fr(m, n)), '2': ([m, n], Fr(-m, n)), '3': ([n, m], Fr(-n, m)), '4': ([n, -m], Fr(n, m)),
           '5': ([1, -1], Fr(1)), '6': ([1, 1], Fr(-1))}
    quad = {'+': [S, -2 * D, S], '-': [S, 2 * D, S]}
    return lin, quad

def canon(key):
    return ''.join(sorted(key, key=lambda c: (c not in '+-', c)))

def family(m, n):
    """Coefficient lists (constant term first) of the 24 quartics, one from each orbit of s -> -s, and a rational
    root r of each.  L1 = m - n s, L2 = m + n s, L3 = n + m s, L4 = n - m s, L5 = 1 - s, L6 = 1 + s,
    q+ = S s^2 - 2 D s + S, q- = S s^2 + 2 D s + S."""
    lin, quad = factors(m, n)
    keys = [''.join(map(str, c)) for c in combinations(range(1, 7), 4)] + [sg + ''.join(map(str, c)) for sg in '+-' for c in combinations(range(1, 7), 2)]
    out = {}; seen = set()
    for key in keys:
        img = canon(''.join(SWAP[c] for c in key))
        if key in seen or img in seen: continue
        seen.add(key); out[key] = quartic(m, n, key)
    return out

def quartic(m, n, key):
    lin, quad = factors(m, n); Q = [Fr(1)]; r = None
    for c in key:
        if c in quad: Q = polmul(Q, [Fr(x) for x in quad[c]])
        else:
            Q = polmul(Q, [Fr(x) for x in lin[c][0]])
            if r is None: r = lin[c][1]
    return Q, r

def mirror(key):
    """The quartic Q*(s) = s^4 Q(-1/s) has the factors MIRR (up to signs); in the family it is this key or its swap."""
    return canon(''.join(MIRR[c] for c in key))

def in_family(m, n, key):
    fam = family(m, n)
    return key if key in fam else canon(''.join(SWAP[c] for c in key))

def taylor(Q, r):
    return [sum(Q[j] * comb(j, k) * r ** (j - k) for j in range(k, len(Q))) for k in range(len(Q))]

def weier(Q, r, d):
    """Y^2 = d Q(s), Q(r) = 0.  With x = A/(s - r), y = A Y/(s - r)^2:  y^2 = x^3 + a2 x^2 + a4 x + a6."""
    c = taylor(Q, r); assert c[0] == 0 and len(c) == 5
    A, B, C, E0 = d * c[1], d * c[2], d * c[3], d * c[4]
    return [Fr(0), B, Fr(0), A * C, A * A * E0], A

def check_model(Q, r, d):
    """The identity y^2 = x^3 + a2 x^2 + a4 x + a6 on Y^2 = d Q(s), at 9 rational s (a polynomial identity of
    degree at most 4 in s after clearing (s - r)^4, so 5 points suffice)."""
    ai, A = weier(Q, r, d)
    for k in range(2, 11):
        s = r + Fr(k, 7)
        x = A / (s - r); y2 = A * A * d * poleval(Q, s) / (s - r) ** 4
        if y2 != x ** 3 + ai[1] * x * x + ai[3] * x + ai[4]: return False
    return True

def integral_model(ai):
    """Scale [0, a2, 0, a4, a6] by u^2, u^4, u^6 to integers; returns (a2, a4, a6, u) with x_int = u^2 x."""
    u = 1
    for k, c in ((2, ai[1]), (4, ai[3]), (6, ai[4])):
        c = Fr(c) * u ** k
        for p, e in factor(c.denominator).items():
            u *= p ** (-(-e // k))
    a2, a4, a6 = (Fr(ai[1]) * u ** 2, Fr(ai[3]) * u ** 4, Fr(ai[4]) * u ** 6)
    assert a2.denominator == a4.denominator == a6.denominator == 1
    return int(a2), int(a4), int(a6), u

def classify_t(m, n, t):
    """The five forms at the rational t: 'no', 'degenerate' (a solution with repeated entries) or 'SOLUTION'."""
    def issq(q):
        q = Fr(q)
        return q >= 0 and isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator
    t = Fr(t); s = Fr(m * m + n * n, 2)
    F0 = m * m + n * n * t * t; F8 = n * n + m * m * t * t; F4 = s * (1 + t * t); L = F4 - 2 * m * n * t; U = F4 + 2 * m * n * t
    if not all(issq(v) for v in (F0, F4, F8, L, U)): return 'no'
    cells = [(m * t + n) ** 2, (m * t - n) ** 2, (n * t + m) ** 2, (n * t - m) ** 2, F0, F8, F4, L, U]
    return 'SOLUTION' if len(set(cells)) == 9 and all(c != 0 for c in cells) else 'degenerate'

# ----------------------------------------------------------------------------------------------------------------
# F_2 linear algebra on bit tuples
# ----------------------------------------------------------------------------------------------------------------

def rank_f2(rows):
    rows = [int(''.join(map(str, r)), 2) if not isinstance(r, int) else r for r in rows]; rk = 0
    while rows:
        piv = max(rows); rows.remove(piv)
        if piv == 0: continue
        rk += 1; hb = piv.bit_length() - 1
        rows = [r ^ piv if (r >> hb) & 1 else r for r in rows]
    return rk

def kernel_f2(vectors, W):
    """Constraint rows (as integers, bit i = coefficient of the i-th unknown) expressing that sum c_i vectors[i]
    lies in the subgroup W of F_2^k: one row for each functional of a basis of the annihilator of W."""
    k = len(vectors[0]); rows = []
    ann = []
    for phi in range(1, 1 << k):
        bits = [(phi >> j) & 1 for j in range(k)]
        if all(sum(x * y for x, y in zip(bits, w)) % 2 == 0 for w in W): ann.append(bits)
    # a basis of the annihilator
    basis = []; seen = {tuple([0] * k)}
    for bits in ann:
        if tuple(bits) not in seen:
            basis.append(bits); seen |= {xor(tuple(bits), t) for t in seen}
    assert len(W) * len(seen) == 1 << k
    for bits in basis:
        row = 0
        for i, v in enumerate(vectors):
            if sum(x * y for x, y in zip(bits, v)) % 2: row |= 1 << i
        rows.append(row)
    return rows

def intersect_kernels(n, row_lists):
    """Basis (tuples of n bits) of the common kernel of all constraint rows."""
    rows = [r for rl in row_lists for r in rl]
    piv = {}                                   # pivot bit -> reduced row
    for r in rows:
        for b, pr in piv.items():
            if (r >> b) & 1: r ^= pr
        if r:
            b = r.bit_length() - 1
            for b2 in list(piv):
                if (piv[b2] >> b) & 1: piv[b2] ^= r
            piv[b] = r
    free = [i for i in range(n) if i not in piv]
    out = []
    for fr in free:
        v = 1 << fr
        for b, pr in piv.items():
            if (pr >> fr) & 1: v |= 1 << b
        vec = tuple((v >> i) & 1 for i in range(n))
        out.append(vec)
    for vec in out:
        x = sum(ci << i for i, ci in enumerate(vec))
        assert all(bin(r & x).count('1') % 2 == 0 for r in rows)
    return out

# ----------------------------------------------------------------------------------------------------------------
# L = Q(sqrt 2): elements (a, b) = a + b sqrt2 with Fractions
# ----------------------------------------------------------------------------------------------------------------

def Lmul(x, y): return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def Lnorm(x): return x[0] * x[0] - 2 * x[1] * x[1]

def sqrt2_mod(p, K):
    """The two square roots of 2 modulo p^K (p odd, 2 a residue), by Hensel."""
    r = next(x for x in range(1, p) if (x * x - 2) % p == 0) if p < 10 ** 6 else tonelli(2, p)
    M = p
    for _ in range(K):
        M *= p; r = (r - (r * r - 2) * pow(2 * r, -1, M)) % M
    M = p ** K; r %= M; assert (r * r - 2) % M == 0
    return r, M - r

def tonelli(a, p):
    a %= p
    if p % 4 == 3: return pow(a, (p + 1) // 4, p)
    q = p - 1; s = 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while legendre(z, p) != -1: z += 1
    c = pow(z, q, p); r = pow(a, (q + 1) // 2, p); t = pow(a, q, p); mm = s
    while t != 1:
        i = 0; t2 = t
        while t2 != 1: t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (mm - i - 1), p); r = r * b % p; c = b * b % p; t = t * c % p; mm = i
    return r

_U2 = None
def _unit_table_2():
    """(O/pi^5)^* for O = Z_2[sqrt 2], pi = sqrt 2: pairs (a mod 8, b mod 4), a odd; squares {(1,0), (3,2)};
    the quotient is (Z/2)^3; returns a dict unit -> 3 bits (a homomorphism)."""
    global _U2
    if _U2 is None:
        mul = lambda x, y: ((x[0] * y[0] + 2 * x[1] * y[1]) % 8, (x[0] * y[1] + x[1] * y[0]) % 4)
        U = [(a, b) for a in (1, 3, 5, 7) for b in range(4)]
        sq = {mul(u, u) for u in U}; assert sq == {(1, 0), (3, 2)}
        coset = lambda u: frozenset(mul(u, s) for s in sq)
        gens = []; known = {coset((1, 0)): (0, 0, 0)}
        for u in U:
            if coset(u) in known: continue
            k = len(gens); gens.append(u)
            for c, bits in list(known.items()):
                rep = next(iter(c)); nb = list(bits); nb[k] = 1
                known[coset(mul(rep, u))] = tuple(nb)
        assert len(gens) == 3 and len(known) == 8
        _U2 = {u: known[coset(u)] for u in U}
        for u in U:
            for w in U: assert _U2[mul(u, w)] == xor(_U2[u], _U2[w])
    return _U2

_R2 = {}
def L_class(x, p, K=40):
    """Class of x = (a, b) != 0 in L_p^*/L_p^*2, L_p = L (x) Q_p, as bits (a homomorphism).  p = -1: two signs."""
    a, b = Fr(x[0]), Fr(x[1]); N = a * a - 2 * b * b; assert N != 0
    if p == -1:
        def sgn(a, b):          # sign of a + b sqrt 2, exact
            if b == 0: return a > 0
            if a == 0: return b > 0
            if (a > 0) == (b > 0): return a > 0
            return (a > 0) == (a * a > 2 * b * b)
        return (0 if sgn(a, b) else 1, 0 if sgn(a, -b) else 1)
    if p == 2:
        va = 2 * val(a, 2) if a != 0 else 10 ** 9; vb = 2 * val(b, 2) + 1 if b != 0 else 10 ** 9
        v = min(va, vb)
        if v % 2 == 0: a, b = a / Fr(2) ** (v // 2), b / Fr(2) ** (v // 2)
        else: a, b = b / Fr(2) ** ((v - 1) // 2), a / Fr(2) ** ((v + 1) // 2)
        ua = a.numerator * pow(a.denominator, -1, 8) % 8; ub = b.numerator * pow(b.denominator, -1, 4) % 4
        return (v % 2,) + _unit_table_2()[(ua, ub)]
    if legendre(2, p) == -1:                      # inert
        vN = val(N, p); assert vN % 2 == 0
        return ((vN // 2) % 2, 0 if legendre(unit_mod(N, p, vN, p), p) == 1 else 1)
    if (p, K) not in _R2: _R2[(p, K)] = sqrt2_mod(p, K)
    M = p ** K; w = min(val(a, p) if a != 0 else 10 ** 9, val(b, p) if b != 0 else 10 ** 9)
    a1, b1 = a / Fr(p) ** w, b / Fr(p) ** w; N1 = a1 * a1 - 2 * b1 * b1; vN = val(N1, p)
    ai = a1.numerator * pow(a1.denominator, -1, M) % M; bi = b1.numerator * pow(b1.denominator, -1, M) % M
    out = []; vals = []
    for r in _R2[(p, K)]:
        z = (ai + bi * r) % M; v = 0
        if z:
            while z % p == 0: z //= p; v += 1
        else: v = None
        vals.append((v, z))
    assert vN < K - 2, 'precision'
    res = []
    for k in (0, 1):
        v, z = vals[k]; vo, zo = vals[1 - k]
        if v is None or v > vN:      # use N1 / other
            assert vo is not None and vo == 0
            v = vN; z = unit_mod(N1, p, vN, p) * pow(zo, -1, p) % p
        res += [(v + w) % 2, 0 if legendre(z, p) == 1 else 1]
    return tuple(res)

def prime_elements_sqrt2(p, hint=None):
    """Generators of the primes of Z[sqrt 2] above p, each checked by its norm."""
    if p == 2: return [(Fr(0), Fr(1))]
    if legendre(2, p) == -1: return [(Fr(p), Fr(0))]
    if hint is None:
        b = 0
        while True:
            for sgn in (1, -1):
                a2 = 2 * b * b + sgn * p
                if a2 >= 0 and isqrt(a2) ** 2 == a2: hint = (isqrt(a2), b); break
            if hint: break
            b += 1
    a, b = hint; assert abs(a * a - 2 * b * b) == p
    return [(Fr(a), Fr(b)), (Fr(a), Fr(-b))]


def padic_sqrt(D, p, K):
    """A square root modulo p^K of the nonzero integer D, if D is a square in Q_p; else None."""
    if D == 0 or not is_qp_square(D, p): return None
    v = val(D, p); u = D // p ** v
    if p == 2:
        r = 1
        for k in range(3, K + 3):
            if (r * r - u) % 2 ** (k + 1): r += 2 ** (k - 1)
        assert (r * r - u) % 2 ** (K + 3) == 0
    else:
        r = tonelli(u, p) if p > 3 else next(x for x in range(1, p) if (x * x - u) % p == 0); M = p
        for _ in range(K):
            M *= p; r = (r - (r * r - u) * pow(2 * r, -1, M)) % M
    return r * p ** (v // 2)

def quad_root_centres(a, b, p):
    """Rational approximations of the roots of x^2 + a x + b in Q_p (or R), for sampling near them."""
    D = a * a - 4 * b
    if p == -1:
        if D <= 0: return []
        s = isqrt(D * 10 ** 12)
        return [Fr(-a * 10 ** 6 + sg * s, 2 * 10 ** 6) for sg in (1, -1)]
    K = 48; s = padic_sqrt(D, p, K)
    if s is None: return []
    out = []
    for sg in (1, -1):
        num = -a + sg * s
        if p == 2:
            if num % 2: continue
            th = num // 2
        else: th = num * pow(2, -1, p ** K)
        for k in (5, 10, 20, 40): out.append(th % p ** k)
    return out

# ----------------------------------------------------------------------------------------------------------------
# local images from explicit local points
# ----------------------------------------------------------------------------------------------------------------

def sample_xs(p, centres, extra=()):
    """A deterministic stream of rational x: n p^e, centre + n p^e, and the extras."""
    for x in extra: yield Fr(x)
    q = 2 if p == -1 else p
    for e in range(-6, 60):
        for n in range(1, 40 if p != -1 else 12):
            if p != -1 and n % p == 0: continue
            for sg in (1, -1):
                yield Fr(sg * n) * Fr(q) ** e
                for c in centres: yield Fr(c) + Fr(sg * n) * Fr(q) ** e

def local_image(mu, f, p, order, centres, torsion_images=(), extra=()):
    """Subgroup generated by the given torsion images and mu(x) for sampled rational x with f(x) a nonzero square
    in Q_p (so x is the abscissa of a point of E(Q_p)); stops when it has the predicted order.  Returns (set,
    list of witnesses (x, image)) or raises."""
    gens = [t for t in torsion_images]; S = span(gens) if gens else None; wit = [('torsion', t) for t in torsion_images]
    for x in sample_xs(p, centres, extra):
        if S is not None and len(S) >= order: break
        y2 = f(x)
        if y2 == 0 or not is_qp_square(y2, p): continue
        v = mu(x)
        if v is None: continue
        if S is None or v not in S:
            gens.append(v); S = span(gens); wit.append((str(x), v))
    if S is None: S = set()
    assert len(S) == order, 'local image at %s: found order %d, predicted %d' % (p, len(S), order)
    return S, wit

# ----------------------------------------------------------------------------------------------------------------
# descent via 2-isogeny on  E: y^2 = x (x^2 + a x + b),  E': y^2 = x (x^2 - 2a x + a^2 - 4b)
# ----------------------------------------------------------------------------------------------------------------

def iso_side(a, b, p):
    """Generators (rational x with x (x^2 + a x + b) a square in Q_p) of the image of E(Q_p) in Q_p^*/Q_p^*2 under
    x (and b at (0,0)); returns the span found among a fixed finite sample (a subgroup of the true image)."""
    f = lambda x: x * (x * x + a * x + b)
    gens = [qp_class(b, p)]
    return gens, f

def two_isogeny(a, b, extra_primes=()):
    """Selmer groups of phi: E -> E' and of the dual, as sets of squarefree integers.
    S(E) = {d | b : d in the image of E(Q_p) under x for all places p}  contains  E(Q)/phi^(E'(Q));
    S(E') likewise with (a', b') = (-2a, a^2 - 4b).  rank <= log2 |S(E)| + log2 |S(E')| - 2.
    The local images W_p, W'_p are generated by explicit local points; they are exact when |W_p| |W'_p| equals
    4 (p odd), 8 (p = 2), 2 (real place), because the two images are exact annihilators of each other under the
    Hilbert symbol [quoted, standard: local duality for a 2-isogeny]."""
    a2, b2 = -2 * a, a * a - 4 * b; assert b != 0 and b2 != 0
    primes = sorted(set(factor(2 * b * b2)) | set(extra_primes))
    out = {'a': a, 'b': b, 'primes': primes, 'places': {}}
    images = {}
    for p in [-1] + primes:
        target = 2 if p == -1 else (8 if p == 2 else 4)
        sides = []
        for (aa, bb) in ((a, b), (a2, b2)):
            f = (lambda aa, bb: (lambda x: x * (x * x + aa * x + bb)))(aa, bb)
            sides.append([f, [qp_class(bb, p)], [('(0,0)', qp_class(bb, p))], sample_xs(p, [0, Fr(-aa, 2)] + quad_root_centres(aa, bb, p))])
        prod = lambda: len(span(sides[0][1])) * len(span(sides[1][1]))
        alive = [True, True]
        while prod() < target and any(alive):
            for k, sd in enumerate(sides):
                f, gens, wit, stream = sd
                for _ in range(200):
                    x = next(stream, None)
                    if x is None: alive[k] = False; break
                    y2 = f(x)
                    if x == 0 or y2 == 0 or not is_qp_square(y2, p): continue
                    v = qp_class(x, p)
                    if v not in span(gens): gens.append(v); wit.append((str(x), v)); break
                if prod() >= target: break
        assert prod() == target, 'local images at %s: product of orders %d, predicted %d' % (p, prod(), target)
        images[p] = (span(sides[0][1]), span(sides[1][1]))
        out['places'][p] = {'image_E': sorted(images[p][0]), 'image_Eprime': sorted(images[p][1]),
                            'witness_E': sides[0][2], 'witness_Eprime': sides[1][2]}
    def selmer(bb, idx):
        ps = [-1] + sorted(factor(bb)); n = len(ps)
        basis = [-1] + ps[1:]
        ker = []
        for p in [-1] + primes:
            ker.append(kernel_f2([qp_class(g, p) for g in basis], images[p][idx]))
        sel = intersect_kernels(n, ker); els = []
        for c in span(sel) if sel else [tuple([0] * n)]:
            d = 1
            for ci, g in zip(c, basis):
                if ci: d *= g
            els.append(d)
        return sorted(els, key=lambda d: (abs(d), d)), basis
    out['selmer_E'], out['basis_E'] = selmer(b, 0)
    out['selmer_Eprime'], out['basis_Eprime'] = selmer(b2, 1)
    out['images'] = images
    from math import log2
    out['bound'] = round(log2(len(out['selmer_E'])) + log2(len(out['selmer_Eprime']))) - 2
    return out

# ----------------------------------------------------------------------------------------------------------------
# complete 2-descent, full rational 2-torsion: y^2 = (x - e1)(x - e2)(x - e3), integers
# ----------------------------------------------------------------------------------------------------------------

def full_Q3(e1, e2, e3):
    """Sel^2 as a set of pairs (d1, d2) of squarefree integers (classes of x - e1, x - e2).  Local images from
    explicit points, exact because the order found equals #E(Q_p)[2] * (2 if p = 2) = 4 or 8, resp. 2 at the real
    place [quoted, standard: #E(Q_p)/2E(Q_p) = #E(Q_p)[2] / |2|_p]."""
    f = lambda x: (x - e1) * (x - e2) * (x - e3)
    primes = sorted(factor(2 * (e1 - e2) * (e1 - e3) * (e2 - e3)))
    basis = [-1] + primes; n = len(basis)
    gl = [(g, 1) for g in basis] + [(1, g) for g in basis]
    places = {}; ker = []
    for p in [-1] + primes:
        mu = lambda x, p=p: (qp_class(x - e1, p) + qp_class(x - e2, p)) if x not in (e1, e2, e3) else None
        tors = [qp_class((e1 - e2) * (e1 - e3), p) + qp_class(e1 - e2, p), qp_class(e2 - e1, p) + qp_class((e2 - e1) * (e2 - e3), p)]
        order = 2 if p == -1 else (8 if p == 2 else 4)
        if p == -1:
            # the real image has order 2 and the torsion images may already generate more than is allowed to be sampled:
            W = span(tors); assert len(W) == 2 or len(W) == 1
            if len(W) < 2: W, wit = local_image(mu, f, p, order, [e1, e2, e3], tors)
            else: wit = [('torsion', t) for t in tors]
        else:
            W, wit = local_image(mu, f, p, order, [e1, e2, e3], tors)
        places[p] = {'image': sorted(W), 'witness': wit}
        ker.append(kernel_f2([qp_class(d1, p) + qp_class(d2, p) for (d1, d2) in gl], W))
    sel = intersect_kernels(2 * n, ker)
    els = []
    for c in (span(sel) if sel else [tuple([0] * (2 * n))]):
        d1 = d2 = 1
        for ci, (g1, g2) in zip(c, gl):
            if ci: d1 *= g1; d2 *= g2
        els.append((d1, d2))
    tors_img = {(1, 1), (sqf_signed((e1 - e2) * (e1 - e3)), sqf_signed(e1 - e2)), (sqf_signed(e2 - e1), sqf_signed((e2 - e1) * (e2 - e3)))}
    t3 = (sqf_signed(e3 - e1), sqf_signed(e3 - e2)); tors_img.add(t3)
    return {'primes': primes, 'basis': basis, 'places': places, 'selmer': sorted(els), 'dim': len(sel), 'torsion_images': sorted(tors_img)}

def sqf_signed(x):
    return (1 if x > 0 else -1) * sqfree(x)

# ----------------------------------------------------------------------------------------------------------------
# complete 2-descent over Q x Q(sqrt 2): y^2 = (x - e)(x^2 + a x + b), a^2 - 4b = 2 w^2
# ----------------------------------------------------------------------------------------------------------------

def full_Qsqrt2(e, a, b, hints=None):
    """Sel^2 inside L(S,2), L = Q(sqrt 2), through alpha = x - theta, theta = (-a + w sqrt 2)/2 (the Q-component
    x - e is N(alpha) up to squares).  L(S,2) is generated by -1, 1 + sqrt 2 and prime elements above S, because
    Z[sqrt 2] is a principal ideal domain with unit group +-(1 + sqrt 2)^Z [quoted, classical: norm-Euclidean].
    No class group computation, no GRH."""
    disc = a * a - 4 * b; assert disc % 2 == 0; w2 = disc // 2; w = isqrt(w2); assert w * w == w2 and w > 0
    theta = (Fr(-a, 2), Fr(w, 2)); thetab = (Fr(-a, 2), Fr(-w, 2))
    f = lambda x: (x - e) * (x * x + a * x + b)
    Dsc = (e * e + a * e + b) ** 2 * disc
    primes = sorted(factor(2 * Dsc))
    basis = [(Fr(-1), Fr(0)), (Fr(1), Fr(1))]; names = ['-1', '1+sqrt2']
    for p in primes:
        for g in prime_elements_sqrt2(p, (hints or {}).get(p)):
            basis.append(g); names.append('%s%+d*sqrt2' % (g[0], g[1]) if g[1] else str(g[0]))
    n = len(basis)
    def cls(al, p):
        return qp_class(Lnorm(al), p) + L_class(al, p)
    places = {}; ker = []
    for p in [-1] + primes:
        split = (p == -1) or (p != 2 and legendre(2, p) == 1)
        order = 2 if p == -1 else ((4 if split else 2) * (2 if p == 2 else 1))
        mu = lambda x, p=p: cls((Fr(x) - theta[0], -theta[1]), p)
        al_e = (Fr(e) - theta[0], -theta[1])
        tors = [cls(al_e, p)]                     # the point (e, 0): (N(e - theta), e - theta)
        centres = [e, Fr(-a, 2)]; extra = []
        if split and p != -1:
            K = 40; r1, r2 = sqrt2_mod(p, K); M = p ** K
            for r in (r1, r2):
                th = (-a + w * r) * pow(2, -1, M) % M
                for k in (6, 9, 14):
                    centres.append(th % p ** k)
        if p == -1:
            from math import sqrt
            for k in (0.3, 0.6):
                extra += [Fr(round((-a / 2 + sg * w * sqrt(2) / 2 + k) * 16), 16) for sg in (1, -1)]
            extra += [Fr(e) + Fr(1, 16), Fr(e) - Fr(1, 16), Fr(10 ** 6) * max(abs(e), abs(a), 1)]
        W, wit = local_image(mu, f, p, order, centres, tors, extra)
        places[p] = {'image': sorted(W), 'witness': wit, 'split': split}
        ker.append(kernel_f2([cls(g, p) for g in basis], W))
    sel = intersect_kernels(n, ker)
    nontriv = next((('real' if p == -1 else p) for p in [-1] + primes if any(cls((Fr(e) - theta[0], -theta[1]), p))), None)
    els = []
    for c in (span(sel) if sel else []):
        els.append('*'.join('(%s)' % nm for ci, nm in zip(c, names) if ci) or '1')
    return {'primes': primes, 'basis': names, 'places': places, 'dim': len(sel), 'selmer': sorted(els),
            'torsion_class': '(N(e - theta), e - theta), e - theta = %s%+s*sqrt2' % (al_e[0], al_e[1]),
            'torsion_class_nontrivial_at': nontriv, 'theta': '(%s) + (%s) sqrt2' % theta}

# ----------------------------------------------------------------------------------------------------------------
# torsion bound and the last step
# ----------------------------------------------------------------------------------------------------------------

def count_points(a2, a4, a6, p):
    return p + 1 + sum(legendre(x * x * x + a2 * x * x + a4 * x + a6, p) for x in range(p))

def torsion_bound(a2, a4, a6, nprimes=8, start=5):
    """gcd of #E(F_p) over the first good primes p >= start (odd, not dividing the discriminant of the cubic):
    a multiple of #E(Q)_tors [quoted: Silverman AEC VII.3.1]."""
    disc = -4 * a2 ** 3 * a6 + a2 * a2 * a4 * a4 + 18 * a2 * a4 * a6 - 4 * a4 ** 3 - 27 * a6 * a6
    g = 0; used = []; p = start
    while len(used) < nprimes:
        if is_prime(p) and disc % p:
            g = gcd(g, count_points(a2, a4, a6, p)); used.append(p)
        p += 2
    return g, used

def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def pscale(a, c): return [c * x for x in a]
def ptrim(a):
    a = list(a)
    while a and a[-1] == 0: a.pop()
    return a
def pdivmod(a, b):
    a = ptrim(a); b = ptrim(b); q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        c = Fr(a[-1]) / b[-1]; k = len(a) - len(b); q[k] = c
        a = ptrim([a[i] - (c * b[i - k] if i >= k else 0) for i in range(len(a))])
    return q, a
def pgcd(a, b):
    a = ptrim(a); b = ptrim(b)
    while b:
        a, b = b, pdivmod(a, b)[1]
    return [Fr(x) / a[-1] for x in a] if a else []

def rational_roots(c):
    """Rational roots of the polynomial with rational coefficients c (constant term first), by sympy's exact
    factorisation over Q; each root is checked by substitution."""
    c = ptrim(c)
    if len(c) <= 1: return []
    import sympy
    X = sympy.Symbol('X')
    P = sympy.Poly(sum(sympy.Rational(x.numerator, x.denominator) * X ** k for k, x in enumerate(map(Fr, c))), X)
    out = []
    for fac, _ in sympy.factor_list(P)[1]:
        if fac.degree() == 1:
            c1, c0 = fac.all_coeffs(); rt = Fr(int(-c0.p) if hasattr(c0, 'p') else int(-c0), 1) / Fr(int(c1))
            rt = Fr(-sympy.Rational(c0) / sympy.Rational(c1)).limit_denominator(10 ** 400) if False else Fr(int((-sympy.Rational(c0) / sympy.Rational(c1)).p), int((-sympy.Rational(c0) / sympy.Rational(c1)).q))
            assert poleval([Fr(x) for x in c], rt) == 0
            out.append(rt)
    return sorted(set(out))

def step8(Q, r, d, torsion_x):
    """The last step on C: Y^2 = d Q(s) with E = Jac(C), x = A/(s - r), when E(Q) is finite.
    A point P of C(K) with sigma(s(P)) = -s(P) has P + sigma P = T in E(Q)_tors, so s(T - P) = -s(P).
    For T = O this is s = -s, i.e. s in {0, infinity}.  For T = (xT, 0) of order 2 and P not in {O, T}:
        (g(x) + a2 + x + xT)(x - xT)^2 = f(x),   g(x) = -A x/(2 r x + A),
    a polynomial equation F_T(s) = 0 with rational coefficients after x = A/(s - r).  A rational t0 = i s0 is a
    common rational root of the real and imaginary parts of F_T(-i t).  (Torsion of odd order or order 4 does not
    occur on the curves used here; the function refuses otherwise.)  Returns per T: degree of F_T, the gcd degree,
    the rational t.  The excluded special points P = O, P = T have s in {r, -r}: rational and nonzero, so t0 is not
    rational."""
    ai, A = weier(Q, r, d); a2, a4, a6 = ai[1], ai[3], ai[4]
    f = [a6, a4, a2, Fr(1)]
    res = [{'T': 'O', 'equation': 's = -s', 'rational_t': ['0', 'infinity']}]
    for xT in torsion_x:
        xT = Fr(xT); assert poleval(f, xT) == 0
        Dn = [A, 2 * r]                                   # 2 r x + A
        lin = padd(pscale([Fr(0), Fr(1)], -A), polmul([a2 + xT, Fr(1)], Dn))        # -A x + (a2 + x + xT) Dn
        Npol = polmul(lin, polmul([-xT, Fr(1)], [-xT, Fr(1)]))
        pol = ptrim(padd(polmul(f, Dn), pscale(Npol, -1)))
        assert pol, 'identity for a torsion point'
        deg = len(pol) - 1
        # x = A/(s - r):  F(s) = sum pol_k A^k (s - r)^(deg - k)
        F = [Fr(0)]
        for k, c in enumerate(pol):
            term = [c * A ** k]
            for _ in range(deg - k): term = polmul(term, [-r, Fr(1)])
            F = padd(F, term)
        F = ptrim(F); assert F
        # s = -i t:  (-i)^k = 1, -i, -1, i
        re = [Fr(0)] * len(F); im = [Fr(0)] * len(F)
        for k, c in enumerate(F):
            if k % 4 == 0: re[k] = c
            elif k % 4 == 1: im[k] = -c
            elif k % 4 == 2: re[k] = -c
            else: im[k] = c
        re, im = ptrim(re), ptrim(im)
        g = pgcd(re, im) if (re and im) else (re or im)
        roots = rational_roots(g)
        # the two special points are checked directly: s = xT-point and s(P) = infinity
        res.append({'T': '(%s, 0)' % xT, 'degree_F': len(F) - 1, 'gcd_degree': len(g) - 1, 'rational_t': [str(t) for t in roots],
                    's_of_T': str(r + A / xT) if xT != 0 else 'infinity'})
    return res

# ----------------------------------------------------------------------------------------------------------------
# the independent brute force: Hensel-lifted search over residue discs
# ----------------------------------------------------------------------------------------------------------------

def tree_quartic_soluble(c4, c2, c0, p, maxdepth=400):
    """Is N^2 = c4 M^4 + c2 M^2 e^2 + c0 e^4 soluble in Q_p with (M, e) != (0, 0)?  Integers c4, c2, c0, nonzero
    discriminant.  Exhaustive over residue discs: a disc x = a mod p^j of the chart g(x) = c4 x^4 + c2 x^2 + c0
    (and of the reversed chart for x in p Z_p) is
      decided   if v(g(a)) + delta <= j (delta = 1, or 3 for p = 2): g(x) has the square class of g(a) on the disc;
      a root    if v(g(a)) > 2 v(g'(a)): Hensel gives a zero of g in the disc (a point with N = 0);
      divided   into p discs otherwise.
    p = -1: real solubility.  No shared code with the local images above."""
    if p == -1: return c4 > 0 or c0 > 0 or (c2 > 0 and c2 * c2 - 4 * c4 * c0 >= 0) or (c2 * c2 - 4 * c4 * c0 >= 0 and c2 > 0)
    delta = 3 if p == 2 else 1
    def sq_class_trivial(vv, u):
        if vv % 2: return False
        return u % 8 == 1 if p == 2 else legendre(u, p) == 1
    for (k4, k2, k0, first) in ((c4, c2, c0, range(p)), (c0, c2, c4, [0])):
        g = lambda x: (k4 * x * x + k2) * x * x + k0
        dg = lambda x: (4 * k4 * x * x + 2 * k2) * x
        # second chart: x in p Z_p only (j starts at 1 with residue 0)
        stack = [(a, 1) for a in first]
        while stack:
            a, j = stack.pop()
            ga = g(a)
            if ga == 0: return True
            v = 0; u = ga
            while u % p == 0: u //= p; v += 1
            if v + delta <= j:
                if sq_class_trivial(v, u): return True
                continue
            da = dg(a)
            if da != 0:
                vd = 0; w = da
                while w % p == 0: w //= p; vd += 1
                if v > 2 * vd and j > vd: return True
            assert j < maxdepth, 'depth'
            M = p ** j
            stack += [(a + k * M, j + 1) for k in range(p)]
    return False

def tree_image(classes_at, f, decided, roots, p, shift, maxdepth):
    """The whole image of {x in Q_p : f(x) a nonzero square} under classes_at (a function of a rational x that is
    locally constant away from the roots of f), by exhaustion: z runs over Z_p, x = z / p^shift.
      A disc z = a mod p^j that contains no root of f is decided when decided(x_a, j - shift) holds (every factor
      has constant class on it: v(factor) + delta <= precision); then it contributes classes_at(x_a) if f(x_a) is a
      square, and nothing otherwise.  Undecided discs are divided into p discs.
      A disc that contains a root rho of f is divided until depth maxdepth; from there on the other factors have
      constant class, the image on the disc is one class (that of the 2-torsion point (rho, 0)), and it is read
      off from explicit points rho + n p^e of the disc with f a square (all must agree, and one must exist).
    roots: Fractions, or (integer modulo p^K, K) for the roots that are not rational.
    The classes of x outside p^(-shift) Z_p are trivial for the monic integral f used here (shift 0 for odd p,
    2 for p = 2).  No shared code with local_image."""
    P = Fr(p) ** shift
    far = classes_at(Fr(p) ** (-2 * (shift + 2))); assert not any(far), 'far point not trivial'
    img = {far}
    def root_in(rho, a, j):
        if isinstance(rho, tuple):
            r, K = rho; assert j + shift < K
            return (r * p ** shift - a) % p ** j == 0
        z = rho * P - a
        return z == 0 or val(z, p) >= j
    def near(rho, a, j):
        out = []
        for e in (j, j + 1, j + 2, j + 3):
            for nn in range(1, 60):
                if nn % p == 0: continue
                for sg in (1, -1):
                    base = Fr(rho[0] % p ** (j + 12), 1) if isinstance(rho, tuple) else rho
                    out.append(base + Fr(sg * nn * p ** e) / P)
        return out
    stack = [(a, 1) for a in range(p)]; nodes = 0
    while stack:
        a, j = stack.pop(); nodes += 1
        x = Fr(a) / P
        inside = [rho for rho in roots if root_in(rho, a, j)]
        if not inside:
            if decided(x, j - shift):
                fx = f(x)
                if is_qp_square(fx, p): img.add(classes_at(x))
                continue
        elif j >= maxdepth:
            assert len(inside) == 1, 'two roots in a terminal disc'
            found = set()
            for xx in near(inside[0], a, j):
                fz = f(xx)
                if fz != 0 and is_qp_square(fz, p) and (xx * P - a).numerator % p ** j == 0 and (xx * P - a).denominator % p:
                    found.add(classes_at(xx))
            assert len(found) == 1, 'terminal disc: %d classes' % len(found)
            img |= found
            continue
        assert j < maxdepth + 40, 'depth'
        M = p ** j
        stack += [(a + k * M, j + 1) for k in range(p)]
    return img, nodes
