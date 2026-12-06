# Round 12b, E: an exploration / finder record (PARI allowed; nothing rests on it). Written by an AI model, not read by a person.
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, time
import explore_common as X
L, RI = X.L, X.RI
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'census_extended', 'fisher_pairings_rank_one_rows'))
import t11_theta as TT
for k in (0, 1):
    C = X.curve_data(k); Rd = RI.first_descent(C['a'], C['b'])
    r, rec = RI.rank_bound(C['a'], C['b'], C['pts'], C['ptsp'], say=lambda s: None)
    oE = [c[0] for c in rec['E']['open']]; oEp = [c[0] for c in rec["E'"]['open']]
    kE = [x for x in rec['E']['known'] if x != 1]; kEp = [x for x in rec["E'"]['known'] if x != 1]
    print('phi%d: E open %s known %s; E\' open %s known %s' % (k + 1, oE, kE, oEp, kEp), flush=True)
    t0 = time.time()
    M = TT.theta2(C, Rd, 'E', oE, oEp + kEp, say=print)
    Mt = TT.theta2(C, Rd, "E'", oEp, oE + kE, say=print)
    print('  %.1f s' % (time.time() - t0), flush=True)
