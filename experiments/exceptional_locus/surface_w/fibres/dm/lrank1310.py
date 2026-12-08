# Written with Claude (an AI model). (13,10), curve Epc: conductor, root number, and PARI's numerical analytic rank.
import os, sys, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes2 import route2
P = cypari2.Pari(); P.allocatemem(4 * 10 ** 9, silent=True)
a = route2('Epc', 13, 10)['ainv']
E = P.ellminimalmodel(P.ellinit([0, a[0], 0, a[1], a[2]]))
Nc = P.ellglobalred(E)[0]
print('conductor', Nc, 'digits', len(str(Nc)), 'factor', P.factor(Nc), 'root number', P.ellrootno(E), flush=True)
