# Written with Claude (an AI model). Tier D. Try to PROVE rank 0 for w = +1 non-Q-reducible quotients (Simon 2-descent
# over Q(i); complete descent for E'_S, E''_S), interleaving the 17 remaining pairs so each gets its smallest curves
# first. Usage: step4d_queue.py WORKER NWORKERS TIMEOUT
import sys, json, time, os
sys.path.insert(0, '.')
from qiq_lib import *
W, NW, TO = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
table = json.load(open('rootno_remaining.json'))
bypair = {}
for d in table:
    if d['w'] != 1 or d['kind'] == 'E': continue
    k = json.dumps(d['pair'])
    bypair.setdefault(k, [])
    key = (tuple(d['base']), d['kind'], tuple(d['S']), d['c'])
    if key not in [x[0] for x in bypair[k]]: bypair[k].append((key, d))
for k in bypair: bypair[k].sort(key=lambda x: max(x[0][0]))
order = []; seen = set()
for rnd in range(20):
    for k in sorted(bypair, key=lambda k: max(max(p) for p in json.loads(k))):
        if rnd < len(bypair[k]):
            key = bypair[k][rnd][0]
            if key not in seen: seen.add(key); order.append(key)
done = set()
for fn in os.listdir('.'):
    if fn.startswith('wplus_w') and fn.endswith('.jsonl'):
        for line in open(fn):
            d = json.loads(line); done.add((tuple(d['base']), d['kind'], tuple(d['S']), d['c']))
print('queue length', len(order), 'done', len(done), flush=True)
for i, key in enumerate(order):
    if i % NW != W or key in done: continue
    base, kind, S, c = key
    t0 = time.time()
    lo, hi, pts = simon_rank_ainvs(curve_S(base, S, c, kind == "E''"), TO)
    d = dict(base=list(base), kind=kind, S=list(S), c=c, lo=lo, hi=hi, note=pts if isinstance(pts, str) else '',
             pts=pts if isinstance(pts, list) else None, secs=round(time.time() - t0, 1))
    with open(f'wplus_w{W}.jsonl', 'a') as f: f.write(json.dumps(d) + '\n')
    print(kind, base, S, c, [lo, hi], d['note'], d['secs'], flush=True)
