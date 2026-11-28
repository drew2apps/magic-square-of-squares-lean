"""Written by an AI model (z23), not read by a person.

Local test of the laws (i)-(iv) of Theorem E on exact p-adic points: integer (u, v) (all residues of t modulo p^2 in
both charts, with random higher digits), kept when F0, F8, L, U are non-zero squares in Q_p (exact on integers);
the rational classes of gamma0, gamma8 in Q_p^x / +-Q_p^x2 are computed exactly from the Gaussian integers, and the
laws are checked. No repository code.
usage: python3 -I z23_local.py NRATIOS SEED"""
import sys, math, random, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z

NR = int(sys.argv[1]) if len(sys.argv) > 1 else 200
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)


def vp(x, p):
    if x == 0:
        return 10 ** 9
    v = 0
    while x % p == 0:
        x //= p; v += 1
    return v


def sq_Qp(x, p):
    """x a non-zero integer: is it a square in Q_p?"""
    if x == 0:
        return False
    v = vp(x, p)
    if v % 2:
        return False
    u = x // p ** v
    if p == 2:
        return u % 8 == 1
    return Z.legendre(u, p) == 1


def iota(p, K):
    """sqrt(-1) mod p^K for p = 1 mod 4."""
    for a in range(2, p):
        r = pow(a, (p - 1) // 4, p)
        if r * r % p == p - 1:
            break
    mod = p
    while mod < p ** K:
        mod = min(mod * mod, p ** K)
        r = (r - (r * r + 1) * pow(2 * r, -1, mod)) % mod
    assert (r * r + 1) % p ** K == 0
    return r


SQ8 = None
def unit_squares_mod8():
    s = set()
    for a in range(8):
        for b in range(8):
            if (a + b) % 2 == 1:          # unit of Z_2[i]: a + b odd
                s.add(((a * a - b * b) % 8, (2 * a * b) % 8))
    return s


def is_sq_Z2i(x, y):
    """x + iy in Z[i], non-zero: a square in Q_2(i)?"""
    global SQ8
    if SQ8 is None:
        SQ8 = unit_squares_mod8()
    w = 0
    while (x - y) % 2 == 0:              # divisible by 1+i: (x+iy)(1-i)/2
        x, y = (x + y) // 2, (y - x) // 2
        w += 1
    if w % 2:
        return False
    return (x % 8, y % 8) in SQ8


def class_at(z, p, IOTA, K):
    """rational class of z = (x, y) (norm a square in Q_p) in Q_p^x / +-Q_p^x2, as an integer representative:
    odd p: p^e (p = 3 mod 4) or p^e * (1 or a fixed non-residue) (p = 1 mod 4); p = 2: one of 1, 3, 2, 6."""
    x, y = z
    if p == 2:
        hits = [r for r in (1, 3, 2, 6) if is_sq_Z2i(r * x, r * y)]
        assert len(hits) == 1, (z, hits)
        return hits[0]
    if p % 4 == 3:
        w = min(vp(x, p), vp(y, p))
        return p ** (w % 2)
    mod = p ** K
    c1 = (x + IOTA * y) % mod
    c2 = (x - IOTA * y) % mod
    out = []
    for c in (c1, c2):
        v = vp(c, p)
        assert v < K - 2, 'precision'
        u = c // p ** v
        out.append((v % 2, Z.legendre(u, p)))
    assert out[0] == out[1], (z, p, out)   # the class is rational
    e, l = out[0]
    nr = next(a for a in range(2, p) if Z.legendre(a, p) == -1)
    return p ** e * (1 if l == 1 else nr)


def class_mul(a, b, p):
    """product of two classes (integer representatives) as a class representative."""
    x = a * b
    v = vp(x, p)
    u = x // p ** v
    if p == 2:
        u8 = u % 8
        u8 = 1 if u8 in (1, 7) else 3
        return 2 ** (v % 2) * u8
    if p % 4 == 3:
        return p ** (v % 2)
    nr = next(t for t in range(2, p) if Z.legendre(t, p) == -1)
    return p ** (v % 2) * (1 if Z.legendre(u, p) == 1 else nr)


def points(p, rng, n_lift=3):
    mod = p * p if p > 2 else 64
    res = list(range(mod)) if mod <= 400 else [0, 1, p] + rng.sample(range(mod), 400)
    for t0 in res:
        for _ in range(n_lift):
            t = t0 + mod * rng.randrange(0, p ** 6)
            yield (t, 1)
            yield (1, t)
            # near-higher-order: a deeper multiple of p
            t2 = t0 * p ** rng.randrange(1, 4) + mod * p ** 3 * rng.randrange(0, p ** 3)
            yield (t2, 1)
            yield (1, t2)


c = collections.Counter()
fails = []
done = 0
while done < NR:
    m = rng.randrange(3, 3000)
    n = rng.randrange(1, m)
    if math.gcd(m, n) != 1 or not Z.h2(m, n):
        continue
    done += 1
    opp = (m * n) % 2 == 0
    A, C = m * m - n * n, m * m + n * n
    primes = {2} | set(Z.fac(m * n)) | set(Z.fac(A * C))
    # two good primes as well
    for q in (3, 5, 7, 11, 13, 17, 29, 37):
        if (m * n * A * C) % q:
            primes.add(q)
    for p in sorted(primes):
        if p > 200:
            continue
        K = 40
        IOTA = iota(p, K) if p % 4 == 1 else None
        for (u, v) in points(p, rng):
            if math.gcd(u, v) != 1:
                continue
            F = Z.four_forms(m, n, u, v)
            if not all(sq_Qp(x, p) for x in F):
                continue
            g0, g8, gL, gU = Z.gforms(m, n, u, v)
            c0 = class_at(g0, p, IOTA, K); c8 = class_at(g8, p, IOTA, K)
            cl = class_mul(class_mul(c0, c8, p), m * n, p)   # local class of mn d0 d8
            c['local points'] += 1
            v0, v8 = vp(c0, p), vp(c8, p)
            if p > 2 and (m * n) % p:
                c['(i) cases'] += 1; ok = v0 % 2 == 0 and v8 % 2 == 0; c['(i) holds'] += ok
                if not ok: fails.append(('i', m, n, p, u, v))
            if p > 2 and (m * n) % p == 0:
                if p % 8 in (3, 5):
                    c['(ii) cases, p = +-3 (8)'] += 1; ok = (v0 + v8) % 2 == 0; c['(ii) holds'] += ok
                    if not ok: fails.append(('ii', m, n, p, u, v))
                else:
                    c['p | mn, p = +-1 (8), v_p(d0 d8) odd (law is not vacuous)'] += (v0 + v8) % 2
            if p == 2:
                if opp:
                    c['(iii) cases, opposite parity'] += 1; ok = (v0 + v8) % 2 == 1; c['(iii) holds, opposite parity'] += ok
                else:
                    c['(iii) cases, both odd'] += 1; ok = cl == 1; c['(iii) holds, both odd'] += ok
                    c['  both odd: local class of d0 d8 (mod +-sq) nontrivial'] += class_mul(c0, c8, 2) != 1
                if not ok: fails.append(('iii', m, n, p, u, v))
            if p > 2 and p % 4 == 1 and (A * C) % p == 0:
                c['(iv) cases'] += 1; ok = cl == 1; c['(iv) holds'] += ok
                c['  (iv): d0 d8 alone non-square here'] += class_mul(c0, c8, p) != 1
                if not ok: fails.append(('iv', m, n, p, u, v))
print('ratios:', NR)
for k, v in sorted(c.items()):
    print('  %s: %d' % (k, v))
print('failures:', fails[:10], len(fails))
print('# matches' if not fails else '# DIFFERS')
