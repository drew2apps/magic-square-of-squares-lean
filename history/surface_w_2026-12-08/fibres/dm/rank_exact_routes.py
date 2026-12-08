# Written with Claude (an AI model). A second program for rank 1: the repository's complete 2-descent with the
# Cassels-Tate pairing (ea_dm.rank_exact -> scripts/census/g1_full/rank_second.py), on the route curves with
# torsion E[2] (routes E3 and H12; E1 has torsion Z/4 x Z/2 and is not run here). Lower bound from G's Kummer image.
import os, sys, json, time
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
from routes import route
mw = json.load(open(os.path.join(HERE, 'mw.json')))
out = {}
for key, rec in mw.items():
    name, rs = key.split()
    if name not in ('E3', 'H12') or rec.get('rank') != 1: continue
    r, s = map(int, rs.split(','))
    es = tuple(int(e) for e in route(name, r, s)['es'])
    G = (Fr(rec['gens'][0][0]), Fr(rec['gens'][0][1]))
    t0 = time.time()
    try:
        R = D.EAD.rank_exact(dict(es=es), G)
        out[key] = dict(dim=R['dim'], rho=R['rho'], lo=R['lo'], up=R['up'], bad=R['bad'])
    except Exception as e:
        out[key] = dict(error=repr(e)[:200])
    print(key, out[key], '%.0fs' % (time.time() - t0), flush=True)
    json.dump(out, open(os.path.join(HERE, 'rank_exact_routes.json'), 'w'), indent=1)
