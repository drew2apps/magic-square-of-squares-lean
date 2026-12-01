"""Written by an AI model, not read by a person.

check_lists.py (hostile review of G2B, own code; does not import G2B_lib / G2B_routes).
Rebuilds over Q(T) the curves W, E+, E-, D and their sections, the finite lists from the K thresholds, and the
polynomial conditions; prints degree of each numerator and its rational roots (PARI nfroots), plus an independent
"no root mod p" certificate where one is found among the first primes.  Also all torsion translates for W.
"""
import sys, time
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1500 * 10**6, silent=True)
T = pari('T')
print('Written by an AI model, not read by a person.')

def num(f):
    return pari.numerator(f)

def report(tag, f):
    N = num(f)
    if N == 0:
        print(tag, 'ZERO'); return
    N = N / pari.content(N)
    deg = int(pari.poldegree(N, T))
    if deg <= 0:
        print('%s: numerator constant (nonzero): no root' % tag); return
    roots = [str(x) for x in pari.nfroots(None, N)]
    # independent certificate: remove the factors T, T-1, T+1 and look for a prime with no root mod p
    M = N
    for g in (T, T - 1, T + 1):
        while pari.poldegree(M, T) > 0 and (M % g) == 0:
            M = M / g
    cert = None
    lc = pari.pollead(M, T)
    if pari.poldegree(M, T) > 0:
        for p in pari.primes(60):
            p = int(p)
            if p < 5 or int(lc % p) == 0:
                continue
            if len(pari.polrootsmod(M, p)) == 0:
                cert = p; break
    else:
        cert = 'const'
    print('%s: degree %d, rational roots %s; after removing T, T-1, T+1: no root mod p for p = %s' % (tag, deg, roots, cert))
    sys.stdout.flush()

def lists(K, parity=None):
    out = []
    for a in range(2, 200):
        for b in range(1, a):
            if a * a - b * b < K and (parity is None or (a % 2 == 1 and b % 2 == 1)):
                out.append((a, b))
    return out

# thresholds -> lists
LV = [(a, b) for (a, b) in lists(16, 'odd') if b >= 3]
print('V: odd a > a_ >= 3 with a^2 - a_^2 < 16:', LV, '(with a_ = 1 allowed: %s, handled by X(G) => t^2 = 1)' % lists(16, 'odd'))
LW = lists(5)
print('W: b > b_ >= 1 with b^2 - b_^2 < 5:', LW)
LB = lists(20)
print('E+-, D: b > b_ >= 1 with b^2 - b_^2 < 20: %d pairs %s' % (len(LB), LB))

k = T**2 + 1
t0 = time.time()
# ---- W (twice-square type)
m = T**2 + 2*T - 1; n = T**2 - 2*T - 1
assert m*m + n*n == 2*k*k
E = pari.ellinit([0, m*m + n*n, 0, m*m*n*n, 0])
G = [-k*k, k*(m*m - n*n)/2]
assert pari.ellisoncurve(E, G)
T4 = [m*n, m*n*(m+n)]
assert pari.ellisoncurve(E, T4) and pari.ellmul(E, T4, 2) == pari('[0,0]')
X2 = pari.ellmul(E, G, 2)[0]; X4 = pari.ellmul(E, G, 4)[0]
# phi1 = 2bG + eps T0, phi2 = 2b'G + eps' T0; X(P + T0) = m^2 n^2 / X(P); relation n^2 X(phi2) = m^2 X(phi1)
cnt = 0
for (xb, xb_, lab) in ((X2, X4, '(b,b_)=(1,2)'), (X4, X2, '(b,b_)=(2,1)')):
    for eps in (0, 1):
        for eps_ in (0, 1):
            x1 = xb if eps == 0 else m*m*n*n/xb
            x2 = xb_ if eps_ == 0 else m*m*n*n/xb_
            report('W %s eps=%d eps_=%d: n^2 X(phi2) - m^2 X(phi1)' % (lab, eps, eps_), n*n*x2 - m*m*x1); cnt += 1
print('W: %d sign/torsion cases done, %.0f s' % (cnt, time.time() - t0)); sys.stdout.flush()

# ---- E+, E- (twice-square type)
for name in ('E+', 'E-'):
    mm, nn = (m, n) if name == 'E+' else (n, m)
    e = k**4*mm*mm; a = 2*nn*nn*(k**4 - 2*mm*mm*nn*nn); b = k**8*nn**4
    E = pari.ellinit([0, e + a, 0, e*a + b, e*b])
    Q0 = [0*T, k**6*mm*nn*nn]
    assert pari.ellisoncurve(E, Q0)
    c = nn*nn*k**4
    X = {1: Q0[0]}
    P = Q0
    for j in range(2, 11):
        P = pari.elladd(E, P, Q0); X[j] = P[0]
    for (bb, b_) in LB:
        report('%s (%d,%d): X_b X_b_ - c^2' % (name, bb, b_), X[bb]*X[b_] - c*c)
    print('%s done, %.0f s' % (name, time.time() - t0)); sys.stdout.flush()

# ---- D (square type)
m = T**2 - 1; n = 2*T; S = m*m + n*n
assert S == k*k
x = pari('x'); h = pari('h')
q = 2*(n*n*x + m*m)*(x + 1)*(S*S*x**2 + (2*S*S - 16*m*m*n*n)*x + S*S)
Pq = pari.subst(q, x, -1 + h)
cc = [pari.polcoef(Pq, i, h) for i in range(5)]
assert cc[0] == 0
A = cc[1]
assert A == 32*m*m*n*n*(m*m - n*n)
E = pari.ellinit([0, cc[2], 0, cc[1]*cc[3], cc[1]**2*cc[4]])
y1 = 4*k*(m*m - n*n)
assert pari.subst(q, x, 1) == y1*y1
G = [A/2, A*y1/4]
assert pari.ellisoncurve(E, G)
X = {1: G[0]}; P = G
for j in range(2, 11):
    P = pari.elladd(E, P, G); X[j] = P[0]
for (aa, a_) in LB:
    report('D (%d,%d): X_a + X_a_ - A' % (aa, a_), X[aa] + X[a_] - A)
# extra: a = 0 is x = -1 (no rational t); a_ = 1 is X = A/2
print('D done, %.0f s' % (time.time() - t0))
print('# matches')
