# Written with Claude (an AI model). Tier D. For E'_1234 of proved rank 0 over Q(i): D has the four Q(i)-rational
# Weierstrass points (X' = +-i s2/s1, -a/b, b/a), so D(Q(i)) = Jac(D)(Q(i))_tors as a set of size #tors; if
# #tors = 4, D(Q(i)) is exactly the four points with y = 0 (some Zj = 0: degenerate).
import sys, json
sys.path.insert(0, '.')
from qiq_lib import *
R = json.load(open('step3_e34_e1234.json'))
done = set()
for row in R:
    for side in ('T', 'S'):
        d = row[side]
        if d['E1234'][1] != 0: continue
        base = tuple(d['base']); k = d['kappa']; c = core(k[0]*k[1]*k[2]*k[3])
        if (base, c) in done: continue
        done.add((base, c))
        E = jac_quartic_Q(quartic_Q_1234(base, c))
        EK = pari.ellinit(E[:5], nfK())
        T = pari.elltors(EK)
        TQ = pari.elltors(E)
        print('fibre', base, 'class e f =', c, ': rank Jac D(Q(i)) = 0 (proved);', 'tors over Q(i):', T[1], '#', T[0], '; over Q:', TQ[1],
              '=> D(Q(i)) =', 'the 4 Weierstrass points (all degenerate)' if int(T[0]) == 4 else 'NEEDS CHECK', flush=True)
