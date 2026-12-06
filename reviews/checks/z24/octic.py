"""Written by an AI model (z24), not read by a person. Cross nodes {0,8} x {L,U}: x-coordinates are roots of m^8+14m^4n^4+n^8."""
import itertools, sympy as sp
m, n, u, v = sp.symbols('m n u v'); I = sp.I
F = {'0+': m*v + I*n*u, '0-': m*v - I*n*u, '8+': n*v + I*m*u, '8-': n*v - I*m*u,
     'L+': (m+n)*(u-v) + I*(m-n)*(u+v), 'L-': (m+n)*(u-v) - I*(m-n)*(u+v),
     'U+': (m-n)*(u-v) + I*(m+n)*(u+v), 'U-': (m-n)*(u-v) - I*(m+n)*(u+v)}
oct_ = sp.Poly(m**8 + 14*m**4 + 1, m, domain='QQ_I')
ok = True
for a in ['0+', '0-', '8+', '8-']:
    for b in ['L+', 'L-', 'U+', 'U-']:
        Pa, Pb = sp.Poly(F[a], u, v), sp.Poly(F[b], u, v)
        r = sp.expand(Pa.coeff_monomial(u)*Pb.coeff_monomial(v) - Pa.coeff_monomial(v)*Pb.coeff_monomial(u))
        q = sp.Poly(r.subs(n, 1), m, domain='QQ_I')
        rem = oct_.rem(q)
        ok &= rem.is_zero and q.degree() == 2
print('all 16 cross-pair resultants are quadratics dividing m^8 + 14 m^4 + 1 over Q(i):', ok)
