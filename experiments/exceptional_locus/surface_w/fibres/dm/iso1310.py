# Written with Claude (an AI model). (13,10): upper rank bounds of the two-map curves over their isogeny classes
# (PARI ellisomat + ellrank with effort 6); the rank is an isogeny invariant, so the smallest upper bound counts.
import os, sys, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import route, ainv, params
from routes2 import route2, Rpoly
P = cypari2.Pari(); P.allocatemem(4 * 10 ** 9, silent=True); P.default('parisizemax', 8 * 10 ** 9)
r, s = int(sys.argv[1]), int(sys.argv[2])
s1, s2, A, B, N, M = params(r, s)
curves = {}
for name in ('E1', 'E3', 'H12'):
    curves[name] = list(ainv(route(name, r, s)['es']))
for name in ('Epc', 'Epq', 'Euc', 'Euq'):
    curves[name] = list(route2(name, r, s)['ainv'])
C1 = '(%d*x^2+%d)' % (A * A, B * B); C3 = '(%d*(x^2+1)+%d*x)' % (N, 2 * M)
curves['E13'] = P.ellfromeqn(P('y^2-%s*%s' % (C1, C3)))
for name, a in curves.items():
    E = P.ellinit([0, a[0], 0, a[1], a[2]] if len(a) == 3 else a)
    E = P.ellminimalmodel(E)
    L = P.ellisomat(E, 0, 1)
    best = None; rows = []
    for c in L[0]:
        Ec = P.ellinit(c)
        R = P.ellrank(Ec, 6)
        rows.append((int(R[0]), int(R[1])))
        best = (max(best[0], int(R[0])), min(best[1], int(R[1]))) if best else (int(R[0]), int(R[1]))
    print(name, 'class size', len(L[0]), 'bounds per curve', rows, '=> rank in', best, flush=True)
