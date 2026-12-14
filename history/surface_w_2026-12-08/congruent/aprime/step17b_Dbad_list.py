# Written with Claude (an AI model). Tier D. (D1)/(D2) and the p-adic bad-prime test of D (as step17) on a given list.
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
from step16_badprimes import solvable
leg = lambda a, p: pow(a % p, (p - 1)//2, p) == 1
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
for k in sys.argv[1:]:
    r, s = map(int, k.split(','))
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; W = s1**8 + 14*s1**4*s2**4 + s2**8
    why = None
    for p in [int(q) for q in pari.factor(s1)[0]]:
        if p % 4 == 1 and vp(s1, p) % 2 and not leg(s2, p): why = ('D1', p); break
    if not why:
        for p in [int(q) for q in pari.factor(s2)[0]]:
            if p % 4 == 1 and vp(s2, p) % 2 and not leg(s1, p): why = ('D2', p); break
    if not why:
        bad = sorted({int(q) for n in (s1, s2, a, b, N, W) for q in pari.factor(abs(n))[0] if int(q) % 4 == 1})
        for p in bad:
            if p > 20000: continue
            ok, maybe = solvable(r, s, p, K=6 if p < 100 else (4 if p < 2000 else 3))
            if not ok and not maybe: why = ('padic', p); break
    print(k, why, flush=True)
