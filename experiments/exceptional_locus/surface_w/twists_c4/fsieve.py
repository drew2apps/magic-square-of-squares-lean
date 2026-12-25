# Written with Claude (an AI model), agent C4K. Direct falsifier for Theorem 108-f^k: search sigma in Z[i], 0 < Re, 0 <= Im
# (units act trivially on sigma^4), |Re|, |Im| <= B, with Z3 conj(Z4) = (b^2 pi^2 sigma^4 + a^2 conj(pi)^2 conj(sigma)^4)/2
# a square in Q(i) (class f = 1; wildD's formula), i.e. 2V a square in Z[i].  k = 1 (pi = 1) is W (control: degenerate sigma).
import sys, math, json, time; sys.path.insert(0, '.')
from ct import pi_of_k, fibre_T
def gm(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def is_gsq(z):
    n = z[0]*z[0] + z[1]*z[1]; r = math.isqrt(n)
    if r*r != n: return False
    # z = (u + iv)^2: u^2 = (r + z0)/2, v^2 = (r - z0)/2
    u2, v2 = (r + z[0]), (r - z[0])
    if u2 % 2 or v2 % 2: return False
    u2 //= 2; v2 //= 2; u = math.isqrt(u2); v = math.isqrt(v2)
    return u*u == u2 and v*v == v2 and (2*u*v == abs(z[1]))
k, B = int(sys.argv[1]), int(sys.argv[2]); taus = json.loads(sys.argv[3])
pi = pi_of_k(k) if k > 1 else (1, 0); pib = (pi[0], -pi[1]); pi2 = gm(pi, pi); pib2 = gm(pib, pib)
for (r, s) in taus:
    t0 = time.time()
    s1, s2 = fibre_T(pi, r, s); a, b = s1 + s2, s1 - s2
    A = (b*b*pi2[0], b*b*pi2[1]); Bc = (a*a*pib2[0], a*a*pib2[1]); hits = []
    for x in range(1, B + 1):
        for y in range(0, B + 1):
            if math.gcd(x, y) != 1: continue
            s2_ = gm((x, y), (x, y)); s4 = gm(s2_, s2_); c4 = (s4[0], -s4[1])
            V1 = gm(A, s4); V2 = gm(Bc, c4); z = (2*(V1[0] + V2[0]), 2*(V1[1] + V2[1]))
            if is_gsq(z): hits.append((x, y))
    print('k', k, 'tau', (r, s), 'B', B, 'primitive sigma with f = 1:', hits[:12], 'count', len(hits), 'time', round(time.time() - t0, 1), flush=True)
