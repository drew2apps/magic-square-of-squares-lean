# Written with Claude (an AI model). Same descent as sel.py, but the candidates are built coordinate by coordinate and
# pruned by the projections of every local image (needed when the candidate set has 2^30 or more tuples).
import sys, json, math, time
sys.path.insert(0, '.')
from sel import forms_tau, local_image, cls_pm, rad_divisors, det, point_classes, prime_list, sqfree
def selmer_pruned(fl, primes, maxdepth=60):
    order = list(range(len(fl)))
    imgs = []; used = []; dropped = []
    for p in primes:
        img, und = local_image(fl, p, maxdepth)
        if und: dropped.append(p); continue
        used.append(p); imgs.append((p, img))
    k = len(fl)
    pref = [[{t[:j] for t in img} for j in range(k+1)] for p, img in imgs]
    divs = [rad_divisors(2*det(f)) for f in fl]
    loc = [[{d: cls_pm(d, p) for d in L} for L in divs] for p, _ in imgs]
    part = [((), [()]*len(imgs))]      # (global prefix, local prefixes per prime)
    ncand = 1
    for j in range(k):
        ncand *= len(divs[j]); new = []
        for g, lp in part:
            for d in divs[j]:
                nl = []; ok = True
                for i in range(len(imgs)):
                    x = lp[i] + (loc[i][j][d],)
                    if x not in pref[i][j+1]: ok = False; break
                    nl.append(x)
                if ok: new.append((g + (d,), nl))
        part = new
    return [g for g, _ in part], ncand, used, dropped
def run(r, s, G):
    s1, s2 = r*r - s*s, 2*r*s
    F = forms_tau(s1, s2); fl = [F[k] for k in ['C1','C2','C3','C4','W']]
    t = time.time()
    sel, n0, used, dropped = selmer_pruned(fl, prime_list(s1, s2, fl, G))
    deg = [point_classes(fl, 1, 0), point_classes(fl, 0, 1)]
    M = abs(s1*s1 - s2*s2)
    return dict(tau=[r, s], ncand=n0, nsel=len(sel), sel=sel, deg=deg, sel_eq_deg=sorted(sel) == sorted(deg),
                lawA=all(sqfree(t[0]*t[1]*M) == 1 for t in sel), lawB=all(sqfree(t[2]*t[3]) == 1 for t in sel),
                dropped=dropped, secs=round(time.time() - t, 1))
if __name__ == '__main__':
    G = int(sys.argv[1]); out = sys.argv[2]; taus = json.loads(sys.argv[3]); res = []
    for r, s in taus:
        d = run(r, s, G); res.append(d)
        print(json.dumps({k: d[k] for k in ['tau','ncand','nsel','sel_eq_deg','lawA','lawB','dropped','secs']}), flush=True)
        if not d['sel_eq_deg']: print('  EXTRA', [t for t in d['sel'] if t not in d['deg']], flush=True)
        json.dump(res, open(out, 'w'))
