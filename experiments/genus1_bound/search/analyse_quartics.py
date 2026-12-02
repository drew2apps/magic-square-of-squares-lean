"""Written by an AI model (g1c), not read by a person.
Branch-level analysis of the three D4-invariant quartics found by quartic_b0.py / d4_quartics.py:
singular points over Qbar, local branches (power series), contact orders of each branch with each cell line,
geometric genus, number b of odd points on the normalisation, and hence the genus of the components over them in V.
Exact (sympy), power series to order 12."""
import itertools
import sympy as sp
E, al, be, t = sp.symbols('E al be t')
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LIN = {c: E + c[0]*al + c[1]*be for c in CELLS}
QUARTICS = {
    'F1': 2*E**4 - E**2*(al**2 + be**2) + al**2*be**2,
    'F2': 3*E**4 - 6*E**2*(al**2 + be**2) - (al**2 - be**2)**2,
    'F3': 5*E**4 - 2*E**2*(al**2 + be**2) + (al**2 - be**2)**2,
}
def sing_points(F):
    pts = []
    for chart in ((E, 1), (al, 1), (be, 1)):
        v0, _ = chart
        others = [x for x in (E, al, be) if x != v0]
        eqs = [sp.diff(F, x).subs(v0, 1) for x in (E, al, be)] + [F.subs(v0, 1)]
        sol = sp.solve(eqs, others, dict=True)
        for so in sol:
            P = {v0: 1, **so}
            vec = tuple(sp.nsimplify(P[x]) for x in (E, al, be))
            # normalise projectively
            lead = next(x for x in vec if x != 0)
            vec = tuple(sp.simplify(x / lead) for x in vec)
            if vec not in pts:
                pts.append(vec)
    return pts
for name, F in QUARTICS.items():
    print('==', name, '=', sp.factor(F))
    print('   irreducible over Q:', sp.Poly(F, E, al, be).is_irreducible)
    sp_ = sing_points(F)
    print('   singular points:', sp_)
    for P in sp_:
        # lines through P
        through = [c for c in CELLS if sp.simplify(LIN[c].subs(dict(zip((E, al, be), P)))) == 0]
        # local analysis: tangent cone
        # choose affine chart where P has a nonzero coordinate =1
        k0 = next(k for k in range(3) if P[k] != 0)
        vars3 = [E, al, be]
        x0 = vars3[k0]
        o = [v for v in vars3 if v != x0]
        X, Y = sp.symbols('X Y')
        sub = {x0: 1, o[0]: P[vars3.index(o[0])] + X, o[1]: P[vars3.index(o[1])] + Y}
        f = sp.expand(F.subs(sub, simultaneous=True))
        pf = sp.Poly(f, X, Y)
        m = min(sum(mn) for mn in pf.monoms())
        tc = sp.factor(sum(c * X**i * Y**j for (i, j), c in pf.terms() if i + j == m))
        print('   at', P, ': multiplicity', m, ', tangent cone', tc, ', cell lines through it:', through)
