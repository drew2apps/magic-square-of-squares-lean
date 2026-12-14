# Written with Claude (an AI model). Tier D. push4_harden step C: adaptive rho-interval certification with rho2.CertRho2.
# usage: python3 -I adapt.py a b w0 wmin out.jsonl  -- certifies [a, b] right to left; an interval that leaves
# uncovered boxes or errors is split in two (down to wmin). Each accepted interval is one jsonl line.
# Release 0.9.2 (R092): adaptive certification of rho-intervals (downwards) for Theorem 108-rho. Supports the LEDGER
# row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from rho2 import CertRho2
a, b, w0, wmin, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
x = b; w = w0
while x > a + 1e-15:
    lo_ = max(x - w, a); t0 = time.time()
    try:
        C = CertRho2(lo_, x); sup = C.run(); ok = (len(C.uncovered) == 0)
        rec = dict(rlo=lo_, rhi=x, sup1=sup['1'], supi=sup['i'], targets=C.targets, nbox=C.nbox, nfail=C.nfail,
                   uncovered=len(C.uncovered), where1=str(C.where['1']), wherei=str(C.where['i']), discs=C.log, time=time.time() - t0, ok=ok)
    except Exception as e:
        ok = False; rec = dict(rlo=lo_, rhi=x, error=repr(e), time=time.time() - t0, ok=False)
    with open(out, 'a') as f: f.write(json.dumps(rec, default=str) + '\n')
    print(round(lo_, 6), round(x, 6), rec.get('sup1'), rec.get('supi'), 'unc', rec.get('uncovered'), rec.get('error'), round(rec['time'], 1), 'OK' if ok else 'SPLIT', flush=True)
    if ok:
        x = lo_; w = min(w*1.5, w0)
    else:
        if w/2 < wmin: print('GIVE UP at', x, flush=True); break
        w = w/2
