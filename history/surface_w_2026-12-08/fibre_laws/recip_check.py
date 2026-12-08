# Written with Claude (an AI model). Automatic relations among the conditions (reciprocity): for every unknown q of
# the B-system, Jacobi (q/N) = (q/W) = 1; for the A-system (q | ab), (q/N) = 1 iff q = +-1 mod 16, and (q/W) = 1.
import sys
from math import gcd
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import lawcrit as L
import cypari2; P = cypari2.Pari()
jac = lambda a, n: int(P.kronecker(a, n))
nb = fb = na = fa = fw = 0
for r in range(2, 120):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; W = L.octic(s1, s2)
        for q in set(L.primes_of(s1) + L.primes_of(s2)):
            if q % 8 in (1, 7):
                nb += 1; fb += (jac(q, N) != 1) or (jac(q, W) != 1)
        for q in L.primes_of(a*b):
            na += 1; fa += (jac(q, N) == 1) != (q % 16 in (1, 15)); fw += jac(q, W) != 1
print('B unknowns: (q/N) = (q/W) = 1 tested', nb, 'failures', fb, '| A unknowns: (q/N) = 1 iff q = +-1 mod 16 tested', na, 'failures', fa, '| (q/W) = 1 failures', fw)
