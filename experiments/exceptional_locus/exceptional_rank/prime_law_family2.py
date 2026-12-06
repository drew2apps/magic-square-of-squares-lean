#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Prime-law families with the pairing law (Theorem P, report R8):
 B*E: a, b, k prime, s odd, and NOT [(4 | r and r+s = +-1 mod 16) or (r = 2 mod 4 and r+s = 3, 5 mod 16)]  => rank E = 0
 B*T: a, b, k prime, b = 7 mod 8, and NOT [(a/k) = +1 and floor((X+1)/8) even], X = r - s (s odd), r + s (s even)
      with (a/k) = (2/k)^(1+v2(s)) (2/(r-s))                                                        => rank E^(-1) = 0
 (A): Cand(m, n) = {sqf(2mn)} (Theorem E), computed.
Checks every member against PARI's ellrank bound (R = 0) and counts members with m <= MMAX."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys
from math import gcd
sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/good_prime_mechanism")
import theorem_e as TE
from sympy import isprime
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
jac2 = lambda n: 1 if n % 8 in (1, 7) else -1
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
def R(x, y):
    return int(pari.ellrank(pari.ellinit([0, x*x - y*y, 0, -x*x*y*y, 0]))[1])
MMAX = int(sys.argv[1]); cnt = dict(prime=0, BE=0, BT=0, B=0, AB=0); members = []
for r in range(2, MMAX):
    if 2 * r - 1 > MMAX: break
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m, n = r*r - s*s, 2*r*s
        if max(m, n) > MMAX: continue
        a, b0, k = r*r + 2*r*s - s*s, r*r - 2*r*s - s*s, r*r + s*s; b = abs(b0)
        if not (b > 1 and isprime(a) and isprime(b) and isprime(k)): continue
        cnt["prime"] += 1
        x = (r + s) % 16
        BE = s % 2 == 1 and not ((r % 4 == 0 and x in (1, 15)) or (r % 4 == 2 and x in (3, 5)))
        X = r - s if s % 2 else r + s
        ak = jac2(k) ** (1 + v2(s)) * jac2(r - s)
        BT = b % 8 == 7 and not (ak == 1 and ((X + 1) // 8) % 2 == 0)
        if BE: assert R(a, b) == 0, ("E", r, s)
        if BT: assert R(b, a) == 0, ("T", r, s)
        M, N = max(m, n), min(m, n)
        A = TE.cand(M, N) == [TE.sqf(2 * M * N)]
        cnt["BE"] += BE; cnt["BT"] += BT; cnt["B"] += BE or BT; cnt["AB"] += A and (BE or BT)
        if A and (BE or BT): members.append((M, N, r, s, "E" if BE else "E^-1"))
print("MMAX", MMAX, cnt, "(every B* member has PARI bound 0)")
for x in members[:40]: print(*x)
