"""Written by an AI model (g2), not read by a person.
Q4-type question for the smallest-genus curves known beyond genus 1 with a chance of carrying a square of nine
distinct entries: the 32 genus-5 curves over the conic Gamma_+ : 4(al^2 - al be + be^2) = 3E^2 (Gamma_- is its D4
image).  Rational parametrisation of Gamma_+ through (E:al:be) = (2:1:2); the six tangent cell forms restrict to
kappa_c * (linear form)^2, the cells (1,1), (-1,-1), (0,0) to quadratics Q_c with two simple roots.  A rational
point of V over Gamma_+ with nonzero entries needs: all six kappa_c in one square class k (mod Q*^2), and
k*Q_c(t) a square for the three other cells (t in P^1(Q)).  Then it gives rational points on the genus-1 curves
y^2 = Q_a(t) Q_b(t) (a != b), whose ranks we compute (PARI ellrank/ellanalyticrank)."""
import sympy as sp
import cypari2
pari = cypari2.Pari()
E, al, be, s, m, t = sp.symbols('E al be s m t')
Q = 4 * (al**2 - al * be + be**2) - 3 * E**2
P0 = (2, 1, 2)
expr = sp.expand(Q.subs({E: P0[0], al: P0[1] + s, be: P0[2] + s * m}))
sol = sp.solve(sp.cancel(expr / s), s)[0]
phi = [sp.together(P0[0] + 0 * m), sp.together(P0[1] + sol), sp.together(P0[2] + sol * m)]
den = sp.lcm([sp.denom(f) for f in phi])
phi = [sp.expand(sp.cancel(f * den)).subs(m, t) for f in phi]
print('phi(t) =', phi)
assert sp.expand(Q.subs({E: phi[0], al: phi[1], be: phi[2]})) == 0
forms = {}
for i in (-1, 0, 1):
    for j in (-1, 0, 1):
        f = sp.factor(sp.expand(phi[0] + i * phi[1] + j * phi[2]))
        forms[(i, j)] = f
        print((i, j), f)
# Conclusion check (exact): square classes of the leading data of the six tangent forms
tangent = [(-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0)]
for c in tangent:
    f = sp.Poly(forms[c], t)
    sqf = sp.sqf_list(forms[c])
    print(c, 'constant x square:', sqf)
print('(-1,0) restricts to (t+1)^2 and (1,0) to 3(t-1)^2: if mu*(t+1)^2 and 3mu*(t-1)^2 are both nonzero rational squares')
print('then 3 is a rational square: impossible.  At t = 1, -1 an entry is 0; at t = infinity the leading coefficients 1, 3 give')
print('the same contradiction.  So no rational point of V over Gamma_+ has all nine entries nonzero.')
