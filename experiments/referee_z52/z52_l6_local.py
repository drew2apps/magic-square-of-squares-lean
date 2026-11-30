# Written by an AI model (z52), not read by a person.
"""z52: an independent local test at an odd prime p for the four-form tuple system of L6 (tuple_descent.magic:
F0 = m v + i n u, F8 = n v - i m u, GL = (1+i)((m - n i) u + (-n + m i) v), GU = (1+i)((m + n i) u + (n + m i) v);
a tuple tau = (d0, d8, dL, dU) of positive integers; a solution is a primitive (u, v) with every d_j F_j(u, v) a square
in Q_p(i) at every place above p).  Written from that definition only; uses none of the repository's local code.

Method: P^1(Z_p) = {(u, 1): u in Z_p} u {(1, v): v in p Z_p}, cut into discs u = r + p^k Z_p.  On a disc every value
d_j F_j changes by multiples of p^k, so its class is constant once its valuation at the centre is below k.
  split p (p = 1 mod 4): the two embeddings i -> +-s, s^2 = -1 mod p^K; a primitive (u, v) times a unit lambda multiplies
     all eight values by lambda, so a disc can hold a solution only if every decided value has even valuation and all
     decided unit parts have the same Legendre symbol;
  inert p (p = 3 mod 4): one place, Q_p(i) unramified; every element of Z_p* is a square there, so the condition is: every
     decided value has even valuation and its unit part has a square norm mod p.
A disc whose classes are not all decided is cut into p discs, down to depth DEPTH; below that an undecided class counts
as any class.  So "excluded" is exact (no disc can hold a solution) and "allowed" may be too generous.
usage: python3 -I -B z52_l6_local.py selftest   (the checks that use it are in z52_l6_check.py)"""
import sys, random
from math import gcd, isqrt
from sympy import primerange, factorint, isprime

def gm(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])

def forms(m, n):
    al = lambda z: gm((1, 1), z)
    return [((0, n), (m, 0)), ((0, -m), (n, 0)), (al((m, -n)), al((-n, m))), (al((m, n)), al((n, m)))]

def vp(x, p, cap):
    if x == 0: return cap
    e = 0
    while x % p == 0 and e < cap: x //= p; e += 1
    return e

def chi(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1

def sqrtm1(p, K):
    g = 2
    while True:
        s = pow(g, (p - 1)//4, p)
        if s*s % p == p - 1: break
        g += 1
    q = p
    for _ in range(K - 1):
        q2 = q*p; s = (s - (s*s + 1)*pow(2*s, -1, q2)) % q2; q = q2
    assert (s*s + 1) % p**K == 0
    return s

def excluded(tau, m, n, p, depth):
    """True: no primitive local point at p (exact).  False: a disc survived (maybe too generous)."""
    assert p % 2 == 1
    K = depth + 2; pK = p**K
    F = forms(m, n)
    dv = [(vp(d, p, 99), d // p**vp(d, p, 99)) for d in tau]
    if p % 4 == 1:
        s = sqrtm1(p, K)
        lin = []
        for j, (A, B) in enumerate(F):
            for sg in (1, -1):
                lin.append((j, (A[0] + sg*s*A[1]) % pK, (B[0] + sg*s*B[1]) % pK))
        def ok(u, v, k):
            par = None; und = False
            for j, a, b in lin:
                x = (a*u + b*v) % pK
                e = vp(x, p, K)
                if e >= k: und = True; continue
                if (e + dv[j][0]) % 2: return 0
                c = chi(dv[j][1] * (x // p**e), p)
                if par is None: par = c
                elif c != par: return 0
            return 2 if und else 1
    else:
        def ok(u, v, k):
            und = False
            for j, (A, B) in enumerate(F):
                x = (A[0]*u + B[0]*v) % pK; y = (A[1]*u + B[1]*v) % pK
                e = min(vp(x, p, K), vp(y, p, K))
                if e >= k: und = True; continue
                if (e + dv[j][0]) % 2: return 0
                x //= p**e; y //= p**e
                if chi(x*x + y*y, p) != 1: return 0
            return 2 if und else 1
    stack = [(r, 'u', 1) for r in range(p)] + [(0, 'v', 1)]
    while stack:
        r, ch, k = stack.pop()
        u, v = (r, 1) if ch == 'u' else (1, r)
        res = ok(u, v, k)
        if res == 0: continue
        if res == 1: return False
        if k >= depth: return False
        pk = p**k
        for t in range(p): stack.append((r + t*pk, ch, k + 1))
    return True

def depth_for(p): return 12 if p < 20 else (8 if p < 60 else (5 if p < 300 else 3))

def rep(z):
    """positive squarefree c with c*z a square in Z[i] (z of square norm), by exact search."""
    x, y = z; N = x*x + y*y; assert isqrt(N)**2 == N
    ps = sorted(set(factorint(2*N)) | {2}); cands = [1]
    for q in ps: cands += [c*q for c in cands]
    def issq(w):
        a, b = w; M = a*a + b*b; r = isqrt(M)
        if r*r != M or (a + r) % 2: return False
        A2 = (a + r)//2; B2 = (r - a)//2; A = isqrt(A2); B = isqrt(B2)
        return A*A == A2 and B*B == B2 and (2*A*B == b or -2*A*B == b)
    hits = [c for c in cands if issq((c*x, c*y))]
    assert len(hits) == 1, (z, hits); return hits[0]

def selftest():
    """planted points: the tuple of a real point (m, n, u, v) with square norms is never excluded; forged tuples
    (one entry changed) are excluded somewhere."""
    rnd = random.Random(5252); bad = 0; tried = 0; forged_killed = 0; forged = 0
    # ratios whose four norms are squares at (u, v): take the trivial points of degenerate ratios and random points
    # of the systems with known solutions: m^2 + n^2 a square gives t = +-1; twice a square gives t = 0, infinity
    pts = []
    for (m, n) in [(4, 3), (12, 5), (24, 7), (15, 8), (7, 1), (17, 7), (41, 1), (31, 17), (40, 9), (21, 20), (35, 12)]:
        S = m*m + n*n
        if isqrt(S)**2 == S: pts += [(m, n, 1, 1), (m, n, -1, 1)]
        if isqrt(2*S)**2 == 2*S: pts += [(m, n, 0, 1), (m, n, 1, 0)]
    for (m, n, u, v) in pts:
        vals = [(A[0]*u + B[0]*v, A[1]*u + B[1]*v) for A, B in forms(m, n)]
        tau = tuple(rep(z) for z in vals)
        for p in [q for q in primerange(3, 120)] + sorted(set(factorint(m*n*(m*m - n*n)*(m*m + n*n)*(m**8 + 14*m**4*n**4 + n**8))) - {2}):
            tried += 1
            if excluded(tau, m, n, p, depth_for(p)): bad += 1; print('PLANTED EXCLUDED', m, n, u, v, tau, p)
        for j in range(4):
            for q in (3, 7, 11):
                t2 = list(tau); t2[j] = t2[j]*q if t2[j] % q else t2[j]//q; t2 = tuple(t2); forged += 1
                if any(excluded(t2, m, n, p, depth_for(p)) for p in primerange(3, 200)): forged_killed += 1
    print('selftest: %d planted (point, prime) cases, %d excluded (must be 0); %d forged tuples, %d excluded at some p < 200'
          % (tried, bad, forged, forged_killed))
    return bad == 0

if __name__ == '__main__':
    if sys.argv[1] == 'selftest': sys.exit(0 if selftest() else 1)
