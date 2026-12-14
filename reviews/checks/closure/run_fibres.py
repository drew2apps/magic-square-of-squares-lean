# Written with Claude (an AI model). Runs sel.py's Selmer computation on a list of tau and records results.
import sys, json, math, time
sys.path.insert(0, '.')
from sel import *
def run(r, s, G):
    s1, s2 = r*r - s*s, 2*r*s
    F = forms_tau(s1, s2); fl = [F[k] for k in ['C1','C2','C3','C4','W']]
    ps = prime_list(s1, s2, fl, G)
    t = time.time()
    sel, n0, used, dropped = selmer(fl, ps)
    deg = [point_classes(fl, 1, 0), point_classes(fl, 0, 1)]
    M = abs(s1*s1 - s2*s2)
    return dict(tau=[r,s], s=[s1,s2], ncand=n0, nsel=len(sel), sel=sel, deg=deg,
                sel_eq_deg=sorted(sel)==sorted(deg), deg_survive=all(d in sel for d in deg),
                lawA=all(sqfree(t[0]*t[1]*M)==1 for t in sel), lawB=all(sqfree(t[2]*t[3])==1 for t in sel),
                nprimes=len(used), dropped=dropped, secs=round(time.time()-t,1))
if __name__ == '__main__':
    G = int(sys.argv[1]); out = sys.argv[2]; taus = json.loads(sys.argv[3])
    res = []
    for r, s in taus:
        d = run(r, s, G); res.append(d)
        print(json.dumps({k: d[k] for k in ['tau','ncand','nsel','sel_eq_deg','deg_survive','lawA','lawB','dropped','secs']}), flush=True)
        json.dump(res, open(out, 'w'))
