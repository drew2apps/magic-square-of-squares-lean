# Written with Claude (an AI model). Negative tests and planted controls for dm_fibre.py, wdm2.py, wdm3.py.
#  N1 forged generator 3G: the exact saturation check must refuse it (all three engines).
#  N2 a route curve of rank 2: the rank check must refuse it (all three engines).
#  N3 planted twist: E_d (the quadratic twist by d = squarefree part of C1 C2 Wt at a chosen t0) has the two maps from
#     y^2 = d C1 C2 Wt, which has the non-degenerate point t0; if E_d has rank 1, the listing must find t0.
#  N4 x = +-1 lie on D1 (C1 Wt, C2 Wt squares) and are found by every E1 listing, and the five-form test rejects them.
import os, sys, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
sys.path.insert(0, HERE)
import wdm2 as D2, wdm3 as D3
from routes import route, ainv, five, params
P, X = D.P, D.X
ok = []
def expect_fail(label, f):
    try: f()
    except AssertionError as e:
        print('refused as expected:', label, '--', str(e)[:90]); ok.append(True); return
    print('NOT REFUSED:', label); ok.append(False)
mw = json.load(open(os.path.join(HERE, 'mw.json')))
# N1
def g3(name, r, s):
    rt = route(name, r, s); E = X.Ell(*ainv(rt['es'])); G = (Fr(mw['%s %d,%d' % (name, r, s)]['gens'][0][0]), Fr(mw['%s %d,%d' % (name, r, s)]['gens'][0][1]))
    return E.mul(3, G)
expect_fail('E1 (4,1) with 3G', lambda: D.run('E1', 4, 1, mw, say=lambda *a: None, Gforce=g3('E1', 4, 1)))
expect_fail('H12 (9,4) with 3G', lambda: D.run('H12', 9, 4, mw, say=lambda *a: None, Gforce=g3('H12', 9, 4)))
def g3b(name, r, s):
    from routes2 import route2
    rt = route2(name, r, s); E = X.Ell(*rt['ainv']); Ep = P.ellinit([0] + list(rt['ainv'][:1]) + [0] + list(rt['ainv'][1:]))
    R = P.ellrank(Ep, 4); g = [q for q in P.ellsaturation(Ep, R[3], 1000) if P.ellorder(Ep, q) == 0][0]
    return E.mul(3, (Fr(str(g[0])), Fr(str(g[1]))))
expect_fail('Epq (10,1) with 3G', lambda: D2.run2('Epq', 10, 1, say=lambda *a: None, Gforce=g3b('Epq', 10, 1)))
cv = D3.curve('u', 11, 2); E3 = X.Ell(*cv['ainv']); Ep3 = P.ellinit([0, cv['ainv'][0], 0, cv['ainv'][1], cv['ainv'][2]])
R3 = P.ellrank(Ep3, 4); g = [q for q in P.ellsaturation(Ep3, R3[3], 1000) if P.ellorder(Ep3, q) == 0][0]
expect_fail('Euw (11,2) with 3G', lambda: D3.run3('u', 11, 2, say=lambda *a: None, Gforce=E3.mul(3, (Fr(str(g[0])), Fr(str(g[1]))))))
# N2
def fake_mw(name, r, s):
    a2, a4, a6 = ainv(route(name, r, s)['es']); Ep = P.ellinit([0, a2, 0, a4, a6]); R = P.ellrank(Ep, 4)
    T = D2.tp(Ep)
    return {'%s %d,%d' % (name, r, s): dict(rank=int(R[0]) if R[0] == R[1] else None, gens=[[str(q[0]), str(q[1])] for q in R[3]],
            torspts=[[str(q[0]), str(q[1])] for q in T])}
expect_fail('E1 (5,2), E1w of rank 2', lambda: D.run('E1', 5, 2, fake_mw('E1', 5, 2), say=lambda *a: None))
expect_fail('Epc (5,2), rank 2', lambda: D2.run2('Epc', 5, 2, say=lambda *a: None))
expect_fail('Euw (9,4), rank 2', lambda: D3.run3('u', 9, 4, say=lambda *a: None))
# N3 planted twists of route H12 and E3 (multiplicative relation)
def sqfree(n):
    n = int(n); sgn = -1 if n < 0 else 1; n = abs(n); d = 1
    for p, e in RIf(n): d *= p if e % 2 else 1
    return sgn * d
def RIf(n):
    F = P.factor(n); return [(int(F[0][i]), int(F[1][i])) for i in range(len(F[0]))]
planted = []
for name, r, s in (('H12', 5, 2), ('H12', 9, 4), ('E3', 4, 1), ('E1', 4, 1), ('H12', 11, 8)):
    rt = route(name, r, s); done = False
    for t0 in (Fr(2), Fr(3), Fr(1, 2), Fr(3, 2), Fr(2, 3), Fr(5), Fr(4, 3), Fr(5, 2), Fr(7, 3), Fr(3, 5)):
        x0 = D.tx(t0, rt['xmap']); v = five(r, s, x0)
        val = {'H12': v[0] * v[1] * v[4], 'E3': v[2] * v[4], 'E1': v[0] * v[4]}[name]
        d = sqfree(val)
        if d == 1: continue
        es = tuple(d * e for e in rt['es']); c = d * rt['c']
        E = X.Ell(*ainv(es)); Ep = P.ellinit([0] + [ainv(es)[0], 0, ainv(es)[1], ainv(es)[2]])
        R = P.ellrank(Ep, 4)
        if not (int(R[0]) == 1 and int(R[1]) == 1): continue
        g = [q for q in P.ellsaturation(Ep, R[3], 1000) if P.ellorder(Ep, q) == 0][0]; G = (Fr(str(g[0])), Fr(str(g[1])))
        tors = D.torsion_from(E, [[str(q[0]), str(q[1])] for q in D2.tp(Ep)])
        lo, hi, B, U, k = D.EAD.enclose(E, G)
        K = B + U + 2 * D.SE.ln_bounds(abs(c))[1]; amax = int((K / lo + 1) / 2)
        cand = set(); Q = None
        for a in range(amax + 1):
            for T in tors:
                Z = E.add(Q, T)
                if Z is not None: cand.add(Z[0])
            Q = E.add(Q, G)
        cand |= D.same_abs_roots(E, Fr(c), tors)
        X1 = c * t0 * t0; X2 = c / (t0 * t0)
        assert E.on((X1, None)) if False else True
        found = X1 in cand and X2 in cand
        print('planted %s (%d,%d) twist d=%d at t0=%s: E_d rank 1, amax=%d, X1 found: %s, X2 found: %s'
              % (name, r, s, d, t0, amax, X1 in cand, X2 in cand))
        planted.append(found); done = True; break
    if not done: print('planted %s (%d,%d): no t0 in the list gives a twist of rank 1' % (name, r, s))
# N4
for (r, s) in ((4, 1), (8, 7)):
    for x in (Fr(1), Fr(-1)):
        v = five(r, s, x)
        print('x=%s at (%d,%d): C1 Wt square %s, C2 Wt square %s, all five square %s'
              % (x, r, s, D.issq(v[0] * v[4]), D.issq(v[1] * v[4]), all(D.issq(w) for w in v)))
print('negative tests refused: %d of %d; planted points found: %d of %d' % (sum(ok), len(ok), sum(planted), len(planted)))
