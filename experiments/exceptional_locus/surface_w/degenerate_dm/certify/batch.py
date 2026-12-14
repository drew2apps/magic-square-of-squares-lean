# Written with Claude (an AI model). Tier D. Batch: certified sup|g_oo^(c)| on the 108 rank-1 fibres.
# usage: python3 -I batch.py <worker index> <number of workers> <margin>   (appends to batch_results.jsonl)
# Release 0.9.2 (R092): runs driver.py on the 108 rank-1 fibres with r <= 40 (batch_results.jsonl; about 22 minutes on
# 2 cores). Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, time, math
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from driver import Certifier, default_targets
k, K, margin = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
VERSION = 2   # v2: float-rounding safety margins in the skip tests
taus = [tuple(map(int, a.split(','))) for a in open('../heights/taus.txt').read().split()]
done = set()
try:
    for line in open('batch_results.jsonl'):
        o = json.loads(line)
        if o.get('margin') == margin and o.get('version') == VERSION: done.add(o['tau'])
except FileNotFoundError:
    pass
order = sorted(range(len(taus)), key=lambda j: 0 if taus[j] in [(2, 1), (12, 5)] else 1)
for idx, j in enumerate(order):
    if idx % K != k: continue
    r, s = taus[j]
    tau = f'{r}+{s}i'
    if tau in done: continue
    t0 = time.time()
    try:
        C = Certifier(r, s, default_targets(r, s, margin))
        sup = C.run()
        rec = dict(tau=tau, version=VERSION, margin=margin, sup1=sup['1'], supi=sup['i'], targets=C.targets, nbox=C.nbox,
                   nfail=C.nfail, uncovered=len(C.uncovered), time=time.time() - t0, discs=C.log,
                   where={c: str(C.where[c]) for c in C.where}, rhoD=C.rhoD, rhoB=C.rhoB, rhob=C.rhob)
    except Exception as e:
        rec = dict(tau=tau, version=VERSION, margin=margin, error=repr(e), time=time.time() - t0)
    with open('batch_results.jsonl', 'a') as f:
        f.write(json.dumps(rec) + '\n')
    print(tau, rec.get('sup1'), rec.get('supi'), rec.get('error'), round(rec['time'], 1), flush=True)
