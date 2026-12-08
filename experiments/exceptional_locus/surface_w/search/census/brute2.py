# Written with Claude (an AI model). Tier D. push3_search step 1: brute-force completeness check of jenum.py.
# Independent of fibdata.py / jtest.py / the push_lawAB json: own fibre data (PARI factorisation of ab, s1 s2, N and of
# W through 4W = (N^4 + J1^2)(N^4 + J2^2), every prime checked with isprime), own test written from the definitions of
# push2_joint Step 1, applied to ALL ordered pairs of normalised fibres with r, p <= R (numpy over sigma, exact ints).
# Output: the passing pairs; compared with enum_1000.json restricted to r, p <= R.
import sys, json, time, math
import numpy as np
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)

def fac(n):
    n = abs(int(n))
    if n <= 1: return {}
    f = pari.factor(n); d = {int(p): int(e) for p, e in zip(f[0], f[1])}
    for p in d: assert pari.isprime(p)
    return d

def leg(a, p): return pow(a % p, (p - 1) // 2, p) == 1   # (a/p) = 1, p odd prime not dividing a

def fibre(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    W = s1**8 + 14*s1**4*s2**4 + s2**8
    J1, J2 = s1*s1 - 2*s1*s2 - s2*s2, s1*s1 + 2*s1*s2 - s2*s2
    A, B = N**4 + J1*J1, N**4 + J2*J2; assert A*B == 4*W
    fW = {}
    for d in (fac(A), fac(B)):
        for p, e in d.items(): fW[p] = fW.get(p, 0) + e
    fW[2] -= 2
    if fW[2] == 0: del fW[2]
    assert math.prod(p**e for p, e in fW.items()) == W
    ab, s12 = abs(a*b), abs(s1*s2)
    fab, fs, fN = fac(ab), fac(s12), fac(N)
    condA = sorted(p for p in set(fs) | set(fN) | set(fW) if p % 4 == 1)
    condB = sorted(p for p in set(fab) | set(fN) | set(fW) if p % 4 == 1)
    assert len(condA) < 63 and len(condB) < 63
    colA = {q: sum(1 << j for j, p in enumerate(condA) if not leg(q, p)) for q in fab}
    colB = {q: sum(1 << j for j, p in enumerate(condB) if not leg(q, p)) for q in fs if q % 8 in (1, 7)}
    coreab = [q for q, e in fab.items() if e % 2]
    sigA = 0
    for q in coreab: sigA ^= colA[q]
    return dict(r=r, s=s, ab=ab, s12=s12, fab=fab, fs=fs, colA=colA, colB=colB, sigA=sigA)

def fibres(R):
    return [fibre(r, s) for r in range(2, R + 1) for s in range(1, r) if (r - s) % 2 and math.gcd(r, s) == 1]

def run(R):
    t0 = time.time(); F = fibres(R); n = len(F); t1 = time.time()
    AB = np.array([f['ab'] for f in F], dtype=np.int64); S12 = np.array([f['s12'] for f in F], dtype=np.int64)
    SIG = np.array([f['sigA'] for f in F], dtype=np.int64)
    # per small prime q (q <= 2R, the only primes that can divide a gcd(ab_x, s1s2_y)): arrays over fibres
    small = sorted({q for f in F for q in f['fs']})
    colB_arr = {q: np.array([f['colB'].get(q, 0) for f in F], dtype=np.int64) for q in small}
    colA_arr = {q: np.array([f['colA'].get(q, 0) for f in F], dtype=np.int64) for q in small}
    def vpar(G, q):  # parity of v_q(G), vectorised
        par = np.zeros(G.shape, dtype=np.int64); G = G.copy()
        while True:
            m = (G % q == 0)
            if not m.any(): return par
            par ^= m.astype(np.int64); G = np.where(m, G // q, G)
    surv = []
    for i, T in enumerate(F):
        # c1: g = core gcd(ab_T, s12_S); h = coreab_T / g in K_A(T)  <=>  synd_A,T(g) == sigA_T;  g in K_B(S)
        G1 = np.gcd(np.int64(T['ab']), S12)
        sA = np.zeros(n, dtype=np.int64); sB = np.zeros(n, dtype=np.int64)
        for q in T['fab']:
            if q > 2*R: continue
            par = vpar(G1, q)
            if not par.any(): continue
            sA ^= np.where(par == 1, T['colA'][q], 0); sB ^= np.where(par == 1, colB_arr[q], 0)
        c1 = (sA == T['sigA']) & (sB == 0)
        if not c1.any(): continue
        # c2: g' = core gcd(s12_T, ab_S); g' in K_B(T), h' = coreab_S / g' in K_A(S) <=> synd_A,S(g') == sigA_S
        G2 = np.gcd(np.int64(T['s12']), AB)
        tB = np.zeros(n, dtype=np.int64); tA = np.zeros(n, dtype=np.int64)
        for q in T['fs']:
            par = vpar(G2, q)
            if not par.any(): continue
            assert q in T['colB'], (T['r'], T['s'], q)   # support: primes of ab are +-1 mod 8
            tB ^= np.where(par == 1, T['colB'][q], 0); tA ^= np.where(par == 1, colA_arr[q], 0)
        c2 = (tB == 0) & (tA == SIG)
        for j in np.nonzero(c1 & c2)[0]:
            surv.append(((T['r'], T['s']), (F[j]['r'], F[j]['s'])))
    return n, surv, t1 - t0, time.time() - t1

if __name__ == '__main__':
    R = int(sys.argv[1])
    n, surv, tf, tp = run(R)
    print('R', R, 'fibres', n, 'pairs', n*n, 'passing', len(surv), 'fibre data %.0fs, pairs %.0fs' % (tf, tp), flush=True)
    mine = set((tuple(a), tuple(b)) for a, b in surv)
    ref = set()
    for v in json.load(open('../joint/enum_1000.json')):
        if v['tau'][0] <= R and v['sigma'][0] <= R: ref.add((tuple(v['tau']), tuple(v['sigma'])))
    print('enum_1000.json restricted to r,p <=', R, ':', len(ref), '| mine - ref', len(mine - ref), sorted(mine - ref)[:10],
          '| ref - mine', len(ref - mine), sorted(ref - mine)[:10])
    json.dump(sorted(mine), open('brute2_%d.json' % R, 'w'))
