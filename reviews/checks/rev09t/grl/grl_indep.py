# Written by an AI model (REV09-T), not read by a person.
# Independent check of generic_rank/tier_c (Theorem GRL): atom models rebuilt here from the recipes of
# lemma_f/PROOF.md 2.3 (own SymPy code, not lf_model.py), the sections of PROOF.md section 2 checked on them over Q(r),
# then at r0 in {7/3, 11/5, 13/4} each atom is mapped to a Weierstrass curve by a non-constant map phi with
# phi(P0) = O (any such map gives a homomorphism Jac -> E with [P1 - P0] -> phi(P1); birationality not needed),
# and PARI's ellorder(E, phi(P1)) = 0 (infinite order; PARI uses Nagell-Lutz/Mazur) and ellheight > 0 are required.
import sympy as sp, cypari2
pari = cypari2.Pari()
r, t, s, X, u, z = sp.symbols('r t s X u z')
S = r**2 + 1
F = {'0': r**2 + t**2, '8': 1 + r**2*t**2, 'L': 2*S*t**2 - 8*r*t + 2*S, 'U': 2*S*t**2 + 8*r*t + 2*S, '4': 2*S*(t**2 + 1)}
def PT(T):
    e = sp.Integer(1)
    for j in T: e *= F[j]
    return sp.expand(e)
def even_part(P, var, newvar):
    p = sp.Poly(P, var)
    assert all(m[0] % 2 == 0 for m in p.monoms()), 'not even'
    return sp.expand(sum(c * newvar**(m[0] // 2) for m, c in zip(p.monoms(), p.coeffs())))
def sigma(P):  # P(t) = g(t^2): atoms y^2 = g(x) ('s'), w^2 = x g(x) ('si')
    g = even_part(P, t, X)
    return g, sp.expand(X * g)
def tau(P, k, var=t):  # (1-s)^(2k) P((1+s)/(1-s)) = h(s^2): atoms Y^2 = h(X) ('t'), W^2 = X h(X) ('ti')
    ht = sp.expand(sp.cancel((1 - s)**(2*k) * P.subs(var, (1 + s)/(1 - s))))
    h = even_part(ht, s, X)
    return h, sp.expand(X * h)
atoms = {}
atoms['0L'] = PT('0L').subs(t, X); atoms['04'] = PT('04').subs(t, X); atoms['L4'] = PT('L4').subs(t, X)
atoms['0LU/s'] = sigma(PT('0LU'))[0]; atoms['8LU/s'] = sigma(PT('8LU'))[0]
atoms['08L/t'] = tau(PT('08L'), 3)[0]; atoms['08U/t'] = tau(PT('08U'), 3)[0]
g08LU, si08LU = sigma(PT('08LU')); atoms['08LU/s'] = g08LU
ht = tau(si08LU.subs(X, t), 3)  # 08LU/si is palindromic of formal degree 6 in x: tau-recipe with k = 3
atoms['08LU/si/t'] = ht[0]; atoms['08LU/si/ti'] = ht[1]
atoms['0LU4/s'] = sigma(PT('0LU4'))[0]; atoms['08L4/t'] = tau(PT('08L4'), 4)[0]
# E_b: reversed model of 08LU/si/ti: y^2 = x^4 q(1/x)
qb = atoms['08LU/si/ti']; atoms['Eb_rev'] = sp.expand(sp.cancel(X**4 * qb.subs(X, 1/X)))
# sections from PROOF.md section 2: (class, atom, P0, P1); P0 = ('inf',), ('root', x0) or ('pt', x0, y0)
SEC = [
 ('E_0L', '0L', ('pt', r, 2*r**3 - 2*r), ((r+1)/(r-1), (2*r**4 - 4*r**3 + 4*r**2 + 4*r + 2)/(r-1)**2)),
 ('E_04', '04', ('pt', 1, 2*r**2 + 2), (r, 2*r**3 + 2*r)),
 ('E_L4', 'L4', ('pt', 0, 2*r**2 + 2), (1/r, (2*r**4 - 2)/r**2)),
 ('E_1', '0LU/s', ('inf',), (0, 2*r**3 + 2*r)),
 ('E_2', '8LU/s', ('inf',), (0, 2*r**2 + 2)),
 ('E_t1', '08L/t', ('inf',), (0, 2*r**3 - 2*r**2 + 2*r - 2)),
 ('E_t2', '08U/t', ('inf',), (0, 2*r**3 + 2*r**2 + 2*r + 2)),
 ('E(08LU)', '08LU/s', ('root', -r**2), (0, 2*r**3 + 2*r)),
 ('E_a', '08LU/si/t', ('inf',), (0, 4*r**4 - 4)),
 ('E_b', 'Eb_rev', ('inf',), (0, 8*r**3 - 8*r)),
 ('E(LU04)', '0LU4/s', ('root', -r**2), (1, 8*r**4 - 8)),
 ('E(08L4)', '08L4/t', ('root', -1), (1, 32*r**3 + 32*r)),
]
ok = True
def on_curve(q, P):
    return sp.simplify(q.subs(X, P[0]) - P[1]**2) == 0
for cl, at, P0, P1 in SEC:
    q = atoms[at]; d = sp.Poly(q, X).degree()
    c1 = on_curve(q, P1)
    c0 = True
    if P0[0] == 'pt': c0 = on_curve(q, (P0[1], P0[2]))
    elif P0[0] == 'root': c0 = sp.simplify(q.subs(X, P0[1])) == 0
    else: c0 = (d == 3)
    if not (c0 and c1):
        # try y -> -y on P1 (allowed only where P0 is a root or infinity: changes P to -P)
        print('K1 FAIL', cl, at, 'deg', d, c0, c1); ok = False
print('K1 (sections lie on the rebuilt atom models over Q(r)):', 'PASS' if ok else 'FAIL')
def weier_cubic(qc, x1, y1):
    # y^2 = A x^3 + B x^2 + C x + D, P0 = infinity: (X, Y) = (A x, A y)
    A, B, C, D = [sp.Poly(qc, X).coeff_monomial(X**k) for k in (3, 2, 1, 0)]
    return [0, B, 0, A*C, A**2*D], (A*x1, A*y1)
def to_weier(q, P0, P1):
    if P0[0] == 'inf':
        return weier_cubic(q, *P1)
    if P0[0] == 'root':
        e = P0[1]
        qc = sp.expand(sp.cancel(z**4 * q.subs(X, e + 1/z)))  # cubic in z; P0 -> z = infinity
        assert sp.Poly(qc, z).degree() == 3
        x1, y1 = P1
        z1 = 1/(x1 - e); w1 = y1 * z1**2
        return weier_cubic(qc.subs(z, X), z1, w1)
    # P0 = (x0, y0), y0 != 0: Washington Thm 2.17 on v^2 = q(x0 + u) (constant term y0^2); any non-constant map
    # with P0 -> O suffices for the conclusion, and the image point is checked to lie on E below.
    x0, y0 = P0[1], P0[2]
    qq = sp.Poly(sp.expand(q.subs(X, x0 + u)), u)
    a_, b_, c_, d_, e_ = [qq.coeff_monomial(u**k) for k in (4, 3, 2, 1, 0)]
    Q = y0
    assert e_ == Q**2
    a1 = d_/Q; a2 = c_ - d_**2/(4*Q**2); a3 = 2*Q*b_; a4 = -4*Q**2*a_; a6 = a2*a4
    u1 = P1[0] - x0; v1 = P1[1]
    xx = (2*Q*(v1 + Q) + d_*u1)/u1**2
    yy = (4*Q**2*(v1 + Q) + 2*Q*(d_*u1 + c_*u1**2) - d_**2*u1**2/(2*Q))/u1**3
    return [a1, a2, a3, a4, a6], (xx, yy)
for r0 in (sp.Rational(7, 3), sp.Rational(11, 5), sp.Rational(13, 4)):
    for cl, at, P0, P1 in SEC:
        q = atoms[at].subs(r, r0)
        P0s = tuple(v.subs(r, r0) if isinstance(v, sp.Basic) else v for v in P0)
        P1s = tuple(sp.nsimplify(v).subs(r, r0) if isinstance(v, sp.Basic) else sp.Integer(v) for v in P1)
        disc = sp.discriminant(q, X)
        if disc == 0: print('singular at', r0, cl); ok = False; continue
        ai, (xx, yy) = to_weier(q, P0s, P1s)
        ai = [sp.Rational(v) for v in ai]
        E = pari.ellinit([pari(str(v)) for v in ai])
        if pari.ellisoncurve(E, [pari(str(xx)), pari(str(yy))]) == 0:
            print('image not on E', cl, r0); ok = False; continue
        o = int(pari.ellorder(E, [pari(str(xx)), pari(str(yy))]))
        h = pari.ellheight(E, [pari(str(xx)), pari(str(yy))])
        if o != 0 or not h > 0: ok = False
        print(f'r0={r0} {cl:8s} atom {at:12s} ellorder {o} height {float(h):.4f}')
# negative control: E_08 (y^2 = F0 F8), points x = 0 and x = 1 (as in the writer's K3); must be torsion
for r0 in (sp.Rational(7, 3), sp.Rational(11, 5)):
    q = PT('08').subs(t, X).subs(r, r0)
    y0 = sp.sqrt(q.subs(X, 0)); y1 = sp.sqrt(q.subs(X, 1))
    if y0.is_rational and y1.is_rational:
        ai, (xx, yy) = to_weier(q, ('pt', 0, y0), (1, y1))
        E = pari.ellinit([pari(str(sp.Rational(v))) for v in ai])
        o = int(pari.ellorder(E, [pari(str(xx)), pari(str(yy))]))
        print(f'negative control E_08 at {r0}: ellorder {o} (must be > 0):', 'PASS' if o > 0 else 'FAIL'); ok &= o > 0
    else:
        print('negative control: points not rational at', r0)
print('RESULT', 'PASS' if ok else 'FAIL')
