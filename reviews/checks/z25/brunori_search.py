# Written by an AI model (z25). Independent exhaustive search for Brunori counterexamples:
# c, (a_i, b_i) positive legs, a_i^2+b_i^2=c^2, a1*b1 + a2*b2 = a3*b3 (repetition allowed).
# Enumerate all (a,b,c) with c <= N directly from primitive triples (Euclid) times k.
import sys
from math import gcd, isqrt
N = int(sys.argv[1])
P = {}
for m in range(2, isqrt(N) + 2):
    for n in range(1, m):
        if (m - n) % 2 == 0 or gcd(m, n) != 1:
            continue
        c0 = m*m + n*n
        if c0 > N:
            break
        p0 = (m*m - n*n) * (2*m*n)
        for k in range(1, N // c0 + 1):
            P.setdefault(k*c0, []).append(k*k*p0)
# sanity: brute-force check of the enumeration for small c
for c in range(1, min(N, 3000) + 1):
    L = sorted(a*b for a in range(1, c) for b in range(a, c) if a*a + b*b == c*c)
    assert L == sorted(P.get(c, [])), c
hits = 0; multi = 0
for c, L in P.items():
    if len(L) < 2:
        continue
    multi += 1
    S = set(L)
    for i, x in enumerate(L):
        for y in L[i:]:
            if x + y in S:
                hits += 1
                print('HIT c=%d %d+%d=%d' % (c, x, y, x+y))
print('N=%d hyps_with_triangles=%d hyps_with_>=2=%d hits=%d' % (N, len(P), multi, hits))
