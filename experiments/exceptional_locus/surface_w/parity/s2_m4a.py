# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S2 for M4a: the degenerate image on M4a^{+-ab}(Q) in closed form, and a uniform non-torsion argument (Nagell-Lutz).
# Piece y^2 = g(X) = prod_{k=1..4} L_k(X)/L_k(1) over Q(i)(r,s); the degenerate points lie over X = 1, where y = +-1.
# X = 1 + 1/T: Y^2 = h(T) = T^4 g(1 + 1/T), monic. Y = T^2 + c1 T/2 + Z gives W^2 = cubic(Z); oo- -> O, oo+ -> P.
# Written with Claude (an AI model), agent RANKSTONES, 23 Dec 2026. Tier D (sympy exact).
import sympy as sp, pickle, time
t0 = time.time()
r, s, X, T, Z = sp.symbols('r s X T Z'); I_ = sp.I
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; s1 = r*r - s*s; s2 = 2*r*s
L = {'1': s1 + s2*X, '2': s1 - s2*X, '3': (1+I_)*(-I_*b + a*X), '4': (1-I_)*(I_*a + b*X)}
num = sp.expand(sp.prod([L[k] for k in '1234'])); den = sp.expand(sp.prod([L[k].subs(X, 1) for k in '1234']))
print('den = prod L_k(1) =', sp.factor(den))
hn = sp.expand(T**4 * num.subs(X, 1 + 1/T))          # = den * h(T)
c = [sp.expand(hn.coeff(T, 4 - i)) for i in range(5)]  # c[0] = den
assert sp.expand(c[0] - den) == 0
c1, c2, c3, c4 = [sp.together(ci/den) for ci in c[1:]]
# quadratic in T: (c2 - c1^2/4 - 2Z) T^2 + (c3 - c1 Z) T + (c4 - Z^2) = 0 ; discriminant = W^2
F = sp.expand((c3 - c1*Z)**2 - 4*(c2 - c1**2/4 - 2*Z)*(c4 - Z**2))
f = [sp.together(F.coeff(Z, 3 - i)) for i in range(4)]   # f[0] = 8
print('leading coefficient of the cubic:', sp.simplify(f[0]))
Z0 = sp.together(c2/2 - c1**2/8)
W0sq = sp.together(F.subs(Z, Z0))
# W0 = value of the discriminant's square root at the point oo+: T-coefficient matching gives W0 = +-(c3 - c1 Z0) - ... ; get it as sqrt
W0 = sp.sqrt(sp.factor(W0sq))
print('W0^2 factored:', sp.factor(W0sq))
pickle.dump(dict(c1=c1, c2=c2, c3=c3, c4=c4, f=f, Z0=Z0, W0sq=W0sq), open('s2_m4a_stage1.pkl', 'wb'))
print('stage 1 done', round(time.time() - t0), 's')
