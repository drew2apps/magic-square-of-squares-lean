# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (sympy exact over Q(i)(r, s)).
# Exact Q(i)(r,s)-isomorphism of ALL genus-1 pieces found by rp_census.py with the closed forms (equal j; A'B/(AB') square).
import sympy as sp, pickle
r, s, X = sp.symbols('r s X'); I = sp.I
d = pickle.load(open('rp_link.pkl', 'rb')); L = dict(d['L']); res = d['res']
found = pickle.load(open('rp_census.pkl', 'rb'))
def IJ(q):
    c0, c1, c2, c3, c4 = [sp.expand(q).coeff(X, 4-i) for i in range(5)]
    return (sp.expand(12*c0*c4 - 3*c1*c3 + c2**2), sp.expand(72*c0*c2*c4 + 9*c1*c2*c3 - 27*c0*c3**2 - 27*c4*c1**2 - 2*c2**3))
for nm, D in found.items():
    At, Bt = res[nm][0], res[nm][1]
    for S, c in D.items():
        if c < 3: continue
        q = sp.expand(sp.prod([L[k] for k in S])); dd = sp.expand(sp.prod([L[k].subs(X, 1) for k in S]))
        Iq, Jq = IJ(q); Ap = sp.expand(-27*Iq*dd**2); Bp = sp.expand(-27*Jq*dd**3)
        jeq = sp.expand(Ap**3*Bt**2 - At**3*Bp**2) == 0
        ratio = sp.factor(sp.cancel(Ap*Bt/(At*Bp)), gaussian=True)
        print(nm, S, 'j equal:', jeq, 'ratio:', ratio, flush=True)
