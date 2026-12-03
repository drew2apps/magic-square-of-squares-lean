# Written by an AI model (refk12), not read by a person.
"""dim_F2 Sel^2(E/Q) for E : y^2 = x(x^2 + a x + b) with FULL rational 2-torsion (a^2 - 4b = r^2), by the classical
complete 2-descent over Q x Q: P = (x, y) -> (x - e1, x - e2) in (Q*/Q*^2)^2, e1 = 0, e2 = (-a + r)/2,
e3 = (-a - r)/2 (with the usual values at the 2-torsion points).  Only rational arithmetic; no PARI; no code
shared with k12.

Sel^2(E) = {(d1, d2) in G^2 : for every place v, the class of (d1, d2) lies in the image L_v of E(Q_v)},
G = <-1, primes of 2(e1-e2)(e1-e3)(e2-e3)>.  L_v is the span of SAMPLED images of points of E(Q_v) (each certified
by an exact square test), so the group computed is a subgroup of Sel^2 (exact lower bound); when every sampled
L_v reaches the known size |E(Q_v)/2E(Q_v)| = |E(Q_v)[2]|/|2|_v (= 4, or 8 at v = 2, and 2 at infinity), L_v is
the whole local image and the value is exact."""
import math, random, sys
import os  # i21
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
from isog_sel import vp, is_sq_Qp, is_sq_R, primes_of, loc_vec, span_add, reduce_vec

def img(e, x):
    """image of the point with abscissa x (y may be 0) in (Q*/Q*^2)^2"""
    e1, e2, e3 = e
    if x == e1: return ((e1 - e2) * (e1 - e3), e1 - e2)
    if x == e2: return (e2 - e1, (e2 - e1) * (e2 - e3))
    return (x - e1, x - e2)

def lvec(v, pair):
    return loc_vec(v, pair[0]) | (loc_vec(v, pair[1]) << 3)

def local_image(v, e, rng, tries):
    e1, e2, e3 = e
    size_dim = 1 if v == 0 else (3 if v == 2 else 2)
    basis = {}
    for t in (e1, e2):                       # the 2-torsion points (e3's image is their product)
        span_add(basis, lvec(v, img(e, t)))
    f = lambda x: (x - e1) * (x - e2) * (x - e3)
    for it in range(tries):
        if len(basis) >= size_dim: break
        if v == 0:
            x = Fr(rng.randint(-10**9, 10**9), rng.randint(1, 1000)) * Fr(10) ** rng.randint(-30, 40)
            if rng.random() < 0.5: x = rng.choice(e) + Fr(rng.randint(-10**6, 10**6), 10**6) * Fr(10) ** rng.randint(-40, 10)
        else:
            m = rng.randint(1, v ** 8 if v < 1000 else 10**12)
            c = rng.random()
            if c < 0.5: x = rng.choice(e) + Fr(v) ** rng.randint(0, 40) * m
            else: x = Fr(m) * Fr(v) ** rng.randint(-12, 30)
        fx = f(x)
        if fx == 0: continue
        if (is_sq_R(fx) if v == 0 else is_sq_Qp(v, fx)):
            span_add(basis, lvec(v, img(e, x)))
    return basis, len(basis) == size_dim

def sel2_full(a, b, seed=1, tries=4000):
    r2 = a * a - 4 * b
    r = math.isqrt(r2); assert r * r == r2 and r2 > 0
    e = (Fr(0), Fr(-a + r, 2), Fr(-a - r, 2))
    rng = random.Random(seed)
    disc = (e[0] - e[1]) * (e[0] - e[2]) * (e[1] - e[2])
    assert disc.denominator == 1
    S = sorted(set(primes_of(2 * int(disc))) | {2})
    gens1 = [-1] + S
    places = [0] + S
    locs = [(v,) + local_image(v, e, rng, tries) for v in places]
    exact = all(c for _, _, c in locs)
    # generators of G^2: (g, 1) and (1, g); constraint: class modulo L_v, 6 bits per place
    rows = []
    for g in gens1:
        for pair in ((g, 1), (1, g)):
            row = 0; off = 0
            for v, L, _ in locs:
                row |= reduce_vec(L, lvec(v, (Fr(pair[0]), Fr(pair[1])))) << off; off += 6
            rows.append(row)
    piv = []; ker = 0
    for rr in rows:
        for (pr, pb) in piv:
            if rr >> pb & 1: rr ^= pr
        if rr == 0: ker += 1
        else: piv.append((rr, rr.bit_length() - 1))
    return ker, exact

if __name__ == '__main__':
    print(sel2_full(int(sys.argv[1]), int(sys.argv[2])))
