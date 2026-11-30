"""Written by an AI model (z43), not read by a person.
sympy check of the bridge identities proposed in LEAN_TARGETS_LOCAL_STEP.md:
  gm (gm (P0 m n u v) (cj (P8 m n u v))) (u^2+v^2, 0) = Vb m n u v
  Vb = RHS of SecondDescentIdentities.coords_quartic_b
  2S(u^2+v^2) = w^2 and d0*P0, d8*P8 Gaussian squares => d0*d8*2S*Vb is a Gaussian square (numeric spot check
  at the degenerate points of (195,28), (440,279)).  Usage: python3 -I vb_check.py"""
import sympy as sp
m, n, u, v = sp.symbols('m n u v', integer=True)
def gm(p, q): return (p[0]*q[0] - p[1]*q[1], p[0]*q[1] + p[1]*q[0])
def cj(p): return (p[0], -p[1])
P0 = (m*v, n*u); P8 = (n*v, m*u)
lhs = gm(gm(P0, cj(P8)), (u**2 + v**2, 0))
Vb = (m*n*(u**2 + v**2)**2, -(m**2 - n**2)*u*v*(u**2 + v**2))
coords = ((m*n)*v**4 - (-2*m*n)*u**2*v**2 + (m*n)*u**4, -((m**2 - n**2)*u*v**3) + (n**2 - m**2)*u**3*v)
print('gm-form == Vb:', all(sp.expand(a - b) == 0 for a, b in zip(lhs, Vb)))
print('Vb == coords_quartic_b RHS:', all(sp.expand(a - b) == 0 for a, b in zip(Vb, coords)))
# Q_b(s) = mn + (m^2-n^2)s - 2mn s^2 + (n^2-m^2)s^3 + mn s^4 at s = -i u/v, times v^4
I = sp.I; s = -I*u/v
Qb = m*n + (m**2 - n**2)*s - 2*m*n*s**2 + (n**2 - m**2)*s**3 + m*n*s**4
print('v^4 Q_b(-iu/v) == Vb.1 + i Vb.2:', sp.simplify(sp.expand(v**4*Qb) - (Vb[0] + I*Vb[1])) == 0)
