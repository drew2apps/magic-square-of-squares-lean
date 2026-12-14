# Written with Claude (an AI model). Fibre descent on a random sample of larger tau (seeded), via run_big.selmer_big.
import sys, random, time, json
from math import gcd
sys.path.insert(0, '.')
from run_big import selmer_big
random.seed(int(sys.argv[3])); R0, R1, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[4])
pool = [(r, s) for r in range(R0, R1 + 1) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2]
out = {}
for (r, s) in random.sample(pool, n):
    t = time.time(); S = selmer_big(r, s, 200)
    extra = [c for c in S['sel'] if c not in S['deg']]; missing = [c for c in S['deg'] if c not in S['sel']]
    out[f"{r},{s}"] = dict(S, extra=extra, missing=missing)
    print((r, s), 'ncand', S['ncand'], '|sel|', len(S['sel']), 'extra', extra, 'missing', missing, 'dropped(undet)', sorted(S['undet']), f"{time.time()-t:.1f}s", flush=True)
json.dump(out, open(f'selsample_{R0}_{R1}_{sys.argv[3]}.json', 'w'))
