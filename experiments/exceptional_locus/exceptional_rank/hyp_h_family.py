#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
A one-parameter subfamily of PF_E:  r = 20 R, s = 21 S,  R = 24 w + 5,  S = 16 w + 3  (w >= 0).
Seven polynomials in w must be prime: R, S, r - s, r + s, a = r^2 + 2rs - s^2, b = s^2 + 2rs - r^2, k = r^2 + s^2.
(1) checks that no prime l <= 10 divides the product for every w (total degree 10, so no larger fixed prime divisor),
    and that each polynomial is irreducible with positive leading coefficient (Hypothesis H's conditions);
(2) lists the w <= W with all seven prime, and for each checks (A) Cand(m, n) = {sqf(2mn)} (theorem_e.cand),
    (B) Sel_2(E) = E[2] (redei.redei_dim) and the hypotheses of PF_E directly."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys
sys.path.insert(0, str(_I16A_HERE))
sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/good_prime_mechanism")
import sympy as sp
from math import gcd
import redei as Rd, theorem_e as TE
w = sp.symbols("w")
R, S = 24*w + 5, 16*w + 3
r, s = 20*R, 21*S
polys = {"R": R, "S": S, "r-s": sp.expand(r - s), "r+s": sp.expand(r + s),
         "a": sp.expand(r**2 + 2*r*s - s**2), "b": sp.expand(s**2 + 2*r*s - r**2), "k": sp.expand(r**2 + s**2)}
for name, f in polys.items():
    P = sp.Poly(f, w)
    print(name, f, "irreducible:", P.is_irreducible, "lc > 0:", P.LC() > 0)
prod = sp.Poly(sp.prod(polys.values()), w)
print("total degree", prod.degree())
for l in sp.primerange(2, 11):
    good = [x for x in range(l) if prod.eval(x) % l != 0]
    print("l =", l, "residues w with product prime to l:", good)
W = int(sys.argv[1]); fl = {k: sp.lambdify(w, v) for k, v in polys.items()}
hits = 0
for x in range(W + 1):
    vals = {k: int(f(x)) for k, f in fl.items()}
    if not all(sp.isprime(v) for v in vals.values()):
        continue
    rr, ss = 20 * vals["R"], 21 * vals["S"]
    m, n = rr*rr - ss*ss, 2*rr*ss
    M, N = max(m, n), min(m, n)
    assert gcd(rr, ss) == 1 and rr > ss and rr*rr - 2*rr*ss - ss*ss < 0
    assert vals["R"] % 8 in (3, 5) and vals["S"] % 8 in (3, 5) and vals["r-s"] % 8 in (3, 5) and vals["r+s"] % 8 in (3, 5)
    a, b, k = vals["a"], vals["b"], vals["k"]
    okA = TE.cand(M, N) == [TE.sqf(2 * M * N)]
    okB = Rd.redei_dim(a, b, k) == 2
    hits += 1
    print("w =", x, "(m, n) =", (M, N), "A:", okA, "B:", okB)
    assert okA and okB
print("W", W, "members", hits)
