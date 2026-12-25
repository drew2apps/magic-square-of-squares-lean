# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S2 for M4a, stage 2: map the point oo+ - oo- to the closed-form model M4a^{ab}, then P + P^conj (on M4a^{ab}(Q)) and
# P - P^conj (on M4a^{-ab}(Q)); x-coordinates in lowest terms. Written with Claude (an AI model), agent RANKSTONES. Tier D.
import sympy as sp, pickle, time
t0 = time.time()
r, s, Z = sp.symbols('r s Z'); I_ = sp.I
d = pickle.load(open('s2_m4a_stage1.pkl', 'rb')); models = pickle.load(open('inputs/models46.pkl', 'rb'))
f = d['f']; Z0 = d['Z0']; W0sq = d['W0sq']; c1, c2, c3, c4 = d['c1'], d['c2'], d['c3'], d['c4']
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s
assert sp.simplify(f[0] + 8) == 0
# W^2 = -8 Z^3 + f1 Z^2 + f2 Z + f3 ; u = -2Z: W^2 = u^3 + (f1/4) u^2 - (f2/2) u + f3 ; v = u + f1/12
e2, e1, e0 = f[1]/4, -f[2]/2, f[3]
p = sp.together(e1 - e2**2/3); q = sp.together(e0 - e1*e2/3 + 2*e2**3/27)
v0 = sp.together(-2*Z0 + e2/3)
def sqrt_exact(e):
    n, dn = sp.fraction(sp.factor(e))
    def half(x):
        c, fl = sp.factor_list(x)
        assert all(m % 2 == 0 for _, m in fl), fl
        cs = sp.sqrt(c); assert cs.is_rational or (cs**2 == c and not cs.has(sp.sqrt)), c
        return cs*sp.prod([g**(m//2) for g, m in fl])
    return half(n)/half(dn)
W0 = sqrt_exact(W0sq)
A4, A6 = models['M4a']; Acf = sp.expand(A4*(a*b)**2); Bcf = sp.expand(A6*(a*b)**3)
mu = 6*(r + I_*s)**2*a*b        # mu^2 = (Bcf/Acf)/(q/p) = 36 (r+is)^4 (ab)^2 since R16 = O8*conj(O8) (first run)
mu2 = sp.expand(mu**2)
assert sp.expand(sp.numer(sp.together(Acf - mu2**2*p))) == 0 and sp.expand(sp.numer(sp.together(Bcf - mu2**3*q))) == 0
print('mu = 6 (r+is)^2 ab verified', round(time.time()-t0), 's', flush=True)
print('mu =', mu, flush=True)
x1 = sp.factor(sp.together(mu2*v0)); y1 = sp.factor(sp.together(mu**3*W0))
print('x1 =', x1, '\ny1 =', y1, flush=True)
chk = sp.expand(sp.numer(sp.together(y1**2 - (x1**3 + Acf*x1 + Bcf))))
print('on curve:', chk == 0, round(time.time()-t0), 's', flush=True)
pickle.dump(dict(x1=x1, y1=y1, mu=mu), open('s2_m4a_stage2.pkl', 'wb'))
def reim(e):
    e = sp.together(e); n, dn = sp.fraction(e); dc = sp.expand(dn.subs(I_, -I_)) if dn.has(I_) else 1
    n = sp.expand(n*dc); dn = sp.expand(dn*dc)
    assert not dn.has(I_)
    nr = sp.expand((n + n.subs(I_, -I_))/2); ni = sp.expand((n - n.subs(I_, -I_))/(2*I_))
    return nr, ni, dn
xr, xi, xd = reim(x1); yr, yi, yd = reim(y1)
print('re/im split done', round(time.time()-t0), 's', flush=True)
xp = sp.cancel((yi*xd/(yd*xi))**2 - 2*xr/xd)     # x(P + P^conj) on M4a^{ab}
xm = sp.cancel((yr*xd/(yd*xi))**2 + 2*xr/xd)     # x-coordinate of the image of P - P^conj on M4a^{-ab}
out = {}
for nm, e in (('plus', xp), ('minus', xm)):
    n, dn = sp.fraction(e)
    out[nm] = (n, dn)
    print(nm, 'denominator =', sp.factor(dn), flush=True)
    print(nm, 'numerator degree', sp.Poly(n, r, s).total_degree(), flush=True)
pickle.dump(out, open('s2_m4a_stage3.pkl', 'wb'))
print('done', round(time.time()-t0), 's')
