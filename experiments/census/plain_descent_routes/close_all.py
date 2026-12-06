#!/usr/bin/env python3
"""X9: from routes.py records, decide per ratio whether every case has a non-even quartic with a summand of
2-Selmer bound 0 (PARI R + s, some curve of the 2-power class) on which step 8 closes (verify_eq.run: no identity,
only degenerate rational t).  Also records whether one of the bound-0 curves has full rational 2-torsion
(RankZeroGen shape) and the own 2-isogeny bound of each bound-0 curve (isog.py).
Written by an AI model (X9), not read by a person.
usage: python3 close_all.py OUT.jsonl routes_*.jsonl"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json
from collections import defaultdict
sys.path.insert(0, str(_I16A_HERE))
import verify_eq
from isog import isogeny_bound, two_torsion_forms

recs = [json.loads(l) for f in sys.argv[2:] for l in open(f)]
by = defaultdict(lambda: defaultdict(list))
for r in recs:
    if 'members' in r:
        by[tuple(r['pair'])][r['case']].append(r)
fo = open(sys.argv[1], 'w')
for pair in sorted(by):
    res = dict(pair=list(pair), cases={})
    for case, rs in sorted(by[pair].items()):
        found = []
        for r in rs:
            if r['even'] or r['min_sel'] != 0:
                continue
            v = verify_eq.run(pair[0], pair[1], r['quartic'], r['d'])
            zs = [c for c in r['members'] if c['sel'] == 0]
            iso = []
            for c in zs:
                for (a, b) in two_torsion_forms([int(x) for x in c['a']]):
                    iso.append(isogeny_bound(a, b)['bound'])
            found.append(dict(quartic=r['quartic'], d=r['d'], twist=r['twist'], step8=v['status'], t=v['rational_t'],
                              full2=any(c['full2'] for c in zs), isog_min=min(iso) if iso else None,
                              curves=[c['a'] for c in zs]))
        res['cases'][case] = found
    res['closed'] = all(any(f['step8'] == 'closed' for f in v) for v in res['cases'].values())
    res['lean_isog'] = all(any(f['step8'] == 'closed' and f['isog_min'] == 0 for f in v) for v in res['cases'].values())
    res['lean_full2'] = all(any(f['step8'] == 'closed' and f['full2'] for f in v) for v in res['cases'].values())
    fo.write(json.dumps(res) + '\n'); fo.flush()
    print(pair, 'closed' if res['closed'] else 'open', 'isog0' if res['lean_isog'] else '', 'full2' if res['lean_full2'] else '',
          {c: [(f['quartic'], f['d'], f['twist'], f['step8'], f['isog_min'], f['full2']) for f in v] for c, v in res['cases'].items()}, flush=True)
