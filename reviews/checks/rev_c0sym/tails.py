# Written with Claude (an AI model). Spot-check of c0sym's two written tails using c0sym's own bound functions
# (run only for comparison) at high precision: E*(rho) = B(rho) - 2 log(1/rho) for rho -> 0, and
# B_i - 2 log(1/eps), B_1 for eps = 1 - rho -> 0.
import sys
sys.path.insert(0, '<workspace>/next/c0sym')
import flint
from flint import arb
import smallrho as S, largerho as L
flint.ctx.prec = 400
print('SR tail: E*(rho) = B - 2 log(1/rho)')
for k in [4, 5, 6, 8, 12, 20, 40, 80]:
    rho = arb(10)**(-k)
    b = S.bounds(rho)
    for c in ('1', 'i'):
        print(' rho=1e-%d c=%s E* <= %.6f' % (k, c, float((b[c]['Bball'] - 2*(1/rho).log()).upper())))
print('LR tail (r = 1/4)')
for k in [12, 13, 16, 20, 30, 60, 100]:
    eps = arb(10)**(-k); rho = 1 - eps
    try:
        b = L.bounds(rho, 0.25)
        print(' eps=1e-%d  B_i - 2log(1/eps) <= %.6f   B_1 <= %.6f' % (k, float((b['i'] - 2*(1/eps).log()).upper()), float(b['1'].upper())))
    except AssertionError as e:
        print(' eps=1e-%d assertion failed' % k)
