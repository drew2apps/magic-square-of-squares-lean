# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# y-coordinates of G+ = (24 (r^4+s^4)(ab)^2, y) on M4a^{ab} and G- = (12 (ab)^2 (r^4+6r^2s^2+s^4), y) on M4a^{-ab}.
# Written with Claude (an AI model), agent RANKSTONES. Tier D (sympy exact).
import sympy as sp, pickle
r, s = sp.symbols('r s')
models = pickle.load(open('inputs/models46.pkl', 'rb'))
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s
A4, A6 = models['M4a']; A = sp.expand(A4*(a*b)**2); B = sp.expand(A6*(a*b)**3)
for nm, x, sg in (('G+', 24*(r**4 + s**4)*(a*b)**2, 1), ('G-', 12*(a*b)**2*(r**4 + 6*r**2*s**2 + s**4), -1)):
    y2 = sp.factor(sp.expand(x**3 + A*x + sg*B))
    print(nm, 'y^2 =', y2)
