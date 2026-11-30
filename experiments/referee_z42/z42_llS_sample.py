"""z42: LL-S (tau+ passes iff tau- passes) sampled with own code at p = 13, 17, 29, 37, 11, 19, 23 on random coprime
ratios and on ratios near the degenerate residues.  Written by an AI model (z42), not read by a person."""
import sys, random
from math import gcd
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z42_partB as B, z42_local as Z
rnd = random.Random(4242); tot = same = und = 0
for p in (11, 13, 17, 19, 23, 29, 37):
    M = p**2
    starts = [0, 1, M - 1]
    if p % 4 == 1: starts.append(Z.sqrt_m1(p, 2))
    for k in range(60):
        if k < 40: m, n = rnd.randrange(1, 10**6), rnd.randrange(1, 10**6)
        else:
            n = rnd.randrange(1, 10**5); a = rnd.choice(starts); m = (a * n + M * p**rnd.randrange(0, 3) * rnd.randrange(1, 50))
        if gcd(m, n) != 1 or m == 0: continue
        r, N = B.decide_odd(p, m, n, Nmax=4)
        tot += 1; und += '?' in r; same += r[0] == r[1]
print('LL-S sample: %d (prime, ratio) cases; tau+ and tau- same status: %d; undecided at the level reached: %d' % (tot, same, und))
good = same == tot and und == 0 and tot > 200
print('# matches' if good else '# DIFFERS'); sys.exit(0 if good else 1)
