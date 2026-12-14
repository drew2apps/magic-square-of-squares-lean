# Written with Claude (an AI model). Reviewer A. Re-run push4_harden's rho-interval certifier (CertRho2, imported
# read-only) on a DIFFERENT subdivision: different interval cuts, 12x12 root grid (theirs 16x16), 48 arcs per circle.
import sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '../../../experiments/exceptional_locus/surface_w/degenerate_dm/harden/rho'); sys.path.insert(1, '../../../experiments/exceptional_locus/surface_w/degenerate_dm/certify')
from rho2 import CertRho2
from driver import Certifier
class C12(CertRho2):
    def charts(self, ngrid=12): return Certifier.charts(self, ngrid=12)
    def circle(self, t0, rho, narc=48, depth_max=14, tol=None): return Certifier.circle(self, t0, rho, narc=48, depth_max=depth_max, tol=tol)
for a in sys.argv[1:]:
    lo, hi = map(float, a.split(',')); t0 = time.time()
    try:
        C = C12(lo, hi); sup = C.run()
        rec = dict(rlo=lo, rhi=hi, sup1=sup['1'], supi=sup['i'], nbox=C.nbox, nfail=C.nfail, uncovered=len(C.uncovered),
                   where1=str(C.where['1']), wherei=str(C.where['i']), time=time.time() - t0)
    except Exception as e:
        rec = dict(rlo=lo, rhi=hi, error=repr(e), time=time.time() - t0)
    with open('rerun_rho.jsonl', 'a') as f: f.write(json.dumps(rec, default=str) + '\n')
    print(lo, hi, rec.get('sup1'), rec.get('supi'), 'unc', rec.get('uncovered'), rec.get('error'), round(rec['time'], 1), flush=True)
