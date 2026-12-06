# Written by an AI model, not read by a person.
"""Library: seven-square (hourglass) configurations with centre root p^k q^l, for a FIXED prime power p^k.

Lines are indexed by (m, n), |m| <= k, |n| <= l; the deviation of the line is
    x(m, n) = p^(2(k-|m|)) q^(2(l-|n|)) Im( Pi_m * Sigma_n ),
Pi_m = pi^(4m) (m >= 0) or conj(pi)^(4|m|), Sigma_n likewise for sigma.  (m, n) and (-m, -n) are the same line.
A configuration is three distinct lines and signs with e1 x1 + e2 x2 + e3 x3 = 0.
"""
import math
import cypari2
pari = cypari2.Pari()

def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def gconj(x): return (x[0], -x[1])
def gpow(x, n):
    r = (1, 0)
    for _ in range(n): r = gmul(r, x)
    return r
def gadd(x, y): return (x[0]+y[0], x[1]+y[1])
def gscale(c, x): return (c*x[0], c*x[1])
def gnorm(x): return x[0]*x[0] + x[1]*x[1]

def gauss_prime(p):
    """(a, b), a > b > 0, a^2 + b^2 = p, for a prime p = 1 mod 4."""
    r = int(pari.sqrt(pari.Mod(-1, p)).lift())
    a, b = p, r
    while b*b > p: a, b = b, a % b
    c = math.isqrt(p - b*b)
    assert b*b + c*c == p
    return (max(b, c), min(b, c))

def Pi(pw, m):
    """pw = list of powers of the Gaussian prime; returns pi^(4m) or conj(pi)^(4|m|)."""
    return pw[4*m] if m >= 0 else gconj(pw[-4*m])

def xdev(p, k, pw, q, l, sw, m, n):
    return p**(2*(k-abs(m))) * q**(2*(l-abs(n))) * gmul(Pi(pw, m), Pi(sw, n))[1]

def relation(p, k, pw, q, l, sw, lines, eps, coef3=(1, 1)):
    """coef3 = (num, den): the third line is weighted by num/den (controls only; the problem itself has (1, 1))."""
    x = [xdev(p, k, pw, q, l, sw, m, n) for (m, n) in lines]
    return coef3[1]*(eps[0]*x[0] + eps[1]*x[1]) + coef3[0]*eps[2]*x[2]

EPS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]

def configs_2a(k, l):
    out = []
    for m in range(-k, k+1):
        for n in range(0, l+1):
            if (m, n) == (0, 0) or (abs(m) == k and n == l): continue
            if n == 0 and m < 0: continue
            out.append([(k, l), (k, -l), (m, n)])
    return out
def configs_2b(k, l):
    return [[(k, l), (k, n2), (m3, l)] for n2 in range(-l+1, l) for m3 in range(-k+1, k)]

def primpart(g):
    c = math.gcd(abs(g[0]), abs(g[1]))
    if c == 0: return (0, 0), 0
    return (g[0]//c, g[1]//c), c

def candidates(p, k, pw):
    """primes q = 1 mod 4 with q^2 | Re(pi^(2t)) or Im(pi^(2t)) for some 1 <= t <= 2k; value = largest h with
    q^(2h) dividing one of them."""
    cand = {}
    for t in range(1, 2*k+1):
        for v in pw[2*t]:
            v = abs(v)
            if v < 25: continue
            f = pari.factor(v)
            for i in range(len(f[0])):
                qq, ee = int(f[0][i]), int(f[1][i])
                if ee >= 2 and qq % 4 == 1:
                    cand[qq] = max(cand.get(qq, 0), ee//2)
    return cand

def solve_fixed(p, k, coef3=(1, 1), qlist=None):
    """All configurations with centre root p^k q^l, q prime = 1 mod 4, q != p, l >= 1 (primitive at p and q).
    Returns (list of solutions, statistics dict)."""
    pi = gauss_prime(p)
    pw = [gpow(pi, 0)]
    for i in range(4*k): pw.append(gmul(pw[-1], pi))
    p2 = lambda j: p**(2*j)
    sols = []; st = dict(cands=0, fourth=0, tests=0, zeroC=0)
    c3n, c3d = coef3      # weights: third line * c3n, the other two * c3d (controls only)
    P4k = pw[4*k]; cP4k = gconj(P4k)
    # --- (A) shape (2a), third line (m, l), |m| < k: C does not depend on q.
    for m in range(-k+1, k):
        for eps in EPS:
            C = gadd(gadd(gscale(c3d*eps[0], P4k), gscale(-c3d*eps[1], cP4k)), gscale(c3n*eps[2]*p2(k-abs(m)), Pi(pw, m)))
            g, cc = primpart(C)
            if cc == 0: st['zeroC'] += 1; continue
            N = gnorm(g)
            if N <= 1: continue
            r = pari.sqrtnint(N, 4)
            if r**4 != N: continue
            st['fourth'] += 1
            ipp = pari.isprimepower(r)
            if ipp == 0: continue
            l = int(ipp); q = int(pari.sqrtnint(r, l))
            assert q**l == r
            if q % 4 != 1 or q == p: continue
            s0 = gauss_prime(q)
            for sg in (s0, gconj(s0)):
                sw = [(1, 0)]
                for i in range(4*l): sw.append(gmul(sw[-1], sg))
                st['tests'] += 1
                lines = [(k, l), (k, -l), (m, l)]
                if relation(p, k, pw, q, l, sw, lines, eps, coef3) == 0:
                    sols.append((p, k, q, l, sg, lines, eps))
    # --- (B) configurations with some |n_i| < l: q from square factors.
    cand = candidates(p, k, pw) if qlist is None else qlist
    st['cands'] = len(cand)
    for q, H in cand.items():
        s0 = gauss_prime(q)
        for sg in (s0, gconj(s0)):
            sgc = gconj(sg)
            spw = [(1, 0)]
            for i in range(2*H): spw.append(gmul(spw[-1], sg))
            def try_l(l, lines, eps):
                sw = [(1, 0)]
                for i in range(4*l): sw.append(gmul(sw[-1], sg))
                st['tests'] += 1
                if relation(p, k, pw, q, l, sw, lines, eps, coef3) == 0:
                    sols.append((p, k, q, l, sg, lines, eps))
            def from_C(Cp, h, mk_lines, eps):
                g, cc = primpart(Cp)
                if cc == 0: st['zeroC'] += 1; return
                N = gnorm(g)
                v = 0
                while N % q == 0: N //= q; v += 1
                if N != 1: return
                if (v + 2*h) % 4: return
                l = (v + 2*h)//4
                if l <= h: return
                try_l(l, mk_lines(l), eps)
            for h in range(1, H+1):
                s2h = spw[2*h]; c2h = gconj(s2h)
                for eps in EPS:
                    # (2a), third line (m, l-h), l > h
                    base = gmul(s2h, gadd(gscale(c3d*eps[0], P4k), gscale(-c3d*eps[1], cP4k)))
                    for m in range(-k, k+1):
                        Cp = gadd(base, gmul(gscale(c3n*eps[2]*p2(k-abs(m)), Pi(pw, m)), c2h))
                        from_C(Cp, h, lambda l, m=m, h=h: [(k, l), (k, -l), (m, l-h)], eps)
                    # (2b), lines (k, l), (k, s(l-h)), (m3, l)
                    for m3 in range(-k+1, k):
                        b2 = gmul(s2h, gadd(gscale(c3d*eps[0], P4k), gscale(c3n*eps[2]*p2(k-abs(m3)), Pi(pw, m3))))
                        for s, c in ((1, P4k), (-1, gscale(-1, cP4k))):
                            Cp = gadd(b2, gmul(gscale(c3d*eps[1], c), c2h))
                            from_C(Cp, h, lambda l, m3=m3, h=h, s=s: [(k, l), (k, s*(l-h)), (m3, l)], eps)
                # n = 0 cases: l = h
                l = h
                for eps in EPS:
                    for m in range(1, k+1):
                        try_l(l, [(k, l), (k, -l), (m, 0)], eps)
                    for m3 in range(-k+1, k):
                        try_l(l, [(k, l), (k, 0), (m3, l)], eps)
    return sols, st
