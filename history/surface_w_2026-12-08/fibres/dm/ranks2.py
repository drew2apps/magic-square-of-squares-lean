# Written with Claude (an AI model). PARI ellrank and elltors of the four curves of routes2.py on the 14 bad fibres.
import os, sys, json, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import BAD
from routes2 import route2
P = cypari2.Pari(); P.allocatemem(2 * 10 ** 9, silent=True)
out = {}
for r, s in BAD:
    row = {}
    for name in ('Epc', 'Epq', 'Euc', 'Euq'):
        a2, a4, a6 = route2(name, r, s)['ainv']
        E = P.ellinit([0, a2, 0, a4, a6]); R = P.ellrank(E, 3)
        row[name] = [int(R[0]), int(R[1]), str(P.elltors(E)[1])]
    out['%d,%d' % (r, s)] = row; print((r, s), row, flush=True)
json.dump(out, open('ranks2.json', 'w'), indent=1)
