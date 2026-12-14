# Written with Claude (an AI model). Tier D. Kill test on one configuration: explicit non-torsion points (Simon's
# bnfellrank lower bound; viaisog for the mixed E_jk) on the 8 mixed curves, w = +1 curves first.
# Usage: step9_points.py r s p q WORKER NWORKERS TIMEOUT LIM3
import sys, json, time
sys.path.insert(0, '.')
from qiq_lib import *
r, s, p, q, W, NW, TO, L3 = map(int, sys.argv[1:9])
load_simon(); pari(f'LIM3={L3}; LIM1=3;')
table = json.load(open('rootno_remaining.json'))
jobs = []
for d in table:
    if d['kind'] == 'E' and d['pair'] in ([[r, s], [p, q]], [[p, q], [r, s]]):
        key = (tuple(d['base']), tuple(d['S']), d['c'], d['w'])
        if key not in jobs: jobs.append(key)
jobs.sort(key=lambda k: -k[3])
for i, (base, S, c, w) in enumerate(jobs):
    if i % NW != W: continue
    t0 = time.time()
    _, (A, B) = curve_jk(base, S[0], S[1], c)
    lo, hi, pts = simon_rank(A, B, TO)
    rec = dict(base=list(base), S=list(S), c=c, w=w, lo=lo, hi=hi, pts=pts if isinstance(pts, list) else None,
               note=pts if isinstance(pts, str) else '', secs=round(time.time() - t0, 1))
    with open(f'points_{r}_{s}_{p}_{q}_w{W}.jsonl', 'a') as f: f.write(json.dumps(rec) + '\n')
    print(base, S, c, 'w', w, [lo, hi], rec['note'], rec['secs'], flush=True)
