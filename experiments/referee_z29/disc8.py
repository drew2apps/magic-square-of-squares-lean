# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person.
The 8 linear forms gamma_j, conj(gamma_j) (j = 0, 8, L, U) over Q(i): product of the 28 pairwise determinants
(resultants of two linear forms in u, v), factored. Good prime <=> p does not divide it (and p odd)."""
from sympy import symbols, I, expand, factor, conjugate, Matrix, Poly, prod, factor_list
m, n = symbols('m n', positive=True)
def lin(re_u, im_u, re_v, im_v): return (re_u + I*im_u, re_v + I*im_v)
# gamma = alpha u + beta v
g0 = lin(0, n, m, 0); g8 = lin(0, -m, n, 0)
gL = lin(m + n, m - n, -(m + n), m - n); gU = lin(m - n, m + n, -(m - n), m + n)
cj = lambda g: (g[0].subs(I, -I), g[1].subs(I, -I))
F = [g0, cj(g0), g8, cj(g8), gL, cj(gL), gU, cj(gU)]
dets = []
for a in range(8):
    for b in range(a + 1, 8):
        dets.append(expand(F[a][0]*F[b][1] - F[a][1]*F[b][0]))
D = expand(prod(dets))
fl = factor_list(D); print(fl)
from sympy import expand as _e
A_ = (m**2 + n**2)**2; B_ = 2*m*n*(m**2 - n**2)
ok = fl[0] == -2**24 and all(e == 4 for _, e in fl[1]) and _e((A_ - B_)*(A_ + B_) - (m**8 + 14*m**4*n**4 + n**8)) == 0 and len(fl[1]) == 7
# check: conj pairs of forms: norms equal F0.. as in THEOREM_E
u, v = symbols('u v')
for g, name, want in ((g0, 'F0', m**2*v**2 + n**2*u**2), (g8, 'F8', n**2*v**2 + m**2*u**2),
                      (gL, 'L', (m+n)**2*(u-v)**2 + (m-n)**2*(u+v)**2), (gU, 'U', (m-n)**2*(u-v)**2 + (m+n)**2*(u+v)**2)):
    z = expand(g[0]*u + g[1]*v); N = expand(z*z.subs(I, -I))
    print(name, expand(N - want) == 0)
print('# matches' if ok else '# DIFFERS')
