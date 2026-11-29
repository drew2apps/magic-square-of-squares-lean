# Written by an AI model, not read by a person.
"""Independent brute force: every configuration (shapes 2a, 2b, all signs) for small p^k, q^l, exact integers.
Run from the repository root: python3 -I experiments/research-pairing/hourglass_fixed_prime_power/brute_check.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hgfix import *
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
zero = 0; cases = 0
for p in PR:
    for k in (1, 2, 3):
        pi = gauss_prime(p); pw = [(1, 0)]
        for i in range(4*k): pw.append(gmul(pw[-1], pi))
        for q in PR:
            if q == p: continue
            for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                for l in (1, 2, 3):
                    sw = [(1, 0)]
                    for i in range(4*l): sw.append(gmul(sw[-1], sg))
                    for lines in configs_2a(k, l) + configs_2b(k, l):
                        for eps in EPS:
                            cases += 1
                            if relation(p, k, pw, q, l, sw, lines, eps) == 0: zero += 1
print("cases", cases, "relations equal to zero", zero)
# the fixed-prime-power algorithm on the same p^k must agree (no solutions with any q, l)
tot = 0
for p in PR:
    for k in (1, 2, 3):
        s, st = solve_fixed(p, k); tot += len(s)
print("solve_fixed solutions for the same p^k (all q, l):", tot)
print("# matches" if zero == 0 and tot == 0 else "# DIFFERS")
