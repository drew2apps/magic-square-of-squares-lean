# Written with Claude (an AI model). Ranks (PARI ellrank) of the Jacobians of the genus-1 curves
#   Epw: y^2 = (T+1) R_p(T)   (from C134w, C234w: T = x^2, 1/x^2)
#   Euw: y^2 = 2 (U+1) R_u(U) (from C123w, C124w: U = u^2, 1/u^2, u = (x-1)/(x+1))
# and of E13 (y^2 = C1 C3, four maps), on the 14 bad fibres.
import os, sys, json, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import BAD, params
from routes2 import Rpoly
P = cypari2.Pari(); P.allocatemem(2 * 10 ** 9, silent=True)
out = {}
for r, s in BAD:
    row = {}
    s1, s2, A, B, N, M = params(r, s)
    for name, fam, k in (('Epw', 'p', 1), ('Euw', 'u', 2)):
        d, c1, b, a = Rpoly(fam, r, s)
        Q = P('%d*(T+1)*(%d*T^3+%d*T^2+%d*T+%d)' % (k, a, b, c1, d))
        E = P.ellinit(P.ellfromeqn(P('y^2') - Q.substpol('T', 'x') if False else P('y^2-(%s)' % str(Q).replace('T', 'x'))))
        R = P.ellrank(E, 3); row[name] = [int(R[0]), int(R[1])]
    out['%d,%d' % (r, s)] = row; print((r, s), row, flush=True)
json.dump(out, open('ranks3.json', 'w'), indent=1)
