# Written by an AI model, not read by a person.
"""7G-B4: the trinomial T(z) = z^(4k) + a z^(4k-2j) + b (a, b = +-1, 1 <= j < k) on the unit circle.

Statements tested (BAKER.md section 4):
 (i)   criterion: T has a root on |z| = 1  iff  3 | (4k - j)/g' and (j/g')[b = -1] + (2k/g')[a = -1] is even,
       g' = gcd(j, 2k); and then deg gcd(T, T*) = 4 g' (T* the reciprocal polynomial).  Exact (sympy gcd over Q).
 (ii)  if T has no root on the circle, |T(z)| >= 1/(8k - 2j) for all |z| = 1.
       Tested (a) in floating point on a grid of 32000*k points of the circle (the grid minimum minus the
       largest possible change between grid points, 8k * step / 2, must be >= 1/(8k - 2j));
       (b) exactly at z = pi/conj(pi) for all primes p = 1 mod 4 below 3000:  N(T(pi, conj pi)) (8k-2j)^2 >= p^(4k).
 (iii) for every family, |T(z)| >= |z^(12k) - b| / (2 pi) on the same grid (floating point, tolerance 1e-9).
Families: all (k, j, a, b) with 1 <= j < k <= 12 (264 families).

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_baker/trinomial_lower.py
"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import sympy
import bk
from bk import gmul, gconj, gauss_prime, gnorm

ok = True
print("Written by an AI model, not read by a person.")
KMAX = 12
PR = [r for r in range(5, 3000, 4) if sympy.isprime(r)]
zs = sympy.symbols('z')

def has_root(k, j, a, b):
    g = math.gcd(j, 2*k)
    if ((4*k - j)//g) % 3: return False
    return ((j//g)*(b == -1) + (2*k//g)*(a == -1)) % 2 == 0

fam = 0; with_root = 0; grid_cases = 0; exact_cases = 0
min_margin = None; min_ratio3 = None
tight = []
pis = [gauss_prime(p) for p in PR]
for k in range(2, KMAX + 1):
    npts = 32000*k
    th = np.arange(npts)*(2*math.pi/npts)
    z4k = np.exp(1j*4*k*th); z12k = np.exp(1j*12*k*th)
    # powers of pi and conj(pi) up to 4k for the exact test
    ppow = [bk.gpowers(pi, 4*k) for pi in pis]
    for j in range(1, k):
        zmid = np.exp(1j*(4*k - 2*j)*th)
        for a in (1, -1):
            for b in (1, -1):
                fam += 1
                T = sympy.Poly(zs**(4*k) + a*zs**(4*k - 2*j) + b, zs)
                Ts = sympy.Poly(b*zs**(4*k) + a*zs**(2*j) + 1, zs)
                dg = sympy.gcd(T, Ts).degree()
                pred = has_root(k, j, a, b)
                if pred != (dg > 0): ok = False
                if pred and dg != 4*math.gcd(j, 2*k): ok = False
                vals = np.abs(z4k + a*zmid + b)
                # (iii)
                r3 = float(np.min(vals - np.abs(z12k - b)/(2*math.pi)))
                if r3 < -1e-9: ok = False
                min_ratio3 = r3 if min_ratio3 is None else min(min_ratio3, r3)
                if pred:
                    with_root += 1
                    continue
                # (ii)(a)
                grid_cases += 1
                lower = float(np.min(vals)) - 8*k*(2*math.pi/npts)/2
                bound = 1.0/(8*k - 2*j)
                if lower < bound: ok = False
                margin = lower/bound
                if min_margin is None or margin < min_margin[0]: min_margin = (margin, k, j, a, b)
                if margin < 3: tight.append((round(margin, 2), k, j, a, b))
                # (ii)(b)
                for p, pw in zip(PR, ppow):
                    A = pw[4*k]; Ab = gconj(A)
                    M = gmul(pw[4*k - 2*j], gconj(pw[2*j]))           # pi^(4k-2j) conj(pi)^(2j)
                    U = (A[0] + a*M[0] + b*Ab[0], A[1] + a*M[1] + b*Ab[1])   # conj(pi)^(4k) T(z), z = pi/conj(pi)
                    exact_cases += 1
                    if gnorm(U)*(8*k - 2*j)**2 < p**(4*k): ok = False
print("families (k, j, a, b), 1 <= j < k <= %d: %d" % (KMAX, fam))
print("families with a root on the unit circle (criterion = exact gcd in all families):", with_root)
print("families without such a root, lower bound 1/(8k-2j) tested on the grid:", grid_cases)
print("smallest (grid lower estimate)/(1/(8k-2j)) and its family (k, j, a, b): %.2f %s" % (min_margin[0], min_margin[1:]))
print("families with that quotient below 3:", sorted(tight)[:12])
print("exact cases (family, prime p < 3000) with N(T(pi, conj pi)) (8k-2j)^2 >= p^(4k):", exact_cases, "; primes:", len(PR))
print("(iii) smallest value of |T| - |z^(12k) - b|/(2 pi) on the grids: %.2e" % min_ratio3)
print("# matches" if ok else "# DIFFERS")
