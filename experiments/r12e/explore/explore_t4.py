# Round 12b, E: an exploration / finder record (PARI allowed; nothing rests on it). Written by an AI model, not read by a person.
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, time, json
HERE = os.path.dirname(os.path.abspath(__file__))
import explore_common as X
L, RI = X.L, X.RI
k = int(sys.argv[1]) - 1; lifted = int(sys.argv[2]); yo = int(sys.argv[3])
C = X.curve_data(k); Rd = RI.first_descent(C['a'], C['b'])
C3 = json.load(open(os.path.join(HERE, 'l3_phi%d_Ep_%d.json' % (k + 1, lifted))))
name = 'E440phi%d#%d' % (k + 1, lifted)
t0 = time.time()
G = L.theta4_gen_module(C, name, "E'", 'E', lifted, yo, C3, (2, 2), os.path.join(HERE, '..', 'e_hints.json'))
G.choose_Xi_lin = L.choose_Xi_lin_images(G, Rd)
G.say = lambda s='': (print(s, flush=True), G.OUT.append(s))[0]
th = G.main(name)
print('THETA4', name, yo, th, '%.0f s' % (time.time() - t0))
