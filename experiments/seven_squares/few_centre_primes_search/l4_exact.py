"""L4: the deviation sets of the centres e = p^a and p^a q^b in exact integers. Written by an AI model; not read by a
person. Experiment, not counted; nothing here changes the census.

dev_set(fac) returns {index: x} for the centre e = prod p^a over fac = [(p, a), ...] (primes = 1 mod 4), with
x = Im(w), w = prod pi_p^(2 k_p) pi_p'^(4 a_p - 2 k_p), over every index (k_p) except (a_p) (x = 0). It also checks
2 e^2 = s^2 + t^2 and x = e^2 - s^2 for a representation s, t read off w (see l4_search.c for the derivation).
relations(D, mirror) returns the exact relations u + v = w in D, split into nondegenerate (three index classes
pairwise distinct) and degenerate ones."""
import math, itertools

def two_squares(p):
    for u in range(1, math.isqrt(p) + 1):
        v2 = p - u * u
        v = math.isqrt(v2)
        if v * v == v2 and u > v:
            return u, v
    raise ValueError(p)

def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def gpow(x, n):
    r = (1, 0)
    while n:
        if n & 1: r = gmul(r, x)
        x = gmul(x, x); n >>= 1
    return r

def dev_set(fac):
    e = 1
    for p, a in fac: e *= p ** a
    parts = []
    for p, a in fac:
        u, v = two_squares(p)
        pi, pic = (u, v), (u, -v)
        parts.append([gmul(gpow(pi, 2 * k), gpow(pic, 4 * a - 2 * k)) for k in range(2 * a + 1)])
    D = {}
    centre = tuple(a for _, a in fac)
    for idx in itertools.product(*[range(2 * a + 1) for _, a in fac]):
        if idx == centre: continue
        w = (1, 0)
        for j, k in enumerate(idx): w = gmul(w, parts[j][k])
        x = w[1]
        # a representation: t^2 - s^2 = 2x, s^2 + t^2 = 2 e^2
        s2, t2 = e * e - x, e * e + x
        s, t = math.isqrt(s2), math.isqrt(t2)
        assert s * s == s2 and t * t == t2, (fac, idx)
        D[idx] = x
    return e, D

def mirror(fac, idx):
    return tuple(2 * a - k for (_, a), k in zip(fac, idx))

def relations(fac, D):
    cls = {i: min(i, mirror(fac, i)) for i in D}
    byval = {}
    for i, x in D.items():
        assert x not in byval, ('two indices with one value', fac, i)
        byval[x] = i
    nondeg, deg = [], []
    items = list(D.items())
    for (i, x) in items:
        for (j, y) in items:
            k = byval.get(x + y)
            if k is None: continue
            (nondeg if len({cls[i], cls[j], cls[k]}) == 3 else deg).append((x, y, x + y))
    return nondeg, deg

def corner_values(fac):
    """For e = p^a q^b: {index: x} for the four indices (k1, k2) with k1 in {0, 2a}, k2 in {0, 2b} (the deviations
    prime to p and to q), computed exactly without the rest of the set."""
    (p, a), (q, b) = fac
    (u, v), (u2, v2) = two_squares(p), two_squares(q)
    out = {}
    for k1 in (0, 2 * a):
        for k2 in (0, 2 * b):
            w = gmul(gmul(gpow((u, v), 2 * k1), gpow((u, -v), 4 * a - 2 * k1)), gmul(gpow((u2, v2), 2 * k2), gpow((u2, -v2), 4 * b - 2 * k2)))
            out[(k1, k2)] = w[1]
    return p ** a * q ** b, out

def is_deviation(e, x):
    """x != 0 and e^2 - x, e^2 + x both squares."""
    if x == 0 or abs(x) > e * e: return False
    s2, t2 = e * e - x, e * e + x
    return math.isqrt(s2) ** 2 == s2 and math.isqrt(t2) ** 2 == t2
