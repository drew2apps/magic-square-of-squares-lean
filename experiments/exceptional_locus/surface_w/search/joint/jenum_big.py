# Written with Claude (an AI model). Tier D. Joint-test census on all fibres r <= 1500 without storing the survivors
# (memory): push_lawAB json for r <= 1000 (verified, verify_fib.py) plus own PARI data fib_1001_1500_{0,1}.json
# (mkfib.py, primes certified). Same complete candidate generation as jenum.py; the three loops are disjoint
# (g = g' = 1 / g != 1 found once under x = g / g = 1, g' != 1 found once under x = g'), so counts are exact.
# Writes counts by range and configuration, and the case-(c) pairs (g != 1 and g' != 1).
import sys, json, time
sys.path.insert(0, '.')
import fibdata
fibdata.pari.allocatemem(10**8)
from fibdata import load, from_json_entry
from jenum import adm
from jtest import jtest, prod
t0 = time.time()
D = load(1000)
for fn in ['fib_1001_1500_0.json', 'fib_1001_1500_1.json']:
    for key, C in json.load(open(fn)).items():
        r, s = map(int, key.split(',')); D[(r, s)] = from_json_entry(key, C)
print('fibres', len(D), 'loaded %.0fs' % (time.time() - t0), flush=True)
keys = sorted(D)
Tp = [k for k in keys if D[k].Tp]
KBidx = {}
for k in keys:
    for x in D[k].KB:
        if x: KBidx.setdefault(x, []).append(k)
RS = [1000, 1100, 1200, 1300, 1400, 1500]
cnt = {R: {} for R in RS}; viol = []
def add(kt, ks, g, g2):
    c = ('g=1' if not g else 'g!=1') + ',' + ("g'=1" if not g2 else "g'!=1")
    m = max(kt[0], ks[0])
    for R in RS:
        if m <= R: cnt[R][c] = cnt[R].get(c, 0) + 1
for kt in Tp:
    for ks in Tp:
        c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks])
        if c1 and c2 and not g and not g2: add(kt, ks, g, g2)
print('loop 1 done %.0fs' % (time.time() - t0), flush=True)
for kt in keys:
    for x in adm(D[kt]):
        if not x: continue
        for ks in KBidx.get(x, ()):
            c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks])
            if c1 and c2 and g == x:
                add(kt, ks, g, g2)
                if g2: viol.append(dict(tau=kt, sigma=ks, g=prod(g), h=prod(h), g2=prod(g2), h2=prod(h2), tauTp=D[kt].Tp, sigTp=D[ks].Tp))
print('loop 2 done %.0fs' % (time.time() - t0), flush=True)
for ks in keys:
    for x in adm(D[ks]):
        if not x: continue
        for kt in KBidx.get(x, ()):
            c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks])
            if c1 and c2 and g2 == x and not g: add(kt, ks, g, g2)
print('loop 3 done %.0fs' % (time.time() - t0), flush=True)
for R in RS:
    nT = sum(1 for k in keys if k[0] <= R); nTp = sum(1 for k in keys if k[0] <= R and D[k].Tp)
    nB = sum(1 for k in keys if k[0] <= R and len(D[k].KB) > 1)
    print('r,p <=', R, 'fibres', nT, "T'", nTp, 'T_B', nB, 'survivors', sum(cnt[R].values()), cnt[R], flush=True)
json.dump(viol, open('viol_1500.json', 'w'))
print('case (c) pairs r,p <= 1500:', len(viol), '; with neither in T\':', sum(1 for v in viol if not v['tauTp'] and not v['sigTp']))
