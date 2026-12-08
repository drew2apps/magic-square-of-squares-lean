# Written with Claude (an AI model). Tier D.
# Step 1 (rank two): Z[i]-structure of S(Q(i)), conj on the basis, G and kappa in the basis, Gram matrix M, and an
# exact-height check of  4(Psi_1 + i Psi_i) = H(Rt, conj Rt)  vs  the closed form  conj(mu) * gamma^T M gamma
# at points R1 = alpha.Q + T (Rt = 2 R1 - kappa, gamma = 2 alpha - (1+i) g).  Heights: absolute (PARI over Q).
# Release 0.9.2 (R092): the structure of a rank-2 fibre (models and degenerate points). Supports the LEDGER row
# "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, math, random
sys.path.insert(0, '.')
from r2core import *

def fibre_struct(r, s, core_pts=None, verbose=True):
    B = build(r, s); S = B['S']; En = B['En']; n = B['n']
    cn = int(P.core(abs(n))); f = math.isqrt(n*n // (cn*cn)); assert f*f*cn*cn == n*n
    Ec = P.ellinit([0, 0, 0, -cn*cn, 0])
    lo, hi, bc = rational_basis(Ec)
    if bc is None: return dict(tau=[r, s], lo=lo, hi=hi, skipped='no independent basis found (ellrank effort <= 8)'), None
    tt = math.isqrt(f); assert tt*tt == f
    basisEn = [[tt*tt*p[0], tt**3*p[1]] for p in bc]
    for p in basisEn: assert P.ellisoncurve(En, p)
    M = P.ellheightmatrix(En, basisEn)
    lam = B['roots'][0]
    Q = [nfify(toS_from_En(p, lam)) for p in basisEn]
    for q in Q: assert P.ellisoncurve(S, q)
    # conj action on Q_j: conj(Q) = [mu] Q, mu a unit
    mus = []
    for q in Q:
        cq = conjpt(q); found = None
        for (a, b) in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            if cq == nfify(gmul(S, q, a, b)): found = (a, b)
        mus.append(found)
    assert mus[0] == mus[1] and mus[0] is not None, mus
    mu = mus[0]
    # pairing checks: <Q_j, Q_k>_S = M_jk, <Q_j, i Q_k> = 0
    err = 0.0
    for j in range(2):
        for k in range(2):
            err = max(err, abs(float(hpair_S(S, Q[j], Q[k]) - M[j][k])), abs(float(hpair_S(S, Q[j], iS(Q[k])))))
    # saturation over Q(i) of Z[i]Q1 + Z[i]Q2 (index 2^k): test (1+i)-divisibility of eps.Q + T, eps in {0,1}^2 x {0,i}...
    T = [nfify(t) for t in torsion(S)]
    extra = []
    reps = []
    for a1 in range(2):
        for b1 in range(2):
            for a2 in range(2):
                for b2 in range(2):
                    if (a1, b1, a2, b2) == (0, 0, 0, 0): continue
                    reps.append((a1, b1, a2, b2))
    for (a1, b1, a2, b2) in reps:
        X0 = add(S, gmul(S, Q[0], a1, b1), gmul(S, Q[1], a2, b2))
        for t in T:
            X = add(S, X0, t)
            Y = add(S, X, neg(S, iS(X)))      # (1 - i) X
            if P.ellisdivisible(S, Y, 2): extra.append(((a1, b1, a2, b2), str(t)))
    # G and kappa
    G = nfify(S_from_D(B, W, 1)); kap = nfify(S_from_D(B, P(1), -1))
    # coordinates of G: H(G, Q_k) = sum_j g_j M_jk  (H sesquilinear: H(g.Q, Q_k) = sum g_j H(Q_j,Q_k) = sum g_j M_jk)
    hG = [complex(H_S(S, G, Q[k])) for k in range(2)]
    Mi = P.matsolve(M, P.matid(2))
    gc = [sum(hG[k]*float(Mi[k][j]) for k in range(2)) for j in range(2)]   # M symmetric
    g = [complex(round(z.real), round(z.imag)) for z in gc]
    gi = [(int(z.real), int(z.imag)) for z in g]
    Gchk = add(S, gmul(S, Q[0], *gi[0]), gmul(S, Q[1], *gi[1]))
    dG = add(S, G, neg(S, Gchk)); Gtors = int(P.ellorder(S, dG))
    # kappa = (1+i) G + T ?
    k1 = add(S, gmul(S, G, 1, 1), neg(S, kap)); ktors = int(P.ellorder(S, k1))
    hGv = float(P.ellheight(S, G))/2
    out = dict(tau=[r, s], n=n, core_n=cn, e0=B['e0'], ab=B['ab'], lo=lo, hi=hi,
               basis=[[str(c) for c in p] for p in basisEn], M=[[float(M[j][k]) for k in range(2)] for j in range(2)],
               detM=float(P.matdet(M)), mu=mu, pair_err=err, one_plus_i_extra=extra, g=gi, g_float=[str(z) for z in gc],
               G_minus_gQ_order=Gtors, kappa_minus_1pi_G_order=ktors, hG=hGv)
    if verbose: print(json.dumps(out), flush=True)
    return out, dict(B=B, S=S, Q=Q, M=M, G=G, kap=kap, T=T, mu=mu, g=gi)

def identity_check(ctx, ntest=6, seed=1):
    S, Q, M, kap, mu, g = ctx['S'], ctx['Q'], ctx['M'], ctx['kap'], ctx['mu'], ctx['g']
    rnd = random.Random(seed); res = []
    T = ctx['T']
    for _ in range(ntest):
        al = [(rnd.randint(-3, 3), rnd.randint(-3, 3)) for j in range(2)]
        t = T[rnd.randrange(len(T))]
        R1 = add(S, add(S, gmul(S, Q[0], *al[0]), gmul(S, Q[1], *al[1])), t)
        Rt = add(S, mul(S, R1, 2), neg(S, kap))
        cR = conjpt(Rt)
        Hv = complex(H_S(S, Rt, cR))               # = 4 (Psi_1 + i Psi_i) for the pair (R1, conj R1)
        gam = [complex(2*al[j][0] - (g[j][0] - g[j][1]), 2*al[j][1] - (g[j][0] + g[j][1])) for j in range(2)]
        m = [[float(M[a][b]) for b in range(2)] for a in range(2)]
        Bq = m[0][0]*gam[0]**2 + 2*m[0][1]*gam[0]*gam[1] + m[1][1]*gam[1]**2
        mu_c = complex(mu[0], mu[1]).conjugate()
        res.append(dict(alpha=al, T=str(t), H=[Hv.real, Hv.imag], closed=[(mu_c*Bq).real, (mu_c*Bq).imag],
                        err=abs(Hv - mu_c*Bq)))
    return res

if __name__ == '__main__':
    for (r, s) in [tuple(map(int, a.split(','))) for a in sys.argv[1:]]:
        out, ctx = fibre_struct(r, s)
        if 'M' not in out: continue
        res = identity_check(ctx)
        print(json.dumps(dict(tau=[r, s], identity=res)), flush=True)
