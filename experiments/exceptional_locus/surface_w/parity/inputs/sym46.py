# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder wildA (an input of the reviewed programs). INT094 added this line and made the machine paths relative; nothing else changed.
# Closed-form Jacobians of the pieces M4a = '1.2.3.4' and M6 = '1.2.3.3b' over Q(i)[r,s] (quartic invariants I, J),
# and a Q-form if j is rational. Written with Claude (an AI model), agent WILDA. Tier D (sympy).
import sympy as sp, pickle
r, s, X = sp.symbols('r s X')
I_ = sp.I
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; s1 = r*r - s*s; s2 = 2*r*s
L = {'1': s1 + s2*X, '2': s1 - s2*X, '1b': s2 + s1*X, '2b': -s2 + s1*X,
     '3': (1+I_)*(-I_*b + a*X), '4': (1-I_)*(I_*a + b*X), '3b': (1+I_)*(-I_*a + b*X), '4b': (1-I_)*(I_*b + a*X)}
def invs(lab):
    S = lab.split('.')
    g = sp.expand(sp.prod([L[k] for k in S]))
    c = [sp.expand(g.coeff(X, 4-i)) for i in range(5)]
    c0, c1, c2, c3, c4 = c
    I = sp.expand(12*c0*c4 - 3*c1*c3 + c2**2)
    J = sp.expand(72*c0*c2*c4 + 9*c1*c2*c3 - 27*c0*c3**2 - 27*c4*c1**2 - 2*c2**3)
    return g, I, J
out = {}
for name, lab in [('M4a', '1.2.3.4'), ('M6', '1.2.3.3b')]:
    g, I, J = invs(lab)
    Ir, Ii = sp.expand(sp.re(I.subs({r: sp.Symbol('R', real=True), s: sp.Symbol('S', real=True)}))), None
    print(name, 'g =', sp.factor(g))
    print('  I =', sp.factor(I))
    print('  J =', sp.factor(J))
    out[name] = (g, I, J)
pickle.dump(out, open('sym46.pkl', 'wb'))
