# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (sympy exact).
# (1) G+ = (24 (r^4+s^4)(ab)^2, 108 (r^2-s^2) N^4 (ab)^2) on M4a^{ab}; G- = (12 (r^4+6r^2s^2+s^4)(ab)^2, 216 rs N^4 (ab)^2)
#     on M4a^{-ab}: check on the curves (exact).
# (2) x(2G+-) by the duplication formula, reduced; denominators; homogeneous Res(numerator, N) and Res(num, other forms).
import sympy as sp, pickle, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
r, s = sp.symbols('r s')
m = pickle.load(open('../../../experiments/exceptional_locus/surface_w/parity/inputs/models46.pkl', 'rb'))
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; N = r*r + s*s; ab = sp.expand(a*b)
A = sp.expand(m['M4a'][0]*ab**2); B = sp.expand(m['M4a'][1]*ab**3)
G = {+1: (24*(r**4 + s**4)*ab**2, 108*(r**2 - s**2)*N**4*ab**2), -1: (12*(r**4 + 6*r**2*s**2 + s**4)*ab**2, 216*r*s*N**4*ab**2)}
def hres(f, g):
    for c in range(10):
        F = sp.Poly(sp.expand(f.subs(r, r + c*s)), r, s); Gp = sp.Poly(sp.expand(g.subs(r, r + c*s)), r, s)
        if F.coeff_monomial(r**F.total_degree()) != 0 and Gp.coeff_monomial(r**Gp.total_degree()) != 0: break
    tp = lambda P: pari(str(sp.expand(P.as_expr().subs({r: sp.Symbol('x'), s: 1}))).replace('**', '^'))
    return int(pari.polresultant(tp(F), tp(Gp)))
for e in (1, -1):
    x, y = [sp.expand(t) for t in G[e]]
    on = sp.expand(y**2 - (x**3 + A*x + e*B))
    print('G', e, 'on M4a^{', e, 'ab}:', on == 0, flush=True)
    num = sp.expand(x**4 - 2*A*x**2 - 8*e*B*x + A**2); den = sp.expand(4*y**2)
    q = sp.cancel(num/den); n_, d_ = sp.fraction(sp.factor(q))
    print('  x(2G) denominator:', sp.factor(d_), flush=True)
    nn = sp.expand(n_)
    cont, prim = sp.Poly(nn, r, s).primitive()
    print('  numerator content', sp.factorint(int(cont)), 'degree', sp.Poly(prim, r, s).total_degree(), flush=True)
    for nm, f in (('N', N), ('r', r), ('s', s), ('r-s', r - s), ('r+s', r + s), ('a', a), ('b', b)):
        R = hres(prim.as_expr(), f)
        print('   Res(num_prim,', nm, ') =', sp.factorint(abs(R)) if R else 0, flush=True)
