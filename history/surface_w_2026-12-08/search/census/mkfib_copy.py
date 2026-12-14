# (copied from push2/joint/mkfib.py into push3/search, unmodified apart from this line)
# Written with Claude (an AI model). Tier D. Compute fibre data (own PARI factorisation, every prime certified by
# isprime) for r in [R0, R1], residue class r = k mod m (for parallel runs); writes a json in the format of
# push_lawAB's crit files (s1, s2, uA, cA, uB, cB, kA, kB) so that fibdata.from_json_entry can read it.
import sys, json
sys.path.insert(0, '../joint')
from fibdata import compute
from math import gcd
R0, R1, k, m, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
res = {}
for r in range(R0, R1 + 1):
    if r % m != k: continue
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        F = compute(r, s, prove=True)
        kA = len(F.KA).bit_length() - 1; kB = len(F.KB).bit_length() - 1
        res['%d,%d' % (r, s)] = dict(s1=F.s1, s2=F.s2, uA=sorted(F.abP), cA=F.cA, uB=F.uB, cB=F.cB, kA=kA, kB=kB)
json.dump(res, open(out, 'w'))
print('done', R0, R1, k, m, len(res))
