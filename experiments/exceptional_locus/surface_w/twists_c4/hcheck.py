# Written with Claude (an AI model), agent C4K. F5^k numerically on all rank-1 fibres r <= 40: h(P1') - (L/2 - log 2), L = log(kN^2).
import json, math, sys; sys.path.insert(0, '.')
from ct import fibres
for k in [977, 2753, 5233, 617, 1513]:
    F = {(r, s): (s1, s2) for (r, s, s1, s2) in fibres(k, 2, 40)}
    d = []
    for l in open(f'fibres_fk_k{k}_r2-40.jsonl'):
        o = json.loads(l)
        if 'h' not in o: continue
        s1, s2 = F[tuple(o['tau'])]; L = math.log(s1*s1 + s2*s2)
        d.append(o['h'] - (L/2 - math.log(2)))
    print(k, len(d), 'min', round(min(d), 4), 'max', round(max(d), 4))
