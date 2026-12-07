# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
import sys, random, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import *
rng = random.Random(1)
# smallest family member 5:3 (r=1, s=4, N=17)
for (m, n) in [(5, 3), (99, 5), (13, 11)]:
    th = Eprime(m, n); b = m*m+n*n
    t0 = time.time()
    c = (1, sqf(2*b), sqf(2*b)); s0 = (sqf(b//2), 1, sqf(b//2)) if b % 2 == 0 else None
    print(m, n, 'c ELS', els(th, c, rng), 's0 ELS', els(th, s0, rng) if s0 else None)
    sel, S = selmer2(th, rng)
    print(' Sel2 dim', len(sel), sel)
    if s0:
        print(' <c,s0> =', pairing(th, c, s0, rng), ' time', round(time.time()-t0, 1))
