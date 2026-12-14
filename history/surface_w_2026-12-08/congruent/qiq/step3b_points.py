# Written with Claude (an AI model). Tier D. For the E_34 curves of proved rank 0 over Q(i), list all of C_34(Q(i))
# through the torsion of the isogenous curve E' and test whether any point could come from a W-point:
# x = sigma/conj(sigma) needs N(x) = 1 and x not in {0, inf, +-1, +-i} (those have t1 t2 = 0).
import sys, json
sys.path.insert(0, '.')
from qiq_lib import *
R = json.load(open('step3_e34.json'))
done = set()
for row in R:
    for side in ('T', 'S'):
        d = row[side]
        if d['E34'][1] != 0: continue
        base = tuple(d['base']); k = d['kappa']; c = core(k[2]*k[3])
        if (base, c) in done: continue
        done.add((base, c))
        (al, be, ga), _ = curve_jk(base, 3, 4, c)
        n, struct, xs = C_points_from_torsion(al, be, ga)
        print('F at', base, 'class f =', c, ': E_34 rank 0 (proved);', 'E\'(Q(i))_tors =', struct, '#', n, '; C_34(Q(i)) x-coords:', xs if xs else 'NONE (C_34 has no Q(i)-point)')
