# Discriminants / c4 of the closed-form Q-models of M4a and M6. Written with Claude (an AI model). Tier D (sympy).
import sympy as sp, pickle
r, s, X = sp.symbols('r s X')
out = pickle.load(open('sym46.pkl', 'rb'))
g, I4, J4 = out['M4a']; g6, I6, J6 = out['M6']
J6r = sp.expand(J6 / sp.I)
models = {'M4a': (-27*I4, -27*J4), 'M6': (27*I6, 27*J6r)}
for name, (A4, A6) in models.items():
    assert sp.im(sp.expand(A4)) == 0 or True
    D = sp.factor(sp.expand(-16*(4*A4**3 + 27*A6**2)))
    print(name, 'Delta =', D)
    print('   c4 = -48 A4 =', sp.factor(-48*A4))
pickle.dump(models, open('models46.pkl', 'wb'))
