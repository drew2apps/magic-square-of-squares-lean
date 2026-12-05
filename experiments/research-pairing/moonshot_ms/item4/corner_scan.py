# Written by an AI model (ms), not read by a person.
# Positive control / small near-miss scan: points with the centre and the four corner cells square by construction
# (1 - a = u^2, 1 + a = w^2, u^2 + w^2 = 2; same for b): a = -4s(s^2-1)/(s^2+1)^2, b = -4t(t^2-1)/(t^2+1)^2,
# s, t rational of height <= H. Count how many of the four edge cells 1 +- a +- b are squares (7 squares = 2 of 4,
# 8 squares = 3 of 4, 9 = all), excluding non-distinct (degenerate) squares.
import sys, math
from fractions import Fraction as F
from kappa_search_lib import classes, cells_int, pari
H = int(sys.argv[1])
vals = sorted({F(p, q) for q in range(1, H+1) for p in range(-H, H+1) if math.gcd(p, q) == 1})
A = {}
for s in vals:
    if s*s == 1 or s == 0: continue
    a = -4*s*(s*s-1)/(s*s+1)**2
    A.setdefault(a, s)      # a(s) = a(s') for the 8 Moebius images; keep one
As = sorted(A)
stats = {}; best = []
for ia, a in enumerate(As):
    for b in As[ia:]:
        iv = cells_int(a, b)
        if iv is None: continue
        if len(set(iv)) < 9: stats['nondistinct'] = stats.get('nondistinct', 0) + 1; continue
        # number of square cells (cells times the common scale: centre is a square so count squares directly)
        sq = sum(1 for v in iv if v > 0 and pari.issquare(v)) if pari.issquare(iv[4]) else None
        k = classes(iv)[0]
        stats[k] = stats.get(k, 0) + 1
        if k >= 7: best.append((k, str(a), str(b)))
print("H =", H, " distinct a values:", len(As), " stats (largest class):", dict(sorted(stats.items(), key=str)))
for x in best[:12]: print(x)
print("number with k >= 7:", len(best), " k >= 8:", sum(1 for x in best if x[0] >= 8))
