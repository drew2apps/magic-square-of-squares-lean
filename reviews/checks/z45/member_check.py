#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.  The member w = 228766 of X8's Hypothesis-H line:
own 2-descent (descent.py) on E(a, b) and PARI ellrank, to confirm Sel_2(E) = E[2] (rank 0) directly."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, time
sys.path.insert(0, str(_I16A_HERE))
import descent as D
w = 228766
r, s = 20*(24*w + 5), 21*(16*w + 3)
a, b, k = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
print("r, s =", r, s, "; a, b, k =", a, b, k, "; isprime:", [bool(D.pari.isprime(x)) for x in (a, b, k)])
t0 = time.time()
print("own dim Sel_2(E) =", D.selmer_dim((0, -a*a, b*b)), "(%.1fs)" % (time.time() - t0))
E = D.pari.ellinit([0, a*a - b*b, 0, -a*a*b*b, 0])
print("PARI ellrank:", D.pari.ellrank(E))
