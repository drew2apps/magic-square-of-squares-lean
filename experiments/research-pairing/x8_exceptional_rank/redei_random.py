#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Theorem B against PARI's ellrank (R + s = 2-Selmer rank) on random (r, s), 100 <= r <= 2000 (both summands)."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, random
from math import gcd
sys.path.insert(0, str(_I16A_HERE))
import redei as R
rnd = random.Random(2026); n = bad = 0
while n < int(sys.argv[1]):
    r = rnd.randint(100, 2000); s = rnd.randint(1, r - 1)
    if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    a, b, k = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
    for (x, y) in ((a, b), (b, a)):
        d = R.redei_dim(x, y, k) - 2; p = R.pari_sel(x, y)
        n += 1; bad += d != p
        if d != p: print("MISMATCH", r, s, x, y, d, p)
print("random curves", n, "mismatches", bad)
