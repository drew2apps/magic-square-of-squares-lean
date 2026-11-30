"""Written by an AI model, not read by a person.

7H-D-search.py -- independent brute-force test of the conclusions of CONE_DIAGONAL.md (no PARI, no Sage).

(a) For k = 4, 5, 6: all s = a/b (0 <= a <= b <= B, gcd 1, and their negatives by symmetry) give u = (1+is)/(1-is),
    t = 2s/(1-s^2) (circle parameter of U = u^2).  A solution of (C) needs P(t) and P(-t) to be rational squares
    (CONE_DIAGONAL.md, 7H-D-0).  The script lists the s for which both are squares.  Expected: only s with
    t in {0, infinity} (s = 0, +-1), i.e. U = +-1.
(b) Direct test of the relation (C) on the torus: all pairs zeta = a/abar, eta = b/bbar with a, b in a box of
    Gaussian integers; lists the pairs with (C) = 0 for some sign pattern.  Expected: only zeta/eta in {+-1, +-i}.

(c) For p = 3 mod 4 (7 primes), the abscissas of the F_p-points of (C) on the two norm-one groups satisfy the
    "weak" conditions used in 7H-D-chabauty.py (a consistency test of 7H-D-0 and of that script's sets).

Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-search.py
"""
from fractions import Fraction
from math import gcd, isqrt, comb

print("Written by an AI model, not read by a person.")
ok = True
B = 400


def is_sq(n):
    if n < 0:
        return False
    r = isqrt(n)
    return r * r == n


def im_pow_coeffs(n):
    """coefficients of Im (1+it)^n as a polynomial in t"""
    c = [0] * (n + 1)
    for j in range(1, n + 1, 2):
        c[j] = comb(n, j) * (-1) ** ((j - 1) // 2)
    return c


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


for k in (4, 5, 6):
    one = [1]
    for _ in range(k):
        one = pmul(one, [1, 0, 1])
    N = padd(im_pow_coeffs(2 * k), pmul([1, 0, 1], im_pow_coeffs(2 * k - 2)))
    P = padd(one, N)
    deg = 2 * k
    found = []
    count = 0
    for b in range(1, B + 1):
        for a in range(0, b + 1):
            if gcd(a, b) != 1:
                continue
            count += 1
            # t = m/n with m = 2ab, n = b^2 - a^2
            m, n = 2 * a * b, b * b - a * a
            if n == 0:
                found.append((a, b, 'inf'))
                continue
            g = gcd(m, n)
            m, n = m // g, n // g
            # n^deg P(m/n) and n^deg P(-m/n)  (deg even, so the square class is that of P(t))
            vp = sum(P[i] * m**i * n ** (deg - i) for i in range(deg + 1))
            if not is_sq(vp):
                continue
            vm = sum(P[i] * (-m) ** i * n ** (deg - i) for i in range(deg + 1))
            if is_sq(vm):
                found.append((a, b, str(Fraction(m, n))))
    triv = all(tt in ('0', 'inf') for (_, _, tt) in found)
    print("(a) k = %d: %d values s = a/b in [0, 1] with b <= %d; P(t), P(-t) both squares for (a, b, t) in %s; "
          "only t in {0, inf}: %s" % (k, count, B, found, triv))
    if not triv:
        ok = False

# (b) direct test on the torus
BOX = 7
gauss = []
seen = set()
for a in range(0, BOX + 1):
    for b in range(-BOX, BOX + 1):
        if (a, b) == (0, 0):
            continue
        n = a * a + b * b
        z = (Fraction(a * a - b * b, n), Fraction(2 * a * b, n))  # a/abar
        if z not in seen:
            seen.add(z)
            gauss.append(z)


def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cpow(x, n):
    r = (Fraction(1), Fraction(0))
    for _ in range(n):
        r = cmul(r, x)
    return r


units = {(Fraction(1), Fraction(0)), (Fraction(-1), Fraction(0)), (Fraction(0), Fraction(1)), (Fraction(0), Fraction(-1))}
for k in (4, 5, 6):
    nsol = ntriv = npairs = 0
    for ze in gauss:
        for et in gauss:
            npairs += 1
            u = cmul(ze, (et[0], -et[1]))
            U = cmul(u, u)
            V = cpow(cmul(ze, et), 2 * k)
            a1, a3, a2 = cpow(U, k)[1], cpow(U, k - 1)[1], V[1]
            if any(a1 + e2 * a2 + e3 * a3 == 0 for e2 in (1, -1) for e3 in (1, -1)):
                nsol += 1
                if u in units:
                    ntriv += 1
    print("(b) k = %d: %d pairs (zeta, eta) of norm-one elements a/abar, |Re a|, |Im a| <= %d; relation (C) holds "
          "for some signs in %d pairs, of which zeta/eta in {1,-1,i,-i}: %d" % (k, npairs, BOX, nsol, ntriv))
    if nsol != ntriv:
        ok = False

# (c) reduction modulo p = 3 mod 4: the abscissas of the F_p-points of (C) ("strong" admissible set of
#     7H-D-chabauty.py) must satisfy the "weak" conditions (x, 1+x, P(t), P(-t) squares or 0 mod p); pure Python,
#     independent of the Sage code.
def legendre_ok(a, p):
    a %= p
    return a == 0 or pow(a, (p - 1) // 2, p) == 1


def sqrt_mod(a, p):
    a %= p
    for r in range(p):
        if r * r % p == a:
            return r
    return None


ncase = 0
for k in (4, 5, 6):
    one = [1]
    for _ in range(k):
        one = pmul(one, [1, 0, 1])
    P = padd(one, padd(im_pow_coeffs(2 * k), pmul([1, 0, 1], im_pow_coeffs(2 * k - 2))))
    for p in (7, 11, 19, 23, 31, 43, 47):
        Np = [(a, b) for a in range(p) for b in range(p) if (a * a + b * b) % p == 1]
        assert len(Np) == p + 1

        def mul(x, y):
            return ((x[0] * y[0] - x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

        def pw(x, n):
            r = (1, 0)
            for _ in range(n):
                r = mul(r, x)
            return r
        weak = {'inf'}
        for xb in range(p):
            if legendre_ok(xb, p) and legendre_ok(1 + xb, p):
                tb = sqrt_mod(xb, p)
                vals = [sum(P[i] * pow(sg * tb, i, p) for i in range(len(P))) for sg in (1, -1)]
                if all(legendre_ok(v, p) for v in vals):
                    weak.add(xb)
        sizes = []
        for e2 in (1, -1):
            for e3 in (1, -1):
                strong = set()
                for ze in Np:
                    for et in Np:
                        u = mul(ze, (et[0], (-et[1]) % p))
                        U = mul(u, u)
                        V = pw(mul(ze, et), 2 * k)
                        if (pw(U, k)[1] + e2 * V[1] + e3 * pw(U, k - 1)[1]) % p == 0:
                            if U[0] == p - 1:
                                xb = 'inf'
                            else:
                                tb = U[1] * pow(1 + U[0], p - 2, p) % p
                                xb = tb * tb % p
                            if e3 == -1:
                                xb = 'inf' if xb == 0 else (0 if xb == 'inf' else pow(xb, p - 2, p))
                            strong.add(xb)
                ncase += 1
                sizes.append(len(strong))
                if not strong <= weak:
                    ok = False
                    print("    strong set not inside weak set: k=%d p=%d signs (1,%d,%d)" % (k, p, e2, e3))
        print("(c) k = %d, p = %d: weak admissible abscissas %d; strong ones for the four sign patterns %s; "
              "strong inside weak" % (k, p, len(weak), sizes))
print("(c) %d cases (k, p, sign pattern) checked" % ncase)
print("# matches" if ok else "# DIFFERS")
