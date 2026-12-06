"""Written by an AI model (x9k), not read by a person.
Variant of X9's close_all.py (unchanged logic otherwise): a route quartic counts when some curve of the 2-power class of
E or E^(-1) has PARI ellrank upper bound R = 0 (2-descent with PARI's Cassels pairing), not only R + s = 0; step 8 by
X9's verify_eq.run, unchanged.  usage: close_ct.py OUT.jsonl routes.jsonl PAIR..."""
import sys, json
from collections import defaultdict
D = str(__import__('pathlib').Path(__file__).resolve().parents[4] / 'experiments' / 'census' / 'plain_descent_routes')
sys.path.insert(0, D)
import verify_eq
want = set(tuple(int(x) for x in a.split(',')) for a in sys.argv[3:])
by = defaultdict(lambda: defaultdict(list))
for l in open(sys.argv[2]):
    r = json.loads(l)
    if 'members' in r and tuple(r['pair']) in want: by[tuple(r['pair'])][r['case']].append(r)
fo = open(sys.argv[1], 'w')
for pair in sorted(by):
    res = dict(pair=list(pair), cases={})
    for case, rs in sorted(by[pair].items()):
        found = []
        for r in rs:
            zs = [c for c in r['members'] if c['rank'][1] == 0]
            if r['even'] or not zs: continue
            v = verify_eq.run(pair[0], pair[1], r['quartic'], r['d'])
            found.append(dict(quartic=r['quartic'], d=r['d'], twist=r['twist'], step8=v['status'], t=v['rational_t'],
                              curves=[c['a'] for c in zs], pari=[c['rank'] for c in zs]))
        res['cases'][case] = found
    res['closed'] = all(any(f['step8'] == 'closed' for f in v) for v in res['cases'].values())
    fo.write(json.dumps(res) + '\n'); fo.flush()
    print(pair, 'closed' if res['closed'] else 'open', {c: [(f['quartic'], f['d'], f['twist'], f['step8'], f['pari']) for f in v] for c, v in res['cases'].items()}, flush=True)
