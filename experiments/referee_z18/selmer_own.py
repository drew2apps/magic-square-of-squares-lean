# Written by an AI model (z18), not read by a person.  Own 2-isogeny Selmer groups of E1 (all three isogenies, both
# directions) from local images found by sampling points (each class certified by a point), with completeness
# checked by |Im delta_phi,p| * |Im delta_psi,p| = |Q_p*/Q_p*^2| (exact annihilators; Tate local duality, quoted).
import random, sys, itertools
from fractions import Fraction as Fr
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z18_qp import cls_of, is_sq, hilb, mul, ROOTS, isog_target
def image(a, b, p, n=60000, seed=5):
    rng = random.Random(seed); out = {cls_of(b, p)}
    for _ in range(n):
        k = rng.randint(-8, 8); X = Fr(rng.randint(1, 10 ** 8) * rng.choice([-1, 1]), rng.choice([1, 1, 3, 5, 7, 11])) * Fr(p) ** k
        f = X * (X * X + a * X + b)
        if f != 0 and is_sq(f, p): out.add(cls_of(X, p))
    while True:
        new = {mul(x, y, p) for x in out for y in out} | out
        if new == out: return out
        out = new
def real_signs(a, b):
    """-1 is in the real image iff X^2 + a X + b <= 0 for some X < 0, i.e. iff it has a real root < 0 (exact)."""
    s = set([1]); D = a * a - 4 * b
    if D >= 0:
        from math import isqrt
        # smaller root (-a - sqrt D)/2 < 0  <=>  -a < sqrt D  <=>  (a > 0) or (a*a < D)
        if a > 0 or a * a < D or (D > 0 and -a < 0): s.add(-1)
    return s
BAD = [2, 7, 23, 521, 719]
EXPECT = {(0, 0): 4, (0, 1): 4, (1, 0): 4, (1, 1): 4, (2, 0): 1, (2, 1): 16}
GOT = {}
gens = [-1, 2, 7, 23, 521, 719]
for j in range(3):
    e = ROOTS[j]; o = [r for r in ROOTS if r != e]
    a0, b0 = 2 * e - o[0] - o[1], (e - o[0]) * (e - o[1])
    a1, b1 = isog_target(j)
    res = {}
    for lab, (A, B), (Ad, Bd) in (('Sel^phi_j(E1)  [X on E_j\']', (a1, b1), (a0, b0)), ('Sel^phihat_j(E_j\') [x on E1]', (a0, b0), (a1, b1))):
        loc = {}
        for p in BAD:
            im = image(A, B, p); imd = image(Ad, Bd, p)
            tot = 8 if p == 2 else 4
            assert len(im) * len(imd) == tot, ('incomplete', j, p, len(im), len(imd))
            assert all(hilb(x, y, p) == 1 for x in im for y in imd)
            loc[p] = im
        rs = real_signs(A, B)
        sel = []
        for mask in range(64):
            d = 1
            for i, g in enumerate(gens):
                if mask >> i & 1: d *= g
            if (d < 0 and -1 not in rs): continue
            if all(cls_of(d, p) in loc[p] for p in BAD): sel.append(d)
        print('T_%d' % (j + 1), lab, sorted(sel, key=lambda z: (abs(z), -z)))
        GOT[(j, 0 if lab.startswith('Sel^phi_j') else 1)] = len(sel)
print('# matches' if GOT == EXPECT else '# DIFFERS')
