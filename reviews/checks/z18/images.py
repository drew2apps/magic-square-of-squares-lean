# Written by an AI model (z18), not read by a person.  Local Kummer images for the three 2-isogenies of E1, own code.
import random, sys
from fractions import Fraction as Fr
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z18_qp import cls_of, is_sq, hilb, mul, ROOTS, isog_target
def image(a, b, p, n=20000, seed=3):
    rng = random.Random(seed); out = {cls_of(b, p)} if b != 0 else set()
    for _ in range(n):
        k = rng.randint(-6, 6); X = Fr(rng.randint(1, 10 ** 7) * rng.choice([-1, 1])) * Fr(p) ** k
        f = X * (X * X + a * X + b)
        if f != 0 and is_sq(f, p): out.add(cls_of(X, p))
    # close under products
    while True:
        new = {mul(x, y, p) for x in out for y in out} | out
        if new == out: break
        out = new
    return out
for p in [2, 7, 23, 521, 719]:
    tot = 8 if p == 2 else 4
    for j in range(3):
        e = ROOTS[j]; o = [r for r in ROOTS if r != e]
        a0, b0 = 2 * e - o[0] - o[1], (e - o[0]) * (e - o[1])     # E1 with T_j at 0: x(x^2 + a0 x + b0)
        psi = image(a0, b0, p)                   # x on E1: Kummer map of psi_j: E_j' -> E1
        a1, b1 = isog_target(j)
        phi = image(a1, b1, p)                   # X on E_j': Kummer map of phi_j: E1 -> E_j'
        ok = len(psi) * len(phi) == tot and all(hilb(x, y, p) == 1 for x in psi for y in phi)
        print(p, 'T_%d' % (j + 1), 'Im psi_j (x - e_j on E1):', sorted(psi), ' Im phi_j:', sorted(phi), ' complete+annihilating:', ok)
