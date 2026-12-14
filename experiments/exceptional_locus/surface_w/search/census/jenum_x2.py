# Written with Claude (an AI model). Tier D. push3_search step 2 (extension to 1600; fib_1501_1600.json from push2's mkfib.py, copied). Copy of push2/joint/jenum_big.py (same complete
# candidate generation, same fibre data: push_lawAB json r <= 1000 + fib_1001_1500_{0,1}.json), modified: every
# passing ordered pair with r, p <= 1500 is exact-checked inline with this folder's exact1.corners (Gaussian
# definitions of Z1..Z4) and written compactly to surv_1600.npy (int16 r, s, p, q, g-flag, g'-flag); the classes
# (g, g') of every pair with g != 1 or g' != 1 go to surv_1600_classes.json. Run with python3 -I -B.
# Release 0.9.2 (R092): Census A to max(r, p) <= 1600: the joint enumeration with Proposition L, the normalisation and
# the gcd form (inputs not committed: docs/OUTPUTS.md). Supports the LEDGER row "Searches and censuses of W" (section
# "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, time, math
import numpy as np
sys.path.insert(0, '../joint')
sys.path.insert(1, '.')
import fibdata
fibdata.pari.allocatemem(10**8)
from fibdata import load, from_json_entry
from jenum import adm
from jtest import jtest, prod
from exact1 import corners, issq
t0 = time.time()
D = load(1000)
for fn in ['../joint/fib_1001_1500_0.json', '../joint/fib_1001_1500_1.json', 'fib_1501_1600.json']:
    for key, C in json.load(open(fn)).items():
        r, s = map(int, key.split(',')); D[(r, s)] = from_json_entry(key, C)
print('fibres', len(D), 'loaded %.0fs' % (time.time() - t0), flush=True)
keys = sorted(D)
Tp = [k for k in keys if D[k].Tp]
KBidx = {}
for k in keys:
    for x in D[k].KB:
        if x: KBidx.setdefault(x, []).append(k)
RS = [1000, 1500, 1550, 1600]
cnt = {R: {} for R in RS}; rows = []; cls = []; hist = [0]*5; hits = []
def add(kt, ks, g, h, g2, h2):
    c = ('g=1' if not g else 'g!=1') + ',' + ("g'=1" if not g2 else "g'!=1")
    m = max(kt[0], ks[0])
    for R in RS:
        if m <= R: cnt[R][c] = cnt[R].get(c, 0) + 1
    Ns, _ = corners(kt[0], kt[1], ks[0], ks[1])
    k = sum(issq(n) for n in Ns); hist[k] += 1
    if k == 4: hits.append((kt, ks))
    rows.append((kt[0], kt[1], ks[0], ks[1], 1 if g else 0, 1 if g2 else 0))
    if g or g2: cls.append(dict(tau=kt, sigma=ks, g=prod(g), h=prod(h), g2=prod(g2), h2=prod(h2), tauTp=D[kt].Tp, sigTp=D[ks].Tp))
for kt in Tp:
    for ks in Tp:
        c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks])
        if c1 and c2 and not g and not g2: add(kt, ks, g, h, g2, h2)
print('loop 1 done %.0fs' % (time.time() - t0), len(rows), hist, flush=True)
for kt in keys:
    for x in adm(D[kt]):
        if not x: continue
        for ks in KBidx.get(x, ()):
            c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks])
            if c1 and c2 and g == x: add(kt, ks, g, h, g2, h2)
print('loop 2 done %.0fs' % (time.time() - t0), len(rows), hist, flush=True)
for ks in keys:
    for x in adm(D[ks]):
        if not x: continue
        for kt in KBidx.get(x, ()):
            c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks])
            if c1 and c2 and g2 == x and not g: add(kt, ks, g, h, g2, h2)
print('loop 3 done %.0fs' % (time.time() - t0), len(rows), hist, flush=True)
for R in RS:
    nT = sum(1 for k in keys if k[0] <= R); nTp = sum(1 for k in keys if k[0] <= R and D[k].Tp)
    print('r,p <=', R, 'fibres', nT, "T'", nTp, 'survivors', sum(cnt[R].values()), cnt[R], flush=True)
np.save('surv_1600.npy', np.array(rows, dtype=np.int16))
json.dump(cls, open('surv_1600_classes.json', 'w'))
# per-fibre kernel sizes for the fibres that occur in a class (used by step 3)
need = set(tuple(c['tau']) for c in cls) | set(tuple(c['sigma']) for c in cls) | set(Tp)
json.dump({'%d,%d' % k: dict(s1=D[k].s1, s2=D[k].s2, Tp=D[k].Tp, KB=[sorted(x) for x in D[k].KB], kA=len(D[k].KA)) for k in need},
          open('fib_info_1600.json', 'w'))
print('EXACT CHECK: survivors', len(rows), 'hist #corners square 0..4', hist, 'W-points', hits, 'time %.0fs' % (time.time() - t0), flush=True)
