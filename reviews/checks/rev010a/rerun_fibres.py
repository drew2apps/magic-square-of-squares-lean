# Written with Claude (an AI model). Reviewer A (rev010). Re-run push3_certify's per-fibre certifier (read-only import)
# on a DIFFERENT subdivision: 12 x 12 root grid (theirs 16 x 16), threshold margin 0.5 (theirs 1.0), 48 arcs per circle.
import sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '../../../experiments/exceptional_locus/surface_w/degenerate_dm/certify')
import driver
from driver import Certifier, default_targets

class C12(Certifier):
    def charts(self, ngrid=12):
        return Certifier.charts(self, ngrid=12)
    def circle(self, t0, rho, narc=48, depth_max=14, tol=None):
        return Certifier.circle(self, t0, rho, narc=48, depth_max=depth_max, tol=tol)

fibres = [tuple(map(int, a.split(','))) for a in sys.argv[1:]]
for r, s in fibres:
    t0 = time.time()
    try:
        C = C12(r, s, default_targets(r, s, 0.5))
        sup = C.run()
        rec = dict(tau=f'{r}+{s}i', sup1=sup['1'], supi=sup['i'], nbox=C.nbox, nfail=C.nfail, uncovered=len(C.uncovered),
                   where1=str(C.where['1']), wherei=str(C.where['i']), discs=C.log, time=time.time() - t0)
    except Exception as e:
        rec = dict(tau=f'{r}+{s}i', error=repr(e), time=time.time() - t0)
    with open('rerun_fibres.jsonl', 'a') as f: f.write(json.dumps(rec, default=str) + '\n')
    print(rec['tau'], rec.get('sup1'), rec.get('supi'), 'unc', rec.get('uncovered'), rec.get('error'), round(rec['time'], 1), flush=True)
