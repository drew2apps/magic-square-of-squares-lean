# Written by an AI model (z44), not read by a person.
# Checks that the four forms of tuple_descent.py are Kepler71's G1 cells c0, c8, 4*c2, 4*c6 (t = u/v).
from sympy import symbols, I, expand, simplify, conjugate
m, n, u, v = symbols('m n u v', real=True)
def N(z): return expand(z * conjugate(z))
g0 = m*v + I*n*u; g8 = n*v - I*m*u
gL = (m+n)*(u-v) + I*(m-n)*(u+v); gU = (m-n)*(u-v) + I*(m+n)*(u+v)
F4 = (m**2 + n**2)*(u**2 + v**2)/2
c0 = m**2*v**2 + n**2*u**2; c8 = n**2*v**2 + m**2*u**2
c2 = F4 - 2*m*n*u*v; c6 = F4 + 2*m*n*u*v
print(simplify(N(g0) - c0), simplify(N(g8) - c8), simplify(N(gL) - 4*c2), simplify(N(gU) - 4*c6))
