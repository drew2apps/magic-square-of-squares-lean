# Written with Claude (an AI model): a program of the separate AI referee REF091, 6 December 2026 (UTC), of the 0.9.1
# candidate; copied by INT31b (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REF091 scratch: does closed() of gen_census1000.py already imply edge_norm's "m^2+n^2 is a square mod 7, 17, 31, 47" clause?
import sys, math
src = open(sys.argv[1] + '/scripts/census/g1_full/gen_census1000.py').read()
pre = src.split('exc = [')[0]
g = {'__name__': 'x', '__file__': sys.argv[1] + '/scripts/census/g1_full/gen_census1000.py'}; sys.argv = [sys.argv[0], '0']  # gen_census1000 reads nothing else before exc
exec(pre, g)
closed = g['closed']
bad = 0; tot = 0; ex = []
for m in range(2, 3001):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or closed(m, n): continue
        tot += 1; b = m*m + n*n
        if not all(pow(b % p, (p - 1)//2, p) in (0, 1) for p in (7, 17, 31, 47)):
            bad += 1; ex.append((m, n))
print('survivors of closed() with m <= 3000:', tot, 'failing the mod 7/17/31/47 square clause:', bad, ex[:5])
