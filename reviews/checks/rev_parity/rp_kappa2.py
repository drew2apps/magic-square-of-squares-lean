# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (sympy exact).
# Second degenerate class kappa0' (normalisation at X = -1): for every genus-1 piece S of the M4a, M6 (and M4b, M4c, M4e)
# classes, is d'(S)/d(S) = prod_{k in S} L_k(-1)/L_k(1) a square in Q(i)(r, s)? If yes, the kappa0' piece is
# K(r,s)-isomorphic to the kappa0 piece, so R6, R4, R5 (statements about K-curves) transfer verbatim.
import sympy as sp, pickle
r, s, X = sp.symbols('r s X'); I = sp.I
d = pickle.load(open('rp_link.pkl', 'rb')); L = d['L']
found = pickle.load(open('rp_census.pkl', 'rb'))
for nm, D in found.items():
    for S, c in D.items():
        if c < 3: continue
        q = sp.factor(sp.cancel(sp.prod([L[k].subs(X, -1)/L[k].subs(X, 1) for k in S])), gaussian=True)
        sq = sp.sqrt(q); ok = not sp.simplify(sq).has(sp.sqrt) if False else None
        # squareness test: factor over Q(i) and check all exponents even up to a unit square (units of Q(i): +-1, +-i; i = ((1+i)^2)/2 ...)
        num, den = sp.fraction(sp.together(q))
        fl_n = sp.factor_list(sp.expand(num), gaussian=True); fl_d = sp.factor_list(sp.expand(den), gaussian=True)
        odd = [f for f, e in fl_n[1] + fl_d[1] if e % 2]
        unit = sp.nsimplify(fl_n[0]/fl_d[0])
        print(nm, S, 'ratio =', q, '| odd-exponent factors:', odd, '| constant:', unit)
