# Written with Claude (an AI model). Tier D. Why E'_1234 is blind on the class ef = 1: G^(-2) always has the points
# x = -Q1, -Q2 (Q1,2 = N^4 -+ 2 m ab); check they are of infinite order on random fibres.
import sys, random
sys.path.insert(0, '.')
from qiq_lib import *
random.seed(4)
inf = tot = 0
for it in range(300):
    while True:
        r, s = random.randint(2, 1000), random.randint(1, 999)
        if r > s and (r - s) % 2 and gcd(r, s) == 1: break
    T = fibre_data(r, s); a, b, m, N = T['a'], T['b'], T['m'], T['N']
    A2 = 2*a*a*b*b; A4 = N**8 - 4*m*m*a*a*b*b
    # G^(-2): -2 y^2 = x(x^2 + A2 x + A4)  <=>  Y^2 = X(X^2 - 2 A2 X + 4 A4) with X = -2x, Y = 4y... use twist model
    E = pari.ellinit([0, -2*A2, 0, 4*A4, 0])
    Q1 = N**4 - 2*m*a*b
    X = 2*Q1                     # x = -Q1 -> X = -2x = 2 Q1
    P = [X, None]
    rhs = X**3 - 2*A2*X**2 + 4*A4*X
    Y = int(pari.sqrtint(rhs)) if rhs >= 0 else None
    assert Y is not None and Y*Y == rhs, (r, s)
    tot += 1
    if int(pari.ellorder(E, [X, Y])) == 0: inf += 1
print('fibres', tot, 'point x = -Q1 on G^(-2) lies on the curve: all; of infinite order on', inf)
