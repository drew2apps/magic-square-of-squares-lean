"""Written by an AI model (z50), not read by a person.
z50: robustness of the 2-descent for the rank-0 case C2 (k = 4) and one more comparison curve:
 (a) C2, k=4 with S = {2,3,2293} (the authors' S), with S + {5,...,19}, and with three sampler seeds: dim Sel must be 0;
 (b) C1, k=4 (y^2 = f1, genus 3): authors' dim Sel = 2 (rank >= 1); recomputed here.
"""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z50_descent import Descent, pari, P, f2_rank, monic_odd_from_lead
print("Written by an AI model (z50), not read by a person.")
x = P('x')
def Sm(m, z):
    a, b = P(1), z
    for _ in range(m - 1):
        a, b = b, z * b - a
    return b
f1 = 4 + x * Sm(3, x + 2)**2
F = pari.simplify(pari.substpol(f1, 'x', -1 / x) * x**7)
f, c = monic_odd_from_lead(F)
for extra, seed in [((), 1), ((5, 7, 11, 13, 17, 19), 2), ((3, 5), 3), ((7, 13), 4)]:
    D = Descent(f, extra=extra, seed=seed, scale=c, log=lambda *a: None)
    dim, info = D.selmer()
    print(f"C2 k=4: S = {D.S}, seed {seed}: local images {[(i[0], i[1], i[2]) for i in info]}; dim Sel^2 = {dim}")
D = Descent(f1, extra=(3, 5, 7), seed=5, log=lambda *a: None)
dim, info = D.selmer()
vecs = []
for x0 in (-3, -2, 0):
    v, el = D.divisor_class_vector(x - x0)
    vecs.append(v)
print(f"C1 k=4: S = {D.S}: local images {[(i[0], i[1], i[2]) for i in info]}; dim Sel^2 = {dim}; F2-rank of x = -3, -2, 0 classes: {f2_rank(vecs)}")
