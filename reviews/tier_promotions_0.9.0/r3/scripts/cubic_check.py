# reviewer r3: independent check of Prop. 4.3 (iii)-(v) (rational cubics): partitions, coordinates, and the
# discriminant identities, recomputed from the parametrisation in (E, alpha, beta) with sympy.
import itertools, sympy as sp
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
PROG = [frozenset(S) for S in itertools.combinations(CELLS, 3)
        if sp.Matrix([[1, *S[0]], [1, *S[1]], [1, *S[2]]]).det() == 0]
parts = [P for P in itertools.combinations(PROG, 3) if len(P[0] | P[1] | P[2]) == 9]
print("partitions of the 9 cells into 3 progressions:", [sorted(sorted(c) for c in p) for p in parts])
pairs = [(P0, p) for p in parts for P0 in PROG if all(len(P0 & Pk) == 1 for Pk in p)]
D4 = [lambda c, s=s, t=t, w=w: ((s*c[1], t*c[0]) if w else (s*c[0], t*c[1])) for s in (1, -1) for t in (1, -1) for w in (0, 1)]
def canon(P0, p):
    return min((tuple(sorted(g(c) for c in P0)), tuple(sorted(tuple(sorted(g(c) for c in Pk)) for Pk in p))) for g in D4)
print("pairs (P0, partition):", len(pairs), " D4-orbits:", len({canon(*x) for x in pairs}))
s, t, q0, q1, q2, k = sp.symbols('s t q0 q1 q2 kappa')
E_, a_, b_ = sp.symbols('E alpha beta')
Q = q0*s**2 + q1*s*t + q2*t**2
K = k*s*(s - t)*(s + t)
X, Y, Z = s*Q, t*Q, -K
cases = {'A': ({E_: X, a_: Y, b_: Z}, lambda i, j: j == 0),
         'B': ({E_: X - Z, a_: Y, b_: Z}, lambda i, j: j == 1),
         'C': ({E_: X, a_: Y - Z, b_: Z}, lambda i, j: i == j)}
for name, (sub, inP0) in cases.items():
    # T = (0:0:1) in XYZ is the triple point of P0; T_k = (-k:1:0) that of row i = k
    for (i, j) in CELLS:
        l = E_ + i*a_ + j*b_
        lin = sp.Poly(l.subs({E_: sp.Symbol('X') - (sp.Symbol('Z') if name == 'B' else 0),
                              a_: sp.Symbol('Y') - (sp.Symbol('Z') if name == 'C' else 0), b_: sp.Symbol('Z')}),
                      *sp.symbols('X Y Z'))
        T = {sp.Symbol('X'): 0, sp.Symbol('Y'): 0, sp.Symbol('Z'): 1}
        assert (lin.as_expr().subs(T) == 0) == inP0(i, j)
        for kk in (-1, 0, 1):
            assert (lin.as_expr().subs({sp.Symbol('X'): -kk, sp.Symbol('Y'): 1, sp.Symbol('Z'): 0}) == 0) == (i == kk)
    D = {}
    for (i, j) in CELLS:
        if inP0(i, j): continue
        F = sp.expand((E_ + i*a_ + j*b_).subs(sub))
        quo, rem = sp.div(sp.Poly(F, s, t), sp.Poly(s + i*t, s, t))
        assert rem.is_zero
        qq = quo.as_expr()
        A2, B2, C2 = [sp.Poly(qq, s, t).coeff_monomial(m_) for m_ in (s**2, s*t, t**2)]
        D[(i, j)] = sp.expand(B2**2 - 4*A2*C2)
    # find all linear combinations sum g_c D_c that are constant multiples of kappa^2 (g_c rational constants)
    g = sp.symbols('g0:%d' % len(D)); keys = sorted(D)
    expr = sp.expand(sum(gi*D[c] for gi, c in zip(g, keys)) - k**2)
    eqs = sp.Poly(expr, q0, q1, q2, k).coeffs()
    sol = sp.solve(eqs, g, dict=True)
    print(name, "cells outside P0:", keys)
    print("  solutions g with sum g_c D_c = kappa^2:", sol)
    # the writer's identities
writer = {'A': ({(0, -1): 1, (0, 1): 1, (-1, -1): -1, (-1, 1): -1}, 6),
          'B': ({(-1, -1): -1, (-1, 0): 2, (0, -1): 1, (0, 0): -2}, 6),
          'C': ({(-1, 0): -4, (-1, 1): 2, (0, -1): 1, (0, 1): 1}, 12)}
for name, (sub, inP0) in cases.items():
    tot = 0
    for c, w in writer[name][0].items():
        F = sp.expand((E_ + c[0]*a_ + c[1]*b_).subs(sub))
        quo, rem = sp.div(sp.Poly(F, s, t), sp.Poly(s + c[0]*t, s, t))
        A2, B2, C2 = [quo.coeff_monomial(m_) for m_ in (s**2, s*t, t**2)]
        tot += w*(B2**2 - 4*A2*C2)
    print("writer identity", name, ":", sp.expand(tot - writer[name][1]*k**2) == 0)
