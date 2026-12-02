"""REFG1B (AI model): missing quintic configuration #1 (T1 + T2 over (1:1:0), T over (0:1:0), T over (1:-1:0)),
after the hand reduction in refg1b.md: p1 = 0 (T1), p2 = oo (T2), p3 = 1, p4 = lam;
A = E - al = t^2 (t-q)^2, beta = t^2 (t-1)(t-lam), q^2 + 6q + 1 = 0, lam = q^2 (scaling kappa2 = 1);
E = (t-1) e(t), deg e <= 4;  conditions: e, e - D0, e + D0 const*square (D0 = t^2 (t-lam));
X1 = E + al = 2E - A divisible by (t - lam), x1 = X1/(t-lam); x1, x1 - D1, x1 + D1 const*square (D1 = t^2 (t-1)).
Necessary conditions for 'quartic = const*square' (vanish identically on k(s0 t^2 + s1 t + s2)^2)."""
import sympy as sp, time
t, q = sp.symbols('t q')
e = sp.symbols('e0:5')
lam = q**2
ep = sum(e[k] * t**k for k in range(5))
def sq(poly):
    P = sp.Poly(sp.expand(poly), t)
    g = [P.coeff_monomial(t**(4 - k)) for k in range(5)]   # g0 = coeff of t^4
    g0, g1, g2, g3, g4 = g
    return [g1*(4*g0*g2 - g1**2) - 8*g0**2*g3, (4*g0*g2 - g1**2)**2 - 64*g0**3*g4,
            g3*(4*g4*g2 - g3**2) - 8*g4**2*g1, (4*g4*g2 - g3**2)**2 - 64*g4**3*g0]
D0 = t**2 * (t - lam)
D1 = t**2 * (t - 1)
X1 = sp.expand(2 * (t - 1) * ep - t**2 * (t - q)**2)
x1, rem = sp.div(sp.Poly(X1, t), sp.Poly(t - lam, t))
eqs = [rem.as_expr()]
for f in (ep, ep - D0, ep + D0, x1.as_expr(), x1.as_expr() - D1, x1.as_expr() + D1):
    eqs += sq(f)
eqs = [sp.expand(x) for x in eqs] + [q**2 + 6*q + 1]
eqs = [x for x in eqs if x != 0]
t0 = time.time()
G = sp.groebner(eqs, *e, q, order='grevlex')
print('equations', len(eqs), '; Groebner basis over Q:', G.exprs if len(G.exprs) < 6 else '%d elements' % len(G.exprs), '; %.1f s' % (time.time() - t0))
