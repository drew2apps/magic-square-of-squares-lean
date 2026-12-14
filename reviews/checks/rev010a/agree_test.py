# Written with Claude (an AI model). Reviewer A. Pointwise agreement of THEIR thin evaluators (FibRho2(rho, rho) and
# per-fibre Fib(r, s), h = 0) with MY independent evaluator: max | |g_theirs| - |g_mine| | over random points.
import sys, math, random, cmath
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from my_ginf import G
sys.path.insert(1, '../../../experiments/exceptional_locus/surface_w/degenerate_dm/certify'); sys.path.insert(1, '../../../experiments/exceptional_locus/surface_w/degenerate_dm/harden/rho')
from cert import Fib, Fail, acb, arb
from rho2 import FibRho2
rnd = random.Random(7); worst = 0; n = 0; nf = 0
def pts():
    out = []
    for _ in range(6): out.append(complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1))*0.99)
    for t0 in (1, -1, 1j, -1j):
        d = 10**rnd.uniform(-4, -1); out.append(t0 + d*cmath.exp(1j*rnd.uniform(0, 6.28)))
    return [p for p in out if abs(p) <= 1]
for k in range(12):
    rho = rnd.uniform(0.06, 0.89)
    F = FibRho2(rho, rho); Gm = G(rho)
    for p in pts():
        for base in ('T', 'S'):
            t = p if base == 'T' else 1/p
            try: a = F.eval_cf((base, None), p, 0.0)
            except Fail: nf += 1; continue
            b = Gm.g(t)
            for c in a:
                n += 1; worst = max(worst, abs(abs(float(a[c].mid())) - abs(b[c])))
print('rho-family: points', n, 'fails', nf, 'max | |theirs| - |mine| | =', worst, flush=True)
worst = 0; n = 0
for r, s in ((2, 1), (12, 5), (29, 12), (39, 38), (17, 6), (6, 5), (8, 1)):
    F = Fib(r, s); s1, s2 = r*r - s*s, 2*r*s; Gm = G(f'{s2}/{s1}')
    for p in pts():
        for base in ('T', 'S'):
            t = p if base == 'T' else 1/p
            try: a = F.eval_cf((base, None), p, 0.0)
            except Fail: nf += 1; continue
            b = Gm.g(t)
            for c in a:
                n += 1; worst = max(worst, abs(abs(float(a[c].mid())) - abs(b[c])))
print('per-fibre: points', n, 'fails', nf, 'max | |theirs| - |mine| | =', worst, flush=True)
