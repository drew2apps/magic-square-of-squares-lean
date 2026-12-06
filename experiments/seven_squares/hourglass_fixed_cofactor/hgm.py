# Written by an AI model, not read by a person.
"""Reference implementation (slow, exact): seven-square configurations with centre root M * q^l for a FIXED
cofactor M (all prime factors = 1 mod 4), q any prime = 1 mod 4 not dividing M, l >= 0.

A line is (W, n): W = w^2 with N(w) = M^2 (w up to units, so W up to sign), 0 <= n <= l, deviation
    x = q^(2(l-n)) * Im(W * sigma^(4n)),   sigma a Gaussian prime above q.
(The conjugate line has the opposite deviation, so n >= 0 loses nothing; the set of W is closed under conjugation.)
Lemma (q-adic): in a relation e1 x1 + e2 x2 + e3 x3 = 0 the value n = l occurs at least twice.
Step A (all n_i = l):  H = e1 W1 + e2 W2 + e3 W3,  relation <=> Im(sigma^(4l) H) = 0 <=> primitive part of H is
    unit * conj(sigma)^(4l)  =>  N(prim H) = (q^l)^4.     (l = 0: Im H = 0, a configuration with centre root M.)
Step B (n1 = n2 = l, n3 = l - h, h >= 1): kappa = e1 W1 + e2 W2 = (w1 + u w2)(w1 - u w2), u in {1, i};
    conj(sigma)^(2h) | kappa, so q^2 | N(w1 + u w2) or N(w1 - u w2); with H' = kappa * (sigma/conj sigma)^(2h) + e3 W3
    the relation <=> sigma^(4(l-h)) H' real  =>  N(prim H') = q^(4(l-h)).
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
def gnorm(x): return x[0]*x[0] + x[1]*x[1]
def gdivexact(x, y):
    """x / y if y | x in Z[i], else None."""
    n = gnorm(y); t = gmul(x, gconj(y))
    if t[0] % n or t[1] % n: return None
    return (t[0]//n, t[1]//n)

def gauss_prime(p):
    r = int(pari.sqrt(pari.Mod(-1, p)).lift())
    a, b = p, r
    while b*b > p: a, b = b, a % b
    c = math.isqrt(p - b*b)
    assert b*b + c*c == p
    return (max(b, c), min(b, c))

def eligible(M):
    """factorisation [(r, k)] if every prime factor of M is 1 mod 4, else None."""
    f = pari.factor(M); out = []
    for i in range(len(f[0])):
        r, k = int(f[0][i]), int(f[1][i])
        if r % 4 != 1: return None
        out.append((r, k))
    return out

def reps(fac):
    """all w with N(w) = M^2 up to units: prod rho^a conj(rho)^(2k-a)."""
    ws = [(1, 0)]
    for r, k in fac:
        rho = gauss_prime(r); rc = gconj(rho)
        new = []
        for w in ws:
            for a in range(2*k+1):
                new.append(gmul(w, gmul(gpow(rho, a), gpow(rc, 2*k-a))))
        ws = new
    return ws

def canon(W):
    return W if (W[0] > 0 or (W[0] == 0 and W[1] > 0)) else (-W[0], -W[1])

def sq_primes(n, M):
    """primes q = 1 mod 4, q not dividing M, with q^2 | n; returns {q: v_q(n)}."""
    out = {}
    if n < 25: return out
    f = pari.factor(n)
    for i in range(len(f[0])):
        q, e = int(f[0][i]), int(f[1][i])
        if e >= 2 and q % 4 == 1 and M % q: out[q] = e
    return out

def solve_M(M, fac=None, coef3=(1, 1)):
    """returns (solutions, counters).  coef3 = (num, den) weights the third line (controls only)."""
    if fac is None: fac = eligible(M)
    c3n, c3d = coef3
    ws = reps(fac); Ws = []
    for idx, w in enumerate(ws):
        W = gmul(w, w)
        if canon(W) != W: w = gmul((0, 1), w); W = gmul(w, w); ws[idx] = w      # keep w^2 = W exactly
        Ws.append(W)
    order = sorted(range(len(Ws)), key=lambda i: Ws[i]); ws = [ws[i] for i in order]; Ws = [Ws[i] for i in order]
    assert all(gmul(w, w) == W for w, W in zip(ws, Ws))
    T = len(Ws)
    st = dict(tau=T, triples=0, fourth=0, pairs=0, cand=0, tests=0, testsB=0, flagged=0, zero=0, vsum=0, pure=0)
    sols = []
    # ---- Step A
    for i in range(T):
        for j in range(i+1, T):
            for k in range(j+1, T):
                for perm in ((i, j, k), (i, k, j), (j, k, i)) if coef3 != (1, 1) else ((i, j, k),):
                    a, b, c = perm
                    for s2 in (1, -1):
                        for s3 in (1, -1):
                            st['triples'] += 1
                            H = (c3d*(Ws[a][0] + s2*Ws[b][0]) + c3n*s3*Ws[c][0], c3d*(Ws[a][1] + s2*Ws[b][1]) + c3n*s3*Ws[c][1])
                            if H == (0, 0): st['zero'] += 1; continue
                            if H[1] == 0: continue     # l = 0 is treated separately below (W and conj W are one line there)
                            g = math.gcd(abs(H[0]), abs(H[1])); N = (H[0]*H[0] + H[1]*H[1])//(g*g)
                            if N == 1: continue
                            r = int(pari.sqrtnint(N, 4))
                            if r**4 != N: continue
                            st['fourth'] += 1
                            ipp = int(pari.isprimepower(r))
                            if ipp == 0: continue
                            l = ipp; q = int(pari.sqrtnint(r, l))
                            if q % 4 != 1 or M % q == 0: continue
                            for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                                st['tests'] += 1
                                if gmul(gpow(sg, 4*l), H)[1] == 0:
                                    sols.append(dict(M=M, q=q, l=l, sigma=sg, lines=[(Ws[a], l), (Ws[b], l), (Ws[c], l)], eps=(1, s2, s3)))
    # ---- l = 0: centre root M itself.  Lines = W up to conjugation with Im W != 0; deviations |Im W|.
    if coef3 == (1, 1):
        X = sorted(set(abs(W[1]) for W in Ws if W[1] != 0)); SX = set(X)
        for a in range(len(X)):
            for b in range(a+1, len(X)):
                st['pairs0'] = st.get('pairs0', 0) + 1
                if X[a] + X[b] in SX:
                    sols.append(dict(M=M, q=1, l=0, lines=[X[a], X[b], X[a]+X[b]], eps=(1, 1, -1)))
    # ---- Step B
    for i in range(T):
        for j in range(i+1, T):
            for s in (1, -1):
                st['pairs'] += 1
                kap = (Ws[i][0] + s*Ws[j][0], Ws[i][1] + s*Ws[j][1])
                u = (1, 0) if s == -1 else (0, 1)
                uw = gmul(u, ws[j])
                qs = {}
                for f in ((ws[i][0] + uw[0], ws[i][1] + uw[1]), (ws[i][0] - uw[0], ws[i][1] - uw[1])):
                    for q, e in sq_primes(gnorm(f), M).items(): qs[q] = max(qs.get(q, 0), e)
                for q in sorted(qs):
                    st['cand'] += 1
                    for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                        sgc = gconj(sg); h = 0; base = kap
                        while True:
                            h += 1
                            # base <- base * sigma^2 / conj(sigma)^2
                            nb = gdivexact(gmul(base, gmul(sg, sg)), gmul(sgc, sgc))
                            if nb is None: break
                            base = nb
                            for t in range(T):
                                for e3 in (1, -1):
                                    st['testsB'] += 1
                                    Hp = (c3d*base[0] + c3n*e3*Ws[t][0], c3d*base[1] + c3n*e3*Ws[t][1])
                                    if Hp == (0, 0): st['zero'] += 1; continue
                                    g = math.gcd(abs(Hp[0]), abs(Hp[1])); N = (Hp[0]*Hp[0] + Hp[1]*Hp[1])//(g*g)
                                    v = 0
                                    while N % q == 0: N //= q; v += 1
                                    st['vsum'] += v; st['pure'] += (N == 1)
                                    if N != 1 or v % 4: continue
                                    n3 = v//4; l = h + n3
                                    if n3 == 0 and Ws[t][1] == 0: continue     # third line would have deviation 0
                                    st['flagged'] += 1
                                    x1 = gmul(Ws[i], gpow(sg, 4*l))[1]; x2 = gmul(Ws[j], gpow(sg, 4*l))[1]
                                    x3 = q**(2*h) * gmul(Ws[t], gpow(sg, 4*n3))[1]
                                    if c3d*(x1 + s*x2) + c3n*e3*x3 == 0:
                                        sols.append(dict(M=M, q=q, l=l, sigma=sg, lines=[(Ws[i], l), (Ws[j], l), (Ws[t], n3)], eps=(1, s, e3)))
    return sols, st
