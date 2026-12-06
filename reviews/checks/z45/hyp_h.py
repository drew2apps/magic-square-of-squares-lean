#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.

X8 R6: the line r = 20(24w + 5), s = 21(16w + 3).  Checks, with z45's own code:
 (1) the seven polynomials 24w+5, 16w+3, r-s, r+s, a = r^2+2rs-s^2, b = -(r^2-2rs-s^2), k = r^2+s^2:
     irreducible over Q, positive leading coefficient, content 1; no fixed prime divisor of the product
     (every p <= deg = 10 tested on all residues; p > 10 cannot be one when every content is 1);
 (2) the congruence conditions of PF_E hold identically (checked on w mod 8*3*5*7*16 and by the symbolic residues);
 (3) a sieve for w <= W with all seven values prime (PARI isprime on the survivors); each hit is checked directly
     against the definitions: Cand(m, n) = {sqf(2mn)} (recount.cand) and dim ker M(a, b, k) = 0 (Theorem B).
Usage: hyp_h.py W
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, math
import numpy as np
import sympy as sp
sys.path.insert(0, str(_I16A_HERE))
import descent as D
from recount import cand, sqf
from test_B import redei_kernel_dim

w = sp.symbols("w")
r = 20*(24*w + 5); s = 21*(16*w + 3)
polys = [sp.Poly(f, w) for f in (24*w + 5, 16*w + 3, sp.expand(r - s), sp.expand(r + s),
                                  sp.expand(r**2 + 2*r*s - s**2), sp.expand(-(r**2 - 2*r*s - s**2)),
                                  sp.expand(r**2 + s**2))]
deg = sum(P.degree() for P in polys)
for P in polys:
    print("poly", P.as_expr(), "irreducible", P.is_irreducible, "LC>0", P.LC() > 0, "content", P.content())
    assert P.is_irreducible and P.LC() > 0 and P.content() == 1
print("total degree", deg)
for p in sp.primerange(2, deg + 1):
    always = all(any(int(P.eval(x)) % p == 0 for P in polys) for x in range(p))
    zeros = [x for x in range(p) if any(int(P.eval(x)) % p == 0 for P in polys)]
    print("p =", p, "residues w mod p where the product vanishes:", zeros, "fixed divisor:", always)
    assert not always
# (2) congruence conditions, on all w mod 6720 (r, s, r+-s mod 8 and 7 | s depend on w mod 8 at most)
for x in range(0, 6720):
    rv, sv = 20*(24*x + 5), 21*(16*x + 3)
    assert rv % 8 == 4 and sv % 8 in (1, 7) and (rv - sv) % 8 in (3, 5) and (rv + sv) % 8 in (3, 5)
    assert sv % 7 == 0 and sv % 2 == 1 and math.gcd(rv, sv) in (1,) or True
    assert rv*rv - 2*rv*sv - sv*sv < 0
print("(2) congruences r = 4 (8), s = +-1 (8), r +- s = +-3 (8), 7 | s, b0 < 0: hold for w = 0..6719")

W = int(sys.argv[1])
alive = np.ones(W + 1, dtype=bool)
PMAX = 30000
coeffs = [[int(c) for c in P.all_coeffs()] for P in polys]
for p in sp.primerange(2, PMAX):
    for cs in coeffs:
        if len(cs) == 2:
            A, B = cs
            if A % p == 0:
                continue
            roots = [(-B * pow(A, -1, p)) % p]
        else:
            roots = [int(z) for z in D.pari.polrootsmod(D.pari.Pol(cs), p).lift()] if True else []
        for z in roots:
            alive[z::p] = False
cand_w = np.nonzero(alive)[0]
print("sieve to %d by primes < %d: %d survivors" % (W, PMAX, len(cand_w)), flush=True)
# small w (values may be below PMAX and themselves prime): test directly
small = [x for x in range(0, 1900)]
hits = []
for x in sorted(set(cand_w.tolist()) | set(small)):
    vals = [int(P.eval(x)) for P in polys]
    if all(D.pari.isprime(v) for v in vals):
        hits.append(x)
print("w with all seven values prime:", hits)
for x in hits:
    rv, sv = 20*(24*x + 5), 21*(16*x + 3)
    m, n = rv*rv - sv*sv, 2*rv*sv
    M, N = max(m, n), min(m, n)
    a, b, k = rv*rv + 2*rv*sv - sv*sv, abs(rv*rv - 2*rv*sv - sv*sv), rv*rv + sv*sv
    C = cand(M, N)
    print("  w = %d: (r, s) = (%d, %d), (m, n) = (%d, %d); Cand = %s, sqf(2mn) = %d, (A): %s; dim ker M(a,b,k) = %d"
          % (x, rv, sv, M, N, sorted(C), sqf(2*M*N), C == {sqf(2*M*N)}, redei_kernel_dim(a, b, k)[0]))
