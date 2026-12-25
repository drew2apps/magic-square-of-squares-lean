# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# R4/R5: Jacobians over Q(i)(r,s) of the normalised pieces M4c = 1.1b.3.4b, M4e = 1.2b.3.4b, M4b = 1.1b.3.3b;
# factor A' = -27 I den^2, B' = -27 J den^3 over Q(i). Written with Claude (an AI model), agent RANKSTONES. Tier D.
import sympy as sp, pickle, time, sys
t0 = time.time()
r, s, X = sp.symbols('r s X'); I_ = sp.I
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; s1 = r*r - s*s; s2 = 2*r*s
L = {'1': s1 + s2*X, '2': s1 - s2*X, '1b': s2 + s1*X, '2b': -s2 + s1*X,
     '3': (1+I_)*(-I_*b + a*X), '4': (1-I_)*(I_*a + b*X), '3b': (1+I_)*(-I_*a + b*X), '4b': (1-I_)*(I_*b + a*X)}
def IJ(g):
    c = [sp.expand(g.coeff(X, 4-i)) for i in range(5)]
    c0, c1, c2, c3, c4 = c
    return sp.expand(12*c0*c4 - 3*c1*c3 + c2**2), sp.expand(72*c0*c2*c4 + 9*c1*c2*c3 - 27*c0*c3**2 - 27*c4*c1**2 - 2*c2**3)
out = {}
for name in sys.argv[1:]:
    lab = {'M4c': ['1', '1b', '3', '4b'], 'M4e': ['1', '2b', '3', '4b'], 'M4b': ['1', '1b', '3', '3b']}[name]
    num = sp.expand(sp.prod([L[k] for k in lab])); den = sp.expand(sp.prod([L[k].subs(X, 1) for k in lab]))
    Ig, Jg = IJ(num)
    Ap = sp.expand(-27*Ig*den**2); Bp = sp.expand(-27*Jg*den**3)
    fa = sp.factor(Ap, extension=I_); fb = sp.factor(Bp, extension=I_)
    print(name, 'den =', sp.factor(den, extension=I_), '\n  A\' =', fa, '\n  B\' =', fb, round(time.time()-t0), 's', flush=True)
    out[name] = (Ap, Bp, den)
pickle.dump(out, open('r45_sym_' + '_'.join(sys.argv[1:]) + '.pkl', 'wb'))
