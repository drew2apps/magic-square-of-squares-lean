# Written with Claude (an AI model). Tier D. For every fibre with a non-zero A- or B-kernel (lawcrit, no law at 5),
# list the residual classes and decide, on E12 (A) resp. E34 (B):
#   (i)  d in X(E(Q)) (mod +-squares): d is the class of a rational point of the genus-one quotient
#        (subcase 'tors' if already a torsion class);
#   (ii) d is in the phi-Selmer group (covering everywhere locally soluble) but not in X(E(Q)) -> Sha(E')[phi] != 0;
#        PROVED when the found points have rank = ellrank's upper bound r2 (2-saturated);
#   (?)  undecided (r2 > number of points found and d not in the image of what was found).
# Also: a point search on the covering (hyperellratpoints) for case (i) witnesses, and analytic rank as support.
# Usage: classify.py crit.json R0 R1 out.json
import sys, json, time
from functools import reduce
sys.path.insert(0, '.')
sys.dont_write_bytecode = True
from ctplib import *

def prod(c): return reduce(lambda u, v: u*v, c, 1)

def residuals(basis):
    gens = [frozenset(b) for b in basis]
    return sorted(span(gens) - {frozenset()}, key=lambda c: prod(c))

def analyse(r, s, which, basis, H=300, effort=1):
    P = params(r, s); E = curve(P, which)
    t0 = time.time()
    R = pari.ellrank(E, effort)
    r1, r2, sh, L = int(R[0]), int(R[1]), int(R[2]), list(R[3])
    if len(L):
        L = list(pari.ellsaturation(E, L, 3))
    T = pari.elltors(E)
    tg = [kummer(E, which, P, g) for g in T[2]]
    Itors = span(tg)
    I = span(tg + [kummer(E, which, P, g) for g in L])
    full = (len(L) == r2)
    out = []
    for c in residuals(basis):
        d = prod(c)
        rec = dict(d=d, primes=sorted(c))
        if c in Itors: rec['case'] = 'i-tors'
        elif c in I: rec['case'] = 'i'
        else:
            ok, bad = els(P, which, d)
            rec['els'] = ok
            if not ok: rec['els_fail'] = {str(k): v for k, v in bad.items()}
            # search for points on the covering
            f = poly(P, which, d)
            pol = pari('Pol(' + str(list(reversed(f))) + ',z)')
            pts = pari.hyperellratpoints(pol, H)
            if len(pts):
                rec['case'] = 'i'; rec['cover_pt'] = str(pts[0])
            elif full: rec['case'] = 'ii'
            else: rec['case'] = '?'
        out.append(rec)
    return dict(r1=r1, r2=r2, s=sh, npts=len(L), tors=[int(x) for x in T[1]], full=full,
                image=[sorted(x) for x in I], res=out, t=round(time.time() - t0, 2))

if __name__ == '__main__':
    crit = json.load(open(sys.argv[1])); R0, R1 = int(sys.argv[2]), int(sys.argv[3])
    res = {}
    cnt = {}
    for key, C in crit.items():
        r, s = map(int, key.split(','))
        if not (R0 <= r <= R1): continue
        if not (C['kA'] or C['kB']): continue
        ent = {}
        if C['kA']: ent['A'] = analyse(r, s, 'A', C['bA'])
        if C['kB']: ent['B'] = analyse(r, s, 'B', C['bB'])
        res[key] = ent
        for w, v in ent.items():
            for rec in v['res']:
                cnt[(w, rec['case'])] = cnt.get((w, rec['case']), 0) + 1
            print(key, w, 'rank', v['r1'], v['r2'], 's', v['s'], 'pts', v['npts'], 'tors', v['tors'],
                  [(x['d'], x['case'], x.get('els')) for x in v['res']], flush=True)
    print('COUNTS', sorted(cnt.items()))
    json.dump(res, open(sys.argv[4], 'w'))
