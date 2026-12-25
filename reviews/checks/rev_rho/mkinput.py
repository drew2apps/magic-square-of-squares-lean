#!/usr/bin/env python3
# Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
# REV_RHO: candidate primes of rho_1, rho_2 on a fibre tau = r + s i (own derivation, section 1(a) of rev_rho.md).
# P1 = {p = 1 mod 4, p | r s}  u  {p = 1 mod 8, p | (r - s)(r + s) N(tau)}
# P2 = {p = 1 mod 8, p | N(tau) a b},  a = s1 + s2, b = s1 - s2
# usage: python3 -I mkinput.py list.txt > list.in
import sys
import cypari2

pari = cypari2.Pari()
VAR = sys.argv[2] if len(sys.argv) > 2 else ''
WIDE = VAR == 'wide'


def pf(n):
    n = abs(int(n))
    if n <= 1:
        return []
    f = pari.factor(n)
    return [int(p) for p in f[0]]


def cand(r, s):
    N = r * r + s * s
    s1 = r * r - s * s
    s2 = 2 * r * s
    a, b = s1 + s2, s1 - s2
    if VAR == 'pi1':
        # the candidate sets as stated in rev_pi1.md (bottom line of Part 2 and section 2.3):
        # rho_1 | (primes = 1 mod 8 of N) x (primes = 1 mod 4 whose square divides r s (r-s)(r+s))
        # rho_2 | (primes of N) x (primes = 1 mod 8 whose square divides a or b)
        def sqp(n):
            n = abs(int(n)); f = pari.factor(n)
            return [int(f[0][i]) for i in range(len(f[0])) if int(f[1][i]) >= 2]
        P1 = set(p for p in pf(N) if p % 8 == 1) | set(p for p in sqp(r) + sqp(s) + sqp(r - s) + sqp(r + s) if p % 4 == 1)
        P2 = set(pf(N)) | set(p for p in sqp(a) + sqp(b) if p % 8 == 1)
        return sorted(P1), sorted(P2)
    if VAR == 'tight':
        # intersection of the two proven restrictions (mine: mod 8 from e = 1; rev_pi1: square divisibility)
        def sqp(n):
            n = abs(int(n)); f = pari.factor(n)
            return [int(f[0][i]) for i in range(len(f[0])) if int(f[1][i]) >= 2]
        P1 = set(p for p in pf(N) if p % 8 == 1) | set(p for p in sqp(r) + sqp(s) if p % 4 == 1) | set(p for p in sqp(r - s) + sqp(r + s) if p % 8 == 1)
        P2 = set(p for p in pf(N) if p % 8 == 1) | set(p for p in sqp(a) + sqp(b) if p % 8 == 1)
        return sorted(P1), sorted(P2)
    if WIDE:
        # robustness variant: no use of the mod 8 restrictions, both labels drawn from one wide set
        P = set(p for p in pf(r) + pf(s) + pf(r - s) + pf(r + s) + pf(N) + pf(a) + pf(b) if p % 4 == 1)
        return sorted(P), sorted(P)
    P1 = set(p for p in pf(r) + pf(s) if p % 4 == 1)
    P1 |= set(p for p in pf(r - s) + pf(r + s) + pf(N) if p % 8 == 1)
    P2 = set(p for p in pf(N) + pf(a) + pf(b) if p % 8 == 1)
    return sorted(P1), sorted(P2)


if __name__ == "__main__":
    for line in open(sys.argv[1]):
        w = line.split()
        if len(w) < 2 or line.startswith("#"):
            continue
        r, s = int(w[0]), int(w[1])
        P1, P2 = cand(r, s)
        print(r, s, len(P1), *P1, len(P2), *P2)
