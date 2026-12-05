"""Written by an AI model (g2), not read by a person.
A natural infinite family of rational curves on the K3 quotient V_X, X = two rows of the grid (the cover of P^2 by
the square roots of the ratios of those six cell forms).  With u_i = E + i alpha, x = u_a / beta, y = u_b / beta
(rows a != b), k(V_X) = k(x, y)(sqrt((x+j)/(x+j')), sqrt((x+j)/(y+j'))), the invariants of
k(Et_x x Et_y) under (-1, -1), Et_x = k(x)(sqrt x, sqrt(x+1), sqrt(x-1)) (genus 1): V_X is birational to the Kummer
surface of Et x Et, Et ~ E: w^2 = x^3 - x (j = 1728).  Images of graphs of endomorphisms psi in Z[i] (and their
translates by 2-torsion) give the plane curves Gamma_psi,T = {(x, X(x))}, X(x) = x(psi P + T) (a Lattes map).
For psi of norm <= NMAX, T in E[2], each pair of rows (a, b) and both orders, compute the exact (b, r, genus) of the
components of V over Gamma (ratgenus.py, over Q(i)).  Also the pairs (psi1, psi2): {(x(psi1 Q), x(psi2 Q))}."""
import sympy as sp, sys, itertools
from ratgenus import invariants, birational, t
I = sp.I
x, w = sp.symbols('x w')
F = x**3 - x
def red(a):            # element of K[w]/(w^2 - F) as (A, B)
    return a
def mul(p, q):
    return (sp.cancel(p[0] * q[0] + p[1] * q[1] * F), sp.cancel(p[0] * q[1] + p[1] * q[0]))
def inv(p):
    den = sp.cancel(p[0]**2 - p[1]**2 * F)
    return (sp.cancel(p[0] / den), sp.cancel(-p[1] / den))
def sub(p, q): return (sp.cancel(p[0] - q[0]), sp.cancel(p[1] - q[1]))
def add_pts(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    dx = sub(x2, x1)
    if dx == (0, 0):
        if sub(y2, y1) == (0, 0):
            # doubling: lam = (3 x1^2 - 1) / (2 y1)
            num = sub(mul(mul((3, 0), x1), x1), (1, 0))
            lam = mul(num, inv(mul((2, 0), y1)))
        else:
            return None
    else:
        lam = mul(sub(y2, y1), inv(dx))
    x3 = sub(sub(mul(lam, lam), x1), x2)
    y3 = sub(mul(lam, sub(x1, x3)), y1)
    return (x3, y3)
def neg(P): return None if P is None else (P[0], (sp.cancel(-P[1][0]), sp.cancel(-P[1][1])))
def mult(n, P):
    if n < 0: return neg(mult(-n, P))
    R = None; Q = P
    while n:
        if n & 1: R = add_pts(R, Q)
        Q = add_pts(Q, Q); n >>= 1
    return R
P = ((x, 0), (0, 1))
iP = ((-x, 0), (0, I))
def X_psi(a, b):
    R = add_pts(mult(a, P), mult(b, iP))
    if R is None: return None
    assert sp.simplify(R[0][1]) == 0
    return sp.factor(R[0][0], extension=I)
T2 = {'O': lambda X: X, '(0,0)': lambda X: -1 / X, '(1,0)': lambda X: (X + 1) / (X - 1), '(-1,0)': lambda X: (1 - X) / (1 + X)}
# check translation formulas: x(Q + (0,0)) = -1/x(Q) etc. on y^2 = x^3 - x (verified below numerically)
def curve_phi(rows, X):
    a, b = rows
    # u_a = x, u_b = X(x), beta = 1, u_i = E + i alpha
    al = (x - X) / (a - b); E = x - a * al
    return [sp.sympify(E).subs(x, t), sp.sympify(al).subs(x, t), sp.Integer(1)]
if __name__ == '__main__':
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    # check translation formulas against point addition
    for name, Tpt in (('(0,0)', (0, 0)), ('(1,0)', (1, 0)), ('(-1,0)', (-1, 0))):
        Q = add_pts(P, ((sp.Integer(Tpt[0]), 0), (0, 0)))
        assert sp.simplify(Q[0][0] - T2[name](x)) == 0, name
    print('Written by an AI model (g2), not read by a person. Output of kummer_rows.py NMAX=%d' % NMAX)
    psis = [(a, b) for a in range(-4, 5) for b in range(0, 5) if 0 < a * a + b * b <= NMAX and (b > 0 or a > 0)]
    # up to units: psi ~ i psi ~ -psi; X_{-psi} = X_psi, X_{i psi}(x) = -X_psi(x) (kept: it changes the curve)
    seen = set(); best = None
    for (a, b) in psis:
        Xp = X_psi(a, b)
        for Tn, Tf in T2.items():
            Xt = sp.factor(sp.cancel(Tf(Xp)), extension=I)
            for rows in ((-1, 1), (0, 1), (1, 0), (0, -1), (-1, 0), (1, -1)):
                phi = curve_phi(rows, Xt)
                inv_ = invariants(phi, ext=I)
                if inv_ is None:
                    res = 'cell line'
                else:
                    res = '%s' % inv_
                    if best is None or inv_['genus'] < best[0]: best = (inv_['genus'], (a, b), Tn, rows)
                print('psi = %d+%di (N=%d), T = %-6s rows %-8s: %s' % (a, b, a*a+b*b, Tn, rows, res)); sys.stdout.flush()
    print('smallest genus in the family:', best)
