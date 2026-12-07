# Written with Claude (an AI model): a program of the separate AI referee REF091, 6 December 2026 (UTC), of the 0.9.1
# candidate; copied by INT31b (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REF091 scratch: Gauss's criterion for (2/p)_4 on all primes p = 1 (mod 8) up to 1,100,000
from sympy import primerange
from math import isqrt
bad = n = 0
for p in primerange(17, 1100000):
    if p % 8 != 1: continue
    n += 1
    b = 0
    while True:
        b += 2
        a2 = p - b * b
        a = isqrt(a2)
        if a * a == a2: break
    if (pow(2, (p - 1) // 4, p) == 1) != (b % 8 == 0): bad += 1
print('primes p = 1 mod 8 below 1.1e6:', n, 'Gauss criterion failures:', bad)
