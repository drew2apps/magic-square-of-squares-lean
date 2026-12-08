# Written with Claude (an AI model). Tier D.
# Step 2: search alpha = a + b i (|a|,|b| <= K) and torsion T for points R = alpha*G + T of S(Q(i)) ~ D(Q(i)) whose
# D-coordinate x = V/U has norm 1 (the "real" points = actual sigma with class e0). Sieve with split primes
# p = 1 mod 4 (both embeddings i -> rho, -rho), then exact check of survivors in PARI.
import sys, math, json, time
sys.path.insert(0, '.')
from step1 import *

def qred(z, rho, p):
    """reduce z in Q(i) (PARI polmod or rational) at embedding w -> rho mod p; None if p | denominator."""
    z = P.lift(P(z))
    if str(P.type(z)) == 't_POL':
        c0 = P.polcoef(z, 0); c1 = P.polcoef(z, 1)
    else:
        c0 = z; c1 = P(0)
    out = 0
    for c, e in ((c0, 0), (c1, 1)):
        num = int(P.numerator(c)); den = int(P.denominator(c))
        if den % p == 0: return None
        out = (out + num * pow(den, -1, p) * pow(rho, e, p)) % p
    return out

def ec_add(P1, P2, A, p):
    if P1 is None: return P2
    if P2 is None: return P1
    x1, y1 = P1; x2, y2 = P2
    if x1 == x2:
        if (y1 + y2) % p == 0: return None
        lam = (3*x1*x1 + A) * pow(2*y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam*lam - x1 - x2) % p
    return (x3, (lam*(x1 - x3) - y1) % p)

def red_pt(pt, rho, p):
    if len(pt) == 1: return None
    X = qred(pt[0], rho, p); Y = qred(pt[1], rho, p)
    if X is None or Y is None: return None
    return (X, Y)

def multiples(G, A, p):
    tab = [None]; cur = G
    while cur is not None:
        tab.append(cur); cur = ec_add(cur, G, A, p)
        if len(tab) > 4*p + 10: raise RuntimeError
    return tab  # tab[j] = j*G, len = order

def xD_mod(R, consts, p):
    """x = V/U of the D-point of R, as (num, den) in P^1(F_p); 'U' if undetermined."""
    if R is None: return (1, 1)
    r_, s_, t_, q, C, D = consts
    X, Y = R
    XW = (X + r_) % p; YW = (Y + s_*X + t_) % p
    Nu = (2*q*(XW + C) - D*D*pow(2*q, -1, p)) % p
    if YW == 0 and Nu == 0: return 'U'
    return ((YW + Nu) % p, YW)

def setup_prime(B, GS, iGS, Tlist, p):
    rho = None
    for g in range(2, p):
        c = pow(g, (p-1)//4, p)
        if c*c % p == p - 1: rho = c; break
    out = []
    for rh in (rho, p - rho):
        A = qred(B['A'], rh, p)
        chg = B['chg']
        consts = [qred(chg[1], rh, p), qred(chg[2], rh, p), qred(chg[3], rh, p), qred(B['q'], rh, p), B['C'] % p, B['D'] % p]
        if A is None or A % p == 0 or any(c is None for c in consts) or consts[3] == 0: return None
        g = red_pt(GS, rh, p); ig = red_pt(iGS, rh, p)
        if g is None or ig is None: return None
        Ts = [red_pt(T, rh, p) for T in Tlist]
        out.append((A, consts, multiples(g, A, p), multiples(ig, A, p), Ts))
    return out

def test_ab(data, a, b, ti, p):
    vals = []
    for (A, consts, mg, mig, Ts) in data:
        R = ec_add(ec_add(mg[a % len(mg)], mig[b % len(mig)], A, p), Ts[ti], A, p)
        vals.append(xD_mod(R, consts, p))
    if 'U' in vals: return True
    (n1, d1), (n2, d2) = vals
    return (n1*n2 - d1*d2) % p == 0

def run(r, s, K, nprimes=16, verbose=False, pstart=4):
    B = build(r, s)
    En = B['En']
    Rk = P.ellrank(En, 1)
    if not (int(Rk[0]) == 1 and int(Rk[1]) == 1): return None
    G = P.ellsaturation(En, [Rk[3][0]], 200)[0]
    lam = B['roots'][0]; S = B['S']
    GS = toS_from_En(G, lam); iGS = iS(GS)
    tors = P.elltors(S)
    T = [[0]]
    for g, o in zip(list(tors[2]), [int(o) for o in tors[1]]):
        newT = []
        for t in T:
            cur = t
            for j in range(o): newT.append(cur); cur = P.elladd(S, cur, g)
        T = newT
    bad = abs(2*B['n']*B['e0']*B['k']*B['s1']*B['s2'])
    cand = [(a, b, ti) for a in range(-K, K+1) for b in range(-K, K+1) for ti in range(len(T))]
    p = pstart; used = []
    t0 = time.time()
    while len(used) < nprimes and len(cand) > 0:
        p += 1
        if p % 4 != 1 or not P.isprime(p) or bad % p == 0: continue
        data = setup_prime(B, GS, iGS, T, p)
        if data is None: continue
        cand = [c for c in cand if test_ab(data, c[0], c[1], c[2], p)]
        used.append(p)
        if verbose: print(p, len(cand), flush=True)
    # exact check of survivors
    real = []
    for (a, b, ti) in cand:
        Rpt = P.elladd(S, P.elladd(S, P.ellmul(S, GS, a), P.ellmul(S, iGS, b)), T[ti])
        x = xD_from_S(B, Rpt)
        assert x is not None
        if (P.norm(P(x)) == 1) if str(P.type(P(x))) == 't_POLMOD' else (P(x)**2 == 1):
            real.append((a, b, ti, str(x)))
    return dict(tau=[r, s], K=K, primes=used, survivors=len(cand), surv=[c for c in cand if not any(c[:3]==tuple(x[:3]) for x in real)], real=real, ntors=len(T), secs=round(time.time()-t0, 1))

if __name__ == '__main__':
    K = int(sys.argv[1]); RMAX = int(sys.argv[2]); RMIN = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    res = []
    for r in range(RMIN, RMAX+1):
        for s in range(1, r):
            if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
            out = run(r, s, K, pstart=int(sys.argv[3]) if len(sys.argv) > 3 else 4)
            if out is None: continue
            nondeg = [x for x in out['real'] if P(x[3])**4 != 1]
            out['nondegenerate'] = nondeg
            print(json.dumps(out), flush=True)
            res.append(out)
    json.dump(res, open('step2_K%d_r%d_%d.json' % (K, RMIN, RMAX), 'w'), indent=1)
