# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Theorem 1 (item 1): D_c ELS  <=>  (P5) and (P2), by my own local-point search (no Selmer code), random ratios.
import sys, random, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import *
rng = random.Random(int(sys.argv[1])); cnt = int(sys.argv[2]); mmax = int(sys.argv[3])
agree = 0; tot = 0; sol = 0
for _ in range(cnt):
    m = rng.randrange(2, mmax); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1: continue
    b = m*m + n*n
    fac = {int(p): int(e) for p, e in zip(*pari.factor(b))}
    P5 = all(e % 2 == 0 for p, e in fac.items() if p % 8 == 5)
    P2 = (b % 16 == 2) if (m*n) % 2 else ((m*n) % 4 == 0)
    c = (1, sqf(2*b), sqf(2*b))
    ok, where = els(Eprime(m, n), c, rng)
    tot += 1; agree += (ok == (P5 and P2)); sol += ok
    if ok != (P5 and P2): print('DISAGREE', m, n, ok, where, P5, P2, flush=True)
print('ratios', tot, 'agree', agree, 'ELS', sol)
