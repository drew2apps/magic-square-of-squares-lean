# REV_PARITY (hostile review). Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Independent check of "the link": derive the eight Gaussian corner forms as linear forms in X = (V/U)^2 from scratch,
# build the pieces y^2 = prod_{k in S} L_k(X)/L_k(1), take their Jacobians (quartic invariants I, J; Cremona's
# normalisation: Jac(Y^2 = q(X)) = y^2 = x^3 - 27 I x - 27 J), and test exact Q(i)(r,s)-isomorphism with the closed forms
# (equal j, and A'B/(AB') a square in Q(i)(r,s)).
import sympy as sp, pickle
r, s, X, U, V = sp.symbols('r s X U V'); I = sp.I
tau = r + I*s; tb = r - I*s
T2 = sp.expand(tau**2); Tb2 = sp.expand(tb**2)
s1 = r**2 - s**2; s2 = 2*r*s
t1 = (U**2 + V**2)/2; t2 = (U**2 - V**2)/(2*I)
Z = {'1': s1*U**2 + s2*V**2, '2': s1*U**2 - s2*V**2, '3': t1*T2 + t2*Tb2, '4': t1*T2 - t2*Tb2}
def conjform(f):
    # complex conjugation of coefficients (r, s real) together with U <-> V
    f = sp.expand(f); u_, v_ = sp.symbols('u_ v_')
    g = f.subs({U: u_, V: v_}, simultaneous=True)
    g = sp.expand(g.subs(I, -I))
    return sp.expand(g.subs({u_: V, v_: U}, simultaneous=True))
for k in list(Z): Z[k+'b'] = conjform(Z[k])
L = {k: sp.expand(sp.expand(Z[k]).subs(V**2, X*U**2)/U**2) for k in Z}
for k in L: assert sp.expand(L[k]).has(U) is False; print(k, sp.factor(L[k]))
def IJ(q):
    c0, c1, c2, c3, c4 = [sp.expand(q).coeff(X, 4-i) for i in range(5)]
    I_ = 12*c0*c4 - 3*c1*c3 + c2**2
    J_ = 72*c0*c2*c4 + 9*c1*c2*c3 - 27*c0*c3**2 - 27*c4*c1**2 - 2*c2**3
    return sp.expand(I_), sp.expand(J_)
models = pickle.load(open('../../../experiments/exceptional_locus/surface_w/parity/inputs/models46.pkl', 'rb'))
qf = pickle.load(open('../../../experiments/exceptional_locus/surface_w/parity/r45_qforms.pkl', 'rb'))
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s
target = {'M4a': (models['M4a'][0]*(a*b)**2, models['M4a'][1]*(a*b)**3),
          'M6': (models['M6'][0]*(2*a*b)**2, models['M6'][1]*(2*a*b)**3),
          'M4c': qf['M4c'], 'M4e': qf['M4e'], 'M4b': qf['M4b']}
pieces = {'M4a': ['1', '2', '3', '4'], 'M6': ['1', '2', '3', '3b'], 'M4c': ['1', '1b', '3', '4b'],
          'M4e': ['1', '2b', '3', '4b'], 'M4b': ['1', '1b', '3', '3b']}
res = {}
for nm, S in pieces.items():
    q = sp.expand(sp.prod([L[k] for k in S])); d = sp.expand(sp.prod([L[k].subs(X, 1) for k in S]))
    Iq, Jq = IJ(q)
    Ap = sp.expand(-27*Iq*d**2); Bp = sp.expand(-27*Jq*d**3)      # Jacobian of Y^2 = d q (same as y^2 = q/d)
    At, Bt = [sp.expand(x) for x in target[nm]]
    jdiff = sp.expand(Ap**3*Bt**2 - At**3*Bp**2)
    ratio = sp.factor(sp.cancel(Ap*Bt/(At*Bp)), gaussian=True)
    print(nm, S, 'j equal:', jdiff == 0, '| A\'B/(AB\') =', ratio, flush=True)
    res[nm] = (Ap, Bp, ratio)
pickle.dump({'L': L, 'res': res}, open('rp_link.pkl', 'wb'))
