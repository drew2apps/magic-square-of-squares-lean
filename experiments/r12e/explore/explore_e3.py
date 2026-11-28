# Round 12b, E: an exploration / finder record (PARI allowed; nothing rests on it). Written by an AI model, not read by a person.
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv_save = sys.argv
import explore_common as X
L, RI = X.L, X.RI
which = int(sys.argv[1]) - 1; side = sys.argv[2]; y = int(sys.argv[3])
C = X.curve_data(which)
Rd = RI.first_descent(C['a'], C['b'])
t0 = time.time()
C3, pv = L.level3_lift(C, Rd, side, y, say=print)
print('C3 lam', C3['lam'], 'xi', C3['xi'], '%.1f s' % (time.time() - t0), flush=True)
json.dump(C3, open(os.path.join(HERE, 'l3_phi%d_%s_%d.json' % (which + 1, side.replace("'", 'p'), y)), 'w'))
R = L.analyse3('E440phi%d#%d' % (which + 1, y), side, C3, y, hints={})
print('dU', R['dU'], 'dV', R['dV'], 'pushout U', R['pushout'] is not None, 'pushout V', R['pushout3'] is not None, '%.1f s' % (time.time() - t0))
