# Round 12b, E: an exploration / finder record (PARI allowed; nothing rests on it). Written by an AI model, not read by a person.
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
import explore_common as X
L, RI = X.L, X.RI
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'census_extended', 'fisher_pairings_rank_one_rows'))
import t11_theta as TT
TT.HINTS = os.path.join(HERE, '..', 'e_hints.json')
C = X.curve_data(2); Rd = RI.first_descent(C['a'], C['b'])
zs = [521, 719, 374599, -1, 2, -521]
res = {}
for y, pair in [(521, 'U'), (521, 'V'), (719, 'U'), (719, 'V')]:
    t0 = time.time()
    try:
        res[(y, pair)] = TT.theta3_row(C, Rd, "E'", y, pair, zs, 'E440phi3#%d' % y, say=print)
    except AssertionError as ex: print('FAILED', y, pair, ex)
    print('ROW', y, pair, res.get((y, pair)), '%.0f s' % (time.time() - t0), flush=True)
