# Written with Claude (an AI model). Tier D. Support only: analytic rank (PARI ellanalyticrank, numerical, assumes
# nothing is proved) of E_A / E_B for a few small fibres, next to ellrank's bounds.
import sys, time
sys.path.insert(0, '.'); sys.dont_write_bytecode = True
from ctplib import params, curve, pari
for item in sys.argv[1:]:
    r, s, w = item.split(',')
    E = curve(params(int(r), int(s)), w)
    Em = pari.ellminimalmodel(E)
    t = time.time()
    N = pari.ellglobalred(Em)[0]
    R = pari.ellrank(Em)
    a = pari.ellanalyticrank(Em)
    print((r, s, w), 'conductor', N, 'ellrank', R[0], R[1], 'analytic rank', a[0], 'L^(r)/r!', a[1], '%.1fs' % (time.time() - t), flush=True)
