# Written by an AI model (z51), not read by a person.
"""z51, task 2: XF-4 (EXCEPTIONAL_FAMILY.md section 4) on curves with composite b, in a range beyond the one of
XF_pairing.py (r', |s'| < 300): normalised r' odd, s' even, RLO <= max(r', |s'|) < RHI; |a| and k prime, every prime of
b = 7 (mod 8), |b| not prime.  a = 9 (mod 16): PARI ellrank must give (R, s) = (0, 0); a = 1 (mod 16): R + s = 2 and
(s = 2) iff the XF-3 product is -1.  usage: python3 -I xf4_composite.py RLO RHI"""
import sys
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
from sympy import factorint, isprime
def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
def xf_value(r, s, a, b, k):
    p = abs(a); t = -1 if (s % 4 == 0 and a < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in factorint(abs(b)).items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t
RLO, RHI = int(sys.argv[1]), int(sys.argv[2]); st = {}
def bump(k): st[k] = st.get(k, 0) + 1
for r in range(1, RHI, 2):
    for s in range(-RHI + (RHI % 2), RHI, 2):
        if s == 0 or gcd(r, s) != 1 or max(r, abs(s)) < RLO: continue
        a = r*r - 2*r*s - s*s; b = r*r + 2*r*s - s*s; k = r*r + s*s; p = abs(a)
        if p == 1 or abs(b) == 1 or not isprime(p) or not isprime(k) or isprime(abs(b)): continue
        fb = factorint(abs(b))
        if any(q % 8 != 7 for q in fb): continue
        R = pari.ellrank(pari.ellinit([0, b*b - a*a, 0, -a*a*b*b, 0])); hi, sh = int(R[1]), int(R[2])
        if a % 16 == 9: bump(('a = 9 mod 16', 'ok' if (hi, sh) == (0, 0) else 'BAD')); continue
        v = xf_value(r, s, a, b, k)
        good = hi + sh == 2 and ((sh == 2) == (v == -1))
        bump(('a = 1 mod 16', 'product %+d' % v, 'ok' if good else 'BAD'))
print("Written by an AI model (z51), not read by a person.")
print('range %d <= max(r, |s|) < %d; composite b, all primes 7 mod 8; |a|, k prime' % (RLO, RHI))
for k_ in sorted(st, key=str): print(k_, st[k_])
bad = sum(v for k_, v in st.items() if 'BAD' in k_)
print('# matches' if bad == 0 else '# DIFFERS'); sys.exit(1 if bad else 0)
