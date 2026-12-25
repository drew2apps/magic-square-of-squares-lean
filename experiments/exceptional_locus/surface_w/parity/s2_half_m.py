# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Same 2-divisibility test for the image of P - P^conj on M4a^{-ab}: y^2 = x^3 + A x - B, roots -e0, -e1, -e2.
# Written with Claude (an AI model), agent RANKSTONES. Tier D (sympy).
import sympy as sp, pickle
r, s, x = sp.symbols('r s x'); I_ = sp.I
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s
e0 = -12*(a*b)**3
e1 = sp.expand(6*r**12 + 72*I_*r**11*s - 108*r**10*s**2 - 360*I_*r**9*s**3 + 666*r**8*s**4 - 432*I_*r**7*s**5 - 1512*r**6*s**6 + 432*I_*r**5*s**7 + 666*r**4*s**8 + 360*I_*r**3*s**9 - 108*r**2*s**10 - 72*I_*r*s**11 + 6*s**12)
n, dn = pickle.load(open('s2_m4a_stage3.pkl', 'rb'))['minus']
print('x + e0 numerator:', sp.factor(sp.expand(n + e0*dn)), '| den', sp.factor(dn))
print('x + e1 numerator:', sp.factor(sp.expand(n + e1*dn), extension=I_))
