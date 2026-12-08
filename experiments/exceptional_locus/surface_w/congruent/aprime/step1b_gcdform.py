# Written with Claude (an AI model). Tier D. Gcd form check on actual points of {C1, C2 squares} (t-coordinates,
# no Wt): e = kappa(Z1 Z2) computed as kappa(Z1) kappa(Z2) with kappa(x+iy) = class of 2(w+x) (Gaussian-square test
# of Z1 Z2 times candidate classes) versus core gcd(ab, t1 t2). Points found by sieving |t1|, |t2| <= HT.
import sys, json
from math import gcd, isqrt
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from step3_search import sieve_mask, issq, gsq
import cypari2
_pari = cypari2.Pari()
def core(n): return int(_pari.core(abs(int(n)))) if n else 0
HT = 600
A, B = np.meshgrid(np.arange(1, HT + 1, dtype=np.int64), np.arange(1, HT + 1, dtype=np.int64), indexing='ij')
A, B = A.ravel(), B.ravel(); k = np.gcd(A, B) == 1; A, B = A[k], B[k]
tested = bad = 0; ex = []
for r in range(2, 26):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; ab = a*b
        C1f = lambda t1, t2, m: ((a*a % m) * (t1*t1 % m) + (b*b % m) * (t2*t2 % m)) % m
        C2f = lambda t1, t2, m: ((b*b % m) * (t1*t1 % m) + (a*a % m) * (t2*t2 % m)) % m
        for j in np.nonzero(sieve_mask(A, B, [C1f, C2f], 12))[0]:
            t1, t2 = int(A[j]), int(B[j])
            if t1 == t2: continue
            if not (issq(a*a*t1*t1 + b*b*t2*t2) and issq(b*b*t1*t1 + a*a*t2*t2)): continue
            Fx, Fy = ab*(t1*t1 - t2*t2), (a*a + b*b)*t1*t2
            # class e: smallest squarefree c (dividing 2ab t1 t2) with c * Z1 Z2 a Gaussian square, modulo +-, 2 ~ i
            e_g = core(gcd(ab, t1*t2))
            w = isqrt(Fx*Fx + Fy*Fy); v = 2*(w + Fx) if w + Fx else 2*(Fx - w)
            e_k = core(abs(v))       # kappa(x+iy) = class of 2(w+x) (COMPLETE.md Lemma 1)
            tested += 1
            if e_k != e_g: bad += 1; ex.append(((r, s), (t1, t2), e_k, e_g))
            if tested >= 40: break
        if tested >= 40: break
    if tested >= 40: break
print('points of {C1, C2} tested:', tested, 'gcd form failures:', bad, ex[:3])
