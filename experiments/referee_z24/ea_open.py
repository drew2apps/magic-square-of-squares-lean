"""Written by an AI model (z24), not read by a person.
Rank bounds (PARI ellrank, bounds only) of E_a: y^2 = 2S(T+1)(n^2 T + m^2)(m^2 T + n^2), S = m^2+n^2
(= f0*g4*f8 of G1_FULL_SYSTEM.md Result 3, w = T) at the nine open ratios and their partners."""
import cypari2
from math import gcd
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9, silent=True)
OPEN = [(195,28), (223,167), (440,279), (609,200), (627,364), (719,161), (809,409), (861,620), (991,263)]
def partner(m, n):
    a, b = m + n, m - n
    g = gcd(a, b); return (a // g, b // g)
X = pari('x')
for m, n in OPEN:
    for (mm, nn) in ((m, n), partner(m, n)):
        S = mm*mm + nn*nn
        h = 2*S*(X + 1)*(nn*nn*X + mm*mm)*(mm*mm*X + nn*nn)
        E = pari.ellinit(pari.ellfromeqn(pari('y')**2 - h))
        E = pari.ellinit(pari.ellminimalmodel(E))
        r = pari.ellrank(E)
        print('(%d,%d)%s E_a rank bounds [%d,%d]' % (mm, nn, '' if (mm, nn) == (m, n) else ' (partner)', int(r[0]), int(r[1])))
