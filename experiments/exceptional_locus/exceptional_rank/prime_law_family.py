#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
The prime-law families (both steps by congruence/Legendre laws, a, b, k prime):
 PF_E: s odd; r < (1+sqrt2) s (so b = s^2 + 2rs - r^2 = 1 mod 8); (2/k)(2/(r+s)) = -1;
       the odd primes of rs(r^2 - s^2) other than 7 are = +-3 (mod 8); 7 | s(r + s).
 PF_T: s even; r < (1+sqrt2) s (b = 7 mod 8); (2/k)^(1+v2(s)) (2/(r-s)) = -1;
       the odd primes of rs(r^2 - s^2) other than 7 are = +-3 (mod 8); 7 | r(r + s).
Claimed: PF_E => Cand(m,n) = {sqf(2mn)} and Sel_2(E) = E[2];  PF_T => Cand singleton and Sel_2(E^-1) = E[2].
Checked here against theorem_e.cand and redei.redei_dim on all (r, s) with m <= MMAX."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, math
from math import gcd
sys.path.insert(0, str(_I16A_HERE))
sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/good_prime_mechanism")
import redei as R, theorem_e as TE
from sympy import isprime, factorint
jac2 = lambda n: 1 if n % 8 in (1, 7) else -1
def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
MMAX = int(sys.argv[1]); hits = []; checked = 0
for r in range(2, MMAX):
    if 2 * r - 1 > MMAX and 2 * r > MMAX: break
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m, n = r*r - s*s, 2*r*s
        if max(m, n) > MMAX: continue
        a, b0, k = r*r + 2*r*s - s*s, r*r - 2*r*s - s*s, r*r + s*s
        b = abs(b0)
        if not (isprime(a) and isprime(b) and isprime(k)): continue
        odd = set(factorint(r * s * (r*r - s*s))) - {2}
        if any(p % 8 in (1, 7) for p in odd - {7}): continue
        E = s % 2 == 1 and b0 < 0 and jac2(k) * jac2(r + s) == -1 and (s * (r + s)) % 7 == 0 and r % 7 and (r - s) % 7
        T = s % 2 == 0 and b0 < 0 and jac2(k) ** (1 + v2(s)) * jac2(r - s) == -1 and (r * (r + s)) % 7 == 0 and s % 7 and (r - s) % 7
        if not (E or T): continue
        M, N = max(m, n), min(m, n)
        C = TE.cand(M, N)
        okA = C == [TE.sqf(2 * M * N)]
        okB = (R.redei_dim(a, b, k) == 2) if E else (R.redei_dim(b, a, k) == 2)
        checked += 1
        assert okA and okB, (r, s, C, okA, okB)
        hits.append((M, N, r, s, "E" if E else "E^-1"))
print("MMAX", MMAX, "family members", checked, "all satisfy (A) and (B)")
for h in hits[:30]: print(*h)
