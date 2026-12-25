# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# R4/R5: Q-forms of M4c, M4e, M4b (from r45_sym output), their c4, c6, Delta factored over Q.
# Written with Claude (an AI model), agent RANKSTONES. Tier D (sympy exact).
import sympy as sp, pickle, time
t0 = time.time()
r, s = sp.symbols('r s'); I_ = sp.I
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; N = r*r + s*s
d1 = pickle.load(open('r45_sym_M4c.pkl', 'rb')); d2 = pickle.load(open('r45_sym_M4e_M4b.pkl', 'rb'))
scal = {'M4c': N*a, 'M4e': N, 'M4b': N*a}     # A' = u^4 A0, B' = u^6 B0 with u = scal
Q = {}
for nm, (Ap, Bp, den) in list(d1.items()) + list(d2.items()):
    u = scal[nm]
    A0 = sp.cancel(Ap/u**4); B0 = sp.cancel(Bp/u**6)
    A0 = sp.expand(A0); B0 = sp.expand(B0)
    assert not A0.has(I_) and not B0.has(I_), nm
    assert sp.fraction(sp.together(A0))[1] == 1 and sp.fraction(sp.together(B0))[1] == 1, nm
    Q[nm] = (A0, B0)
    c4 = sp.factor(-48*A0); c6 = sp.factor(-864*B0); D = sp.factor(-16*(4*A0**3 + 27*B0**2))
    print(nm, '\n  c4 =', c4, '\n  c6 =', c6, '\n  Delta =', D, round(time.time()-t0), 's', flush=True)
pickle.dump(Q, open('r45_qforms.pkl', 'wb'))
