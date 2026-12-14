# Written with Claude (an AI model). Tier D. Compare independent fibre data (PARI, isprime-certified) with the
# push_lawAB json files: all fibres r <= R1, plus a random sample of fibres with R1 < r <= 1000.
import sys, random, time
sys.path.insert(0, '.')
from fibdata import compute, load, same
from math import gcd
R1 = int(sys.argv[1]); NS = int(sys.argv[2])
t0 = time.time()
J = load(1000)
print('json fibres r<=1000:', len(J), 'T\'', sum(F.Tp for F in J.values()), 'kB>=1', sum(len(F.KB) > 1 for F in J.values()), flush=True)
keys = [k for k in J if k[0] <= R1]
rest = [k for k in J if k[0] > R1]
random.seed(1); keys += random.sample(rest, NS)
bad = 0
for k in keys:
    if not same(compute(*k, prove=True), J[k]): bad += 1; print('MISMATCH', k)
print('compared', len(keys), 'fibres (all r <=', R1, '+', NS, 'random above), mismatches', bad, 'time %.0fs' % (time.time() - t0))
