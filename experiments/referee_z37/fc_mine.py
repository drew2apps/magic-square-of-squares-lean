# Written by an AI model (z37), not read by a person.
"""Independent implementation (z37) of Steps C0, A, B of FIXED_COFACTOR.md, written from the prose, not from hgm.py.
Differences from hgm.py on purpose:
  * w of norm M^2 found by brute force over a^2 + b^2 = M^2 (no Gaussian prime factorisation of M);
  * Step B candidates q: all primes q = 1 mod 4, q not dividing M, with q | N(kappa) (sympy factorint), and the
    exponent h is read from the sigma-bar-adic valuation of kappa computed directly (no use of the factorisation
    kappa = (w1 + u w2)(w1 - u w2)); the q^2 | N(w1 +- u w2) count is computed separately only as a counter;
  * relations are confirmed on explicit deviations x = q^(2(l-n)) Im(W sigma^(4n)) and on e^2 +- x being squares;
  * a general weighted mode (weights c1, c2, c3 on ordered positions, identities H = 0 expanded) for controls.
"""
import math, sys
from sympy import factorint, isprime

def mul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def cj(x): return (x[0], -x[1])
def nrm(x): return x[0]*x[0] + x[1]*x[1]
def pw(x, n):
    r = (1, 0); b = x
    while n:
        if n & 1: r = mul(r, b)
        b = mul(b, b); n >>= 1
    return r
def divex(x, y):
    n = nrm(y); t = mul(x, cj(y))
    if t[0] % n or t[1] % n: return None
    return (t[0]//n, t[1]//n)
def content(x): return math.gcd(abs(x[0]), abs(x[1]))
def prim(x):
    g = content(x); return (x[0]//g, x[1]//g)

_sig = {}
def sigma_of(q):
    """a + bi with a > b > 0, a^2 + b^2 = q (brute force)."""
    if q in _sig: return _sig[q]
    for b in range(1, math.isqrt(q) + 1):
        a2 = q - b*b; a = math.isqrt(a2)
        if a*a == a2 and a > b: _sig[q] = (a, b); return (a, b)
    raise ValueError(q)

def all_prime_1mod4(M):
    return all(p % 4 == 1 for p in factorint(M))

def Wlist(M):
    """canonical W = w^2 (W.re > 0 or W.re == 0 < W.im), with w^2 = W exactly; one per unit class of w."""
    out = []
    for a in range(1, M + 1):
        b2 = M*M - a*a; b = math.isqrt(b2)
        if b*b != b2: continue
        w = (a, b); W = mul(w, w)
        if not (W[0] > 0 or (W[0] == 0 and W[1] > 0)):
            w = mul((0, 1), w); W = mul(w, w)
        assert W[0] > 0 or (W[0] == 0 and W[1] > 0)
        out.append((w, W))
    Ws = [W for _, W in out]
    assert len(set(Ws)) == len(Ws)
    tau = 1
    for p, k in factorint(M).items(): tau *= 2*k + 1
    assert len(out) == tau, (M, len(out), tau)
    return out

def val_sigbar(k, sb):
    v = 0
    while True:
        d = divex(k, sb)
        if d is None: return v
        k = d; v += 1

def vq(n, q):
    v = 0
    while n % q == 0: n //= q; v += 1
    return v, n

def is_square(n): return n >= 0 and math.isqrt(n)**2 == n

def check_config(M, q, l, lines_W_n, eps, sg, c=(1, 1, 1)):
    """explicit deviations; returns positive deviations X and signs s with sum c_i s_i X_i = 0, or None."""
    e = M * q**l
    xs = []
    for (W, n) in lines_W_n:
        x = q**(2*(l - n)) * mul(W, pw(sg, 4*n))[1]
        xs.append(x)
    if any(x == 0 for x in xs): return None
    if sum(ci*ei*x for ci, ei, x in zip(c, eps, xs)) != 0: return None
    X = [abs(x) for x in xs]
    if len(set(X)) != 3: return None
    for x in X:
        assert is_square(e*e + x) and is_square(e*e - x), (M, q, l, x)
    return [(ci, ei*(1 if x > 0 else -1)*abs(x)) for ci, ei, x in zip(c, eps, xs)]

# ------------------------------------------------------------------ unweighted solver with counters
def solve_unweighted(M):
    WL = Wlist(M); T = len(WL); ws = [w for w, _ in WL]; Ws = [W for _, W in WL]
    st = dict(tau=T, pairs0=0, triples=0, fourth=0, pairs=0, cand=0, testsB=0, flagged=0, zero=0, vsum=0, pure=0,
              candN=0, candv=0)
    sols = []
    # C0
    X = sorted(set(abs(W[1]) for W in Ws if W[1] != 0)); SX = set(X)
    for a in range(len(X)):
        for b in range(a + 1, len(X)):
            st['pairs0'] += 1
            if X[a] + X[b] in SX: sols.append(('C0', M, X[a], X[b]))
    # A
    for i in range(T):
        for j in range(i + 1, T):
            for k in range(j + 1, T):
                for s2 in (1, -1):
                    for s3 in (1, -1):
                        st['triples'] += 1
                        H = (Ws[i][0] + s2*Ws[j][0] + s3*Ws[k][0], Ws[i][1] + s2*Ws[j][1] + s3*Ws[k][1])
                        if H == (0, 0): st['zero'] += 1; continue
                        if H[1] == 0: continue
                        N = nrm(prim(H))
                        if N == 1: continue
                        r = math.isqrt(math.isqrt(N))
                        if r**4 != N: continue
                        st['fourth'] += 1
                        f = factorint(r)
                        if len(f) != 1: continue
                        (q, l), = f.items()
                        if q % 4 != 1 or M % q == 0: continue
                        a_, b_ = sigma_of(q)
                        for sg in ((a_, b_), (a_, -b_)):
                            res = check_config(M, q, l, [(Ws[i], l), (Ws[j], l), (Ws[k], l)], (1, s2, s3), sg)
                            if res: sols.append(('A', M, q, l, res))
    # B
    for i in range(T):
        for j in range(i + 1, T):
            for s in (1, -1):
                st['pairs'] += 1
                kap = (Ws[i][0] + s*Ws[j][0], Ws[i][1] + s*Ws[j][1])
                # counter only: q^2 | N(w_i +- u w_j)
                u = (1, 0) if s == -1 else (0, 1)
                uw = mul(u, ws[j])
                qq = set()
                for f in ((ws[i][0] + uw[0], ws[i][1] + uw[1]), (ws[i][0] - uw[0], ws[i][1] - uw[1])):
                    nf = nrm(f)
                    for p, e in factorint(nf).items():
                        if e >= 2 and p % 4 == 1 and M % p: qq.add(p)
                assert nrm(mul((ws[i][0] + uw[0], ws[i][1] + uw[1]), (ws[i][0] - uw[0], ws[i][1] - uw[1]))) == nrm(kap)
                st['cand'] += len(qq)
                for q in sorted(factorint(nrm(kap))):
                    if q % 4 != 1 or M % q == 0: continue
                    st['candN'] += 1
                    a_, b_ = sigma_of(q)
                    for sg in ((a_, b_), (a_, -b_)):
                        sb = cj(sg)
                        v = val_sigbar(kap, sb)
                        if v >= 2: st['candv'] += 1; assert q in qq
                        for h in range(1, v//2 + 1):
                            base = divex(mul(kap, pw(sg, 2*h)), pw(sb, 2*h))
                            assert base is not None
                            for t in range(T):
                                for e3 in (1, -1):
                                    st['testsB'] += 1
                                    Hp = (base[0] + e3*Ws[t][0], base[1] + e3*Ws[t][1])
                                    if Hp == (0, 0): st['zero'] += 1; continue
                                    N = nrm(prim(Hp))
                                    vv, rest = vq(N, q)
                                    st['vsum'] += vv; st['pure'] += (rest == 1)
                                    if rest != 1 or vv % 4: continue
                                    n3 = vv // 4; l = h + n3
                                    if n3 == 0 and Ws[t][1] == 0: continue
                                    st['flagged'] += 1
                                    res = check_config(M, q, l, [(Ws[i], l), (Ws[j], l), (Ws[t], n3)], (1, s, e3), sg)
                                    if res: sols.append(('B', M, q, l, res))
    return sols, st

# ------------------------------------------------------------------ weighted solver (controls)
def canon_rel(rel):
    a = tuple(sorted(rel)); b = tuple(sorted((c, -x) for c, x in rel))
    return min(a, b)

def solve_weighted(M, c, E):
    """all weighted relations sum c_i s_i X_i = 0 at centre roots M q^l <= E (q = 1 mod 4 prime, q not | M c1 c2 c3,
    l >= 1, q-reduced) from Steps A, B (with identities H = 0 or H' = 0 expanded), and at centre root M (C0).
    Returns dict {(q, l): set(canon rel)} and set C0."""
    WL = Wlist(M); T = len(WL); Ws = [W for _, W in WL]
    cprod = c[0]*c[1]*c[2]
    out = {}; zeroA = 0; zeroB = 0
    def add(q, l, res, tag):
        out.setdefault((q, l), {})[canon_rel(res)] = tag
    # C0
    C0 = set()
    X = sorted(set(abs(W[1]) for W in Ws if W[1] != 0)); SX = set(X)
    for X1 in X:
        for X2 in X:
            if X2 == X1: continue
            for s2 in (1, -1):
                t = c[0]*X1 + s2*c[1]*X2
                if t == 0 or abs(t) % c[2]: continue
                X3 = abs(t) // c[2]
                if X3 in SX and X3 != X1 and X3 != X2:
                    C0.add(canon_rel([(c[0], X1), (c[1], s2*X2), (c[2], -(1 if t > 0 else -1)*X3)]))
    qs_all = [q for q in range(5, E // M + 1) if q % 4 == 1 and isprime(q) and M % q and cprod % q]
    # A: ordered distinct triples
    for i in range(T):
        for j in range(T):
            if j == i: continue
            for k in range(T):
                if k == i or k == j: continue
                for s2 in (1, -1):
                    for s3 in (1, -1):
                        H = (c[0]*Ws[i][0] + c[1]*s2*Ws[j][0] + c[2]*s3*Ws[k][0],
                             c[0]*Ws[i][1] + c[1]*s2*Ws[j][1] + c[2]*s3*Ws[k][1])
                        if H == (0, 0):
                            zeroA += 1
                            for q in qs_all:
                                a_, b_ = sigma_of(q)
                                l = 1
                                while M * q**l <= E:
                                    for sg in ((a_, b_), (a_, -b_)):
                                        res = check_config(M, q, l, [(Ws[i], l), (Ws[j], l), (Ws[k], l)], (1, s2, s3), sg, c)
                                        if res: add(q, l, res, 'A0')
                                    l += 1
                            continue
                        if H[1] == 0: continue
                        N = nrm(prim(H))
                        if N == 1: continue
                        r = math.isqrt(math.isqrt(N))
                        if r**4 != N: continue
                        f = factorint(r)
                        if len(f) != 1: continue
                        (q, l), = f.items()
                        if q % 4 != 1 or M % q == 0 or cprod % q == 0 or M * q**l > E: continue
                        a_, b_ = sigma_of(q)
                        for sg in ((a_, b_), (a_, -b_)):
                            res = check_config(M, q, l, [(Ws[i], l), (Ws[j], l), (Ws[k], l)], (1, s2, s3), sg, c)
                            if res: add(q, l, res, 'A')
    # B: positions (pa, pb) at n = l, position pc at n = l - h
    for pc in range(3):
        pa, pb = [p for p in range(3) if p != pc]
        for i in range(T):
            for j in range(T):
                if j == i: continue
                for s in (1, -1):
                    kap = (c[pa]*Ws[i][0] + s*c[pb]*Ws[j][0], c[pa]*Ws[i][1] + s*c[pb]*Ws[j][1])
                    assert kap != (0, 0)
                    Nk = nrm(kap)
                    for q in qs_all:
                        if Nk % q: continue
                        a_, b_ = sigma_of(q)
                        for sg in ((a_, b_), (a_, -b_)):
                            sb = cj(sg)
                            v = val_sigbar(kap, sb)
                            for h in range(1, v//2 + 1):
                                if M * q**h > E: break
                                base = divex(mul(kap, pw(sg, 2*h)), pw(sb, 2*h))
                                for t in range(T):
                                    for e3 in (1, -1):
                                        Hp = (base[0] + e3*c[pc]*Ws[t][0], base[1] + e3*c[pc]*Ws[t][1])
                                        if Hp == (0, 0):
                                            zeroB += 1; ls = range(h, 200)
                                        else:
                                            N = nrm(prim(Hp)); vv, rest = vq(N, q)
                                            if rest != 1 or vv % 4: continue
                                            ls = [h + vv // 4]
                                        for l in ls:
                                            if M * q**l > E: break
                                            n3 = l - h
                                            lw = [None, None, None]; ep = [None, None, None]
                                            lw[pa] = (Ws[i], l); lw[pb] = (Ws[j], l); lw[pc] = (Ws[t], n3)
                                            ep[pa] = 1; ep[pb] = s; ep[pc] = e3
                                            res = check_config(M, q, l, lw, tuple(ep), sg, c)
                                            if res: add(q, l, res, ('B0' if Hp == (0, 0) else ('B' if n3 else 'Bn0')) + '@' + str(pc))
    return out, C0, zeroA, zeroB
