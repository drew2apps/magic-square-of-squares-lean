"""Written by an AI model (z20), not read by a person.

Independent check of PAIRING_FORMULA_4.md (note4), written from the note's text, without importing any bundle code.
  * Sel^2 of E: y^2 = x(x - A^2)(x - C^2) from local images found by random points (exact rationals; PARI only for
    hilbert(), factor() and p-adic square roots);
  * the pairing by Cassels' formula (1) evaluated DIRECTLY: for each a = (1, d, d) and each place v | 2ABC, a random
    point of D_a(Q_v) is searched (u random in Q_v), the three forms u - A, u - C, u_m - u_* are evaluated and
    paired with b_*, b_m, b_r; the real place is evaluated too; TWO independent random points per place are used
    and must give the same t_v (local constancy, T2) -- otherwise the value is "undecided";
  * formula (2) of the note, S' of section 4 and Theta (3), each written from the text.
Usage: python3 -I z20_pairing.py m n cv [seed]   (cv = 08 or LU)  ->  one JSON line
"""
import sys, json, random, itertools
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari()

def primes_of(n):
    n = abs(int(n))
    if n < 2:
        return []
    f = pari.factor(n)
    return [int(q) for q in f[0]]

def sqf(n):
    n = int(n); s = -1 if n < 0 else 1; r = 1
    f = pari.factor(abs(n))
    for q, e in zip(f[0], f[1]):
        if int(e) % 2:
            r *= int(q)
    return s * r

def vp(x, p):
    x = Fr(x)
    if x == 0:
        return None
    a, b = x.numerator, x.denominator; v = 0
    while a % p == 0:
        a //= p; v += 1
    while b % p == 0:
        b //= p; v -= 1
    return v

def unit(x, p):
    x = Fr(x); v = vp(x, p)
    return x / Fr(p) ** v

def unit_mod(x, p, k):
    """unit part of rational x modulo p^k, as an integer"""
    u = unit(x, p); M = p ** k
    return (u.numerator * pow(u.denominator, -1, M)) % M

def issq(x, p):
    """non-zero rational x a square in Q_p (p prime) or in R (p = 0)"""
    x = Fr(x)
    if x == 0:
        return False
    if p == 0:
        return x > 0
    if vp(x, p) % 2:
        return False
    if p == 2:
        return unit_mod(x, 2, 3) == 1
    return pow(unit_mod(x, p, 1), (p - 1) // 2, p) == 1

def clsvec(x, p):
    """F2-vector of the class of rational x in Q_p^x / squares"""
    v = vp(x, p) % 2
    if p == 2:
        u = unit_mod(x, 2, 3)
        return (v, 1 if u % 4 == 3 else 0, 1 if u % 8 in (3, 5) else 0)
    u = unit_mod(x, p, 1)
    return (v, 0 if pow(u, (p - 1) // 2, p) == 1 else 1)

def hil(x, y, p):
    """Hilbert symbol of non-zero rationals; p = 0 is the real place"""
    x = Fr(x); y = Fr(y)
    if p == 0:
        return -1 if (x < 0 and y < 0) else 1
    xi = x.numerator * x.denominator; yi = y.numerator * y.denominator
    return int(pari.hilbert(xi, yi, p))

def padic_sqrt_approx(x, p, k=12):
    """rational approximation r of a square root of rational x in Q_p (x must be a square), accurate to p^(v+k)"""
    x = Fr(x); v = vp(x, p); assert v % 2 == 0
    u = unit(x, p)
    N = k + 4
    s = pari(f'sqrt(({u.numerator})/({u.denominator}) + O({p}^{N}))')
    s = int(pari.lift(s))
    return Fr(p) ** (v // 2) * s

def triple(m, n, cv):
    if cv == '08':
        A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    else:
        A, B, C = 2 * m * n, m * m - n * n, m * m + n * n
    if m % 2 and n % 2:
        A, B, C = A // 2, B // 2, C // 2
    if A % 2 == 0 and B % 2 == 0:
        raise ValueError
    return A, B, C

def rand_padic(p, rng, vmin=-4, vmax=6):
    v = rng.randint(vmin, vmax)
    u = rng.randrange(1, p ** 8)
    while u % p == 0:
        u = rng.randrange(1, p ** 8)
    return Fr(u) * Fr(p) ** v

# ---------------------------------------------------------------- Sel^2
def local_image(A, C, p, rng):
    e2, e3 = A * A, C * C
    want = 3 if p == 2 else 2
    vecs = []
    def add(v):
        # Gaussian elimination over F2, vectors as ints
        for b in vecs:
            v = min(v, v ^ b)
        if v:
            vecs.append(v)
            vecs.sort(reverse=True)
    def tobits(c1, c2):
        t = clsvec(c1, p) + clsvec(c2, p)
        return sum(b << i for i, b in enumerate(t))
    # 2-torsion: T_r -> (e2 e3, -e2) ; T_m -> (e2, e2(e2-e3)) ; both computed with the product rule
    add(tobits(e2 * e3, -e2)); add(tobits(e2, e2 * (e2 - e3)))
    tries = 0
    while len(vecs) < want:
        tries += 1
        assert tries < 200000, (A, C, p)
        x = rand_padic(p, rng)
        if rng.random() < 0.5:
            x = x + rng.choice([e2, e3, 0])
        f = x * (x - e2) * (x - e3)
        if f != 0 and issq(f, p):
            add(tobits(x, x - e2))
    return vecs, tobits

def reduce(v, basis):
    for b in basis:
        v = min(v, v ^ b)
    return v

def sel2(A, C, rng):
    S = sorted({2} | set(primes_of(A)) | set(primes_of(C)) | set(primes_of(C * C - A * A)))
    LI = {p: local_image(A, C, p, rng) for p in S}
    gens = [-1] + S
    gp = [(g, 1) for g in gens] + [(1, g) for g in gens]
    # linear map F2^len(gp) -> prod_p (local classes / image) x (sign of c1)
    rows = []
    for (c1, c2) in gp:
        out = []
        for p in S:
            vecs, tobits = LI[p]
            out.append(reduce(tobits(c1, c2), vecs))
        out.append(1 if c1 < 0 else 0)
        rows.append(tuple(out))
    # kernel by brute Gaussian elimination: represent each row as big int by concatenation
    width = 8
    def pack(t):
        r = 0
        for i, x in enumerate(t):
            r |= x << (width * i)
        return r
    R = [pack(t) for t in rows]
    # augmented: (image, combination)
    piv = []  # list of (img, comb)
    kernel = []
    for i, r in enumerate(R):
        img, comb = r, 1 << i
        for (pi, pc) in piv:
            if img ^ pi < img:
                img ^= pi; comb ^= pc
        if img == 0:
            kernel.append(comb)
        else:
            piv.append((img, comb))
            piv.sort(key=lambda t: -t[0])
    # reduce kernel to independent set
    kb = []
    for k in kernel:
        for b in kb:
            k = min(k, k ^ b)
        if k:
            kb.append(k); kb.sort(reverse=True)
    basis = []
    for k in kb:
        c1 = c2 = 1
        for i, x in enumerate(gp):
            if k >> i & 1:
                c1 *= x[0]; c2 *= x[1]
        basis.append((sqf(c1), sqf(c2)))
    return basis, S

def span(basis):
    els = [(1, 1)]
    for b in basis:
        els += [(sqf(x[0] * b[0]), sqf(x[1] * b[1])) for x in els]
    return els

# ---------------------------------------------------------------- Cassels' formula (1), evaluated directly
def point_on_Da(A, C, d, p, rng, tries=20000):
    """a point (u, u_m, u_*) of D_a(Q_p), a = (1, d, d), with the three forms non-zero; u_m, u_* as p-adic approximants"""
    for _ in range(tries):
        if rng.random() < 0.5:
            u = rand_padic(p, rng)
        else:
            u = rng.choice([A, -A, C, -C, 0]) + rand_padic(p, rng, -2, 3 * (vp(A, p) + vp(C, p)) + 10)
        X1 = u * u - A * A; X2 = u * u - C * C
        if X1 == 0 or X2 == 0:
            continue
        if issq(X1 / d, p) and issq(X2 / d, p):
            um = padic_sqrt_approx(X1 / d, p)
            us = padic_sqrt_approx(X2 / d, p)
            if rng.random() < 0.5:
                us = -us
            return u, um, us
    return None

def lm_us_class(um, us, p, X1, X2, d):
    """class of u_m - u_* in Q_p (approximants accurate enough); use (u_m - u_*)(u_m + u_*) = (X1 - X2)/d for safety"""
    diff = um - us; summ = um + us
    # pick the one with smaller valuation, deduce the other from the product
    prod = (X1 - X2) / d
    if diff != 0 and (summ == 0 or vp(diff, p) <= vp(summ, p)):
        # diff is accurately known only up to the approximation; valuation small compared to precision
        return diff
    return prod / summ

def t_v(A, C, d, b, p, pt):
    u, um, us = pt
    br, bm = b; bs = sqf(br * bm)
    X1 = u * u - A * A; X2 = u * u - C * C
    w = lm_us_class(um, us, p, X1, X2, d)
    return hil(u - A, bs, p) * hil(u - C, bm, p) * hil(w, br, p)

def t_inf(A, C, d, b):
    br, bm = b; bs = sqf(br * bm)
    if d > 0:
        u = Fr(10 * C + 1)  # u^2 > C^2
        # u_m = sqrt((u^2 - A^2)/d) > u_* = sqrt((u^2 - C^2)/d) > 0
        return hil(u - A, bs, 0) * hil(u - C, bm, 0) * hil(1, br, 0)
    u = Fr(0)
    # u_m = A/sqrt(-d), u_* = C/sqrt(-d): u_m - u_* has the sign of A - C
    return hil(-A, bs, 0) * hil(-C, bm, 0) * hil(A - C, br, 0)

def cassels_direct(A, C, d, b, pts):
    val = t_inf(A, C, d, b)
    for p, (P1, P2) in pts.items():
        x1 = t_v(A, C, d, b, p, P1); x2 = t_v(A, C, d, b, p, P2)
        if x1 != x2:
            return None
        val *= x1
    return val

# ---------------------------------------------------------------- formula (2), S', Theta, from the note's text
def formula2(A, B, C, d, b):
    br, bm = b; bs = sqf(br * bm)
    val = 1
    for p in primes_of(B):
        cond = ((C + A) % 8 == 0) if p == 2 else ((C + A) % p == 0)
        if cond:
            val *= hil(d, bs, p)
    places = set(primes_of(A * C))
    if A % 2 == 0:
        places.add(2)
    for v in places:
        if issq(d, v):
            s = padic_sqrt_approx(d, v)
            val *= hil(2 * s, br, v)
        else:
            assert issq(-d, v), ('dichotomy fails', A, C, d, v)
            r = padic_sqrt_approx(-d, v)
            val *= hil(-A, bs, v) * hil(-C, bm, v) * hil((A - C) * r, br, v)
    return val

def Sprime(A, B, C):
    gens = [-1] + primes_of(B)
    places = list(primes_of(A * C)) + ([2] if A % 2 == 0 else [])
    out = set()
    for k in range(1 << len(gens)):
        beta = 1
        for i, g in enumerate(gens):
            if k >> i & 1:
                beta *= g
        if all(issq(beta, p) or issq(-beta, p) for p in places):
            out.add(beta)
    return out

def Theta(A, B, C, d, beta):
    val = 1
    for p in primes_of(B):
        cond = ((C + A) % 8 == 0) if p == 2 else ((C + A) % p == 0)
        if cond:
            val *= hil(d, beta, p)
    places = set(primes_of(A * C)) | ({2} if A % 2 == 0 else set())
    for v in places:
        if (not issq(d, v)) and issq(-d, v):
            val *= hil(A * C, beta, v)
    return val

def run(m, n, cv, seed=1):
    rng = random.Random(seed)
    A, B, C = triple(m, n, cv)
    basis, S = sel2(A, C, rng)
    els = span(basis)
    assert len(set(els)) == 2 ** len(basis)
    h2 = (A % 2 == 0) or (C - A) % 32 == 0 or (C + A) % 32 == 0
    res = {'agree12': 0, 'dis12': 0, 'undec': 0, 'dis_list': []}
    Sp = Sprime(A, B, C)
    sp_ok = (Sp == {x[1] for x in els if x[0] == 1})
    th = {'agree': 0, 'dis': 0}
    for a in els:
        if a[0] != 1:
            continue
        d = a[1]
        pts = {}
        for p in S:
            P1 = point_on_Da(A, C, d, p, rng); P2 = point_on_Da(A, C, d, p, rng)
            assert P1 and P2, ('no local point', p, d)
            pts[p] = (P1, P2)
        for b in els:
            ref = cassels_direct(A, C, d, b, pts)
            if ref is None:
                res['undec'] += 1; continue
            f2 = formula2(A, B, C, d, b) if h2 or True else None
            if f2 == ref:
                res['agree12'] += 1
            else:
                res['dis12'] += 1
                if len(res['dis_list']) < 3:
                    res['dis_list'].append([d, list(b)])
            if b[0] == 1:
                th['agree' if Theta(A, B, C, d, b[1]) == ref else 'dis'] += 1
    return dict(m=m, n=n, cv=cv, A=A, B=B, C=C, h2=h2, dim=len(basis), sp_dim=len(Sp).bit_length() - 1,
                sp_ok=sp_ok, **res, th=th)

if __name__ == '__main__':
    m, n, cv = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    print(json.dumps(run(m, n, cv, seed)))
