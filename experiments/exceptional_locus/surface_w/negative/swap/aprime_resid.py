# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Density of the elementary A' residual on F_sigma (wildC): sigma = p + qi primitive, p > q > 0, p - q odd.
# (D1) [push2_aprime]: e = 1 at a non-degenerate point of F_sigma needs every prime = 5 (mod 8) to divide p^2 - q^2
# to an even power.  Theorem A'-1 needs rank E_m = 0 (m = 2pq(p^2-q^2)), possible only if w(E_m) = +1,
# i.e. core(m) = 1, 2, 3 (mod 8).  Residual upper bound R = {(D1) passes and w(E_m) = -1}.
import random, sys, math
from sympy import factorint
def core_and_fac(nums):
    f = {}
    for x in nums:
        for pr, e in factorint(abs(x)).items(): f[pr] = f.get(pr,0) + e
    c = 1
    for pr, e in f.items():
        if e % 2: c *= pr
    return c, f
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
for X in [10**3, 10**4, 10**5, 10**6, 10**7]:
    n = 0; d1 = 0; d1w = 0; wm = 0
    while n < 4000:
        p = random.randrange(2, X); q = random.randrange(1, p)
        if (p - q) % 2 == 0 or math.gcd(p, q) != 1: continue
        n += 1
        _, fs1 = core_and_fac([p - q, p + q])
        ok = all(e % 2 == 0 for pr, e in fs1.items() if pr % 8 == 5)
        c, _ = core_and_fac([2, p, q, p - q, p + q])
        w = +1 if c % 8 in (1, 2, 3) else -1
        wm += (w == -1)
        if ok:
            d1 += 1
            if w == -1: d1w += 1
    print(f"p < {X:>9}: n={n}  (D1) passes {d1/n:.4f}   w(E_m)=-1 {wm/n:.4f}   (D1) & w=-1 {d1w/n:.4f}", flush=True)
