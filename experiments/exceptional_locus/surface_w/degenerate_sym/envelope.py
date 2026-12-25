# Written with Claude (an AI model). Tier D. Envelope of the symbolic bounds over rho in (0,1) and the resulting c_h condition
# for the K=1 box: (5 sqrt2 - 2) log c_h - 5 sqrt2 log 2 > B(rho*).
import sys, math
sys.path.insert(0, '.')
from flint import arb
import general as Gn
lo, hi, n = 0.1, 0.891125, int(sys.argv[1])
worst = None
for j in range(n):
    a, b = lo + (hi - lo)*j/n, lo + (hi - lo)*(j + 1)/n
    rho = arb((a + b)/2, (b - a)/2*(1 + 1e-9))
    best = None
    for r in (0.08, 0.1, 0.13, 0.18, 0.25):
        try:
            bd = Gn.bounds(rho, r)
        except (AssertionError, ValueError):
            continue
        v = float(bd['1'].max(bd['i']).upper())
        best = v if best is None else min(best, v)
    if worst is None or best > worst[0]: worst = (best, a, b)
k = 5*math.sqrt(2)
Lreq = (worst[0] + k*math.log(2))/(k - 2)
print('max over [%.3f, %.6f] (%d balls) of the Lemma G bound: %.4f at %s' % (lo, hi, n, worst[0], worst[1:]))
print('K=1 box suffices for rho* in that range once log c_h > %.4f, i.e. c_h > %.1f, i.e. r^2 + s^2 > %.3f' % (Lreq, math.exp(Lreq), math.exp(Lreq/2)))
