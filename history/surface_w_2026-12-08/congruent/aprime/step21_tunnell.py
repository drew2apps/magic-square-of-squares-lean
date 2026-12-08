# Written with Claude (an AI model). Tier D. Independent check of the rank-0 inputs of Theorem 1 with Tunnell's theorem
# (unconditional direction: n congruent => A_n = 2 B_n; so A_n != 2 B_n proves n not congruent, i.e. rank E_n(Q) = 0).
# n = squarefree kernel of m = s1 s2; E_m and E_n are twists by a square, so have the same rank.
import sys, json
from math import isqrt
import cypari2
pari = cypari2.Pari()
def count(N, c1, c3):
    # #{(x,y,z) in Z^3 : N = c1 x^2 + y^2 + c3 z^2}
    tot = 0; x = 0
    while c1*x*x <= N:
        z = 0
        while c1*x*x + c3*z*z <= N:
            rem = N - c1*x*x - c3*z*z; y = isqrt(rem)
            if y*y == rem:
                k = (1 if y == 0 else 2) * (1 if x == 0 else 2) * (1 if z == 0 else 2)
                tot += k
            z += 1
        x += 1
    return tot
def tunnell(n):
    if n % 2: A, B = count(n, 2, 8), count(n, 2, 32)
    else: A, B = count(n // 2, 4, 8), count(n // 2, 4, 32)
    return A, B, A != 2*B
E = json.load(open('step4_Em_T300.json'))
ok = tested = skipped = 0; disagree = []
for k, v in E.items():
    if not v['T'] or v['rankEm'][1] != 0: continue
    r, s = map(int, k.split(',')); m = (r*r - s*s)*2*r*s; n = int(pari.core(m))
    if n > 3 * 10**6: skipped += 1; continue
    A, B, noncong = tunnell(n); tested += 1; ok += noncong
    if not noncong: disagree.append((k, n, A, B))
print(f'Theorem-1 fibres of T\' (r <= 300) with squarefree kernel n <= 3e6: {tested}; Tunnell proves n non-congruent on {ok}; '
      f'skipped (n large) {skipped}; Tunnell inconclusive (A = 2B, would need BSD): {disagree}')
