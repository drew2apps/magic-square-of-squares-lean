#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
For E = E(a, b) and E^(-1) = E(b, a): the 2-isogeny bounds of indep_rank.isogeny_bound for the three
kernels (0,0), (-a^2, 0), (b^2, 0) (curve translated so the kernel point is at 0), next to the Redei bound."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json
from math import gcd
sys.path.insert(0, str(_I16A_HERE)); sys.path.insert(0, str(_I16A_ROOT)+"/scripts/census/second_descent")
import indep_rank as IR, redei as R
def bounds(a, b):
    out = []
    for e in (0, -a*a, b*b):
        roots = [0 - e, -a*a - e, b*b - e]   # translated roots, one is 0
        o = [x for x in roots if x != 0]
        A, B = -(o[0] + o[1]), o[0] * o[1]
        r, *_ = IR.isogeny_bound(A, B)
        out.append(r)
    return out
MMAX = int(sys.argv[1])
for r in range(2, 200):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m, n = r*r - s*s, 2*r*s
        if max(m, n) > MMAX: continue
        a, b, k = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
        print(json.dumps({"r": r, "s": s, "redE": R.redei_dim(a, b, k) - 2, "redT": R.redei_dim(b, a, k) - 2,
                          "isoE": bounds(a, b), "isoT": bounds(b, a)}), flush=True)
