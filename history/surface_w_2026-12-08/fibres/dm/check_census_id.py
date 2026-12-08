# Written with Claude (an AI model). The fibre F_tau of W is the census G1 system at the ratio (m, n) = (B, A),
# A = s1 + s2, B = s1 - s2: identities in Z[r, s, t] (sympy).
import sympy as sp
r, s, t = sp.symbols('r s t')
s1, s2 = r**2 - s**2, 2*r*s; A, B = s1 + s2, s1 - s2; N = s1**2 + s2**2; M = s1**2 - s2**2
C1 = A**2*t**2 + B**2; C2 = B**2*t**2 + A**2; C3 = N*(t**2+1) + 2*M*t; C4 = N*(t**2+1) - 2*M*t; Wt = t**2 + 1
m, n = B, A; S = m**2 + n**2
F0 = m**2 + n**2*t**2; F8 = n**2 + m**2*t**2; G4 = 2*S*(t**2+1); GL = G4 - 8*m*n*t; GU = G4 + 8*m*n*t
z = lambda e: sp.expand(e) == 0
assert z(F0 - C1) and z(F8 - C2) and z(G4 - 4*(r**2+s**2)**2*Wt) and z(GL - 4*C4) and z(GU - 4*C3)
assert z(S - 2*(r**2+s**2)**2) and z(N - (r**2+s**2)**2) and z(M - A*B)
print('F0 = C1, F8 = C2, G4 = 4(r^2+s^2)^2 Wt, GL = 4 C4, GU = 4 C3, m^2 + n^2 = 2 (r^2+s^2)^2: OK')
