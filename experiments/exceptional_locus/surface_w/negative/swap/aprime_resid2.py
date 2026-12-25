# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC: density of sigma on which the uniform elementary conditions of the repository do NOT exclude e = 1
# (A'(sigma)): Prop L [T': (|ab|/p) = 1 for all p = 1 mod 4 dividing s1 s2 N W], (D1) [every p = 5 mod 8 divides
# s1 to an even power], and parity for Theorem A'-1 [w(E_m) = -1, m = s1 s2]. W only trial-divided by primes < 2*10^4
# (so T' here is an upper bound). Fibre parameter sigma = r + si, primitive, r - s odd.
import random, sys, math
from sympy import factorint, primerange
SP = list(primerange(3, 20000))
def fac(nums):
    f = {}
    for x in nums:
        for pr, e in factorint(abs(x)).items(): f[pr] = f.get(pr, 0) + e
    return f
leg = lambda a, p: pow(a % p, (p - 1)//2, p) == 1
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
for X in [300, 10**3, 10**4, 10**5, 10**6]:
    n = cT = cTD = cTDw = 0
    while n < 3000:
        r = random.randrange(2, X); s = random.randrange(1, r)
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
        n += 1
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; ab = abs(a*b); N = r*r + s*s
        W = s1**8 + 14*s1**4*s2**4 + s2**8
        bad = set(fac([r - s, r + s, 2, r, s, N]))
        bad |= {p for p in SP if W % p == 0}
        T = all(leg(ab, p) for p in bad if p % 4 == 1 and ab % p)
        if not T: continue
        cT += 1
        f1 = fac([r - s, r + s])
        D1 = all(e % 2 == 0 for p, e in f1.items() if p % 8 == 5)
        if not D1: continue
        cTD += 1
        c = 1
        for p, e in fac([2, r, s, r - s, r + s]).items():
            if e % 2: c *= p
        if c % 8 not in (1, 2, 3): cTDw += 1
    print(f"r < {X:>8}: n={n}  T' {cT/n:.4f}   T'&(D1) {cTD/n:.4f}   T'&(D1)&w(E_m)=-1 {cTDw/n:.4f}", flush=True)
