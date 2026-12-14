# Written with Claude (an AI model). Spot check of the criterion against the exact disc images at larger r: random
# fibres, bad primes <= PMAX on both sides (primes with undetermined discs dropped on both sides).
import sys, random
from math import gcd
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import pairs as P, lawcrit as L
rng = random.Random(int(sys.argv[1])); NT = int(sys.argv[2]); PMAX = int(sys.argv[3])
agree = viol = 0
for _ in range(NT):
    while True:
        r = rng.randint(300, 700); s = rng.randint(1, r - 1)
        if gcd(r, s) == 1 and (r - s) % 2: break
    A = P.analyse(r, s, pmax=PMAX, goodbound=3)
    alive = A['alive']; dA = {c[0] for c in alive} == {A['tA']}; dB = {c[1] for c in alive} == {1}
    C = L.crit(r, s, law5=False, pmax=PMAX, drop=set(A['und']))
    cA, cB = C['kA'] == 0, C['kB'] == 0
    miss = (A['tA'], 1) not in alive
    if (cA and not dA) or (cB and not dB) or miss: viol += 1
    agree += (cA, cB) == (dA, dB)
    print((r, s), 'disc', dA, dB, 'criterion', cA, cB, 'degenerate missing' if miss else '', 'und', list(A['und']), flush=True)
print('fibres', NT, 'same verdict', agree, 'violations', viol)
