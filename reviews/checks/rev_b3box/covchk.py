# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# covchk: recompute ellrank bounds (own calls, effort 1 then 2) for M4a+-, M6+- on 10 of the 64 CM-even fibres r <= 40,
# and compare with wildA's sel_r40.jsonl (used by b3box cov.py). Curves: wildA cf46.curves (definitions, read-only).
import sys, json, random, time
sys.path.insert(0, '../../../experiments/exceptional_locus/surface_w/parity/inputs')
from cf46 import curves, pari as gp
roots = {}
for l in open('../../../experiments/exceptional_locus/surface_w/parity/inputs/roots_r60.jsonl'):
    d = json.loads(l)
    if d['status'] == 'ok': roots[(d['r'], d['s'])] = d['res']
sel = {(d['r'], d['s']): d['o'] for d in map(json.loads, open('../../../experiments/exceptional_locus/surface_w/parity/inputs/sel_r40.jsonl')) if d['st'] == 'ok'}
even = [k for k in sorted(sel) if k in roots and list(roots[k]['En'].values())[0][0] == 1 and list(roots[k]['Ef'].values())[0][0] == 1]
print('CM-even fibres:', len(even))
rest = {(7,2),(12,1),(13,4),(17,4),(21,4),(32,13),(33,8),(34,3),(34,11),(35,8),(37,4),(38,11),(40,1)}
random.seed(7); pick = random.sample([k for k in even if k not in rest], 6) + random.sample(sorted(rest), 4)
t0 = time.time()
for (R, S) in pick:
    C = curves(R, S); row = {}
    for key, tag in ((('M4a', 1), 'M4a+'), (('M4a', -1), 'M4a-'), (('M6', 1), 'M6+'), (('M6', -1), 'M6-')):
        E = C[key]; best = None
        for eff in (1, 2):
            rk = gp(f'iferr(alarm(50, ellrank({E}, {eff})), e, 0)')
            if str(gp.type(rk)) != 't_VEC': continue
            lo, hi = int(rk[0]), int(rk[1]); best = (lo, hi)
            if lo == hi: break
        w = int(gp.ellrootno(E)); o = sel[(R, S)][tag]
        row[tag] = dict(mine=best, theirs=(o['lo'], o['hi']), mu=o['mu'], w=w, w_theirs=o['w'])
    m4 = any(row[t]['mine'] and row[t]['mine'][0] == row[t]['mine'][1] == row[t]['mu'] - 1 for t in ('M4a+', 'M4a-'))
    m6 = any(row[t]['mine'] and row[t]['mine'][0] == row[t]['mine'][1] == row[t]['mu'] - 1 for t in ('M6+', 'M6-'))
    print(json.dumps(dict(r=R, s=S, in13=(R, S) in rest, m4a_rank_mu1=m4, m6_rank_mu1=m6, row=row, sec=round(time.time()-t0))), flush=True)
