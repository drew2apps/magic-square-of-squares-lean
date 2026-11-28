# Written by an AI model (z33), not read by a person.
# Independent re-implementation of the factor table of NINE_TWO_PRIMES.md §3: all primes p = 1 (mod 4) with
# p^2 | 2^n + 1 or p^2 | 2^n - 1 for some 1 <= n <= N, with the largest valuation.  Method: every prime factor of
# 2^n -+ 1 divides some Phi_d(2), d <= 2N; factor each Phi_d(2) with PARI, check the product, prove each factor
# prime with isprime (flag 0 and, as a second opinion for factors > 2^64, flag 2 = APRCL); then compute
# valuations directly with pow(2, n, p^v).  Cross-check: for p not Wieferich, p^2 | 2^n -+ 1 forces
# p * ord_p(2) | 2n, so p <= 2N; all primes p <= 2N are tested directly (no factoring).
# Usage: python3 -I z33_table.py N
import sys, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

N = int(sys.argv[1])
t0 = time.time()
primes = set()
nfac = 0
big = 0
for d in range(1, 2 * N + 1):
    if d % 2 == 1 and d > N:
        continue   # odd d | 2n implies d | n <= N: Phi_d(2) never divides 2^n -+ 1 for n <= N
    Phi = int(pari.polcyclo(d, 2))
    F = pari.factor(Phi)
    prod = 1
    for i in range(len(F[0])):
        pr = int(F[0][i]); e = int(F[1][i])
        prod *= pr ** e
        assert bool(pari.isprime(pr)), (d, pr)
        if pr > 2 ** 64:
            big += 1
            assert bool(pari.isprime(pr, 2)), (d, pr)   # APRCL second opinion
        primes.add(pr)
        nfac += 1
    assert prod == Phi, d
t1 = time.time()
res = {}
for p in sorted(primes):
    if p % 4 != 1:
        continue
    best = 0; where = []
    for n in range(1, N + 1):
        for s in (1, -1):
            m = 2 ** n + s
            v = 0
            while m % p == 0:
                m //= p; v += 1
            if v >= 2:
                where.append((n, '+' if s == 1 else '-', v))
            best = max(best, v)
    if best >= 2:
        res[p] = where
# cross-check on small primes without factoring
def isp(n):
    return n > 1 and all(n % r for r in range(2, int(n ** 0.5) + 1))
small = []
for p in range(5, 2 * N + 2, 4):
    if isp(p):
        if any(pow(2, n, p * p) in (1, p * p - 1) for n in range(1, N + 1)):
            small.append(p)
wief = [p for p in sorted(primes) if p > 2 and pow(2, p - 1, p * p) == 1]
print('N', N, 'cyclotomic values factored: d <= N and even d <= 2N', 'prime factors', len(primes), 'factors>2^64 (APRCL too)', big)
for p, w in res.items():
    print('p', p, 'count', len(w), 'max_v', max(x[2] for x in w), 'min_n', min(x[0] for x in w), 'list', w)
print('small-prime direct check (p <= 2N, p = 1 mod 4, p^2 | 2^n -+ 1 for some n <= N):', small)
print('Wieferich primes among the factors:', wief)
print('time factor %.1f s, total %.1f s' % (t1 - t0, time.time() - t0))
