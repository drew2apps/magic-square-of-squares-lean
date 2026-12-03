# Written by an AI model (k12), not read by a person.
"""Exact lower bound (and, with PARI's S-unit generators, the value) of dim_F2 Sel^2(E/Q) for
E : y^2 = x(x^2 + a x + b), as a subgroup of K*/K*^2, K = Q[w]/(w^2 - D), D = a^2 - 4b (a field or Q x Q).

Exactness: every square test is exact (rational valuations, Legendre symbols, p-adic square roots carried to a
precision that is checked to decide the class).  The local image at a place v is the span of sampled classes
x - theta of points of E(Q_v); sampling stops when the span reaches the known size
|E(Q_v)/2E(Q_v)| = |E(Q_v)[2]| * |2|_v^{-1} (|E(R)[2]|/2 at infinity), so each local image is exact.
The global group is spanned by generators from PARI (untrusted); every prime dividing a generator's norm is
added as a place, so the returned kernel elements are exactly everywhere locally in the image (an exact lower
bound on dim Sel^2).  If PARI's generators span K(S,2), the value is exact."""
import random, math
from fractions import Fraction as Fr

def vp(p, n):
    n = abs(n); v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

def leg(u, p):
    u %= p
    return pow(u, (p - 1) // 2, p) == 1

def unit_sq(p, u):
    """u a p-adic unit given as an integer (p odd: mod p; p = 2: mod 8)"""
    if p == 2: return u % 8 == 1
    return leg(u, p)

def is_sq_Qp(p, z):
    z = Fr(z)
    if z == 0: return False
    nu, de = z.numerator, z.denominator
    v = vp(p, nu) - vp(p, de)
    if v % 2: return False
    u = (nu // p ** vp(p, nu)) * (de // p ** vp(p, de))
    return unit_sq(p, u)

def is_sq_R(z): return Fr(z) > 0

def sqrt_unit(p, u, N):
    """r with r^2 = u mod p^N, u a unit square in Z_p (p=2: u = 1 mod 8)"""
    M = p ** N
    if p == 2:
        assert u % 8 == 1
        r = 1
        for k in range(3, N):
            if (r * r - u) % (2 ** (k + 1)) != 0:
                r += 2 ** (k - 1)
        assert (r * r - u) % M == 0
        return r % M
    u0 = u
    u %= p
    # Tonelli-Shanks for p
    if p % 4 == 3:
        r = pow(u, (p + 1) // 4, p)
    else:
        q, s = p - 1, 0
        while q % 2 == 0: q //= 2; s += 1
        z = 2
        while leg(z, p): z += 1
        mm, c, t, r = s, pow(z, q, p), pow(u, q, p), pow(u, (q + 1) // 2, p)
        while t != 1:
            i, t2 = 0, t
            while t2 != 1: t2 = t2 * t2 % p; i += 1
            bb = pow(c, 1 << (mm - i - 1), p)
            mm, c, t, r = i, bb * bb % p, t * bb * bb % p, r * bb % p
    # Hensel
    pk = p
    while pk < M:
        pk = min(pk * pk, M)
        r = (r - (r * r - u0) * pow(2 * r, -1, pk)) % pk
    assert (r * r - u0) % M == 0
    return r % M

def sq_class_known(p, t, prec):
    """t known modulo p^prec (integer); return True/False if its square class is decided, else None"""
    t %= p ** prec
    if t == 0: return None
    v = vp(p, t)
    need = 3 if p == 2 else 1
    if v + need > prec: return None
    if v % 2: return False
    return unit_sq(p, (t // p ** v) % (p ** need))

def is_sq_Kp(p, D, a1, a2):
    """is a1 + a2*w (a1, a2 Fractions, w^2 = D) a square in (Q_p[w]/(w^2-D))* ?  (norm assumed nonzero)"""
    a1, a2 = Fr(a1), Fr(a2)
    den = math.lcm(a1.denominator, a2.denominator)
    a1, a2 = int(a1 * den * den), int(a2 * den * den)
    Nm = a1 * a1 - D * a2 * a2
    assert Nm != 0
    if not is_sq_Qp(p, Nm): return False
    if a2 == 0:
        return is_sq_Qp(p, a1) or is_sq_Qp(p, Fr(a1, D))
    k = vp(p, Nm) // 2
    u = Nm // p ** (2 * k)
    for N in (64, 256, 1024, 4096):
        r = sqrt_unit(p, u, N)
        n = p ** k * r
        res = []
        for eps in (1, -1):
            c = sq_class_known(p, 2 * (a1 + eps * n), N + k)
            res.append(c)
        if True in res: return True
        if res == [False, False]: return False
    raise RuntimeError('precision')

def is_sq_Kinf(D, a1, a2):
    a1, a2 = Fr(a1), Fr(a2)
    if D < 0: return True
    Nm = a1 * a1 - D * a2 * a2
    return Nm > 0 and a1 > 0

def kmul(D, x, y):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def norm(D, x): return x[0] * x[0] - D * x[1] * x[1]

def issq(v, D, x):
    return is_sq_Kinf(D, *x) if v == 0 else is_sq_Kp(v, D, *x)

def is_square_int(n):
    if n < 0: return False
    r = math.isqrt(n); return r * r == n

def in_span(v, D, x, B):
    for m in range(1 << len(B)):
        y = x
        for j in range(len(B)):
            if m >> j & 1: y = kmul(D, y, B[j])
        if issq(v, D, y): return m
    return None

def D_is_sq_local(v, D):
    if v == 0: return D > 0
    return is_sq_Qp(v, D)

def local_image(v, a, b, D, rng, tries=20000):
    """basis (list of K elements) of the image of E(Q_v) in K_v*/K_v*^2"""
    dsq = D_is_sq_local(v, D)
    if v == 0: dim = 1 if D > 0 else 0
    else: dim = 1 + (1 if dsq else 0) + (1 if v == 2 else 0)
    B = []
    def add(x):
        if x[0] == 0 and x[1] == 0: return
        if norm(D, x) == 0: return
        if in_span(v, D, x, B) is None: B.append(x)
    f = lambda x: x * (x * x + a * x + b)
    def cls(x):  # x - theta, theta = (-a + w)/2  ->  (2x + a - w)/2
        return (Fr(2 * x + a, 2), Fr(-1, 2))
    if v != 0:
        add((Fr(a, 2), Fr(-1, 2)))  # T = (0,0): -theta
    roots = []
    if v != 0 and dsq:
        N = 80
        k = vp(v, D) // 2; u = D // v ** (2 * k)
        r = v ** k * sqrt_unit(v, u, N)
        M = v ** (N + k)
        for s in (r, -r):
            roots.append(Fr(-a + s, 2))  # approximate root in Z_p (as rational, accurate mod p^(N+k-1))
    it = 0
    while len(B) < dim and it < tries:
        it += 1
        if v == 0:
            x = Fr(rng.randint(-10**6, 10**6), rng.randint(1, 1000)) * rng.choice([1, 10, 1000, 10**6, 10**12, 10**20])
            if D > 0 and rng.random() < 0.7:
                sq = Fr(math.isqrt(D * 10**40), 10**20)
                r = rng.choice([Fr(0), (-a + sq) / 2, (-a - sq) / 2])
                x = r + Fr(rng.randint(-10**6, 10**6), 10**6) * Fr(10) ** rng.randint(-60, 30)
        else:
            j = rng.randint(-8, 12)
            m = rng.randint(1, v ** 12)
            if roots and rng.random() < 0.5:
                x = rng.choice(roots) + Fr(v) ** rng.randint(0, 30) * m
            elif rng.random() < 0.2:
                x = Fr(v) ** rng.randint(0, 30) * m  # near 0
            elif rng.random() < 0.3:
                x = Fr(-a, 2) + Fr(v) ** rng.randint(-2, 30) * m  # near the centre of x^2 + ax + b
            else:
                x = Fr(m) * Fr(v) ** j
        fx = f(x)
        if fx == 0: continue
        ok = is_sq_R(fx) if v == 0 else is_sq_Qp(v, fx)
        if not ok: continue
        add(cls(x))
    if len(B) < dim:
        raise RuntimeError(f'local image at {v}: {len(B)} < {dim}')
    return B

def full_dim(v, D):
    if v == 0: return 2 if D > 0 else 0
    dsq = D_is_sq_local(v, D)
    base = 2 if v != 2 else 3
    return base * (2 if dsq else 1) if v != 2 else (6 if dsq else 4)

def sq_part(D):
    f = 1
    for q in primes_of(D):
        f *= q ** (vp(q, D) // 2)
    return f

def complement(v, D, B, rng):
    """extend B to a basis of K_v*/K_v*^2; return the added elements"""
    dimf = full_dim(v, D)
    f = sq_part(D)
    C = []
    cand = []
    if v != 0:
        cand += [(Fr(v), Fr(0)), (Fr(0), Fr(1, f)), (Fr(v), Fr(1, f)), (Fr(1), Fr(v, f)), (Fr(-1), Fr(0))]
        D0 = D // (f * f)
        if D0 % v and is_sq_Qp(v, D0):
            s0 = sqrt_unit(v, D0 % (v ** 10) if v != 2 else D0 % 2**20, 8)
            cand += [(Fr(-s0 + v), Fr(1, f)), (Fr(s0 + v), Fr(1, f)), (Fr(-s0 + v * v), Fr(1, f)), (Fr(s0 + 2 * v), Fr(1, f))]
    else:
        cand += [(Fr(-1), Fr(0)), (Fr(0), Fr(1)), (Fr(1), Fr(1)), (Fr(-1), Fr(1))]
    it = 0
    while len(B) + len(C) < dimf:
        if cand: x = cand.pop(0)
        else:
            it += 1
            if it > 5000: raise RuntimeError('complement')
            x = (Fr(rng.randint(-30, 30)), Fr(rng.randint(-30, 30), f))
            if rng.random() < 0.5 and v != 0: x = (x[0] * v, x[1])
            if rng.random() < 0.3 and v != 0: x = (x[0], x[1] * v)
        if norm(D, x) == 0: continue
        if in_span(v, D, x, B + C) is None: C.append(x)
    return C

def coords(v, D, g, B, C):
    m = in_span(v, D, g, B + C)
    assert m is not None
    return m >> len(B)  # the C-part

def primes_of(n):
    n = abs(n); out = []
    p = 2
    while p * p <= n and p < 10**6:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        # remaining cofactor: must be prime (checked by sympy)
        import sympy
        if sympy.isprime(n): out.append(n)
        else:
            out += [q for q in sympy.factorint(n)]
    return sorted(set(out))

def kernel_F2(rows, ncols):
    """rows: list of ints (bit vectors of length ncols); return basis of {c : sum c_i rows_i = 0} as bitmasks"""
    n = len(rows)
    aug = [(rows[i], 1 << i) for i in range(n)]
    piv = []
    basis = []
    for r, t in aug:
        for (pr, pt, pb) in piv:
            if r >> pb & 1: r ^= pr; t ^= pt
        if r == 0: basis.append(t)
        else:
            pb = r.bit_length() - 1
            piv.append((r, t, pb))
    return basis

def selmer(a, b, gens, extra_places=(), seed=1):
    """gens: list of K elements (Fraction pairs) generating the global group; returns (dim of kernel, kernel basis
    as products of gens, places)"""
    D = a * a - 4 * b
    rng = random.Random(seed)
    S = set(primes_of(2 * b * D)) | {2} | set(extra_places)
    for g in gens:
        den = math.lcm(Fr(g[0]).denominator, Fr(g[1]).denominator)
        S |= set(primes_of(int(norm(D, (g[0] * den, g[1] * den)))))
    places = [0] + sorted(S)
    cols = []
    rows = [0] * len(gens)
    off = 0
    for v in places:
        B = local_image(v, a, b, D, rng)
        C = complement(v, D, B, rng)
        for i, g in enumerate(gens):
            rows[i] |= coords(v, D, g, B, C) << off
        off += len(C)
    ker = kernel_F2(rows, off)
    return len(ker), ker, places
