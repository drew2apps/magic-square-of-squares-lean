# Written by an AI model (REV09-T), not read by a person.
# Independent checks of low_degree/PROOF.md: (1) Prop. 4.2 (iv): the conics tangent to >= 5 cell lines, with own code
# (SymPy, exact): for every 5-subset of cells without a progression, the conic through the dual points, its dual Gamma,
# the tangent cells, the graph of the non-tangent cells (vertices = points of Gamma on cell lines; a special point on
# Gamma is shared), b, r = b - #components, g = 1 + 2^(r-2)(b-4). (2) Prop. 4.3 (v): the six discriminants D_c computed
# from the parametrisation (s Q : t Q : -K) in the coordinates of cases A, B, C, and the three linear identities.
import itertools, sympy as sp
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
progs = [p for p in itertools.combinations(cells, 3)
         if sp.Matrix([[1, *p[0]], [1, *p[1]], [1, *p[2]]]).det() == 0]
assert len(progs) == 8
E, al, be = sp.symbols('E alpha beta')
def line(c): return sp.Matrix([1, c[0], c[1]])  # l_c = E + i alpha + j beta, as a dual vector
# special points: intersections of pairs of cell lines
special = {}
for c, d in itertools.combinations(cells, 2):
    P = line(c).cross(line(d))
    g = sp.gcd(list(P)); P = P / g if g != 0 else P
    # normalise sign
    for k in range(3):
        if P[k] != 0:
            if P[k] < 0: P = -P
            break
    special.setdefault(tuple(P), set()).update({c, d})
print('special points:', len(special), '(triple:', sum(1 for v in special.values() if len(v) == 3), ')')
X0, X1, X2 = sp.symbols('X0 X1 X2')
mons = [X0**2, X1**2, X2**2, X0*X1, X0*X2, X1*X2]
results = {}
seen = set()
for S in itertools.combinations(cells, 5):
    if any(set(p) <= set(S) for p in progs): continue
    # conic through the five dual points (1, i, j)
    M = sp.Matrix([[m.subs({X0: 1, X1: c[0], X2: c[1]}) for m in mons] for c in S])
    ns = M.nullspace()
    assert len(ns) == 1
    v = ns[0]; v = v / sp.gcd(list(v))
    A = sp.Matrix([[v[0], v[3]/2, v[4]/2], [v[3]/2, v[1], v[5]/2], [v[4]/2, v[5]/2, v[2]]])  # dual conic
    assert A.det() != 0
    key = tuple(sp.Matrix(A).applyfunc(lambda z: z / A[0, 0] if A[0, 0] != 0 else z))
    if key in seen: continue
    seen.add(key)
    G = A.inv()  # Gamma: x^T G x = 0 (point conic); a line l is tangent iff l^T A l = 0
    tang = [c for c in cells if (line(c).T * A * line(c))[0] == 0]
    nont = [c for c in cells if c not in tang]
    onG = [P for P in special if (sp.Matrix(P).T * G * sp.Matrix(P))[0] == 0]
    # graph: vertices are points of Gamma met by non-tangent lines
    edges = []; priv = 0
    for c in nont:
        ends = [P for P in onG if c in special[P]]
        assert len(ends) <= 2
        while len(ends) < 2:
            ends.append(('priv', priv)); priv += 1
        edges.append(tuple(ends))
    verts = {x for e in edges for x in e}
    parent = {x: x for x in verts}
    def find(x):
        while parent[x] != x: x = parent[x]
        return x
    for a_, b_ in edges: parent[find(a_)] = find(b_)
    comps = len({find(x) for x in verts})
    b = len(verts); r = b - comps
    g = 1 + sp.Rational(2)**(r - 2) * (b - 4)
    results.setdefault((len(tang), b, r, g), 0); results[(len(tang), b, r, g)] += 1
print('distinct conics tangent to >= 5 cell lines:', len(seen))
print('(n_t, b, r, g) -> count:', results)
ok1 = len(seen) == 18 and all((b_, r_) != (5, 3) for (_, b_, r_, _) in results) and \
      set(results) == {(5, 7, 4, 13), (5, 8, 4, 17), (6, 6, 3, 5)}
print('Prop 4.2 (iv):', 'PASS' if ok1 else 'FAIL')
# (2) rational cubics
s, t, q0, q1, q2, k = sp.symbols('s t q0 q1 q2 kappa')
Q = q0*s**2 + q1*s*t + q2*t**2; K = k*s*(s - t)*(s + t)
Xp, Yp, Zp = s*Q, t*Q, -K
cases = {'A': (lambda i, j: (E, al, be), {0: None}), }
coords = {'A': lambda E_, a_, b_: (E_, a_, b_), 'B': lambda E_, a_, b_: (E_ + b_, a_, b_), 'C': lambda E_, a_, b_: (E_, a_ + b_, b_)}
P0 = {'A': [(i, 0) for i in (-1, 0, 1)], 'B': [(i, 1) for i in (-1, 0, 1)], 'C': [(i, i) for i in (-1, 0, 1)]}
ok2 = True
for case in 'ABC':
    # express E, alpha, beta in terms of X, Y, Z: solve the linear change of coordinates
    Xs, Ys, Zs = sp.symbols('Xs Ys Zs')
    sol = sp.solve([sp.Eq(Xs, coords[case](E, al, be)[0]), sp.Eq(Ys, coords[case](E, al, be)[1]), sp.Eq(Zs, coords[case](E, al, be)[2])], [E, al, be])
    D = {}
    for c in cells:
        if c in P0[case]: continue
        lc = (sol[E] + c[0]*sol[al] + c[1]*sol[be]).subs({Xs: Xp, Ys: Yp, Zs: Zp})
        lc = sp.expand(lc)
        quo, rem = sp.div(sp.Poly(lc, s, t), sp.Poly(s + c[0]*t, s, t))
        assert rem.is_zero, (case, c)
        qq = sp.Poly(quo.as_expr(), s, t)
        a2 = qq.coeff_monomial(s**2); a1 = qq.coeff_monomial(s*t); a0 = qq.coeff_monomial(t**2)
        D[c] = sp.expand(a1**2 - 4*a2*a0)
    # find a linear combination of the six D_c equal to a nonzero multiple of kappa^2 (any, by linear algebra)
    keys = sorted(D)
    co = sp.symbols('w0:%d' % len(keys))
    expr = sp.expand(sum(w*D[c] for w, c in zip(co, keys)))
    polyE = sp.Poly(expr, q0, q1, q2, k)
    eqs = [cf for mon, cf in zip(polyE.monoms(), polyE.coeffs()) if mon != (0, 0, 0, 2)]
    lin = sp.solve(eqs, co, dict=True)
    found = None
    for sl in lin:
        val = sp.expand(expr.subs(sl))
        free = [w for w in co if w not in sl]
        for trial in itertools.product([0, 1, 2], repeat=len(free)):
            v = sp.expand(val.subs(dict(zip(free, trial))))
            if v != 0 and sp.simplify(v / k**2).is_number:
                found = (dict(zip(keys, [sp.expand(sp.sympify(w).subs(sl).subs(dict(zip(free, trial)))) for w in co])), v); break
        if found: break
    print(f'case {case}: P0 = {P0[case]}; a combination of the six D_c equals', found[1] if found else None, '; coefficients', {c: w for c, w in found[0].items() if w != 0} if found else None)
    ok2 &= found is not None
print('Prop 4.3 (v):', 'PASS' if ok2 else 'FAIL')
print('RESULT', 'PASS' if ok1 and ok2 else 'FAIL')
