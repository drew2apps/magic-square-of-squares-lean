# Written with Claude (an AI model). Reviewer A. rho <-> 1/rho symmetry of |g| (Theorem 108-rho uses it), my evaluator.
import sys, random
sys.path.insert(0, '.')
from my_ginf import G
rnd = random.Random(5); worst = 0; n = 0
for rho in (0.07, 0.2, 0.45, 0.6, 0.8, 0.89):
    A = G(rho); B = G(1/rho)
    for k in range(5):
        t = complex(rnd.uniform(-1.6, 1.6), rnd.uniform(-1.6, 1.6))
        a = A.g(t); b = B.g(t)
        for c in a: n += 1; worst = max(worst, abs(abs(a[c]) - abs(b[c])))
print('rho in {0.07,...,0.89}: points', n, 'max | |g(t; rho)| - |g(t; 1/rho)| | =', worst)
