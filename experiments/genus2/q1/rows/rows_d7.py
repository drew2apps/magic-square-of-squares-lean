"""Written by an AI model (g2), not read by a person.
Degree-7 genus-2 configurations (configs2: two, both of 'rows' type: the nine cells fall into the three row classes,
odd points 3 + 1 + 1 at the three row triple points).  Lemma C (b) with k = 3, 1, 1 and d = 7 forces, for each row i,
(s_{i,-1} : s_{i,0} : s_{i,1}) to be h_i * (conic parametrisation) o tau_i with tau_i a Moebius map.  Hence
x_i := u_i / beta (u_i = E + i alpha) is K(tau_i(t)), K the Klein V4-quotient P^1 -> P^1 branched over x = 0, 1, -1
(x + j = constant x square x common factor).  The magic-square relation u_-1 + u_1 = 2 u_0 gives
   K(tau_-1(t)) + K(tau_1(t)) = 2 K(tau_0(t))   identically in t.
Normalise tau_0 = id (reparametrisation).  Solve for tau_-1, tau_1 in PGL_2 (Singular over Q), then compute the
genus of every non-degenerate solution (ratgenus).  Control: tau_-1 = tau_1 = id gives alpha = 0 (degenerate line).
Also: this functional equation is necessary for ANY curve whose nine cells fall into the three row classes with
Moebius-degree Klein maps (it does not use the positions of the odd points)."""
import sys, itertools
sys.path.insert(0, '..'); sys.path.insert(0, '../families')
import sympy as sp
y, t = sp.symbols('y t')
mu = lambda Y: Y / (2 - Y)
K = lambda tau: mu(((tau**2 + 1) / (2 * tau))**2)
# check K: K, K+1, K-1 are squares times a common factor
tt = sp.symbols('tt')
for j in (-1, 0, 1):
    print('K +', j, '=', sp.factor(sp.together(K(tt) + j)))
a, b, c, d_, e, f, g, h = sp.symbols('a b c d e f g h')
tm1 = (a * t + b) / (c * t + d_)
tp1 = (e * t + f) / (g * t + h)
expr = sp.together(K(tm1) + K(tp1) - 2 * K(t))
num = sp.numer(expr)
P = sp.Poly(sp.expand(num), t)
eqs = [sp.expand(co) for co in P.coeffs()]
print('equations:', len(eqs), 'max degree', max(sp.Poly(q, a, b, c, d_, e, f, g, h).total_degree() for q in eqs))
from sage.all__sagemath_singular import PolynomialRing, QQ
R = PolynomialRing(QQ, 'a,b,c,d,e,f,g,h,z1,z2', order='degrevlex')
A, B, C, D, E, F, G, H, Z1, Z2 = R.gens()
loc = {'a': A, 'b': B, 'c': C, 'd': D, 'e': E, 'f': F, 'g': G, 'h': H}
Req = [R(sp.sstr(q).replace('d_', 'd')) if False else R(eval(sp.sstr(q).replace('**', '^').replace('^', '**').replace('d_', 'd'), {}, loc)) for q in eqs]
I = R.ideal(Req + [Z1 * (A * D - B * C) - 1, Z2 * (E * H - F * G) - 1])
print('dimension', I.dimension())
comps = I.minimal_associated_primes()
for Pm in comps:
    print('component:', Pm.gens()[:12], 'dim', Pm.dimension())
