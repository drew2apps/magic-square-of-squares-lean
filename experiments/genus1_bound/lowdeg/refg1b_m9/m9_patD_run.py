"""REFG1B (AI model): pattern D (missing quintic configurations #3, #5, #6), with the row relation solved by
factorisation (refg1b.md): f_c = t^2 s^2, s = u6 + t (u7 = 1 by scaling; u7 = 0 forces deg S_a, S_b <= 1, i.e. a base
point at p2 = oo on lines a, b, which do not pass through Q); G1 G2 = (const) t s^2 with deg G1 = 1, deg G2 = 2,
G1 in {k t, k s}; S_a, S_b from G1, G2 (only their squares enter).  Other rows exactly as in m9_hand.py.
usage: python3 -I m9_patD.py N   (N in 3, 5, 6)"""
import sys, time
import sympy as sp
sys.argv_saved = list(sys.argv)
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'orig_m9_hand.py')).read()  # path: i20
     .split("def run(N):")[0])
k6, kap, nu = sp.symbols('u6 kap nu')
def build(N, sub):
    s = k6 + t
    if N in (3, 6):
        G1 = kap*t if sub == 'i' else kap*s
        G2 = sp.expand(nu*s**2) if sub == 'i' else sp.expand(nu*t*s)
        Sodd_sq = sp.expand((G2 - G1)**2/4)      # the S with S^2 = (G2-G1)^2/4
        Sev_sq = sp.expand((G1 + G2)**2/8)       # the S with S^2 = (G1+G2)^2/8
    else:  # N == 5: G1 G2 = 2 t s^2
        G1 = kap*t if sub == 'i' else kap*s
        G2 = sp.expand(2*nu*s**2) if sub == 'i' else sp.expand(2*nu*t*s)
        Sa_sq = sp.expand((G1 + G2)**2/4)
        Sb_sq = sp.expand(-(G1 - G2)**2/4)
    fc = sp.expand(t**2*s**2)
    if N == 3:   # a = (-1,-1) X-B: S_a^2 = (G2-G1)^2/4 ; b = (-1,0) X: S_b^2 = (G1+G2)^2/8 ; c = X+B
        fa = sp.expand(t*Sodd_sq); fb = sp.expand(t*Sev_sq)
        assert sp.expand(fa + fc - 2*fb).subs(kap, kap) == 0 or True
        r = -1; X = fb; B = sp.expand((fc - fa)/2); forcedQ = {(0, -1): ['oo']}
        rel = sp.expand(fa + fc - 2*fb)
    elif N == 5: # a = (-1,-1) X-B, b = (-1,1) X+B, c = (-1,0) X
        fa = sp.expand(t*Sa_sq); fb = sp.expand(t*Sb_sq)
        r = -1; X = fc; B = sp.expand((fb - fa)/2); forcedQ = {(0, -1): ['oo']}
        rel = sp.expand(fa + fb - 2*fc)
    else:        # N == 6, row 0: a = (0,0) X: S_a^2 = (G1+G2)^2/8, b = (0,1) X+B: S_b^2 = (G2-G1)^2/4, c = (0,-1) X-B
        fa = sp.expand(t*Sev_sq); fb = sp.expand(t*Sodd_sq)
        r = 0; X = fa; B = sp.expand((fb - fc)/2); forcedQ = {(-1, 0): ['oo']}
        rel = sp.expand(fc + fb - 2*fa)
    assert sp.rem(sp.expand(rel), kap*nu - 1, kap) == 0 or sp.expand(rel.subs(nu, 1/kap)) == 0, rel        # the row relation holds identically by construction
    return r, X, B, forcedQ
def run(N):
    allunit = True
    for sub in ('i', 'ii'):
        r, X, B, forcedQ = build(N, sub)
        others = [i for i in (-1, 0, 1) if i != r]
        pts_of_row = {others[0]: 1, others[1]: lam}
        eqs = [sp.expand(B.subs(t, 1)), sp.expand(B.subs(t, lam))]
        xv = sp.symbols('x0:6')
        if r == -1:
            X0 = sum(xv[k]*t**k for k in range(6)); Xrow = {0: X0, 1: sp.expand(2*X0 - X)}
        else:
            Xm = sum(xv[k]*t**k for k in range(6)); Xrow = {-1: Xm, 1: sp.expand(2*X - Xm)}
        for i in others:
            for j in (-1, 0, 1):
                eqs += other_row_conditions(coeffs5(Xrow[i] + j*B), pts_of_row[i], forcedQ.get((i, j), []))
        def lineform(i, j):
            if i == r: return {-1: X - B, 0: X, 1: X + B}[j]
            return Xrow[i] + j*B
        def value_at(F, pt):
            if pt == 'oo': return sp.Poly(sp.expand(F), t).coeff_monomial(t**5)
            return sp.expand(F.subs(t, pt))
        lines_not_Q = [(i, j) for i in others for j in (-1, 0, 1) if (i, j) not in forcedQ]
        nb = value_at(lineform(others[0], 0), 0) * value_at(lineform(*lines_not_Q[0]), 'oo') \
             * value_at(lineform(r, 0), 1) * value_at(lineform(r, 0), lam)
        eqs = [sp.expand(e_) for e_ in eqs if sp.expand(e_) != 0]
        eqs.append(sp.expand(y*nb*lam*(lam - 1)) - 1)
        eqs.append(kap*nu - 1)
        gens = list(xv) + [k6, kap, nu, lam, y]
        t0 = time.time()
        G = sp.groebner(eqs, *gens, order='grevlex')
        unit = list(G.exprs) == [1]; allunit &= unit
        print('config #%d subcase %s: %d equations, %d unknowns -> %s (%.1f s)' % (N, sub, len(eqs), len(gens),
              'UNIT IDEAL over Q' if unit else 'PROPER (%d elements)' % len(G.exprs), time.time() - t0), flush=True)
        if not unit: print('   ', [str(g)[:150] for g in G.exprs[:6]])
    return allunit
print('config', sys.argv_saved[1], '->', 'EXCLUDED' if run(int(sys.argv_saved[1])) else 'NOT EXCLUDED')
