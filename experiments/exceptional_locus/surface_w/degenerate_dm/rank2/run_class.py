# Written with Claude (an AI model). Tier D.
# Class d on F_tau, directly on E_N, N = d m (m = s1 s2), over Q(i): a real point P of class d gives
# Z = phi_d(P) = (d s1^2 U^2/V^2, ...) in E_N(Q(i)) with |X(Z)| = |d| s1^2 (circle). With Z = delta.P (P1, P2 a Z-basis of
# E_N(Q) mod torsion, delta in Lambda_d, conj(delta.P) = conj(delta).P), H(Z, conj Z) = delta^T M_d delta, and
# 2Z = psi(Rtilde) with psi: Jac(D_d) -> E_N of degree 2 gives |delta^T M_d delta| = |gamma^T M gamma|/2 <= 2 C0*,
# where C0* is the constant of the class -- equal to the degenerate one IF prompt_1's (H-a) holds (not proved).
# Enumeration of gamma' = (1+i) delta in Z[i]^2 with |B(gamma')| <= 4 C0* * scale, then certified circle test.
# Release 0.9.2 (R092): the same for one survivor class. Supports the LEDGER row "Searches and censuses of W" (section
# "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, math, time
sys.path.insert(0, '.')
from r2core import *
import enum2, cert
from r2ctx import saturate
I_ = P('I')

def C0est(r, s):
    s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; n = s1*s2*ab; c = s1*s1 + s2*s2
    En = P.ellinit([0, 0, 0, -n*n, 0])
    Ptri = [P(c*c)/4, P(c*(ab*ab - 4*s1*s1*s2*s2))/8]; assert P.ellisoncurve(En, Ptri)
    hG = float(P.ellheight(En, Ptri))/4
    delta = 4*hG - 2*math.log(c)
    C01 = hG/2 + max(0.0, -delta)/4; C0i = 0.5*math.log(s1 + s2)
    return hG, math.sqrt(C01**2 + C0i**2)

def run(r, s, d, LOG2B, scale=1.0, bound_factor=2.0):
    t0 = time.time()
    s1, s2 = r*r - s*s, 2*r*s; m = s1*s2; N = d*m
    hG, C0s = C0est(r, s)
    cn = int(P.core(abs(N))); u2 = abs(N)//cn; u = math.isqrt(u2); assert u*u == u2
    Ec = P.ellinit([0, 0, 0, -cn*cn, 0])
    lo, hi, bc = rational_basis(Ec)
    if bc is None: return dict(tau=[r, s], d=d, lo=lo, hi=hi, skipped='rank not exactly 2 or no basis')
    EN = P.ellinit([0, 0, 0, -N*N, 0])
    basis = [[u*u*p[0], u**3*p[1]] for p in bc]
    digits = int(LOG2B*0.30103*4) + 60
    enum2.setprec(digits); P.set_real_precision(digits); bits = enum2.BITS[0]
    Mh = P.ellheightmatrix(EN, basis, precision=bits)
    M = [[P.component(P.component(Mh, j+1), i+1) for j in range(2)] for i in range(2)]
    ENk = P.ellinit([0, 0, 0, -N*N, 0], nf)
    Q = [nfify(p) for p in basis]
    T = [nfify(t) for t in torsion(ENk)]
    Rb, Cm, steps = saturate(ENk, Q, T)
    Cb = P(str(bound_factor*2*C0s*scale))      # |B(gamma')| = 2|B(delta)| <= 2 * bound_factor * C0*
    sols, npts, K = enum2.enumerate_shells(M, Cb, LOG2B)
    Cmat = P.matrix(2, 2, [Cm[0][0], Cm[1][0], Cm[0][1], Cm[1][1]]); Cinv = P.matsolve(Cmat, P.matid(2))
    cands = []
    for v in sols:
        gp = [P(v[0]) + P(v[1])*I_, P(v[2]) + P(v[3])*I_]
        de = [g/(1 + I_) for g in gp]
        kap = [P.component(P.component(Cinv, 1), j+1)*de[0] + P.component(P.component(Cinv, 2), j+1)*de[1] for j in range(2)]
        if all(P.denominator(P.real(k)) == 1 and P.denominator(P.imag(k)) == 1 for k in kap):
            cands.append((v, kap, de))
    # delta = 0 too (Z torsion): Z torsion is excluded by Theorem 1(d) (phi_d(P) has infinite order when UV != 0)
    t1 = time.time()
    tb = int((LOG2B*0.30103 + 80)*3.33) + 64
    C = cert.Cert(P(-N*N), tb + 64); C.inbits = tb - 40
    SC = P.ellinit([0, 0, 0, -N*N, 0], precision=tb)
    uR = []
    for j in range(2):
        zp = P.ellpointtoz(SC, [Rb[j][0]*P(1) if len(Rb[j]) == 2 else 0, Rb[j][1]] if False else
                           [P.subst(P.lift(P(Rb[j][0])), 'w', I_), P.subst(P.lift(P(Rb[j][1])), 'w', I_)], precision=tb)
        sc = P(2)**(tb - 8)
        z0 = cert.acb(cert.arb(int(P.round(P.real(zp)*sc)))/cert.arb(2)**(tb - 8),
                      cert.arb(int(P.round(P.imag(zp)*sc)))/cert.arb(2)**(tb - 8))
        uR.append(C.zlog(cert.to_acb(Rb[j][0]), cert.to_acb(Rb[j][1]), z0/C.om))
    halves = [cert.acb(0.5), cert.acb(0, 0.5), cert.acb(0.5, 0.5)]
    uT = []
    for t in T:
        if len(t) == 1: uT.append(cert.acb(0)); continue
        xt = cert.to_acb(t[0]); hit = [h for h in halves if (C.point(h)[0] - xt).abs_upper() < 1e-20]
        assert len(hit) == 1; uT.append(hit[0])
    target = cert.arb(abs(d)*s1*s1)
    n_ex = 0; n_und = 0; und = []; minm = None
    for (v, kap, de) in cands:
        ks = [(int(P.real(kap[j])), int(P.imag(kap[j]))) for j in range(2)]
        for it in range(len(T)):
            uu = uT[it]
            for j in range(2):
                uu = uu + ks[j][0]*uR[j] + ks[j][1]*(cert.acb(0, 1)*uR[j])
            try:
                Xb, Yb = C.point(uu)
                dd = abs(Xb) - target
                if dd.abs_lower() > 0:
                    n_ex += 1; lo_ = float(dd.abs_lower()/target); minm = lo_ if minm is None else min(minm, lo_)
                else:
                    n_und += 1; und.append(dict(gamma1pi=v, T=it, X=str(Xb.mid())[:40]))
            except Exception as e:
                n_und += 1; und.append(dict(gamma1pi=v, T=it, err=repr(e)[:60]))
    t2 = time.time()
    out = dict(tau=[r, s], d=d, N=N, core=cn, rank=[lo, hi], hG=hG, C0star=C0s, bound=float(Cb)/2, LOG2B=LOG2B,
               detM=float(P.matdet(Mh)), K=K, sat=len(steps), n_sol=len(sols), n_coset=len(cands),
               n_tests=len(cands)*len(T), excluded=n_ex, undecided=n_und, undecided_list=und[:12], min_rel_margin=minm,
               t_enum=t1 - t0, t_test=t2 - t1)
    print(json.dumps(out), flush=True)
    return out

if __name__ == '__main__':
    LOG2B = int(sys.argv[1]); scale = float(sys.argv[2])
    for a in sys.argv[3:]:
        r, s, d = map(int, a.split(','))
        try:
            run(r, s, d, LOG2B, scale)
        except Exception as e:
            print(json.dumps(dict(tau=[r, s], d=d, error=repr(e)[:300])), flush=True)
