# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/descent4/exact.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r30 (AI-written, unreviewed): decide c on E' exactly when the rank is pinned down over the isogeny class.
For each member (m, n) of each undecided partner class, E': y^2 = prod(x - e_i), e = (-2bm^2n^2, -2bm^4, -2bn^4),
c = (1, core(2b)) in (x - e1, x - e2) coordinates (as in recount.py).
 1. ellrank(effort EFF) on every curve of the isogeny class (ellisomat). lo = max lower bound, hi = min upper bound.
 2. If lo == hi = r: map the points found on any curve back to E' with ellisomat's dual isogenies, keep r independent
    ones (height-matrix determinant), 2-saturate them (ellsaturation, B = 3), add the torsion generators (elltors).
    The Kummer image of E'(Q)/2E'(Q) is the span of their classes.
     - c not in the span: c is not the class of a rational point, so D_c(Q) is empty: the member closes.
     - c in the span: the point P with that class gives an explicit rational point on D_c:
       (x, sqrt((x - e1)/c1), sqrt((x - e2)/c2)), printed.
Rank upper bounds are PARI ellrank's (class groups from bnfinit, not certified: GRH-conditional).
Usage: python3 -I exact.py EFF in.jsonl ...   (recount.py outputs; uses classes marked undecided or ceiling)"""
import sys, json
from fractions import Fraction as Fr
import cypari2; pari = cypari2.Pari(); pari.allocatemem(2*10**9)
EFF = int(sys.argv[1])
def core(v): return int(pari.core(int(v)))
def cls(x, es):
    e1, e2, e3 = es
    if x == e1: return (core((e1-e2)*(e1-e3)), core(e1-e2))
    if x == e2: return (core(x-e1), core((e2-e1)*(e2-e3)))
    q1 = x - e1; q2 = x - e2
    return (core(q1.numerator*q1.denominator), core(q2.numerator*q2.denominator))
def span(gens):
    sp = {(1, 1): []}
    for i, g in enumerate(gens):
        for u, w in list(sp.items()):
            k = (core(u[0]*g[0]), core(u[1]*g[1]))
            if k not in sp: sp[k] = w + [i]
    return sp
def fr(g): return Fr(str(g))
def member(m, n):
    b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]; c = (1, core(2*b))
    s1 = sum(es); s2 = es[0]*es[1] + es[0]*es[2] + es[1]*es[2]; s3 = es[0]*es[1]*es[2]
    E = pari.ellinit([0, -s1, 0, s2, -s3])
    L = pari.ellisomat(E)[0]; E0 = pari.ellinit(L[0][0]); v0 = pari.ellisisom(E0, E)
    lo = 0; hi = 99; pts = []; per = []
    for cur in L:
        Ek = pari.ellinit(cur[0]); rr = pari.ellrank(Ek, EFF)
        lo = max(lo, int(rr[0])); hi = min(hi, int(rr[1])); per.append((int(rr[0]), int(rr[1])))
        g = cur[2]
        for P in rr[3]:
            h = pari.subst(g[2], 'x', P[0])
            if h == 0: continue
            X = pari.subst(g[0], 'x', P[0]) / h**2
            Y = pari.subst(pari.subst(g[1], 'x', P[0]), 'y', P[1]) / h**3
            Q = pari.ellchangepoint([X, Y], v0)
            if not pari.ellisoncurve(E, Q): continue
            pts.append(Q)
    out = {'m': m, 'n': n, 'isog_bounds': per, 'lo': lo, 'hi': hi}
    if lo != hi: out['decided'] = False; return out
    r = lo; ind = []
    for P in pts:
        if pari.ellorder(E, P) != 0: continue
        T = ind + [P]
        if pari.matdet(pari.ellheightmatrix(E, T)) > 1e-20: ind = T
        if len(ind) == r: break
    if len(ind) < r: out['decided'] = False; out['why'] = 'only %d independent points found for rank %d' % (len(ind), r); return out
    if r: ind = list(pari.ellsaturation(E, ind, 3))
    tors = pari.elltors(E)
    gens = [cls(fr(T[0]), es) for T in tors[2]] + [cls(fr(P[0]), es) for P in ind]
    sp = span(gens)
    out['rank'] = r; out['decided'] = True; out['c_is_point_class'] = c in sp
    if c in sp:
        allg = list(tors[2]) + ind; S = [0]
        for i in sp[c]: S = pari.elladd(E, S, allg[i])
        x = fr(S[0]) if S != [0] else None
        out['point_on_E'] = [str(S[0]), str(S[1])] if x is not None else 'O'
        if x is not None and x not in es[:2]:
            q1 = (x - es[0]) / c[0]; q2 = (x - es[1]) / c[1]
            ok = all(pari.issquare(pari(str(q))) for q in (q1, q2, (x - es[2]) / (c[0]*c[1])))
            out['point_on_D_c'] = {'x': str(x), 'x-e1 over c1 is square': bool(pari.issquare(pari(str(q1)))),
                                   'x-e2 over c2 is square': bool(pari.issquare(pari(str(q2)))), 'all three squares': ok}
    return out
seen = set()
for fn in sys.argv[2:]:
    for l in list(open(fn))[1:]:
        cl = json.loads(l)
        if cl['class'] == 'closed': continue
        key = (cl['odd']['m'], cl['odd']['n'])
        if key in seen: continue
        seen.add(key)
        A = member(cl['odd']['m'], cl['odd']['n']); B = member(cl['op']['m'], cl['op']['n'])
        closes = [x['m'] for x in (A, B) if x.get('decided') and not x['c_is_point_class']]
        print(json.dumps({'class_was': cl['class'], 'odd': A, 'op': B,
                          'closed_now': bool(closes)}), flush=True)
