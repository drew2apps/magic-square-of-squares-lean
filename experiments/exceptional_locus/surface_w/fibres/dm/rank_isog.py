# Written with Claude (an AI model). A second program for rank 1 on the curves with one rational 2-torsion point
# (routes Epq, Epc, Euw): the repository's exact 2-isogeny descent with an exact second descent
# (scripts/census/g1_full/rank_indep.py: first_descent, second_descent, rank_bound; no PARI in the bound; PARI only
# proposes points, checked on the curve). Usage: python3 -I rank_isog.py [key ...]
import os, sys, io, json, contextlib, signal
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
sys.path.insert(0, HERE)
import wdm3 as D3
from routes2 import route2
with contextlib.redirect_stdout(io.StringIO()):
    import rank_indep as RIND
jobs = []
for rec in json.load(open(os.path.join(HERE, 'wdm2.json'))):
    jobs.append(('%s %d,%d' % (rec['route'], *rec['tau']), route2(rec['route'], *rec['tau'])['ainv'], rec['G']))
for rec in json.load(open(os.path.join(HERE, 'wdm3.json'))):
    jobs.append(('%s %d,%d' % (rec['route'], *rec['tau']), D3.curve('u', *rec['tau'])['ainv'], rec['G']))
only = sys.argv[1:]
out = {}
for key, ai, G in jobs:
    if only and key not in only: continue
    a2, a4, a6 = ai
    try:
        e, a, b = RIND.shift_to_two_torsion(a2, a4, a6)
        GE = (Fr(G[0]) - e, Fr(G[1]))
        ap, bp = -2 * a, a * a - 4 * b
        with contextlib.redirect_stdout(io.StringIO()):
            pts = RIND.find_points([0, ap, 0, bp, 0])
        r, rec = RIND.rank_bound(a, b, [GE], pts, say=lambda *z: None)
        out[key] = dict(rank_bound=r, bad=rec['bad'])
    except Exception as ex:
        out[key] = dict(error=repr(ex)[:200])
    print(key, out[key], flush=True)
    json.dump(out, open(os.path.join(HERE, 'rank_isog%s.json' % ('_part' if only else '')), 'w'), indent=1)
