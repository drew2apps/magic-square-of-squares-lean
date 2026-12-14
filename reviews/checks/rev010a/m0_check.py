# Written with Claude (an AI model). Reviewer A. m = 0 (no log term at t0 = +-1, +-i) for rho off the 108 fibres,
# with MY evaluator: |g| at distance d = 1e-3, 1e-6, 1e-9 from t0 must stay bounded (a term m log d would grow by
# |m| * 6.9 per factor 1e-3).
import sys, cmath
sys.path.insert(0, '.')
from my_ginf import G, pari
pari.set_real_precision(60)
for rho in (0.0613, 0.333, 0.7071, 0.8899):
    g = G(rho); row = []
    for t0 in (1, -1, 1j, -1j):
        vals = []
        for d in (1e-3, 1e-6, 1e-9):
            v = g.g(t0 + d*cmath.exp(0.7j)); vals.append((round(v['1'], 6), round(v['i'], 6)))
        row.append((t0, vals))
    print('rho', rho, row, flush=True)
