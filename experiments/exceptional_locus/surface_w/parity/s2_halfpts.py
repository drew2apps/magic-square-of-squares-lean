# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Closed forms of the half-trace points G+ (on M4a^{ab}) and G- (on M4a^{-ab}) by the halving formula
# x(G) = x(Q) + rho0 rho1 + rho0 rho2 + rho1 rho2, rho_i = sqrt(x(Q) - e_i) (signs: one of the 4 halves).
# Written with Claude (an AI model), agent RANKSTONES. Tier D (sympy exact; checked numerically with PARI).
import sympy as sp, pickle, sys
sys.path.insert(0, 'inputs')
r, s = sp.symbols('r s'); I_ = sp.I
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; N = r*r + s*s
e0 = -12*(a*b)**3
e1 = sp.expand(6*r**12 + 72*I_*r**11*s - 108*r**10*s**2 - 360*I_*r**9*s**3 + 666*r**8*s**4 - 432*I_*r**7*s**5 - 1512*r**6*s**6 + 432*I_*r**5*s**7 + 666*r**4*s**8 + 360*I_*r**3*s**9 - 108*r**2*s**10 - 72*I_*r*s**11 + 6*s**12)
e2 = sp.expand(e1.subs(I_, -I_))
st3 = pickle.load(open('s2_m4a_stage3.pkl', 'rb'))
# square roots found in s2_half.py / s2_half_m.py
rp = {0: 3*(r**6 - 17*r**4*s**2 + 11*r**2*s**4 - 3*s**6)*(3*r**6 - 11*r**4*s**2 + 17*r**2*s**4 - s**6)/(2*(r - s)*(r + s)*N**2),
      1: 3*(r**12 - 16*I_*r**11*s + 6*r**10*s**2 + 144*I_*r**9*s**3 + 15*r**8*s**4 - 352*I_*r**7*s**5 + 20*r**6*s**6 + 352*I_*r**5*s**7 + 15*r**4*s**8 - 144*I_*r**3*s**9 + 6*r**2*s**10 + 16*I_*r*s**11 + s**12)/(2*(r - s)*(r + s)*N**2)}
rp[2] = rp[1].subs(I_, -I_)
rm = {0: 3*(r**6 - 4*r**5*s + 3*r**4*s**2 + 24*r**3*s**3 + 3*r**2*s**4 - 4*r*s**5 + s**6)*(r**6 + 4*r**5*s + 3*r**4*s**2 - 24*r**3*s**3 + 3*r**2*s**4 + 4*r*s**5 + s**6)/(4*r*s*N**2),
      1: 3*(r**12 + 6*r**10*s**2 + 64*I_*r**9*s**3 + 15*r**8*s**4 - 448*I_*r**7*s**5 + 20*r**6*s**6 + 448*I_*r**5*s**7 + 15*r**4*s**8 - 64*I_*r**3*s**9 + 6*r**2*s**10 + s**12)/(4*r*s*N**2)}
rm[2] = rm[1].subs(I_, -I_)
out = {}
for nm, rho, ee in (('plus', rp, (e0, e1, e2)), ('minus', rm, (-e0, -e1, -e2))):
    n, dn = st3[nm]; xQ = n/dn
    for i in range(3): assert sp.expand(sp.numer(sp.together(rho[i]**2 - (xQ - ee[i])))) == 0, (nm, i)
    xs = []
    for sg in (1, -1):
        xG = sp.factor(sp.together(xQ + sg*rho[0]*(rho[1] + rho[2]) + rho[1]*rho[2]))
        xs.append(xG); print(nm, 'sign', sg, ': x(G) =', xG, flush=True)
    out[nm] = xs
pickle.dump(out, open('s2_halfpts.pkl', 'wb'))
