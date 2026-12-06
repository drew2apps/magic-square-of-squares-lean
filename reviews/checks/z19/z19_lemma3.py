"""z19 (AI model; not read by a person).  Lemma 3 of LAW_B_AND_FAMILY.md by explicit 2-adic points, own code.
For every coprime m <= 80 with mn = 2 (mod 4): E_08: y^2 = x(x - A^2)(x - C^2).  Exact rational abscissas x (genuine
points of E(Q_2): x(x-A^2)(x-C^2) a 2-adic square), classes (x, x - A^2, x - C^2) in (Q_2*/squares)^3 by my own
2-adic code; the 2-torsion classes added.  The found set must be exactly G = {(a, b, ab): a in {1,5}, b in {1,3,5,7}};
since |E(Q_2)/2E(Q_2)| = 8 the image is then G.  Also the three explicit points of the proof, C = 5 (mod 8), and
Remark (1): no primitive (u, v) in Z_2^2 makes F0, F8, FL, FU all 2-adic squares (exhaustive over t = u/v mod 2^K)."""
import math, random
from fractions import Fraction as Fr
def v2(x):
    x = Fr(x); a, b = x.numerator, x.denominator; v = 0
    while a % 2 == 0: a //= 2; v += 1
    while b % 2 == 0: b //= 2; v -= 1
    return v, a, b
def cl(x):
    v, a, b = v2(x); u = (a * pow(b, -1, 8)) % 8
    return u * (2 if v % 2 else 1)          # representatives 1,3,5,7 and 2,6,10,14
def mul(c1, c2):
    e = (c1 % 2 == 0) + (c2 % 2 == 0); u = ((c1 if c1 % 2 else c1 // 2) * (c2 if c2 % 2 else c2 // 2)) % 8
    return u * (2 if e % 2 else 1)
def is_sq(x):
    if x == 0: return False
    v, a, b = v2(x); return v % 2 == 0 and (a * pow(b, -1, 8)) % 8 == 1
G = {(a, b, mul(a, b)) for a in (1, 5) for b in (1, 3, 5, 7)}
rng = random.Random(1127)
nrat = nok = 0; extra = []
for m in range(2, 81):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or (m * n) % 4 != 2: continue
        A, C = m*m - n*n, m*m + n*n; e = (0, A*A, C*C); w = m*n // 2
        assert C % 8 == 5
        found = {(1, cl(-A*A), cl(-C*C)), (cl(A*A), cl(A*A*(A*A - C*C)), cl(A*A - C*C)), (cl(C*C), cl(C*C - A*A), cl(C*C*(C*C - A*A)))}
        found = {tuple(cl(z) if z != 0 else 1 for z in t) for t in [(A*A*C*C, -A*A, -C*C), (A*A, A*A*(A*A - C*C), A*A - C*C), (C*C, C*C - A*A, C*C*(C*C - A*A))]}
        cands = [Fr(rng.randrange(-2**12, 2**12) | 1, 1) * Fr(2)**rng.randrange(-8, 9) for _ in range(3000)]
        for r in e:
            cands += [r + Fr(rng.randrange(-2**10, 2**10) | 1) * Fr(2)**k for k in range(0, 14) for _ in range(40)]
        npt = 0
        for x in cands:
            f = x * (x - e[1]) * (x - e[2])
            if f != 0 and is_sq(f):
                npt += 1; found.add((cl(x), cl(x - e[1]), cl(x - e[2])))
        # the three explicit points
        c = (20 + w*w) % 32
        pts = {A*A + 16*c: (1, 5, 5), A*A + 4: (5, 1, 5)}
        good = all(is_sq(Fr(x) * (x - e[1]) * (x - e[2])) and (cl(x), cl(x - e[1]), cl(x - e[2])) == want for x, want in pts.items())
        good &= (cl(A*A*C*C), cl(-A*A), cl(-C*C)) == (1, 7, 7)
        nrat += 1; nok += good and found == G
        if found != G: extra.append((m, n, sorted(found - G), sorted(G - found), npt))
print('Lemma 3: %d ratios (coprime m <= 80, mn = 2 mod 4): found image = G and the explicit points have the stated classes: %d of %d; C = 5 mod 8 at all' % (nrat, nok, nrat))
print('   ratios with a class outside G or G not filled:', extra[:5])
# Remark (1): no 2-adic point of the four-form problem
def forms(m, n, u, v):
    return (m*m*v*v + n*n*u*u, n*n*v*v + m*m*u*u, (m + n)**2*(u - v)**2 + (m - n)**2*(u + v)**2, (m - n)**2*(u - v)**2 + (m + n)**2*(u + v)**2)
K = 12; M = 2**K
def no_point(m, n):
    """exhaustive: every class (t mod 2^K, v = 1) and (u = 1, v = s, s even mod 2^K) is decided and excluded"""
    undecided = 0; points = 0
    for u, v in [(t, 1) for t in range(M)] + [(1, s) for s in range(0, M, 2)]:
        F = forms(m, n, u, v); dec = True; sq = True
        for f in F:
            vv, a, b = v2(f)
            if vv > K - 3: dec = False; break
            if vv % 2 or a % 8 != 1: sq = False
        if not dec: undecided += 1
        elif sq: points += 1
    return undecided, points
r1 = []
for m in range(2, 41):
    for n in range(1, m):
        if math.gcd(m, n) != 1: continue
        typ = '2mod4' if (m*n) % 4 == 2 else ('4|mn' if (m*n) % 4 == 0 else ('odd, m=+-n mod 8' if (m - n) % 8 == 0 or (m + n) % 8 == 0 else 'odd, not H2'))
        und, pts = no_point(m, n)
        r1.append((typ, und, pts > 0))
import collections
cnt = collections.Counter((t, 'undecided classes' if u else 'decided', 'has 2-adic point' if p else 'no 2-adic point') for t, u, p in r1)
print('Remark (1), all coprime m <= 40 (K = %d):' % K)
for k, v in sorted(cnt.items()): print('   %-18s %-18s %-18s %d' % (k + (v,)))
