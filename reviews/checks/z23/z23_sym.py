"""Written by an AI model (z23), not read by a person.
Symbolic checks (sympy): exchange symmetry (m,n) <-> (u,v) of the five forms; the partner map
(m,n,u,v) -> (m+n, m-n, u+v, u-v): F0 -> L, F8 -> U, L -> 16 F0, U -> 16 F8, F4 -> 4 F4; L + U = 2 F4;
F0 + F8 = F4/2; the Gaussian forms under the partner map (gamma0' = gammaL, gamma8' = conj(gammaU),
gammaL' = 4*i*?...); norms of the Gaussian forms; Lemma C1's identities (own derivation, not laws_check's code)."""
import sympy as sp
m, n, u, v = sp.symbols('m n u v', integer=True)
I = sp.I
def forms(m, n, u, v):
    C = m**2 + n**2
    F0 = m**2*v**2 + n**2*u**2; F8 = n**2*v**2 + m**2*u**2
    L = 2*C*(u**2 + v**2) - 8*m*n*u*v; U = 2*C*(u**2 + v**2) + 8*m*n*u*v
    F4 = 2*C*(u**2 + v**2)
    return [F0, F8, L, U, F4]
def gforms(m, n, u, v):
    return [m*v + I*n*u, n*v - I*m*u, (m+n)*(u-v) + I*(m-n)*(u+v), (m-n)*(u-v) + I*(m+n)*(u+v), (1+I)*(m+I*n)*(u+I*v)]
f = forms(m, n, u, v); g = gforms(m, n, u, v)
z = lambda e: sp.expand(e) == 0
out = {}
out['norms of the Gaussian forms = F0, F8, L, U, F4'] = all(z(sp.expand(gj*sp.conjugate(gj)) - fj) for gj, fj in zip(g, f))
fe = forms(u, v, m, n)
out['exchange (m,n)<->(u,v) fixes F0, F8, L, U, F4'] = all(z(a - b) for a, b in zip(f, fe))
fp = forms(m+n, m-n, u+v, u-v)
F0, F8, L, U, F4 = f
out['partner: F0->L, F8->U, L->16F0, U->16F8, F4->4F4'] = [z(fp[0]-L), z(fp[1]-U), z(fp[2]-16*F0), z(fp[3]-16*F8), z(fp[4]-4*F4)]
out['L + U = 2 F4, F0 + F8 = F4/2'] = [z(L + U - 2*F4), z(F0 + F8 - F4/2)]
gp = gforms(m+n, m-n, u+v, u-v)
out["gamma0' = gammaL, gamma8' = conj(gammaU) (real m,n,u,v)"] = [z(gp[0] - g[2]), z(gp[1] - sp.conjugate(g[3]))]
out["gammaL' = 4i*conj(gamma0)? , gammaU' = ?"] = [sp.expand(gp[2]), sp.expand(gp[3])]  # expected 4*gamma0, 4*conj(gamma8)
# Lemma C1 (own check): with f0^2 = F0, f8^2 = F8 symbolic, reduce
f0, f8 = sp.symbols('f0 f8')
A, C = m**2 - n**2, m**2 + n**2
gg = m*n*(u**2 + v**2); k = m*n*(u**2 - v**2); w = f0*f8
def red(e):
    e = sp.expand(e)
    e = sp.rem(e, f0**2 - F0, f0); e = sp.rem(sp.expand(e), f8**2 - F8, f8)
    return sp.expand(e)
X = (w + gg)*(w + k)/(u*v)**2
Y2 = X*(X - A**2)*(X - C**2)
out['C1: (w+g)(w+k) = u^2 (m f0 + n f8)^2'] = red((w+gg)*(w+k) - u**2*(m*f0 + n*f8)**2) == 0
out['C1: x - A^2 = 2mn u^2 (w+g)/(uv)^2'] = red(sp.numer(sp.together(X - A**2 - 2*m*n*u**2*(w+gg)/(u*v)**2))) == 0
out['C1: x - C^2 = 2mn u^2 (w+k)/(uv)^2'] = red(sp.numer(sp.together(X - C**2 - 2*m*n*u**2*(w+k)/(u*v)**2))) == 0
yy = (2*m*n)*u**4*(m*f0 + n*f8)**2/(u*v)**3   # candidate y, from the product of the three factors
out['C1: y^2 = x(x-A^2)(x-C^2) with y = 2mn u^4 (m f0+n f8)^2/(uv)^3'] = red(sp.numer(sp.together(Y2 - yy**2))) == 0
out['gamma0*gamma8 = g - i A u v'] = z(g[0]*g[1] - (gg - I*A*u*v))
for k_, v_ in out.items(): print(k_, ':', v_)
ok = all((all(x) if isinstance(x, list) else x) for k, x in out.items() if not k.startswith("gammaL'"))
ok &= sp.expand(out["gammaL' = 4i*conj(gamma0)? , gammaU' = ?"][0] - 4*g[0]) == 0 and sp.expand(out["gammaL' = 4i*conj(gamma0)? , gammaU' = ?"][1] - 4*sp.conjugate(g[1])) == 0
print('# matches' if ok else '# DIFFERS')
