"""Written by an AI model (g2), not read by a person. Symbolic check of the identities used by diag6b.py
(s_c = sqrt(l_c) as independent symbols subject to s_c^2 = l_c(E, alpha, beta))."""
import sympy as sp
E, a, b = sp.symbols('E a b')
l = lambda i, j: E + i * a + j * b
S = {c: sp.Symbol('s_%d_%d' % c) for c in [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, 1), (1, -1)]}
sub = {S[c]: sp.sqrt(l(*c)) for c in S}
I = sp.I
P1, P1p = S[(-1, 0)] + I * S[(1, 0)], S[(-1, 0)] - I * S[(1, 0)]
P2, P2p = S[(0, -1)] + I * S[(0, 1)], S[(0, -1)] - I * S[(0, 1)]
P3, P3p = S[(-1, 1)] + I * S[(1, -1)], S[(-1, 1)] - I * S[(1, -1)]
F = 2 * E
chk = [sp.expand((P1 * P1p - F).subs(sub)), sp.expand((P2 * P2p - F).subs(sub)), sp.expand((P3 * P3p - F).subs(sub)),
       sp.expand((P1**2 + P1p**2 - P2**2 - P2p**2 - P3**2 - P3p**2).subs(sub)),
       sp.expand((4 * l(-1, -1) - (4 * F + (P1 + P1p)**2 + (P1 - P1p)**2 - (P3 + P3p)**2)).subs(sub))]
print('identities (all must be 0):', chk)
# negative control: the wrong constant 2F must fail
print('negative control (2F instead of 4F, must be non-zero):', sp.expand((4 * l(-1, -1) - (2 * F + (P1 + P1p)**2 + (P1 - P1p)**2 - (P3 + P3p)**2)).subs(sub)))
