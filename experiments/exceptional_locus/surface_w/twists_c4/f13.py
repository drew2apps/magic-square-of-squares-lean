# Written with Claude (an AI model), agent C4K. f-side fibres with ellrank [1,3] at effort 1: retry with higher effort.
import sys, json, time, math; sys.path.insert(0, '.')
from fibres_fk import run, pari
from ct import fibres
k, eff, tmax = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
F = {(r, s): (s1, s2) for (r, s, s1, s2) in fibres(k, 2, 40)}
t0 = time.time(); fo = open(f'f13_k{k}_e{eff}.jsonl', 'w'); n = 0
for l in open(f'fibres_fk_k{k}_r2-40.jsonl'):
    o = json.loads(l)
    if o.get('rank') != [1, 3]: continue
    if time.time() - t0 > tmax: break
    r, s = o['tau']; s1, s2 = F[(r, s)]
    o2 = run(k, r, s, s1, s2, effort=eff); fo.write(json.dumps(o2) + '\n'); fo.flush(); n += 1
print('done', k, n, round(time.time() - t0))
