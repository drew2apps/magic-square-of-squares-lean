# Written with Claude (an AI model). Tier D. Deeper boxes (K = 700, rank 1; K = 20 rank 2) on every both_odd class of
# push3_cong's survivors that has already been searched; ordered by n0.
import json
D = './'
order = json.load(open(D + 'jobs_cong_order.json'))
both = {(r, s, g): n0 for r, s, g, n0, tag in order if tag == 'cong_bothodd'}
best = {}
for l in open(D + 'mw_results.jsonl'):
    o = json.loads(l); k = (o['tau'][0], o['tau'][1], o['g'])
    if k in both and 'hits' in o: best[k] = o['rank'][0]
jobs = [dict(r=k[0], s=k[1], g=k[2], K=(700 if rk == 1 else 20), maxpts=(2e7 if rk == 1 else 1.2e7), tag='cong_deep', effort=5, n0=both[k])
        for k, rk in sorted(best.items(), key=lambda kv: both[kv[0]])]
json.dump(jobs, open(D + 'jobs_deep.json', 'w')); print(len(jobs))
