# Written by an AI model (refk12), not read by a person.
"""full2.sel2_full vs PARI ellrank's C = 2 + r2 + s on random curves with full 2-torsion (must be equal when exact)."""
import sys, random
import os  # i21
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
import full2, cypari2
pari = cypari2.Pari()
rng = random.Random(7); n = bad = inexact = 0
for t in range(200):
    e2 = rng.randint(-300, 300); e3 = rng.randint(-300, 300)
    if e2 == 0 or e3 == 0 or e2 == e3: continue
    a = -(e2 + e3); b = e2 * e3
    d, ex = full2.sel2_full(a, b, seed=t)
    rk = pari.ellrank(pari.ellinit([0, a, 0, b, 0])); C = 2 + int(rk[1]) + int(rk[2])
    n += 1
    if not ex: inexact += 1
    if (ex and d != C) or d > C: bad += 1; print('BAD', a, b, d, ex, C)
print('curves', n, 'bad', bad, 'inexact', inexact)
