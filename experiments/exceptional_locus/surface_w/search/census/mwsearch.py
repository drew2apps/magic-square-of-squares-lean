# Written with Claude (an AI model). Tier D. push3_search step 3: Mordell-Weil lattice search on a fibre-class (tau, g).
# D_g : g y^2 = s1^2 U^4 - s2^2 V^4 over Q(i).  With z = V/U, d = g s1^2, w = g y/U^2 it is the 2-isogeny covering
# d w^2 = d^2 - n^2 z^4 of E_n : Y^2 = X^3 - n^2 X (n = g s1 s2), map (X, Y) = (d/z^2, d w/z^3); so the points of D_g
# are the points of E_n(Q(i)) with X in g s1^2 Q(i)^*2, and (U : V) = (sigma : conj sigma) <=> |U/V| = 1 <=>
# |X| = g s1^2.  With n0 = core(n), n = n0 m^2, X = m^2 X0 on E_{n0}: the circle condition is |X0| = n0 s1/s2.
# E_{n0}(Q(i)) is enumerated as  R_h + sum_j beta_j P_j + T  (P_j saturated generators of E_{n0}(Q), beta_j in Z[i]
# with [i](x, y) = (-x, i y), |Re|, |Im| <= K, T in E[2], R_h the halves found by the 2-saturation over Q(i)
# (ellisdivisible over nfinit(t^2+1)); torsion over Q(i) checked with elltors).  Prefilter numerically (numpy p-function,
# wp.py), every hit recomputed EXACTLY over Q(i) in PARI: |X0|^2, the class (X0 s2/(n0 s1) a square in Q(i)), then
# sigma = 1 + U/V, the point on D_g, and the four corners N(Z1..Z4) (exact1.corners).
# Release 0.9.2 (R092): the Mordell-Weil lattice search on one fibre class. Supports the LEDGER row "Searches and
# censuses of W" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run
# from this folder.
import sys, json, time, math, itertools
import numpy as np
sys.path.insert(0, '.')
from wp import p1
from exact1 import corners, issq
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.set_real_precision(50)
pari('nfK = nfinit(t^2+1); iP(P) = if(#P==1, P, [-P[1], t*P[2]]); ')
pari('bmul(E, P, a, b) = elladd(E, ellmul(E, P, a), ellmul(E, iP(P), b));')
pari('cpx(P) = if(#P==1, P, [subst(lift(P[1]), t, I), subst(lift(P[2]), t, I)]);')

import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'lib'))
from swlib import core

def rank_gens(n0, effort=2, sat=200):
    E = pari.ellinit([0, 0, 0, -n0*n0, 0])
    R = pari.ellrank(E, effort)
    lo, hi = int(R[0]), int(R[1])
    G = R[3]
    if len(G) > 0:
        G = pari.ellsaturation(E, G, sat)
    return E, lo, hi, G

def setup(n0, G):
    """2-saturation over Q(i); returns list of (label, exact point string, complex u) for the half-classes, torsion u's."""
    pari('EK = ellinit([0,0,0,-%d,0], nfK);' % (n0*n0))
    tors = pari('elltors(EK)')
    r = len(G)
    pari('GG = %s;' % str(G))
    Ts = ['[0]', '[0,0]', '[%d,0]' % n0, '[%d,0]' % (-n0)]
    units = [(0, 0), (1, 0), (0, 1), (1, 1)]
    halves = []
    for al in itertools.product(range(4), repeat=r):
        for ti, T in enumerate(Ts):
            if all(a == 0 for a in al) and ti == 0: continue
            expr = T
            for j, a in enumerate(al):
                ab = units[a]
                if ab != (0, 0): expr = 'elladd(EK, %s, bmul(EK, GG[%d], %d, %d))' % (expr, j+1, ab[0], ab[1])
            res = pari('my(R, c = %s); if(ellisdivisible(EK, c, 2, &R), R, 0)' % expr)
            if res != 0: halves.append(((al, ti), str(res)))
    return tors, halves

def zu(E, P, om):
    z = pari.ellpointtoz(E, P)
    return complex(float(pari.real(z)), float(pari.imag(z))) / om

def search(r_, s_, g, K, effort=2, maxpts=3e7, log=None, ranks=(1, 2)):
    t0 = time.time()
    s1, s2 = r_*r_ - s_*s_, 2*r_*s_
    n = g*s1*s2; n0 = core(n); m2 = n // n0; assert m2 * n0 == n and math.isqrt(m2)**2 == m2
    out = dict(tau=[r_, s_], g=g, n0=n0, K=K)
    E, lo, hi, G = rank_gens(n0, effort)
    out.update(rank=[lo, hi], ngens=len(G))
    if not (lo == hi and lo in ranks and len(G) == lo):
        out['skipped'] = 'rank not in %s, or bounds differ, or generators not found' % (ranks,); out['time'] = time.time() - t0; return out
    out['gens'] = str(G)
    out['heights'] = [float(pari.ellheight(E, P)) for P in G]
    om = float(E.omega()[0])
    tors, halves = setup(n0, G)
    out['tors_QI'] = str(tors[1]); out['halves'] = len(halves)
    # complex coordinates (u = z / omega, lattice Z[i])
    uj = [zu(E, P, om) for P in G]
    uT = [0j] + [zu(E, pari(T), om) for T in ['[0,0]', '[%d,0]' % n0, '[%d,0]' % (-n0)]]
    uH = [0j] + [zu(E, pari('cpx(%s)' % h), om) for (_, h) in halves]
    Hlab = [None] + halves
    # check [i] <-> multiplication by i on u
    for j, P in enumerate(G):
        ui = zu(E, pari('cpx(iP(%s))' % str(P)), om); d = ui - 1j*uj[j]
        assert abs(d.real - round(d.real)) < 1e-9 and abs(d.imag - round(d.imag)) < 1e-9
    target = n0 * s1 / s2
    rr = len(G)
    while (2*K+1)**(2*rr) * 4 * len(uH) > maxpts and K > 2: K -= 1
    out['K'] = K
    ax = np.arange(-K, K+1)
    B = (ax[:, None] + 1j*ax[None, :]).ravel()          # beta in the box
    if rr == 1: lat = B * uj[0]; coef = [(b,) for b in B]
    else:
        lat = (B[:, None]*uj[0] + B[None, :]*uj[1]).ravel()
    hits = []
    npts = 0
    for hi_, uh in enumerate(uH):
        for ti, ut in enumerate(uT):
            u = lat + uh + ut
            with np.errstate(all='ignore'): X = n0 * p1(u)
            npts += u.size
            with np.errstate(all='ignore'): rel = np.abs(np.abs(X)/target - 1.0)
            rel = np.nan_to_num(rel, nan=1.0, posinf=1.0)
            for idx in np.nonzero(rel < 1e-9)[0]:
                if rr == 1: bet = [B[idx]]
                else: bet = [B[idx // B.size], B[idx % B.size]]
                hits.append((hi_, ti, [(int(b.real), int(b.imag)) for b in bet], float(rel[idx])))
    out['points'] = npts
    # canonical height reached (Q-normalised heights; E(Q) and [i]E(Q) orthogonal, <[i]P,[i]Q> = <P,Q>)
    Hm = pari.ellheightmatrix(E, G); Hm = [[float(Hm[i][j]) for j in range(rr)] for i in range(rr)]
    corners_b = [complex(K, K)]*rr
    out['max_height_box'] = max(sum((bj*np.conj(bk)).real*Hm[j][k] for j, bj in enumerate(bb) for k, bk in enumerate(bb))
                                for bb in itertools.product([complex(K, K), complex(K, -K)], repeat=rr))
    # exact recheck of every hit
    Ts = ['[0]', '[0,0]', '[%d,0]' % n0, '[%d,0]' % (-n0)]
    res = []
    for (hi_, ti, bet, rel) in hits:
        expr = Ts[ti] if hi_ == 0 else Hlab[hi_][1]
        if hi_ != 0: expr = 'elladd(EK, %s, %s)' % (expr, Ts[ti])
        for j, (a, b) in enumerate(bet):
            expr = 'elladd(EK, %s, bmul(EK, GG[%d], %d, %d))' % (expr, j+1, a, b)
        Q = pari('QQ = %s' % expr)
        if str(Q) == '[0]': continue
        X0 = pari('X0 = lift(QQ[1])')
        nrm = pari('X0 * subst(X0, t, -t) % (t^2+1)')
        on_circle = (pari('(%s) == (%s)^2' % (str(nrm), str(pari('%d*%d/%d' % (n0, s1, s2))))) == 1)
        rec = dict(h=hi_, T=ti, beta=bet, rel=rel, X0digits=len(str(X0)), on_circle=on_circle)
        if on_circle:
            w0 = pari('Mod(X0 * %d / (%d*%d), t^2+1)' % (s2, n0, s1))
            rts = pari('nfroots(nfK, x^2 - lift(%s))' % str(w0))
            rec['class_g'] = len(rts) > 0
            if len(rts) > 0:
                uu = pari('lift(%s)' % str(rts[0]))   # u = U/V = sigma / conj(sigma)
                # sigma = 1 + u  (or i if u = -1), made a primitive Gaussian integer
                sg = pari('my(v = 1 + %s); if(v == 0, t, v)' % str(uu))
                re_, im_ = pari('polcoef(%s, 0, t)' % str(sg)), pari('polcoef(%s, 1, t)' % str(sg))
                den = int(pari('denominator([%s, %s])' % (re_, im_)))
                p_, q_ = int(pari('(%s)*%d' % (re_, den))), int(pari('(%s)*%d' % (im_, den)))
                gg = math.gcd(p_, q_); p_, q_ = p_//gg, q_//gg
                rec['sigma'] = [p_, q_]; rec['sigma_digits'] = max(len(str(abs(p_))), len(str(abs(q_))))
                rec['degenerate'] = (p_ == 0 or q_ == 0 or abs(p_) == abs(q_))
                # point on D_g: (s1^2 sigma^4 - s2^2 conj(sigma)^4) / g must be a square in Q(i)
                val = pari('lift(Mod(((%d)^2*((%d) + (%d)*t)^4 - (%d)^2*((%d) - (%d)*t)^4)/(%d), t^2+1))' % (s1, p_, q_, s2, p_, q_, g))
                rec['on_Dg'] = len(pari('nfroots(nfK, x^2 - (%s))' % str(val))) > 0
                Ns, _ = corners(r_, s_, p_, q_)
                rec['corners_square'] = [issq(v) for v in Ns]
                rec['W'] = all(rec['corners_square'])
        res.append(rec)
    out['hits'] = res
    out['time'] = time.time() - t0
    return out

if __name__ == '__main__':
    r_, s_, g, K = map(int, sys.argv[1:5])
    o = search(r_, s_, g, K)
    print(json.dumps(o, default=str))
