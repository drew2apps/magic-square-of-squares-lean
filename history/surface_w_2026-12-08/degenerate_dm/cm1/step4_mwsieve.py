# Written with Claude (an AI model). Tier D.
# Step 4: Mordell-Weil sieve for the reality condition N(x(alpha G + T)) = 1 on D(Q(i)) ~ S(Q(i)) = Z[i]G + E[2].
# Output: the set of (alpha mod M, T) allowed by all primes used; compare with the 8 degenerate points.
import sys, math, json, time
import numpy as np
sys.path.insert(0, '.')
from step1 import *
from step2_sieve import qred, ec_add, red_pt

def xD_val(R, c, p):
    """x = V/U at reduced point R (affine tuple or None=O) for consts c = (r,s,t,q,C,D,A,B) mod p; (num,den) or None."""
    if R is None: return (1, 1)
    r_, s_, t_, q, C, D, A, Bq, YA = c
    X, Y = R
    XW = (X + r_) % p; YW = (Y + s_*X + t_) % p
    i2q = pow(2*q, -1, p)
    Nu = (2*q*(XW + C) - D*D*i2q) % p
    if YW != 0 or Nu != 0:
        return ((YW + Nu) % p, YW)
    if YA == 0: return None
    iq2 = pow(q*q, -1, p)
    num = (XW*D*i2q*pow(q, -1, p) + Bq) % p          # XD/(2q^2) + B
    den = (XW*XW*iq2*pow(4, -1, p) - A) % p           # X^2/(4q^2) - A
    if den == 0 and num == 0: return None
    return ((den + num) % p, den)                     # x = 1 + num/den

def prime_table(B, GS, iGS, T, p):
    rho = None
    for g in range(2, p):
        c = pow(g, (p-1)//4, p)
        if c*c % p == p - 1: rho = c; break
    Ap = qred(B['A'], rho, p)
    if Ap is None or Ap == 0 or qred(B['A'], p - rho, p) != Ap: return None
    Ep = P.ellinit([0, 0, 0, Ap, 0], p)
    grp = P.ellgroup(Ep, None, 1)
    cyc = [int(c) for c in grp[1]]; gens = [(int(P.lift(g[0])), int(P.lift(g[1]))) for g in grp[2]]
    if len(cyc) == 1: cyc.append(1); gens.append(None)
    d1, d2 = cyc
    def enum(gens):
        look = {}; pts = [[None]*d2 for _ in range(d1)]
        base = None
        for i in range(d1):
            cur = base
            for j in range(d2):
                pts[i][j] = cur; look[cur] = (i, j)
                cur = ec_add(cur, gens[1], Ap, p) if gens[1] is not None else cur
            base = ec_add(base, gens[0], Ap, p)
        return look, pts
    def emul(Q, k):
        R = None; B_ = Q
        while k:
            if k & 1: R = ec_add(R, B_, Ap, p)
            B_ = ec_add(B_, B_, Ap, p); k >>= 1
        return R
    def ok(gens):
        if emul(gens[0], d1) is not None: return False
        if gens[1] is not None and emul(gens[1], d2) is not None: return False
        return True
    look, pts = (enum(gens) if ok(gens) else ({}, None))
    if len(look) != d1*d2:
        # own basis: g1 of order d1, then g2 of order dividing d2 independent of g1
        allpts = []
        for X in range(p):
            rhs = (X*X*X + Ap*X) % p
            if rhs == 0: allpts.append((X, 0)); continue
            if pow(rhs, (p-1)//2, p) == 1:
                Y = int(P.lift(P.sqrt(P.Mod(rhs, p)))); allpts.append((X, Y))
        primes_d1 = [int(z) for z in P.factor(d1)[0]] if d1 > 1 else []
        g1 = None
        for Q in allpts:
            if emul(Q, d1) is None and all(emul(Q, d1//l) is not None for l in primes_d1): g1 = Q; break
        if g1 is None: return None
        if d2 == 1: gens = [g1, None]; look, pts = enum(gens)
        else:
            for Q in allpts:
                if emul(Q, d2) is not None: continue
                look, pts = enum([g1, Q])
                if len(look) == d1*d2: gens = [g1, Q]; break
        if len(look) != d1*d2: return None
    embs = []
    for rh in (rho, p - rho):
        chg = B['chg']
        c = [qred(chg[1], rh, p), qred(chg[2], rh, p), qred(chg[3], rh, p), qred(B['q'], rh, p), B['C'] % p, B['D'] % p,
             (-B['e0']*B['s2']**2) % p, (4*(-B['e0']*B['s2']**2)) % p,
             qred(B['EW'][0]*B['EW'][1] - B['EW'][2], rh, p)]
        if any(z is None for z in c) or c[3] == 0: return None
        if qred(B['A'], rh, p) != Ap: return None
        g = red_pt(GS, rh, p); ig = red_pt(iGS, rh, p)
        if g is None or ig is None: return None
        lg = look[g]; lig = look[ig]; lT = [look[red_pt(t, rh, p)] for t in T]
        num = np.zeros((d1, d2), dtype=np.int64); den = np.zeros((d1, d2), dtype=np.int64); und = np.zeros((d1, d2), dtype=bool)
        for i in range(d1):
            for j in range(d2):
                v = xD_val(pts[i][j], c, p)
                if v is None: und[i, j] = True
                else: num[i, j], den[i, j] = v
        embs.append((lg, lig, lT, num, den, und))
    return dict(p=p, d1=d1, d2=d2, embs=embs, pts=pts, look=look, gens=gens)

def allowed(tab, a, b, t):
    """vectorised: a, b, t int arrays -> bool array."""
    p, d1, d2 = tab['p'], tab['d1'], tab['d2']
    vals = []
    for (lg, lig, lT, num, den, und) in tab['embs']:
        lt = np.array(lT)
        i = (a*lg[0] + b*lig[0] + lt[t, 0]) % d1
        j = (a*lg[1] + b*lig[1] + lt[t, 1]) % d2
        vals.append((num[i, j], den[i, j], und[i, j]))
    (n1, e1, u1), (n2, e2, u2) = vals
    return u1 | u2 | (((n1*n2 - e1*e2) % p) == 0)

def sieve(r, s, Pmax=2000, budget=3*10**7, smooth=13, verbose=False):
    B = build(r, s); En = B['En']
    Rk = P.ellrank(En, 1)
    if not (int(Rk[0]) == 1 and int(Rk[1]) == 1): return None
    G = P.ellsaturation(En, [Rk[3][0]], 200)[0]
    S = B['S']; GS = toS_from_En(G, B['roots'][0]); iGS = iS(GS)
    tors = P.elltors(S)
    T = [[0]]
    for g, o in zip(list(tors[2]), [int(o) for o in tors[1]]):
        newT = []
        for t in T:
            cur = t
            for j in range(o): newT.append(cur); cur = P.elladd(S, cur, g)
        T = newT
    nT = len(T)
    bad = abs(2*B['n']*B['e0']*B['k']*B['s1']*B['s2'])
    # candidate primes with smooth exponent
    cands = []
    for p in range(5, Pmax):
        if p % 4 != 1 or not P.isprime(p) or bad % p == 0: continue
        Ap = int(P.lift(P(B['A']))) % p
        if Ap == 0: continue
        e = int(P.ellgroup(P.ellinit([0, 0, 0, Ap, 0], p))[0])
        f = P.factor(e)
        if max(int(q) for q in f[0]) <= smooth: cands.append((e, p))
    cands.sort()
    M = 1; a = np.zeros(nT, dtype=np.int64); b = np.zeros(nT, dtype=np.int64); t = np.arange(nT)
    used = []
    for (e, p) in cands:
        Mn = M * e // math.gcd(M, e); f = Mn // M
        if f*f*len(a) > budget: continue
        tab = prime_table(B, GS, iGS, T, p)
        if tab is None: continue
        if f > 1:
            ii, jj = np.meshgrid(np.arange(f), np.arange(f), indexing='ij')
            ii = ii.ravel(); jj = jj.ravel()
            a = (a[:, None] + M*ii[None, :]).ravel(); b = (b[:, None] + M*jj[None, :]).ravel(); t = np.repeat(t, f*f)
            M = Mn
        keep = allowed(tab, a, b, t)
        a, b, t = a[keep], b[keep], t[keep]
        used.append(p)
        if verbose: print(p, e, M, len(a), flush=True)
    # known real points from an exact search (box K = 3)
    known = []
    for aa in range(-2, 3):
        for bb in range(-2, 3):
            for ti in range(nT):
                R = P.elladd(S, P.elladd(S, P.ellmul(S, GS, aa), P.ellmul(S, iGS, bb)), T[ti])
                x = xD_from_S(B, R)
                if x is not None and P(x)**4 == 1: known.append((aa % M, bb % M, ti))
    surv = sorted(set(zip(a.tolist(), b.tolist(), t.tolist())))
    extra = [z for z in surv if z not in set(known)]
    def cen(z): z %= M; return z - M if z > M//2 else z
    ext = sorted(((cen(x)**2 + cen(y)**2, cen(x), cen(y), tt) for (x, y, tt) in extra))
    small = []
    for (nn, x, y, tt) in ext:
        if nn > 2000: break
        R = P.elladd(S, P.elladd(S, P.ellmul(S, GS, x), P.ellmul(S, iGS, y)), T[tt])
        xx = xD_from_S(B, R)
        isreal = bool((P.norm(P(xx)) == 1) if str(P.type(P(xx))) == 't_POLMOD' else (P(xx)**2 == 1))
        small.append((x, y, tt, str(xx), isreal))
    big = [e for e in ext if e[0] > 2000]
    minN = big[0][0] if big else None
    return dict(tau=[r, s], M=M, primes=used, survivors=len(surv), known=len(set(known)), n_extra=len(extra),
                small_extra_checked=small, min_norm_unresolved=minN, min_norm_unresolved_over_hG=None)

if __name__ == '__main__':
    RMIN, RMAX = int(sys.argv[1]), int(sys.argv[2])
    res = []
    for r in range(RMIN, RMAX+1):
        for s in range(1, r):
            if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
            t0 = time.time()
            out = sieve(r, s)
            if out is None: continue
            out['secs'] = round(time.time() - t0, 1)
            print(json.dumps(out), flush=True); res.append(out)
    json.dump(res, open('step4_mwsieve_r%d_%d.json' % (RMIN, RMAX), 'w'), indent=1)
