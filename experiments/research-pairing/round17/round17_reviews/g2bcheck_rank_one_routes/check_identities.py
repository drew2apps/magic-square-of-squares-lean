"""Written by an AI model, not read by a person.

check_identities.py (hostile review of G2B; own sympy code, no import from the folder under review).
For each route: the two maps land on the SAME Weierstrass curve over Q(m, n) (same equation, not a twist), the
relation between the abscissas, the 2-descent / 2-isogeny classes, images of t = 0, 1, the section.
"""
from sympy import symbols, expand, factor, simplify, sqrt, Rational, together, cancel, Poly, diff
print('Written by an AI model, not read by a person.')
m, n, t, X, x, k = symbols('m n t X x k')
S = m**2 + n**2
F0 = m**2 + n**2*t**2; F8 = n**2 + m**2*t**2; F4 = 2*S*(t**2 + 1)
L = 2*(S*t**2 - 4*m*n*t + S); U = 2*(S*t**2 + 4*m*n*t + S)
ok = True
def chk(tag, e):
    global ok
    z = cancel(together(e)) == 0
    ok = ok and z
    print('%-100s %s' % (tag, z))

# ---- V / W general model  Y^2 = X (X + 2 S m^2)(X + 2 S n^2)
cub = lambda X_: X_*(X_ + 2*S*m**2)*(X_ + 2*S*n**2)
chk('VW: cubic(2 S n^2 t^2) = (2 S n^2 t)^2 F0 F4', cub(2*S*n**2*t**2) - (2*S*n**2*t)**2*F0*F4)
chk('VW: cubic(2 S m^2 t^2) = (2 S m^2 t)^2 F8 F4', cub(2*S*m**2*t**2) - (2*S*m**2*t)**2*F8*F4)
# small model, square type S = k^2: X = k^2 X', Y = k^3 Y': Y'^2 = X'(X' + 2m^2)(X' + 2n^2); X'(phi1) = 2 n^2 t^2
cubV = lambda X_: X_*(X_ + 2*m**2)*(X_ + 2*n**2)
chk('V: cubicV(2 n^2 t^2) * S = (2 n^2 t)^2 F0 F4   [so a rational point iff F0 F4 / S is a square]', cubV(2*n**2*t**2)*S - (2*n**2*t)**2*F0*F4)
chk('V: cubicV(2 m^2 t^2) * S = (2 m^2 t)^2 F8 F4', cubV(2*m**2*t**2)*S - (2*m**2*t)**2*F8*F4)
chk('V: X1 + 2m^2 = 2 F0;  X1 + 2n^2 = n^2 F4 / S', (2*n**2*t**2 + 2*m**2 - 2*F0)**2 + (2*n**2*t**2 + 2*n**2 - n**2*F4/S)**2)
chk('V: X2 + 2m^2 = m^2 F4 / S;  X2 + 2n^2 = 2 F8', (2*m**2*t**2 + 2*m**2 - m**2*F4/S)**2 + (2*m**2*t**2 + 2*n**2 - 2*F8)**2)
chk('V: G = (2n^2, 4 n^2 k) on the curve when k^2 = S', cubV(2*n**2) - (4*n**2)**2*S)
# small model twice-square: S = 2 k^2: X = 2S X' = 4k^2 X': Y'^2 = X'(X' + m^2)(X' + n^2)
cubW = lambda X_: X_*(X_ + m**2)*(X_ + n**2)
chk('W: cubicW(n^2 t^2) * 2S = (n^2 t)^2 F0 F4   [rational point iff F0 F4 / 2S is a square]', cubW(n**2*t**2)*2*S - (n**2*t)**2*F0*F4)
chk('W: cubicW(m^2 t^2) * 2S = (m^2 t)^2 F8 F4', cubW(m**2*t**2)*2*S - (m**2*t)**2*F8*F4)
chk('W: X1 + m^2 = F0, X1 + n^2 = n^2 F4/(2S); X2 + m^2 = m^2 F4/(2S), X2 + n^2 = F8',
    (n**2*t**2 + m**2 - F0)**2 + (n**2*t**2 + n**2 - n**2*F4/(2*S))**2 + (m**2*t**2 + m**2 - m**2*F4/(2*S))**2 + (m**2*t**2 + n**2 - F8)**2)
chk('W: G_W = (-S/2, k (m^2-n^2)/2) on curve when 2k^2 = S: cubicW(-S/2) = (S/2) ((m^2-n^2)/2)^2', cubW(-S/2) - (S/2)*((m**2 - n**2)/2)**2)
chk('W: G_W classes: X = -k^2, X + m^2 = (m^2-n^2)/2, X + n^2 = -(m^2-n^2)/2', (-S/2 + m**2 - (m**2 - n**2)/2)**2 + (-S/2 + n**2 + (m**2 - n**2)/2)**2)
chk('W: T4 = (mn, mn(m+n)) on curve', cubW(m*n) - (m*n*(m + n))**2)
# doubling T4: x(2P) = (x^2 - b)^2 / (4 y^2), b = m^2 n^2
chk('W: 2 T4 = (0,0)', ((m*n)**2 - m**2*n**2))

# ---- E+ general model
LUx = 4*(S**2*x**2 + (2*S**2 - 16*m**2*n**2)*x + S**2)
chk('L U = LU(t^2)', L*U - LUx.subs(x, t**2))
cubB = lambda X_: (X_ + m**2*S**2)*(X_**2 + (2*S**2 - 16*m**2*n**2)*n**2*X_ + S**4*n**4)
chk('E+: cubicB(n^2 S^2 t^2) = (S^2 n^2/2)^2 F0 L U', cubB(n**2*S**2*t**2) - (S**2*n**2/2)**2*F0*L*U)
chk('E+: t^6 cubicB(n^2 S^2/t^2) = (S^2 n^2/2)^2 F8 L U   [phi2 rational iff t^2 F8 LU square iff F8 LU square]', t**6*cubB(n**2*S**2/t**2) - (S**2*n**2/2)**2*F8*L*U)
chk('E+: alpha(phi1) = S^2 F0, alpha(phi2) = S^2 F8 / t^2', (n**2*S**2*t**2 + m**2*S**2 - S**2*F0)**2 + (n**2*S**2/t**2 + m**2*S**2 - S**2*F8/t**2)**2)
chk('E+: Q0 = (0, S^3 m n^2) on curve (general model)', cubB(0) - (S**3*m*n**2)**2)
discq = ((2*S**2 - 16*m**2*n**2)*n**2)**2 - 4*S**4*n**4
print('E+: disc of the quadratic factor =', factor(discq), ' (negative for m != n: one rational 2-torsion point)')
# ---- D
q = 2*(n**2*x + m**2)*(x + 1)*(S**2*x**2 + (2*S**2 - 16*m**2*n**2)*x + S**2)
chk('D: q(x) * 4S = F0 F4 LU (x = t^2)', q.subs(x, t**2)*4*S - F0*F4*LUx.subs(x, t**2))
chk('D: x^4 q(1/x) * 4S = F8 F4 LU', (x**4*q.subs(x, 1/x)*4*S).subs(x, t**2) - F8*F4*LUx.subs(x, t**2))
h = symbols('h')
P = Poly(expand(q.subs(x, -1 + h)), h)
c = [P.coeff_monomial(h**i) for i in range(5)]
A = c[1]
chk('D: q(-1) = 0 and A = q\'(-1) = 32 m^2 n^2 (m^2 - n^2)', c[0]**2 + (A - 32*m**2*n**2*(m**2 - n**2))**2)
W_ = lambda X_: X_**3 + c[2]*X_**2 + c[1]*c[3]*X_ + c[1]**2*c[4]
chk('D: Weierstrass(A/(x+1)) = (A/(x+1)^2)^2 q(x)', W_(A/(x + 1)) - (A/(x + 1)**2)**2*q)
X1 = A/(t**2 + 1); X2 = A/(1/t**2 + 1)
chk('D: X1 + X2 = A', X1 + X2 - A)
e1 = A/(-m**2/n**2 + 1)
chk('D: e1 = X(x = -m^2/n^2) is a root', W_(e1))
chk('D: X1 - e1 = A F0 / ((t^2+1)(m^2-n^2))', X1 - e1 - A*F0/((t**2 + 1)*(m**2 - n**2)))
chk('D: X2 - e1 = A F8 / ((t^2+1)(m^2-n^2))', X2 - e1 - A*F8/((t**2 + 1)*(m**2 - n**2)))
print('D: A/(m^2-n^2) =', factor(A/(m**2 - n**2)), ' => alpha(phi1) ~ 2 F0 (t^2+1) ~ F0 F4 / S;  alpha(T1) = W\'(e1) =', factor(diff(W_(X), X).subs(X, e1)))
print('# matches' if ok else '# DIFFERS')
