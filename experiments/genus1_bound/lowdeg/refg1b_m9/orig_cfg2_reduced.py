"""REFG1B (AI model): missing quintic configuration #2 (T1 over (1:1:0) with odd line (-1,0); T2 over (1:1:0) with odd
lines (-1,-1),(-1,1); T over (0:1:0); T over (1:-1:0)), hand reduction (refg1b.md): p1 = 0 (T1), p2 = oo (T2),
p3 = 1, p4 = lam.  Line (-1,0): order >= 3 at p1, >= 2 at p2 => A = E - al = k t^3, mu1 = 2, mu2 = 1;
A -+ B = k_-+ t^2 (t -+ q_-+)^2 ... => (normalising k_- = 1) A - B = t^2 (t-q)^2, A + B = -t^2 (t+q)^2, A = -2q t^3,
B = -t^2 (t^2 + q^2); B(1) = B(lam) = 0 => lam = -1, q^2 = -1.
E = (t-1) e(t); e - j*(B/(t-1)) const*square for j = -1,0,1 (B/(t-1) = -t^2 (t+1));
X1 = 2E - A divisible by (t+1); x1 = X1/(t+1); x1 + j*(B/(t+1)) const*square (B/(t+1) = -t^2 (t-1))."""
import sympy as sp, time
t, q = sp.symbols('t q')
e = sp.symbols('e0:5')
ep = sum(e[k] * t**k for k in range(5))
def sq(poly):
    P = sp.Poly(sp.expand(poly), t)
    g = [P.coeff_monomial(t**(4 - k)) for k in range(5)]
    g0, g1, g2, g3, g4 = g
    return [g1*(4*g0*g2 - g1**2) - 8*g0**2*g3, (4*g0*g2 - g1**2)**2 - 64*g0**3*g4,
            g3*(4*g4*g2 - g3**2) - 8*g4**2*g1, (4*g4*g2 - g3**2)**2 - 64*g4**3*g0]
A = -2*q*t**3
B = -t**2*(t**2 + q**2)
lam = -1
Bq = sp.expand(-t**2*(t + 1))                 # B/(t-1) when q^2 = -1
X1 = sp.expand(2*(t - 1)*ep - A)
x1, rem = sp.div(sp.Poly(X1, t), sp.Poly(t - lam, t))
Bq1 = sp.expand(-t**2*(t - 1))                # B/(t+1)
eqs = [rem.as_expr()]
for jj in (-1, 0, 1):
    eqs += sq(ep + jj*Bq)
    eqs += sq(x1.as_expr() + jj*Bq1)
eqs = [sp.expand(x) for x in eqs] + [q**2 + 1]
# sanity: B/(t-1) identity under q^2 = -1
assert sp.rem(sp.expand(B - (t - 1)*Bq), q**2 + 1, q) == 0
eqs = [x for x in eqs if x != 0]
t0 = time.time()
G = sp.groebner(eqs, *e, q, order='grevlex')
print('config #2 reduced: equations', len(eqs), '; Groebner basis over Q:', G.exprs if len(G.exprs) < 6 else '%d elements' % len(G.exprs), '; %.1f s' % (time.time() - t0))
