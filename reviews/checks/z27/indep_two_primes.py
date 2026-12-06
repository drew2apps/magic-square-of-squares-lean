"""Written by an AI model (z27), not read by a person.

Independent check (review z27) of the corollaries of SUNIT_R2.md, written from the prose only, exact integers.
For a centre root e, the deviations are the x > 0 with e^2 - x and e^2 + x both squares, i.e. 2e^2 = s^2 + t^2,
x = (t^2 - s^2)/2, s < t. A seven-square configuration is x1 + x2 = x3 with x's non-zero and |x|'s pairwise
distinct (signed set D = X u -X); a degenerate one (x, 2x) is also looked for and reported separately.

Method A: Gaussian factorisation, 2e^2 = N((1+i) pi^j pibar^(2k-j) sigma^h sigmabar^(2l-h)).
Method B (does not use the Gaussian primes of p, q): every representation n = s^2 + t^2 is d*(a, b) with d^2 | n
          and (a, b) primitive for m = n/d^2; primitive ones come from the roots r of r^2 = -1 (mod m) by the
          Hermite-Serret/Cornacchia algorithm (sympy.sqrt_mod for the roots, own Euclid).
Method C (small e only): direct enumeration of s with isqrt.
The three sets of X must agree, and |X| must be ((2k+1)(2l+1) - 1)/2.
"""
import sys
import time
from math import isqrt
from sympy.ntheory import sqrt_mod

T0 = time.time()


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def two_squares_prime(p):
    for a in range(1, isqrt(p) + 1):
        b2 = p - a * a
        b = isqrt(b2)
        if b * b == b2:
            return (a, b)
    raise ValueError(p)


def mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def pw(u, n):
    r = (1, 0)
    for _ in range(n):
        r = mul(r, u)
    return r


def devs_A(fac):
    """fac: list of (p, k). Returns the set of x > 0."""
    elems = [(1, 1)]
    for p, k in fac:
        a, b = two_squares_prime(p)
        pi, pib = (a, b), (a, -b)
        new = []
        for j in range(2 * k + 1):
            f = mul(pw(pi, j), pw(pib, 2 * k - j))
            for g in elems:
                new.append(mul(g, f))
        elems = new
    X = set()
    for (s, t) in elems:
        s, t = abs(s), abs(t)
        if s != t:
            X.add(abs(t * t - s * s) // 2)
    return X


def cornacchia_all(m):
    """All primitive (a, b), 0 <= a <= b, with a^2 + b^2 = m (m >= 2)."""
    out = set()
    roots = sqrt_mod(m - 1, m, all_roots=True) or []
    lim = isqrt(m)
    for r in roots:
        x, y = m, r
        while y > lim:
            x, y = y, x % y
        a = y
        b2 = m - a * a
        b = isqrt(b2)
        if b * b == b2 and __import__('math').gcd(a, b) == 1:
            out.add(tuple(sorted((a, b))))
    return out


def devs_B(e, fac):
    n = 2 * e * e
    # divisors d of e (d^2 | 2e^2 implies d | e)
    divs = [1]
    for p, k in fac:
        divs = [d * p ** i for d in divs for i in range(k + 1)]
    X = set()
    for d in divs:
        m = n // (d * d)
        for (a, b) in cornacchia_all(m):
            s, t = d * a, d * b
            assert s * s + t * t == n
            if s != t:
                X.add((t * t - s * s) // 2)
    return X


def devs_C(e):
    n = 2 * e * e
    X = set()
    s = 0
    while 2 * s * s < n:
        t2 = n - s * s
        t = isqrt(t2)
        if t * t == t2:
            X.add((t * t - s * s) // 2)
        s += 1
    return X


def relations(X):
    D = sorted(X | {-x for x in X})
    S = set(D)
    nondeg, deg = [], []
    for x1 in D:
        for x2 in D:
            x3 = x1 + x2
            if x3 in S:
                if len({abs(x1), abs(x2), abs(x3)}) == 3:
                    nondeg.append((x1, x2, x3))
                else:
                    deg.append((x1, x2, x3))
    # deg: relations with a coincidence of |x|; the only possible ones are x + x = 2x
    deg = [r for r in deg if r[0] == r[1]]
    return nondeg, deg


ok = True
P = [p for p in primes_upto(3000) if p % 4 == 1]
print("primes = 1 (mod 4) below 3000: %d" % len(P))
stats = {}


def run(label, items, use_C_below):
    global ok
    n = nd = dg = nC = 0
    for fac in items:
        e = 1
        for p, k in fac:
            e *= p ** k
        XA = devs_A(fac)
        XB = devs_B(e, fac)
        want = 1
        for p, k in fac:
            want *= 2 * k + 1
        want = (want - 1) // 2
        if XA != XB or len(XA) != want:
            ok = False
            print("SETS DIFFER", fac, len(XA), len(XB), want)
        if e <= use_C_below:
            nC += 1
            if devs_C(e) != XA:
                ok = False
                print("BRUTE DIFFERS", fac)
        r, d = relations(XA)
        n += 1
        if r:
            nd += 1
            ok = False
            print("RELATION", fac, r[:3])
        if d:
            dg += 1
            print("DEGENERATE (x, 2x)", fac, d[:3])
    print("%s: %d centre roots; method A = method B and |X| as predicted in all: %s; brute force (method C) on %d"
          " of them; non-degenerate relations: %d; degenerate (x, 2x): %d"
          % (label, n, ok, nC, nd, dg))
    print("%.1f s so far" % (time.time() - T0), file=sys.stderr)
    sys.stdout.flush()


pq = [[(p, 1), (q, 1)] for i, p in enumerate(P) for q in P[i + 1:]]
run("e = pq, p < q < 3000", pq, 3 * 10 ** 5)
P5 = [p for p in P if p < 500]
p2q = [[(p, 2), (q, 1)] for p in P5 for q in P5 if p != q]
run("e = p^2 q, p != q < 500 (covers p q^2 with the roles exchanged)", p2q, 3 * 10 ** 5)
single = [[(p, k)] for p in P if p < 200 for k in range(1, 7)]
run("e = p^k, p < 200, k <= 6", single, 3 * 10 ** 5)
P2 = [p for p in P if p < 100]
more = [[(p, k), (q, l)] for p in P2 for q in P2 if p != q for k in range(1, 4) for l in range(1, 4)]
run("e = p^k q^l, p != q < 100, k, l <= 3", more, 10 ** 5)
print("# matches" if ok else "# DIFFERS")
