# Written by an AI model (ms), not read by a person.
# Null control for kappa_search.py: random points x = (a, b) of P^2(Q) with numerators/denominators of the size
# seen on the leaves; same statistic (largest square class among the nine cells). Planted control: a point of V
# from a degenerate square (a = 0, 1 - b = u^2, 1 + b = w^2: u = 1/5, w = 7/5) must give one class of size 9.
import sys, random, math, json
from fractions import Fraction as F
from kappa_search_lib import classes, cells_int
random.seed(int(sys.argv[2])); N = int(sys.argv[1]); B = int(sys.argv[3])
stats = {}
for _ in range(N):
    a = F(random.randint(-B, B), random.randint(1, B)); b = F(random.randint(-B, B), random.randint(1, B))
    iv = cells_int(a, b)
    if iv is None: continue
    k = classes(iv)[0]; d = len(set(iv)) == 9
    stats[(k, d)] = stats.get((k, d), 0) + 1
print("random control, N =", N, "B =", B, ":", {str(k): v for k, v in sorted(stats.items(), key=str)})
iv = cells_int(F(0), F(1) - F(1, 25))
print("planted degenerate square (a = 0, b = 24/25): classes", classes(iv), "distinct:", len(set(iv)) == 9)
