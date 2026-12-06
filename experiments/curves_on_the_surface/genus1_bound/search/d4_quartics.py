"""Written by an AI model (g1c), not read by a person.
D4-invariant plane quartics F = a E^4 + b E^2 (al^2+be^2) + c al^2 be^2 + e (al^4+be^4) whose restrictions to all
nine cell lines are constant multiples of squares (by D4 symmetry: the centre line, one edge line, one corner line).
Exact over Q (sympy).  Prompted by the F_7 hits of quartic_b0.py, which are D4-invariant."""
import sympy as sp
a, b, c, e, E, al, be, u, v, w, lam, X, Y = sp.symbols('a b c e E al be u v w lam X Y')
F = a*E**4 + b*E**2*(al**2 + be**2) + c*al**2*be**2 + e*(al**4 + be**4)
def square_conditions(binq, x, y):
    """conditions on parameters for binq(x,y) (quartic) to be lam*(u x^2 + v x y + w y^2)^2: eliminate via
    the classical criterion: a binary quartic is a constant times a square iff its Hessian is proportional to it
    and ... here: use explicit coefficient matching with unknowns lam,u,v,w and return the equations"""
    P = sp.Poly(sp.expand(binq - lam*(u*x**2 + v*x*y + w*y**2)**2), x, y)
    return P.coeffs()
res = []
cen = F.subs(E, 0)
edge = F.subs(al, -E)
corner = F.subs(E, -al - be)
# Square criterion for a binary quartic q: q = lam*s^2 <=> the discriminant-type conditions; simplest: solve jointly.
eqs = []
syms = []
for k, (q, x, y) in enumerate(((cen, al, be), (edge, E, be), (corner, al, be))):
    lk, uk, vk, wk = sp.symbols('l%d u%d v%d w%d' % (k, k, k, k))
    P = sp.Poly(sp.expand(q - lk*(uk*x**2 + vk*x*y + wk*y**2)**2), x, y)
    eqs += P.coeffs(); syms += [lk, uk, vk, wk]
# normalise: square roots up to scaling: set lk = 1 (absorb into u,v,w over Qbar)
sub = {sp.Symbol('l%d' % k): 1 for k in range(3)}
eqs = [sp.expand(q.subs(sub)) for q in eqs]
syms = [s_ for s_ in syms if s_ not in sub]
G = sp.groebner(eqs + [], *syms, a, b, c, e, order='lex')
elim = [g for g in G.exprs if not (set(g.free_symbols) & set(syms))]
print('elimination ideal in (a,b,c,e):')
for g in elim:
    print('  ', sp.factor(g))
print()
print('components (projective solutions in (a:b:c:e)), case split on e(c-2e)(c+2e) = 0:')
sols = set()
for case in ({e: 0}, {c: 2*e}, {c: -2*e}):
    sys_ = [sp.expand(g.subs(case)) for g in elim]
    sys_ = [g for g in sys_ if g != 0]
    for norm in ({a: 1}, {a: 0, b: 1}, {a: 0, b: 0, c: 1}, {a: 0, b: 0, c: 0, e: 1}):
        s2 = [sp.expand(g.subs(norm)) for g in sys_]
        s2 = [g for g in s2 if g != 0]
        free = sorted({x for g in s2 for x in g.free_symbols} | ({a, b, c, e} - set(norm) - set(case)), key=str)
        free = [x for x in free if x in (a, b, c, e) and x not in norm and x not in case]
        if any(g.is_number for g in s2):
            continue
        sol = sp.solve(s2, free, dict=True) if s2 else [{}]
        for so in sol:
            full = {**case, **norm, **so}
            vec = tuple(sp.simplify(sp.sympify(full.get(x, x)).subs(full).subs(full)) for x in (a, b, c, e))
            sols.add(vec)
for vec in sorted(sols, key=str):
    Fv = sp.factor(F.subs(dict(zip((a, b, c, e), vec))))
    print('  (a,b,c,e) =', vec, '  F =', Fv)
