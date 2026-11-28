# Round 12b, E: an exploration / finder record (PARI allowed; nothing rests on it). Written by an AI model, not read by a person.
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, time, json
HERE = os.path.dirname(os.path.abspath(__file__))
import explore_common as X
L, RI = X.L, X.RI
k = int(sys.argv[1]) - 1; lifted = int(sys.argv[2]); yo = int(sys.argv[3]); mult = int(sys.argv[4]) if len(sys.argv) > 4 else None
C = X.curve_data(k); Rd = RI.first_descent(C['a'], C['b'])
TAG = os.environ.get('TAG', '%d' % lifted)
C3 = json.load(open(os.path.join(HERE, 'l3_phi%d_Ep_%s.json' % (k + 1, TAG))))
if mult: C3 = L.recertify_xi(C3, Rd, "E'", mult, say=print)
name = 'E440phi%d#%s' % (k + 1, TAG)
G = L.theta4_gen_module(C, name, "E'", 'E', lifted, yo, C3, (2, 2), os.path.join(HERE, '..', 'e_hints.json'))
G.choose_Xi_lin = L.choose_Xi_lin_images(G, Rd)
quiet = lambda s='': None
P = G.prepare(name, quiet=True)
D, C3x, RD, y, imgs = P['D'], P['C'], P['RD'], P['y'], P['imgs']
nd, ps = G.pencil_primes(D, known=sorted(set([2] + RD['bad'])))
B0 = sorted(set([2] + RD['bad'] + ps))
M = G.T.Model(D['QA'], D['QB'])
places = sorted(set([2, 3, 5, 7, 11, 13] + B0))
sols, K, Rs = G.choose_Xi_lin(M, D, C3x, places)
print('C3 xi', C3['xi'], 'twists', sols, flush=True)
ys = [y] + [z for z in imgs if z != 1]
for Xi in sols:
    for kmul in (False, True):
        try:
            r, S, _ = G.theta4_value(M, D, C3x, Xi, ys, B0, say=quiet, kmul=kmul)
            print('Xi', Xi, 'kmul', kmul, 'values', r, flush=True)
        except AssertionError as ex:
            print('Xi', Xi, 'kmul', kmul, 'FAILED', str(ex)[:100], flush=True); break
