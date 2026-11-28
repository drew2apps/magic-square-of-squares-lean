"""Written by an AI model (z23), not read by a person.
Formula (3) of note4 against classes of rational points found by PARI (no four-form structure used): for random
coprime H2 ratios, E_08: y^2 = x(x - A^2)(x - C^2) (triple halved for odd m, n); points from PARI's ellrank (each
checked to be on the curve exactly) and the torsion; the 2-descent class of each point (x, x - A^2, x - C^2) mod
squares (for y = 0 the standard values); every element of the subgroup they generate whose first component is 1 is
(1, delta, delta) with delta the class of a rational point, so delta must lie in S' and in the radical of Theta
(my implementation, z23_g). usage: python3 -I z23_ptsG.py N SEED MMAX"""
import sys, os, math, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z23lib as Z, z23_g as G
import cypari2
P = cypari2.Pari(); P.allocatemem(4 * 10**8, silent=True)
from fractions import Fraction as Fr
N = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); MMAX = int(sys.argv[3])
def sqfr(q):
    """signed squarefree class of a non-zero rational"""
    q = Fr(q); s = -1 if q < 0 else 1
    return s * Z.sqf(abs(q.numerator) * q.denominator)
def cls(pt, a, b):
    x, y = Fr(pt[0]), Fr(pt[1])
    assert y * y == x * (x - a) * (x - b)
    if y != 0:
        return (sqfr(x), sqfr(x - a), sqfr(x - b))
    if x == 0: return (sqfr(a * b), sqfr(-a), sqfr(-b))
    if x == a: return (sqfr(a), sqfr(a * (a - b)), sqfr(a - b))
    return (sqfr(b), sqfr(b - a), sqfr(b * (b - a)))
def mut(A, B, C, d, b):
    s = 1
    for p in Z.fac(B):
        if p == 2:
            if (C + A) % 8 == 0: s *= G.hilbert(d, b, 2)
        elif (C + A) % p == 0: s *= G.hilbert(d, b, p)
    return s
c = collections.Counter(); bad = []
while c['ratios'] < N:
    m = rng.randrange(3, MMAX); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1 or not Z.h2(m, n): continue
    A, B, C = G.triple08(m, n); a, b = A * A, C * C
    E = P.ellinit([0, -(a + b), 0, a * b, 0])
    try:
        rk = P.ellrank(E)
    except Exception as ex:
        c['ellrank error'] += 1; continue
    pts = [(int(p[0].numerator()) / Fr(1) if False else Fr(str(p[0])), Fr(str(p[1]))) for p in rk[3]]
    gens = [cls(p, a, b) for p in pts] + [cls((0, 0), a, b), cls((a, 0), a, b)]
    c['ratios'] += 1; c['points from ellrank'] += len(pts)
    S = set(G.sprime(A, B, C))
    seen = set()
    for mask in range(1, 1 << len(gens)):
        t = [1, 1, 1]
        for j, g in enumerate(gens):
            if mask >> j & 1:
                t = [sqfr(Fr(t[k] * g[k])) for k in range(3)]
        if t[0] != 1 or tuple(t) in seen: continue
        seen.add(tuple(t))
        d = t[1]
        assert t[2] == d
        c['classes (1, d, d) of rational points'] += 1
        inS = d in S; c['  in S\''] += inS
        rad = inS and all(G.theta(A, B, C, d, bb) == 1 for bb in S)
        c['  in the radical'] += rad
        c['  of them d != +-1'] += abs(d) != 1
        c['  mutated Theta (second product deleted): in the radical'] += inS and all(mut(A, B, C, d, bb) == 1 for bb in S)
        if not rad: bad.append((m, n, d))
print(dict(c)); print('failures', bad[:5])
print('# matches' if not bad else '# DIFFERS')
