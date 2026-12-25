# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# R4/R5 at p = 3: the 3-scaled models of M4c and M4e are integral (Kraus: v3(c6/3^6) != 2) and have unit discriminant,
# so both have good reduction at 3. v3(rs(r^2-s^2) Wc) >= 3 for all (r, s) mod 27 with gcd(r, s, 3) = 1 (exhaustive).
# Written with Claude (an AI model), agent RANKSTONES. Tier D.
import sympy as sp
r, s = sp.symbols('r s')
Wc = 9*r**16 - 200*r**14*s**2 + 2012*r**12*s**4 - 8440*r**10*s**6 + 15542*r**8*s**8 - 8440*r**6*s**10 + 2012*r**4*s**12 - 200*r**2*s**14 + 9*s**16
f = sp.lambdify((r, s), r*s*(r - s)*(r + s)*Wc, 'math')
bad = [(x, y) for x in range(27) for y in range(27) if (x % 3 or y % 3) and int(f(x, y)) % 27 != 0]
print('residues mod 27 with v3(rs(r^2-s^2) Wc) < 3:', bad[:10], len(bad))
# v3 of Wc alone, for the record
g = sp.lambdify((r, s), Wc, 'math')
from collections import Counter
def v3(n):
    n = abs(int(n)); k = 0
    while n and n % 3 == 0: n //= 3; k += 1
    return k
print('v3(Wc) over residues mod 81:', Counter(min(v3(g(x, y)), 4) for x in range(81) for y in range(81) if (x % 3 or y % 3)))
