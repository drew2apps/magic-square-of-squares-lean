# Written with Claude (an AI model): a program of the separate AI referee REF091, 6 December 2026 (UTC), of the 0.9.1
# candidate; copied by INT31b (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REF091 scratch: an independent primality proof of Corollary 3's q (pure Python, no PARI):
# Crandall-Pomerance, Prime Numbers, Thm 4.1.6 (Brillhart-Lehmer-Selfridge): n - 1 = F R with F fully factored,
# n^(1/3) <= F < n^(1/2), and for every prime p | F some a with a^(n-1) = 1 and gcd(a^((n-1)/p) - 1, n) = 1.
# Write n = c2 F^2 + c1 F + 1 (0 <= c1 < F). Then n is prime iff c1^2 - 4 c2 is not a square.
import sys, os, math
repo = sys.argv[1]
table = {}
for line in open(os.path.join(repo, 'scripts/census/g1_full/modp_classes.txt')):
    p, r = map(int, line.split()); table.setdefault(p, set()).add(r)
primes = sorted(table)
def isprime_small(p): return p > 1 and all(p % d for d in range(2, math.isqrt(p) + 1))
assert all(isprime_small(p) for p in primes) and 2 not in primes, primes
M = math.prod(primes); L = 8 * M
j = 187
a, b = 1 + L * j, L
n = a * a + b * b
print('primes in M:', len(primes), 'q digits:', len(str(n)), 'q mod 16:', n % 16)
F = L; R = (n - 1) // F
assert (n - 1) % F == 0
Fprimes = [2] + primes
assert F == 2**3 * M
assert F**3 >= n and F * F < n
for p in Fprimes:
    for base in range(2, 200):
        if pow(base, n - 1, n) != 1: raise SystemExit('Fermat fails: composite')
        if math.gcd(pow(base, (n - 1) // p, n) - 1, n) == 1: break
    else: raise SystemExit('no witness for %d' % p)
c2, rem = divmod(n - 1, F * F); c1, z = divmod(rem, F)
assert z == 0 and n == c2 * F * F + c1 * F + 1 and 0 <= c1 < F
D = c1 * c1 - 4 * c2
sq = D >= 0 and math.isqrt(D) ** 2 == D
print('c2 =', c2, 'c1 =', c1, 'c1^2 - 4 c2 =', D, '-> q is', 'COMPOSITE?' if sq else 'PRIME (BLS, F >= q^(1/3))')
