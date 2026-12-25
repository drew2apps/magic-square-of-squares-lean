# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Is the trace P + P^conj divisible by 2 in M4a^{ab}(Q), uniformly? 2-descent test: x - e must be a square for each
# root e of the cubic (over the field of e). Written with Claude (an AI model), agent RANKSTONES. Tier D (sympy).
import sympy as sp, pickle, time
t0 = time.time()
r, s, x = sp.symbols('r s x'); I_ = sp.I
models = pickle.load(open('inputs/models46.pkl', 'rb'))
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s
A4, A6 = models['M4a']; A = sp.expand(A4*(a*b)**2); B = sp.expand(A6*(a*b)**3)
cub = sp.Poly(x**3 + A*x + B, x)
fl = sp.factor_list(cub.as_expr(), x)
print('cubic over Q(r,s):', [(sp.degree(g, x), m) for g, m in fl[1]], round(time.time()-t0), 's', flush=True)
lin = [g for g, m in fl[1] if sp.degree(g, x) == 1][0]
e0 = sp.solve(lin, x)[0]; print('e0 =', sp.factor(e0), flush=True)
n, dn = pickle.load(open('s2_m4a_stage3.pkl', 'rb'))['plus']
q = sp.factor(sp.together(n/dn - e0))
print('x(P+P^conj) - e0 =', q, round(time.time()-t0), 's', flush=True)
quad = sp.factor(sp.cancel(cub.as_expr() / lin), extension=I_)
print('quadratic factor over Q(i):', quad, round(time.time()-t0), 's', flush=True)
e1 = sp.expand(6*r**12 + 72*I_*r**11*s - 108*r**10*s**2 - 360*I_*r**9*s**3 + 666*r**8*s**4 - 432*I_*r**7*s**5 - 1512*r**6*s**6 + 432*I_*r**5*s**7 + 666*r**4*s**8 + 360*I_*r**3*s**9 - 108*r**2*s**10 - 72*I_*r*s**11 + 6*s**12)
assert sp.expand(cub.as_expr().subs(x, e1)) == 0
num1 = sp.expand(n - e1*dn)
q1 = sp.factor(num1, extension=I_)
print('numerator of x(P+P^conj) - e1 =', q1, ' denominator', sp.factor(dn), round(time.time()-t0), 's', flush=True)
