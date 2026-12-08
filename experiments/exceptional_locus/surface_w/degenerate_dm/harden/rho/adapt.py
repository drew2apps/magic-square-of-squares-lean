# Written with Claude (an AI model). Tier D. push4_harden step C: adaptive rho-interval certification with rho2.CertRho2.
# usage: python3 -I adapt.py a b w0 wmin out.jsonl  -- certifies [a, b] left to right; an interval that leaves
# uncovered boxes or errors is split in two (down to wmin). Each accepted interval is one jsonl line.
# Release 0.9.2 (R092): adaptive certification of rho-intervals (upwards) for Theorem 108-rho (adapt_*.jsonl).
# Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from rho2 import CertRho2
a, b, w0, wmin, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
x = a; w = w0
while x < b - 1e-15:
    hi = min(x + w, b); t0 = time.time()
    try:
        C = CertRho2(x, hi); sup = C.run(); ok = (len(C.uncovered) == 0) and max(sup['1'], sup['i']) < 11.42   # split also when the bound is too loose for the threshold
        rec = dict(rlo=x, rhi=hi, sup1=sup['1'], supi=sup['i'], targets=C.targets, nbox=C.nbox, nfail=C.nfail,
                   uncovered=len(C.uncovered), where1=str(C.where['1']), wherei=str(C.where['i']), discs=C.log, time=time.time() - t0, ok=ok)
    except Exception as e:
        ok = False; rec = dict(rlo=x, rhi=hi, error=repr(e), time=time.time() - t0, ok=False)
    with open(out, 'a') as f: f.write(json.dumps(rec, default=str) + '\n')
    print(round(x, 6), round(hi, 6), rec.get('sup1'), rec.get('supi'), 'unc', rec.get('uncovered'), rec.get('error'), round(rec['time'], 1), 'OK' if ok else 'SPLIT', flush=True)
    if ok:
        x = hi; w = min(w*1.5, w0)
    else:
        if w/2 < wmin: print('GIVE UP at', x, flush=True); break
        w = w/2
