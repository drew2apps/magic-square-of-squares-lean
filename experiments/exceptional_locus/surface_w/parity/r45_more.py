# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# R5 inputs: (i) P8- = |F|^2 with F in Z[i][r,s]: Res(Re F, Im F); (ii) which cores vanish mod 3.
# Written with Claude (an AI model), agent RANKSTONES. Tier D (sympy exact).
import sympy as sp
r, s = sp.symbols('r s'); I_ = sp.I
F = r**4 + r**3*s*(-2 - 2*I_) + r**2*s**2*(-2 - 4*I_) + r*s**3*(2 + 2*I_) + s**4
Fr = sp.expand((F + F.subs(I_, -I_))/2); Fi = sp.expand((F - F.subs(I_, -I_))/(2*I_))
P8m = r**8 - 4*r**7*s + 4*r**6*s**2 + 28*r**5*s**3 + 6*r**4*s**4 - 28*r**3*s**5 + 4*r**2*s**6 + 4*r*s**7 + s**8
print('Re F^2 + Im F^2 - P8- =', sp.expand(Fr**2 + Fi**2 - P8m), '| Re F =', Fr, '| Im F =', sp.factor(Fi))
R = sp.resultant(sp.Poly(Fr.subs(s, 1), r).as_expr(), sp.Poly(Fi.subs(s, 1), r).as_expr(), r)
print('Res(Re F, Im F) =', sp.factorint(abs(int(R))), '(Im F has degree', sp.Poly(Fi, r, s).total_degree(), ')')
cores = {
 'Uc': 3*r**16 - 88*r**14*s**2 + 628*r**12*s**4 - 2792*r**10*s**6 + 5266*r**8*s**8 - 2792*r**6*s**10 + 628*r**4*s**12 - 88*r**2*s**14 + 3*s**16,
 'Wc': 9*r**16 - 200*r**14*s**2 + 2012*r**12*s**4 - 8440*r**10*s**6 + 15542*r**8*s**8 - 8440*r**6*s**10 + 2012*r**4*s**12 - 200*r**2*s**14 + 9*s**16,
 'Ue': 3*r**16 - 24*r**14*s**2 - 268*r**12*s**4 + 1240*r**10*s**6 - 1134*r**8*s**8 + 1240*r**6*s**10 - 268*r**4*s**12 - 24*r**2*s**14 + 3*s**16,
 'Ve': 9*r**16 - 72*r**14*s**2 + 220*r**12*s**4 - 376*r**10*s**6 + 2742*r**8*s**8 - 376*r**6*s**10 + 220*r**4*s**12 - 72*r**2*s**14 + 9*s**16,
 'Yb': r**16 + 56*r**14*s**2 - 644*r**12*s**4 + 3080*r**10*s**6 - 4730*r**8*s**8 + 3080*r**6*s**10 - 644*r**4*s**12 + 56*r**2*s**14 + s**16,
 'Z8-': r**8 - 12*r**7*s + 4*r**6*s**2 + 84*r**5*s**3 + 6*r**4*s**4 - 84*r**3*s**5 + 4*r**2*s**6 + 12*r*s**7 + s**8}
for nm, c in cores.items():
    zs = [(x, y) for x in range(3) for y in range(3) if (x, y) != (0, 0) and int(c.subs({r: x, s: y})) % 3 == 0]
    print(nm, 'vanishes mod 3 at (r, s) mod 3 =', zs)
