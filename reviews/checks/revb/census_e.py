# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import *
rng = random.Random(3)
for (m, n) in [(933, 331), (879, 697)]:
    th = Eprime(m, n); b = m*m + n*n; N = b // 2; d = sqf(N)
    c = (1, d, d); s0 = (d, 1, d)
    fac = {int(p): int(e) for p, e in zip(*pari.factor(N))}
    print(m, n, 'N', fac, 'c ELS', els(th, c, rng)[0], 's0 ELS', els(th, s0, rng)[0],
          '<c,s0> mine', pairing(th, c, s0, rng)[0], pairing(th, c, s0, random.Random(9))[0])
