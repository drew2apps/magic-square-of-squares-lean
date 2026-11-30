# Written by an AI model (z44), not read by a person.
# Checks, for odd m, n: m^2 + n^2 = 2 (mod 16)  <=>  m = +-n (mod 8); and that the union
# {4|m} u {4|n} u {m = +-n (8), both odd} equals {odd part of m^2+n^2 = 1 (mod 8)} on coprime pairs mod 64.
from math import gcd
bad = 0
for m in range(1, 129, 2):
    for n in range(1, 129, 2):
        a = (m*m + n*n) % 16 == 2
        b = (m - n) % 8 == 0 or (m + n) % 8 == 0
        bad += a != b
print("odd m,n < 128: mismatches", bad)
bad2 = 0; tot = 0
for m in range(1, 257):
    for n in range(1, 257):
        if gcd(m, n) != 1: continue
        tot += 1
        s = m*m + n*n
        while s % 2 == 0: s //= 2
        kep = s % 8 == 1
        ll = (m % 4 == 0) or (n % 4 == 0) or (m % 2 == 1 and n % 2 == 1 and ((m - n) % 8 == 0 or (m + n) % 8 == 0))
        bad2 += kep != ll
print("coprime m,n <= 256:", tot, "pairs, mismatches", bad2)
