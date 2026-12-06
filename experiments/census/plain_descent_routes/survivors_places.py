# X9: for each class left by the Lean-semantics test (lean_cert.py), every place where the exact test (full2_exact.py)
# excludes it.  Written by an AI model (X9), not read by a person.
import sys, json
from full2_exact import local_ok, real_ok
from sympy import factorint
from collections import Counter
e2, e3 = int(sys.argv[1]), int(sys.argv[2])
good = [tuple(g) for g in json.loads(open(sys.argv[3]).read().strip().splitlines()[-1])['good']]
places = sorted(set(factorint(abs(e2*e3))) | set(factorint(abs(e2*(e2-e3)))) | {2})
cnt = Counter(); out = {}
for (d1, d2) in good:
    bad = [p for p in places if not local_ok(e2, e3, d1, d2, p)]
    if not real_ok(e2, e3, d1, d2): bad.append('inf')
    out['%d,%d' % (d1, d2)] = bad
    cnt[tuple(bad)] += 1
print(json.dumps(dict(curve=[e2, e3], survivors=len(good), places=out)))
print('excluding places of the survivors (place set: count):', dict(cnt), file=sys.stderr)
