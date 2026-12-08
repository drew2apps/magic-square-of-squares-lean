# Written with Claude (an AI model). Reviewer A. Timing + rho <-> 1/rho symmetry check with my own evaluator.
import sys, time, random
sys.path.insert(0, '.')
from my_ginf import G
A = G(4/3); B = G(3/4)
t0 = time.time(); n = 0
rnd = random.Random(1)
worst = 0
for k in range(12):
    t = complex(rnd.uniform(-1.5, 1.5), rnd.uniform(-1.5, 1.5))
    a = A.g(t); b = B.g(t); b2 = B.g(1/t); n += 3
    print(round(abs(t),3), {c: round(a[c], 9) for c in a}, {c: round(b[c], 9) for c in b}, {c: round(b2[c], 9) for c in b2})
    for c in a: worst = max(worst, min(abs(abs(a[c]) - abs(b[c])), abs(abs(a[c]) - abs(b2[c]))))
print('worst min-diff', worst, 'time per eval', (time.time() - t0)/n)
