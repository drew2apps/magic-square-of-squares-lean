# Round 12b, E: an exploration / finder record (PARI allowed; nothing rests on it). Written by an AI model, not read by a person.
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, json
import explore_common as X
L, RI = X.L, X.RI
k = int(sys.argv[1]) - 1; y = int(sys.argv[2]); mult = int(sys.argv[3])
C = X.curve_data(k); Rd = RI.first_descent(C['a'], C['b'])
C3 = json.load(open('l3_phi%d_Ep_%d.json' % (k + 1, y)))
C3b = L.recertify_xi(C3, Rd, "E'", mult, say=print)
json.dump(C3b, open('l3_phi%d_Ep_%dx%d.json' % (k + 1, y, mult), 'w'))
print('xi', C3['xi'], '->', C3b['xi'])
