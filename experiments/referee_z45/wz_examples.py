#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.
Wang-Zhang (arXiv:2303.05058, Remark 1.2(1)) list (a, b) = (7,23), (23,47), (119,167), (167,223), (287,359) with
Sel_2(E) = (Z/2)^2 for E: y^2 = x(x - a^2)(x + b^2), 2(a^2 + b^2) a square.  In X8's notation that curve is E(b, a)
= y^2 = x(x + b^2)(x - a^2).  Find (r, s) and compare with Theorem B (own Redei) and own descent."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import sys
sys.path.insert(0, str(_I16A_HERE))
import descent as D
from test_B import redei_kernel_dim
from math import gcd, isqrt
for (A, B) in ((7, 23), (23, 47), (119, 167), (167, 223), (287, 359)):
    k = isqrt((A*A + B*B)//2); assert 2*k*k == A*A + B*B
    found = [(r, s) for r in range(2, 40) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 and
             {r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s)} == {A, B}]
    r, s = found[0]
    a, b = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s)
    side = "E" if (a, b) == (B, A) else "E^(-1)"
    kd = redei_kernel_dim(B, A, k)[0]
    sel = D.selmer_dim((0, -B*B, A*A))
    print("WZ (a,b) =", (A, B), "k =", k, "(r,s) =", (r, s), "X8 summand:", side, "dim ker M =", kd, "own dim Sel2 =", sel)
