#!/usr/bin/env python3
# Written by an AI model (k12), not read by a person.
"""K12 triage: for each of the 136 rows (78 rank-0 computation-only closures of docs/CENSUS_TABLE.md on run18_d18,
union K7's 118 Sha-blocked rows), every curve of every closing isogeny class: PARI (untrusted) torsion and
ellrank [r, R, s]; exact dim Sel^2 (sel2.py; global generators from PARI's S-units, so the value is an exact lower
bound and exact if PARI's generators span K(S,2)); a curve is a full-2-descent candidate iff dim Sel^2 = dim E(Q)[2].
Classes are told apart by their minimal models (two curves with the same j-invariant may be twists).
Closing classes: the classes (ellisomat) of the curves among K7's 16 (12 of the pair, 4 of the partner) with PARI
rank bound 0 somewhere in the class (k7/curves12.jsonl 'hi_class' = 0), and for the L-value rows the census curve.
usage: python3 -I triage.py OUT.jsonl"""
import json, sys, time, os, signal
class TO(Exception): pass
def _alarm(sig, frm): raise TO()
signal.signal(signal.SIGALRM, _alarm)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
import selpari, sel2
from selpari import pari
JF = pari('e->e.j')

K7 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k7_inputs')  # i21: K7's two input files, copied

def load():
    rows = {}
    for l in open(K7 + '/triage.tsv'):
        if l.startswith('#'): continue
        c = l.rstrip('\n').split('\t'); rows[(int(c[0]), int(c[1]))] = c
    c78 = [tuple(map(int, l.split()[:2])) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'census78.txt')) if not l.startswith('#')]
    sha = [p for p, c in rows.items() if c[7].startswith('out: Sha')]
    lval = [p for p, c in rows.items() if c[7].startswith('out: L-value')]
    return rows, c78, sha, lval

def model(poly):
    if len(poly) == 5:
        assert poly[0] == 0
        c = [poly[4], poly[3], poly[2], poly[1]]
    else:
        c = poly
    c0, c1, c2, c3 = c
    return [0, c2, 0, c1 * c3, c0 * c3 * c3]

def main():
    out = sys.argv[1]
    rows, c78, sha, lval = load()
    T = sorted(set(c78) | set(sha))
    c12 = {tuple(json.loads(l)['pair']): json.loads(l) for l in open(K7 + '/curves12.jsonl')}
    done = set()
    if os.path.exists(out):
        for l in open(out): done.add(tuple(json.loads(l)['pair']))
    f = open(out, 'a')
    cache = {}
    for P in T:
        if P in done: continue
        t0 = time.time()
        r = c12[P]
        names = []
        for nm, d in r['curves'].items():
            if d['hi_class'] == 0: names.append(nm)
        for nm, d in r['pcurves'].items():
            if d['hi_class'] == 0: names.append('P:' + nm)
        if P in lval:
            for nm in ('w*f0*f8', 'w*K'): names.append(nm)
        classes = []
        seen = set()
        for nm in names:
            d = r['pcurves'][nm[2:]] if nm.startswith('P:') else r['curves'][nm]
            E = pari.ellminimalmodel(pari.ellinit(d['ai']))
            iso = pari.ellisomat(E, 0, 1)[0]
            js = tuple(sorted(tuple(int(pari.ellminimalmodel(pari.ellinit(it))[k]) for k in range(5)) for it in iso))
            if js in seen:
                for c in classes:
                    if c['js'] == js: c['names'].append(nm)
                continue
            seen.add(js)
            if js in cache:
                classes.append(dict(names=[nm], js=js, curves=cache[js])); continue
            cur = []
            for it in iso:
                e = pari.ellminimalmodel(pari.ellinit(it))
                ai = [int(e[k]) for k in range(5)]
                rk = pari.ellrank(e)
                tors = [int(x) for x in pari.elltors(e)[1]]
                a, b = selpari.xform(ai)[0]
                t1 = time.time()
                try:
                    signal.alarm(int(os.environ.get('K12_TO', '180')))
                    sd, t2, ng, pl = selpari.sel_dim(a, b)
                    signal.alarm(0)
                    err = None
                except BaseException as ex:
                    signal.alarm(0)
                    sd, t2, ng, pl, err = None, None, None, None, repr(ex)
                    try:  # fallback: exact lower bound with small independent generators
                        import selsmall
                        G = selsmall.gens_small(a, b)
                        sd, ker, pl = sel2.selmer(a, b, G)
                        t2 = 2 if sel2.is_square_int(a * a - 4 * b) else 1
                        ng = len(G); err = 'lower bound (selsmall) after ' + err
                    except BaseException as ex2:
                        err = err + '; selsmall: ' + repr(ex2)
                cur.append(dict(ai=ai, ab=[a, b], tors=tors, pari=[int(rk[0]), int(rk[1]), int(rk[2])], sel=sd, t2=t2,
                                ngens=ng, places=pl, err=err, t=round(time.time() - t1, 1)))
            cache[js] = cur
            classes.append(dict(names=[nm], js=js, curves=cur))
        for c in classes: del c['js']
        rec = dict(pair=list(P), in78=P in c78, k7=rows[P][7], classes=classes, t=round(time.time() - t0, 1))
        f.write(json.dumps(rec) + '\n'); f.flush()
        print(P, rec['t'], [(c['names'], [(x['sel'], x['t2']) for x in c['curves']]) for c in classes], flush=True)

main()
