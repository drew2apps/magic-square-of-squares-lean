# Written by an AI model (refk12), not read by a person.
"""Independent recheck of K12's triage (k12/triage2.jsonl): for curves of the 109 closing classes, an exact lower
bound for dim Sel^2(E) from my own 2-isogeny code (isog_sel.py, no PARI in the bound; PARI's elltors only proposes
torsion points, each checked on the curve exactly), compared with dim E(Q)[2]; and PARI's ellrank C = T + r2 + s
(recomputed here, a different program from K12's sel2.py).
usage: python3 -I triage_check.py OUT.tsv [all|sample]"""
import json, sys, random, time, signal
import os  # i21
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
sys.set_int_max_str_digits(0)
import isog_sel, full2
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)

class TO(Exception): pass
def _al(s, f): raise TO()
signal.signal(signal.SIGALRM, _al)

def load():
    rows = [json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'triage2.jsonl'))]  # i21
    fix = {tuple(json.loads(l)['ab']): json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'triage_fix.jsonl'))}  # i21
    curves = {}
    for r in rows:
        r['classes'] = [c for c in r['classes'] if all(x['pari'][0] == 0 for x in c['curves'])]
        for c in r['classes']:
            for x in c['curves']:
                if x['sel'] is None and tuple(x['ab']) in fix:
                    x['sel'] = fix[tuple(x['ab'])]['sel']; x['t2'] = fix[tuple(x['ab'])]['t2']
                curves[tuple(x['ai'])] = x
    return rows, curves

def tors_points(a, b):
    E = pari.ellinit([0, a, 0, b, 0])
    T = pari.elltors(E)
    orders = [int(x) for x in T[1]]; gens = list(T[2])
    pts = [pari('[0]')]
    for g, d in zip(gens, orders):
        pts = [pari.elladd(E, P, pari.ellmul(E, g, k)) for P in pts for k in range(d)]
    out = []
    for P in pts:
        if len(P) == 1: continue
        out.append((Fr(str(P[0])), Fr(str(P[1]))))
    return out, int(T[0])

def main():
    out = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'sample'
    rows, curves = load()
    keys = sorted(curves)
    lb = [k for k in keys if curves[k].get('err')]
    rng = random.Random(20261201)
    if mode == 'sample':
        sample = rng.sample([k for k in keys if k not in lb], 45) + lb
    else:
        sample = lb + [k for k in keys if k not in lb]
    done = set()
    try:
        for l in open(out):
            if not l.startswith('#'): done.add(l.split('\t')[0])
    except FileNotFoundError:
        open(out, 'w').write('# Written by an AI model (refk12), not read by a person.\n# ai\ta\tb\tt2\tL(isog, exact lower bound; full2 for t2=2)\tdphi\teps\tdalpha\t#tors\tPARI C=T+r2+s\tPARI [r1,r2,s]\tk12 sel\tk12 err\tsecs\n')
    f = open(out, 'a')
    for k in sample:
        if str(list(k)) in done: continue
        x = curves[k]; a, b = x['ab']
        t0 = time.time()
        try:
            signal.alarm(600)
            pts, nt = tors_points(a, b)
            L, t2, dphi, eps, dal = isog_sel.lower_bound(a, b, pts, seed=1, tries=3000)
            if t2 == 2:
                F, fex = full2.sel2_full(a, b, seed=1, tries=4000)
                L = max(L, F); dal = f'{dal};full2={F}{"(exact)" if fex else "(lb)"}'
            signal.alarm(0)
        except BaseException as ex:
            signal.alarm(0)
            L = t2 = dphi = eps = dal = nt = repr(ex)[:40]
        try:
            signal.alarm(600)
            rk = pari.ellrank(pari.ellinit([0, a, 0, b, 0]))
            signal.alarm(0)
            T = 2 if (a * a - 4 * b) > 0 and int(pari.issquare(a * a - 4 * b)) else 1
            C = T + int(rk[1]) + int(rk[2]); R = [int(rk[0]), int(rk[1]), int(rk[2])]
        except BaseException as ex:
            signal.alarm(0)
            C = R = repr(ex)[:40]
        f.write(f"{list(k)}\t{a}\t{b}\t{t2}\t{L}\t{dphi}\t{eps}\t{dal}\t{nt}\t{C}\t{R}\t{x['sel']}\t{x.get('err') or ''}\t{round(time.time()-t0,1)}\n")
        f.flush()

main()
