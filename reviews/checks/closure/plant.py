# Written with Claude (an AI model). Over-rejection test: rational points with t1*t2 != 0 on sub-systems of the five
# forms must have their class tuple in the Selmer set computed (with the same code) for that sub-system.
import sys, json, math, itertools
sys.path.insert(0, '.')
from sel import *
names = ['C1','C2','C3','C4','W']
def subsys_points(fl, B):
    pts = []
    for t1 in range(1, B+1):
        for t2 in range(-B, B+1):
            if t2 == 0 or math.gcd(t1, abs(t2)) != 1: continue
            c = point_classes(fl, t1, t2)
            if c is not None: pts.append(((t1, t2), c))
    return pts
taus = json.loads(sys.argv[1]); B = int(sys.argv[2]); G = int(sys.argv[3])
subs = [('C1','C2'), ('C3','C4'), ('C1','W'), ('C3','W'), ('C1','C3'), ('C2','C4'), ('C1','C2','W'), ('C3','C4','W'), ('C1','C3','W')]
tot = 0; miss = 0; nondeg_cls = 0
for r, s in taus:
    s1, s2 = r*r - s*s, 2*r*s
    F = forms_tau(s1, s2)
    for sub in subs:
        fl = [F[k] for k in sub]
        pts = subsys_points(fl, B)
        if not pts: continue
        ps = prime_list(s1, s2, fl, G)
        sel, n0, used, dropped = selmer(fl, ps)
        degc = {point_classes(fl, 1, 0), point_classes(fl, 0, 1)} - {None}
        for pt, c in pts:
            tot += 1
            if c not in sel: miss += 1; print("MISSING", (r, s), sub, pt, c)
            if c not in degc: nondeg_cls += 1
        print(f"tau=({r},{s}) {'+'.join(sub)}: {len(pts)} points t1 t2 != 0 (|t|<={B}), |Sel|={len(sel)}, "
              f"classes {sorted(set(c for _, c in pts))[:4]}{'...' if len(set(c for _,c in pts))>4 else ''}, dropped {dropped}", flush=True)
print(f"TOTAL planted points {tot}, with non-degenerate class {nondeg_cls}, missing from Sel {miss}")
