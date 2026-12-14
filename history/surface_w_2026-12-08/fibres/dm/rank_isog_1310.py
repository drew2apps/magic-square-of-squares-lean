# Written with Claude (an AI model). (13,10), curve Epc (PARI: rank in [1,3]): the repository's exact 2-isogeny descent
# with second descent (rank_indep.rank_bound). If it gives 1, the Demjanenko-Manin listing of wdm2.py is run.
import os, sys, io, contextlib
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
sys.path.insert(0, HERE)
import wdm2 as D2
from routes2 import route2
with contextlib.redirect_stdout(io.StringIO()):
    import rank_indep as RIND
P = D.P
ai = route2('Epc', 13, 10)['ainv']
e, a, b = RIND.shift_to_two_torsion(*ai)
Ep = P.ellinit([0, ai[0], 0, ai[1], ai[2]]); R = P.ellrank(Ep, 4)
pts = [(Fr(str(q[0])) - e, Fr(str(q[1]))) for q in R[3]]
with contextlib.redirect_stdout(io.StringIO()):
    ptsp = RIND.find_points([0, -2 * a, 0, a * a - 4 * b, 0])
r, rec = RIND.rank_bound(a, b, pts, ptsp, say=print)
print('Epc (13,10): exact 2-isogeny descent rank bound', r)
