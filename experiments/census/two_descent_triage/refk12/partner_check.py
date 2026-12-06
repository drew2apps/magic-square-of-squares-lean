# Written by an AI model (refk12), not read by a person.
"""Scope check of K12's claim B.  K7/K12 looked at 16 curves per row: the 12 of the pair (global.py) and 4 of the
partner pair ('w*f0*f8', 'f0*g4*f8', 'w*f0*g4', 'w*f8*g4').  The partner's forms are the pair's forms
(G1.partner_forms, in Lean), so a rank-0 curve among the partner's OTHER 8 curves could also close the row.
For each of the 136 rows, for each of those 8 curves: PARI ellrank [r1, r2, s] on every curve of its isogeny class
(ellisomat); a class is "2-descent reachable" if some curve has r1 = 0 and C - T = r2 + s = 0 (then a full 2-descent
alone proves rank 0).  For a reachable class, global.py's own torsion/classify_t step is run to see whether the
curve would close the row (no non-degenerate t).  PARI is untrusted here: this is a screen, not a proof.
usage: python3 -I partner_check.py OUT.jsonl"""
import json, sys, math, time, importlib.util, signal
import os  # i21
spec = importlib.util.spec_from_file_location('glob', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'scripts', 'census', 'g1_full', 'global.py'))  # i21: the repository's (byte-identical to REFK12's worktree copy)
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
pari = G.pari
class TO(Exception): pass
def _al(s, f): raise TO()
signal.signal(signal.SIGALRM, _al)

K7FOUR = ('w*f0*f8', 'f0*g4*f8', 'w*f0*g4', 'w*f8*g4')

def model(poly):
    if len(poly) == 5:
        c = [poly[4], poly[3], poly[2], poly[1]]
    else:
        c = poly
    c0, c1, c2, c3 = c
    return [0, c2, 0, c1 * c3, c0 * c3 * c3]

def partner(m, n):
    M, N = m + n, m - n; g = math.gcd(M, N); return M // g, N // g

def two_rank(E):
    # number of rational roots of the 2-division cubic -> dim E(Q)[2]
    b2, b4, b6 = int(E[5]), int(E[6]), int(E[7])
    P = pari(f'4*x^3 + {b2}*x^2 + {2*b4}*x + {b6}')
    r = sum(1 for f in pari.factor(P)[0] if pari.poldegree(f) == 1)
    return {0: 0, 1: 1, 3: 2}[r]

def main():
    out = sys.argv[1]
    rows = [tuple(json.loads(l)['pair']) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'triage2.jsonl'))]  # i21
    done = set()
    try:
        for l in open(out): done.add(tuple(json.loads(l)['pair']))
    except FileNotFoundError: pass
    f = open(out, 'a')
    for (m, n) in rows:
        if (m, n) in done: continue
        P = partner(m, n); t0 = time.time()
        rec = dict(pair=[m, n], partner=list(P), curves={})
        for nm, poly in G.curves(*P).items():
            if nm in K7FOUR: continue
            try:
                signal.alarm(900)
                E = pari.ellinit(model(poly))
                rk = pari.ellrank(E)
                r1, r2, s = int(rk[0]), int(rk[1]), int(rk[2])
                d = dict(rank=[r1, r2, s], T=two_rank(E))
                if r1 == 0 and r2 + s > 0:
                    cls = []
                    for it in pari.ellisomat(pari.ellminimalmodel(E), 0, 1)[0]:
                        e2 = pari.ellinit(it); k2 = pari.ellrank(e2)
                        cls.append([int(k2[0]), int(k2[1]), int(k2[2]), two_rank(e2)])
                    d['class'] = cls
                    d['reachable'] = any(c[0] == 0 and c[1] + c[2] == 0 for c in cls)
                else:
                    d['reachable'] = (r1 == 0 and r2 + s == 0)
                if d['reachable']:
                    lo, hi, ws, Tn = G.torsion_w(poly)
                    v = set()
                    for w in ws:
                        if w is None: v.add('degenerate'); continue
                        if w < 0 or not G.issq(w): continue
                        t = G.sqrt_fr(w)
                        for tt in {t, -t}: v.add(G.classify_t(*P, tt))
                    d['closes'] = 'SOLUTION' not in v
                signal.alarm(0)
            except BaseException as ex:
                signal.alarm(0)
                d = dict(err=repr(ex)[:80])
            rec['curves'][nm] = d
        rec['t'] = round(time.time() - t0, 1)
        f.write(json.dumps(rec) + '\n'); f.flush()
        hits = [nm for nm, d in rec['curves'].items() if d.get('reachable')]
        print((m, n), P, rec['t'], 'REACHABLE' if hits else '', hits, flush=True)

main()
