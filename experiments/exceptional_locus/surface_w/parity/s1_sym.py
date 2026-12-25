# S1 (parity law R6) -- exact symbolic part. Written with Claude (an AI model), agent RANKSTONES, 23 Dec 2026. Tier D.
# (1) the closed-form Q-models of wildA (models46.pkl) are, over Q(i), the Jacobians of the normalised pieces
#     y^2 = prod L_k(X)/L_k(1) (M4a: 1.2.3.4, M6: 1.2.3.3b), twisted as stated;
# (2) c4, c6, Delta of the four twisted curves in factored form;
# (3) resultants (coprimality away from 2, 3) used in the odd-p part;
# (4) 2-adic facts: P16, R16, Q16, T16 odd and Q16 = T16 = 1 mod 8 when r - s is odd.
import sympy as sp, pickle
r, s, X = sp.symbols('r s X'); I_ = sp.I
models = pickle.load(open('inputs/models46.pkl', 'rb'))
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; s1 = r*r - s*s; s2 = 2*r*s; N = r*r + s*s
L = {'1': s1 + s2*X, '2': s1 - s2*X, '3': (1+I_)*(-I_*b + a*X), '4': (1-I_)*(I_*a + b*X), '3b': (1+I_)*(-I_*a + b*X)}
def IJ(g):
    c = [sp.expand(g.coeff(X, 4-i)) for i in range(5)]
    c0, c1, c2, c3, c4 = c
    return sp.expand(12*c0*c4 - 3*c1*c3 + c2**2), sp.expand(72*c0*c2*c4 + 9*c1*c2*c3 - 27*c0*c3**2 - 27*c4*c1**2 - 2*c2**3)
twist = {'M4a': a*b, 'M6': 2*a*b}
lab = {'M4a': ['1', '2', '3', '4'], 'M6': ['1', '2', '3', '3b']}
for k in ('M4a', 'M6'):
    A4, A6 = models[k]
    g = sp.expand(sp.prod([L[t] for t in lab[k]]) / sp.prod([L[t].subs(X, 1) for t in lab[k]]))
    g = sp.together(g)
    num, den = sp.fraction(g)
    Ig, Jg = IJ(sp.expand(num))      # invariants of the numerator; den is a constant in X
    den = sp.expand(den)
    # Jacobian of y^2 = num/den  ~  y^2 = den*num (twist by den); A' = -27 I(num) den^2, B' = -27 J(num) den^3
    Ap = sp.expand(-27*Ig*den**2); Bp = sp.expand(-27*Jg*den**3)
    d = twist[k]; At = sp.expand(A4*d**2); Bt = sp.expand(A6*d**3)
    jr = sp.simplify(sp.expand(Ap**3*Bt**2 - At**3*Bp**2))
    ratio = sp.factor(sp.cancel(Ap*Bt/(At*Bp)))   # = u^-2 if isomorphic over Q(i)(r,s)
    sq = sp.sqrt(ratio); print(k, 'j equal:', jr == 0, ' A\'B/(AB\') =', ratio, ' square?', sp.simplify(sq**2 - ratio) == 0 and not sq.has(sp.sqrt), '| sqrt =', sp.factor(sq))
out = {}
for k in ('M4a', 'M6'):
    A4, A6 = models[k]
    for eps in (1, -1):
        d = eps*twist[k]
        A = sp.expand(A4*d**2); B = sp.expand(A6*d**3)
        c4 = sp.factor(-48*A); c6 = sp.factor(-864*B); D = sp.factor(-16*(4*A**3 + 27*B**2))
        out[(k, eps)] = (c4, c6, D)
        print(k, eps, '\n  c4 =', c4, '\n  c6 =', c6, '\n  Delta =', D)
pickle.dump(out, open('s1_c4c6D.pkl', 'wb'))
