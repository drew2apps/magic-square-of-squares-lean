# Written with Claude (an AI model), agent C4K. Summary of fibres_fk runs.
import json, sys, glob
from collections import Counter
for f in sorted(glob.glob('fibres_fk_k*_r2-40.jsonl')):
    rows = [json.loads(l) for l in open(f)]
    C = Counter()
    for o in rows:
        if o['ab_sign'] > 0: C['ab>0'] += 1; continue
        C['ab<0'] += 1; C['rank' + str(o['rank'])] += 1
        if 'H' in o:
            C['H' if o['H'] else 'H fails'] += 1
            if not o['H']: C['fail:' + str((o['index_sq'], o['torsQi'], o['one_plus_i_saturated']))] += 1
    print(f, len(rows), dict(C))
