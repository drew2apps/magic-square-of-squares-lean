# Written with Claude (an AI model). push4_allclass: classes d with D_d(Q(i)) non-empty on a fibre, from small
# Gaussian (U, V) (|coords| <= B), Lemma 0 of push3_cong: z = X + iY with N(z) = w^2 lies in 2(w + X) Q(i)*^2.
# d is reported as the positive squarefree core (over Q(i), d ~ -d). Tier D.
import sys, math
from collections import Counter

def core(n):
    n = abs(n); c = 1; p = 2
    while p * p <= n:
        while n % (p * p) == 0: n //= p * p
        if n % p == 0: c *= p; n //= p
        p += 1
    return c * n

def gmul(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])

def classes(r, s, B=6):
    s1, s2 = r*r - s*s, 2*r*s
    cnt = Counter()
    for u0 in range(-B, B+1):
        for u1 in range(-B, B+1):
            for v0 in range(-B, B+1):
                for v1 in range(-B, B+1):
                    U, V = (u0, u1), (v0, v1)
                    if U == (0, 0) or V == (0, 0): continue
                    U2 = gmul(U, U); U4 = gmul(U2, U2); V2 = gmul(V, V); V4 = gmul(V2, V2)
                    X = s1*s1*U4[0] - s2*s2*V4[0]; Y = s1*s1*U4[1] - s2*s2*V4[1]
                    N = X*X + Y*Y
                    w = math.isqrt(N)
                    if w*w != N or N == 0: continue
                    d = core(2*(w + X)) if w + X != 0 else core(w)
                    cnt[d] += 1
    return cnt

if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2]); B = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    s1, s2 = r*r - s*s, 2*r*s
    print('tau', (r, s), 's1 s2', s1, s2, 'e0 = core|ab| =', core(s1*s1 - s2*s2), 'classes (d: #(U,V) hits):',
          dict(sorted(classes(r, s, B).items())))
