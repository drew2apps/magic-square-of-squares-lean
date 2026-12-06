"""Written by an AI model, not read by a person.

The pairing test on five-form tuples, one JSON line per ratio.  Run from the repository root:
    python3 -I experiments/local_laws_and_pairings/five_form_pairing/run5.py LIST i N OUT [--recipe-old]
LIST: a file with one ratio "m,n ..." per line (first word); the ratios LIST[i::N] are done; OUT is written in this folder.
Per ratio:
  n4, t4: the four-form residual tuples (z16_five.residual, five=False) with the kill flags of the six OLD pair curves
          (classes and curves of explore4/pipeline.py, verbatim);  with --recipe-old also the flags of the same six
          curves computed by the general recipe of five.py (base points t = 0, +-m/n, +-n/m): a cross-check;
  n5, t5: the five-form residual tuples (z16_five.residual, five=True) with the flags of the four NEW pair curves
          04, 84, L4, U4 (five.Pair / five.Curve) and, for the other sign of y, a second flag ("neg").
Flags: 1 killed (pairs to -1 with a Selmer element), 0 not killed, "outside" (class not in Sel^2).
dims: dimension of Sel^2 (with the 2-torsion) per curve."""
import sys, json, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import five as V
def fl(v): return v if v == 'outside' else int(v)
def run(m, n, recipe_old=False):
    T4 = sorted(V.Z.residual(m, n, five=False)); T5 = sorted(V.Z.residual(m, n, five=True))
    rec = dict(m=m, n=n, tierA=V.tierA_pass(m, n), deg=V.degenerate(m, n), n4=len(T4), n5=len(T5), dims={})
    if T4:
        oc = V.old_curves(m, n)
        rec['dims'].update({cv: len(E.basis) for cv, (E, f) in oc.items()})
        rec['t4'] = [[list(t), {cv: fl(E.killed(f(t))) for cv, (E, f) in oc.items()}] for t in T4]
        if recipe_old:
            rc = V.recipe_curves(m, n, V.OLD)
            rec['t4r'] = [[list(t), {cv: fl(E.killed3(pr.cls_tuple(t))) for cv, (pr, E) in rc.items()}] for t in T4]
    else: rec['t4'] = []
    if T5:
        nc = V.recipe_curves(m, n, V.NEW)
        rec['dims'].update({cv: len(E.basis) for cv, (pr, E) in nc.items()})
        rec['t5'] = [[list(t), {cv: fl(E.killed3(pr.cls_tuple(t))) for cv, (pr, E) in nc.items()},
                      {cv: fl(E.killed3(pr.cls_tuple(t, -1))) for cv, (pr, E) in nc.items()}] for t in T5]
    else: rec['t5'] = []
    return rec
if __name__ == '__main__':
    lst, i, N, outf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    pairs = [tuple(int(x) for x in l.split()[0].split(',')) for l in open(lst) if l.strip() and not l.startswith('#')][i::N]
    with open(HERE/outf, 'w') as fo:
        for m, n in pairs:
            t0 = time.time()
            try: rec = run(m, n, '--recipe-old' in sys.argv)
            except Exception as ex: rec = dict(m=m, n=n, error=repr(ex)[:300])
            rec['time'] = round(time.time() - t0, 1)
            fo.write(json.dumps(rec) + '\n'); fo.flush()
