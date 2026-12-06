#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.

Which square-type ratios (m, n) = (r^2 - s^2, 2rs) (normalised m > n) are covered by the uniform argument:
 (A)  Cand(m, n) = {sqf(2mn)}  (Theorem E of the repository, tier C; its function `cand` is imported),
      which holds in particular when no prime = +-1 (mod 8) divides mn  ("law A0");
 (B)  rank 0 of E = E(a, b) or of E^(-1) = E(b, a) by the Redei matrix (redei.py), and the prime-case laws
      "B1": a, b, k prime, s odd, (2/k)(2/(r+s)) = -1   =>  Sel_2(E) = E[2]
      "B2": a, b, k prime, b = 7 (mod 8), (2/k)^(1 + v2(s)) (2/|r - s|) = -1   =>  Sel_2(E^(-1)) = E[2]
 (C)  uniform (step_c.py).
Prints counts, checks that the laws imply the Redei result, and lists the covered ratios.
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, math
from math import gcd
sys.path.insert(0, str(_I16A_HERE))
sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/good_prime_mechanism")
import redei as R
import theorem_e as TE
from sympy import isprime

def jac2(n):  # (2/n) for odd n > 0
    return 1 if n % 8 in (1, 7) else -1

def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

def main(MMAX):
    cnt = dict(total=0, A=0, A0=0, BE=0, BT=0, B=0, AB=0, A0B=0, B1=0, B2=0, primes=0)
    covered = []
    for r in range(2, 10 ** 6):
        if r * r - (r - 1) ** 2 > MMAX and 2 * r > MMAX:
            break
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0:
                continue
            m, n = r * r - s * s, 2 * r * s
            M, N = max(m, n), min(m, n)
            if M > MMAX:
                continue
            a, b, k = r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s), r * r + s * s
            cnt["total"] += 1
            C = TE.cand(M, N)
            target = TE.sqf(2 * M * N)
            assert target in C, (M, N, C)
            A = C == [target]
            A0 = all(p % 8 not in (1, 7) for p in TE.fact(M * N))
            if A0: assert A
            BE = R.redei_dim(a, b, k) == 2
            BT = R.redei_dim(b, a, k) == 2
            prime = all(x == 1 or isprime(x) for x in (a, b, k)) and b > 1
            e = v2(s)
            B1 = prime and s % 2 == 1 and jac2(k) * jac2(r + s) == -1
            B2 = prime and b % 8 == 7 and jac2(k) ** (1 + e) * jac2(abs(r - s)) == -1
            if B1: assert BE, (r, s)
            if B2: assert BT, (r, s)
            if prime:
                cnt["primes"] += 1
                # in the prime case the laws are exact (if and only if), by the 2x2 / 3x3 matrices
                assert BE == B1, ("B1 not iff", r, s)
                assert BT == B2, ("B2 not iff", r, s)
            for key, val in (("A", A), ("A0", A0), ("BE", BE), ("BT", BT), ("B", BE or BT),
                             ("AB", A and (BE or BT)), ("A0B", A0 and (BE or BT)), ("B1", B1), ("B2", B2)):
                cnt[key] += val
            if A and (BE or BT):
                covered.append((M, N, r, s, "E" if BE else "E^-1", "A0" if A0 else "A"))
    print("MMAX", MMAX, cnt)
    return covered

if __name__ == "__main__":
    cov = main(int(sys.argv[1]))
    show = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    for c in sorted(cov)[:show]:
        print(*c)
