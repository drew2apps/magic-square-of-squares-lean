# Written with Claude (an AI model). Tier D.
# Rank-two degenerate class on one fibre: candidates delta = gamma in Z[i]^2 with |gamma^T M gamma| <= 4 C0* * scale
# and |gamma_2| < 2^(LOG2B+1), coset filter alpha = (gamma + (1+i) g)/2 in Lambda, then the archimedean circle test
# | x_D(alpha.Q + T) | = 1 at high precision (PARI, complex model of S; elliptic logarithms).
# Release 0.9.2 (R092): the thin set of Gaussian approximations on one rank-2 fibre (the rank-2 census). Supports the
# LEDGER row "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, math, time
sys.path.insert(0, '.')
from r2ctx import *
import enum2
CERT = [False]

def run(r, s, LOG2B, scale=1.0, verbose=True):
    t0 = time.time()
    out, ctx = context(r, s)
    if ctx is None:
        print(json.dumps(out), flush=True); return out
    digits = int(LOG2B*0.30103*4) + 60
    P.set_real_precision(digits); enum2.setprec(digits)
    B = ctx['B']; S = ctx['S']; Q = ctx['Q']; T = ctx['T']; Rb = ctx['Rb']; Cm = ctx['Cm']; g = ctx['g']
    # high-precision Gram matrix on E_n(Q) basis
    En = B['En']
    basis = [[P(c) for c in p] for p in out['basis']]
    bits = enum2.BITS[0]
    Mh = P.ellheightmatrix(En, basis, precision=bits)
    M = [[Mh[i][j] if False else P.component(P.component(Mh, j+1), i+1) for j in range(2)] for i in range(2)]
    I = P('I')
    gq = [P(g[j][0]) + P(g[j][1])*I for j in range(2)]
    # lattice checks: 2*Cm integral, (1+i) g integral
    for col in Cm:
        for c in col:
            assert P.denominator(P.real(2*c)) == 1 and P.denominator(P.imag(2*c)) == 1
    Cb = P(str(4*out['C0star']*scale))
    sols, npts, K = enum2.enumerate_shells(M, Cb, LOG2B)
    t1 = time.time()
    # coset filter
    Cmat = P.matrix(2, 2, [Cm[0][0], Cm[1][0], Cm[0][1], Cm[1][1]])   # columns = coords of Rb
    Cinv = P.matsolve(Cmat, P.matid(2))
    cands = []
    for v in sols:
        gam = [P(v[0]) + P(v[1])*I, P(v[2]) + P(v[3])*I]
        al = [(gam[j] + (1 + I)*gq[j])/2 for j in range(2)]
        kap = [Cinv[0][0]*0 + P.component(P.component(Cinv, 1), j+1)*al[0] + P.component(P.component(Cinv, 2), j+1)*al[1]
               for j in range(2)]
        if all(P.denominator(P.real(k)) == 1 and P.denominator(P.imag(k)) == 1 for k in kap):
            cands.append((v, kap, al))
    # complex model of S (the circle test needs only ~log10|k| + 60 digits)
    bits = int((LOG2B*0.30103 + 80)*3.33) + 64
    emb = lambda c: P.subst(P.lift(P(c)), 'w', I) if P(c).type() == 't_POLMOD' else P(c)
    SC = P.ellinit([0, 0, 0, emb(S[3]), 0], precision=bits)
    zp = lambda pt: P.ellpointtoz(SC, [emb(pt[0]), emb(pt[1])], precision=bits) if len(pt) == 2 else P(0)
    zR = [zp(Rb[j]) for j in range(2)]; ziR = [zp(nfify(iS(Rb[j]))) for j in range(2)]
    zT = [zp(t) for t in T]
    chg = B['chg']; rr, ss, tt = emb(chg[1]), emb(chg[2]), emb(chg[3])
    q = emb(B['q']); Cc = P(B['C']); Dc = P(B['D'])
    def xD_of_z(z):
        pt = P.ellztopoint(SC, z, precision=bits)
        if len(pt) == 1: return P(1)
        X, Y = pt[0], pt[1]
        XW = X + rr; YW = Y + ss*X + tt
        return 1 + (2*q*(XW + Cc) - Dc**2/(2*q))/YW
    res = []; nreal = 0; mins = []
    degen = set()
    for (v, kap, al) in cands:
        for it, t in enumerate(T):
            z = zT[it]
            for j in range(2):
                z = z + P.real(kap[j])*zR[j] + P.imag(kap[j])*ziR[j]
            try:
                xd = xD_of_z(z)
                dist = abs(float(P.abs(xd) - 1)) if True else None
                distP = P.abs(P.abs(xd) - 1)
            except Exception as e:
                dist = None; distP = None
            if distP is not None and distP < P(10)**(-int(LOG2B*0.30103 + 80)//2):
                nreal += 1
                res.append(dict(gamma=v, alpha=[str(a) for a in al], T=it, xD=str(P.round(xd*10**6)/10**6)))
            else:
                mins.append(dist if dist is not None else -1)
    t2 = time.time()
    hist = {}
    for v in sols:
        a2 = v[2]*v[2] + v[3]*v[3]
        jb = -1 if a2 == 0 else int(math.floor(math.log2(a2)/2))
        hist[jb] = hist.get(jb, 0) + 1
    cum = []; c = 0
    for jb in sorted(hist):
        c += hist[jb]; cum.append((jb, c))
    finite = [m for m in mins if m >= 0]
    certres = {}
    if CERT[0]:
        import cert as _cert
        degen_alphas = set(str([a for a in x['alpha']]) for x in res)
        degen_alphas = set((str([P(a) for a in x['alpha']]), x['T']) for x in res)
        certres = _cert.certify_candidates(B, S, Rb, T, [(v, k, [P(a) for a in al]) for (v, k, al) in cands], bits + 64,
                                           degen_alphas)
    t3 = time.time()
    summ = dict(tau=[r, s], LOG2B=LOG2B, digits=digits, scale=scale, detM=float(P.matdet(Mh)),
                lam_plus=str(P.round(enum2.lambdas(M)[0][0]*10**12)/10**12), K=K, C0star=out['C0star'],
                C0star_over_hG=out['C0star_over_hG'], hG=out['hG'], g=g, sat=out['sat_steps'],
                n_sol=len(sols), n_coset=len(cands), n_tests=len(cands)*len(T), n_real=nreal,
                n_excluded=len(finite), n_undecided=len(mins) - len(finite),
                min_dist_excluded=min(finite) if finite else None, real=res, qfminim_pts=npts, cum_by_log2_gamma2=cum[::max(1, len(cum)//12)] + cum[-1:],
                t_enum=t1 - t0, t_test=t2 - t1, t_cert=t3 - t2, **certres)
    if verbose: print(json.dumps(summ), flush=True)
    return summ

if __name__ == '__main__':
    LOG2B = int(sys.argv[1]); scale = float(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == 'cert':
        CERT[0] = True; sys.argv.pop(3)
    for a in sys.argv[3:]:
        r, s = map(int, a.split(','))
        try:
            run(r, s, LOG2B, scale)
        except Exception as e:
            print(json.dumps(dict(tau=[r, s], error=repr(e)[:300])), flush=True)
