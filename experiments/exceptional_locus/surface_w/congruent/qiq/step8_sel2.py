# Written with Claude (an AI model). Tier D. Full 2-Selmer rank bounds over Q(i) (sel2.py) for the non-Q-reducible
# quotients with w = +1 on the remaining survivor pairs: E'_S, E''_S directly; mixed E_jk via the 2-isogenous curve
# E'_jk: Y^2 = X(X^2 + be X + al ga) (full 2-torsion over Q(i), same rank). Validation curves first.
import sys, json, time, os
sys.path.insert(0, '.')
from qiq_lib import *
import sel2
W, NW = int(sys.argv[1]), int(sys.argv[2])
def isog_ainvs(base, j, k, c):
    (al, be, ga), _ = curve_jk(base, j, k, c)
    A = be; B = al*ga
    d = int(pari.lcm(pari.denominator(pari.content(pari.lift(A))), pari.denominator(pari.content(pari.lift(B)))))
    return [0, A*d*d, 0, B*d**4, 0]
def bound(ai):
    e = sel2.roots_G(ai)
    return sel2.selmer2(e)
jobs = []
if W == 0:
    jobs += [('VAL E34 (76,51) f=17 [rank 0 proved]', isog_ainvs((76, 51), 3, 4, 17)),
             ('VAL E34 (2,1) f=1 [rank 1]', isog_ainvs((2, 1), 3, 4, 1)),
             ('VAL E34 (182,75) f=7 [rank 2]', isog_ainvs((182, 75), 3, 4, 7))]
table = json.load(open('rootno_remaining.json'))
seen = set(); cur = []
for d in table:
    if d['w'] != 1: continue
    key = (tuple(d['base']), d['kind'], tuple(d['S']), d['c'])
    if key in seen: continue
    seen.add(key); cur.append((d['pair'], key))
cur.sort(key=lambda x: max(max(p) for p in x[0]))
for i, (pair, (base, kind, S, c)) in enumerate(cur):
    if i % NW != W: continue
    ai = isog_ainvs(base, S[0], S[1], c) if kind == 'E' else curve_S(base, S, c, kind == "E''")
    jobs.append((json.dumps(dict(pair=pair, base=base, kind=kind, S=S, c=c)), ai))
for name, ai in jobs:
    t0 = time.time()
    try:
        res = bound(ai)
    except Exception as ex:
        res = ('error', str(ex)[:80])
    rec = dict(job=name, sel2_dim=res[0], rank_bound=res[1], secs=round(time.time() - t0, 1))
    with open(f'sel2_w{W}.jsonl', 'a') as f: f.write(json.dumps(rec) + '\n')
    print(name, res, rec['secs'], flush=True)
