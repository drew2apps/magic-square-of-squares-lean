# Written with Claude (an AI model). Demjanenko-Manin with a linear relation, for the genus-1 curve
#   Euw: y^2 = g(U) = 2 (U+1) R_u(U)     (quotient of C123w: y^2 = C1 C2 C3 Wt and of C124w, u = (x-1)/(x+1), U = u^2)
# (and Epw: y^2 = (T+1) R_p(T), from C134w/C234w, T = x^2, as a cross-check where its rank is 1).
# U = -1 + 1/S sends the root U = -1 to infinity: S^4 g(-1 + 1/S) = h3 S^3 + h2 S^2 + h1 S + h0; X = h3 S gives
# Y^2 = X^3 + h2 X^2 + h1 h3 X + h0 h3^2.  The two maps U = u^2 and U = 1/u^2 give S2 = 1 - S1, so X1 + X2 = k = h3:
#   |h(X1) - h(X2)| <= log(|k| + 1),  |(a^2 - a'^2)| hhat(G) <= B + U + log(|k| + 1);
# |a| = |a'| gives X(Q) + X(Q + T) = k for a torsion T (exact roots).  Inputs as in dm2.py (PARI rank and saturation).
import os, sys, json, random
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
sys.path.insert(0, HERE)
import wdm2 as D2
from routes import BAD, five, params
from routes2 import Rpoly
P, X, RI, SE, EAD = D.P, D.X, D.RI, D.SE, D.EAD

def pmul(a, b): return D.pmul(a, b)
def curve(fam, r, s):
    d, c1, b, a = Rpoly(fam, r, s)
    k0 = 2 if fam == 'u' else 1
    g = [Fr(k0 * v) for v in pmul([1, 1], [d, c1, b, a])]            # g(U) = k0 (U+1) R(U), coefficients U^0..U^4
    assert sum(g[i] * (-1) ** i for i in range(5)) == 0
    # S^4 g(-1 + 1/S) = sum g_i (1 - S)^i S^(4-i)
    h = [Fr(0)] * 5
    for i, gi in enumerate(g):
        pw = [Fr(1)]
        for _ in range(i): pw = pmul(pw, [1, -1])
        term = [Fr(0)] * (4 - i) + pw
        for j, v in enumerate(term): h[j] += gi * v
    assert h[4] == 0
    h0, h1, h2, h3 = h[0], h[1], h[2], h[3]
    ai = (h2, h1 * h3, h0 * h3 * h3)
    assert all(v.denominator == 1 for v in ai)
    return dict(g=g, h=h[:4], ainv=tuple(int(v) for v in ai), k=h3, vx='x' if fam == 'p' else 'u',
                src=[(0, 2, 3, 4), (1, 2, 3, 4)] if fam == 'p' else [(0, 1, 2, 4), (0, 1, 3, 4)])

def v_to_x(v, cv):
    if cv['vx'] == 'x': return v
    if v is None: return Fr(-1)
    if v == 1: return None
    return (1 + v) / (1 - v)

def xs_from_X(Xv, cv):
    """X -> S = X/k -> U = -1 + 1/S -> v = +-sqrt(U) (phi1) or +-1/sqrt(U) (phi2) -> x"""
    out = set()
    S = Xv / cv['k']
    if S == 0: Us = [None]                       # U = infinity <-> v = infinity or v = 0
    else: Us = [-1 + 1 / S]
    for U in Us:
        if U is None: vs = [None, Fr(0)]
        elif U == 0: vs = [Fr(0), None]
        elif D.issq(U): w = D.sqrt_fr(U); vs = [w, -w, 1 / w, -1 / w]
        else: vs = []
        for v in vs: out.add(v_to_x(v, cv))
    return out

def same_abs_roots_lin(E, k, tors):
    out = {k / 2}
    f = [Fr(E.a6), Fr(E.a4), Fr(E.a2), Fr(1)]
    for T in tors[1:]:
        xT, yT = T
        sq = pmul([-xT, 1], [-xT, 1])
        P0 = D.padd(D.padd(f, [yT * yT]), D.psc(sq, -(k + E.a2 + xT)))     # = 2 yT Y
        if yT == 0: rr = D.pol_roots_Q(P0)
        else: rr = D.pol_roots_Q(D.padd(pmul(P0, P0), D.psc(f, -4 * yT * yT)))
        assert rr is not None, 'phi2 = +-phi1 + T: dependent maps'
        out.update(rr); out.add(xT)
    return out

def check_maps(cv, r, s, E, rng):
    for _ in range(30):
        v = Fr(rng.randrange(-50, 50), rng.randrange(1, 50))
        if v == 0: continue
        x = v_to_x(v, cv)
        if x is None or x == 0: continue
        w = five(r, s, x)
        for U, sub in ((v * v, cv['src'][0]), (1 / (v * v), cv['src'][1])):
            S = 1 / (U + 1); Xv = cv['k'] * S
            F = 1
            for i in sub: F *= w[i]
            assert D.issq(E.f(Xv) / F), 'a map is wrong'

def run3(fam, r, s, say=print, Gforce=None, check_rank=True):
    cv = curve(fam, r, s); a2, a4, a6 = cv['ainv']; k = Fr(cv['k'])
    E = X.Ell(a2, a4, a6); Ep = P.ellinit([0, a2, 0, a4, a6])
    check_maps(cv, r, s, E, random.Random(2))
    if check_rank:
        R = P.ellrank(Ep, 4)
        assert int(R[0]) == 1 and int(R[1]) == 1, ('rank not [1,1]', R[0], R[1])
        Gs = [g for g in P.ellsaturation(Ep, R[3], 1000) if P.ellorder(Ep, g) == 0]
        G = (Fr(str(Gs[0][0])), Fr(str(Gs[0][1])))
    if Gforce is not None: G = Gforce
    assert E.on(G)
    tors = D.torsion_from(E, [[str(Q[0]), str(Q[1])] for Q in D2.tp(Ep)])
    if check_rank: D2.saturation_odd2(E, G, 97)
    lo, hi, B, U, kk = EAD.enclose(E, G); assert lo > 0
    K = B + U + SE.ln_bounds(abs(int(k)) + 1)[1]; amax = int((K / lo + 1) / 2)
    cand = {}; Q = None
    for a in range(0, amax + 1):
        for T in tors:
            Z = E.add(Q, T)
            if Z is not None: cand.setdefault(Z[0], 'a=%d' % a)
        Q = E.add(Q, G)
    for x0 in same_abs_roots_lin(E, k, tors): cand.setdefault(x0, "|a|=|a'|")
    xs = set([Fr(0), None, Fr(1), Fr(-1)])
    for Xv in cand: xs |= xs_from_X(Xv, cv)
    srcpts, nondeg = set(), []
    for x in xs:
        w = five(r, s, x)
        if all(D.issq(w[i] * w[j] * w[l] * w[m]) for (i, j, l, m) in cv['src']): srcpts.add('inf' if x is None else str(x))
        if all(D.issq(z) for z in w) and not (x is None or x == 0): nondeg.append(str(x))
    name = 'E%sw' % fam
    say('%s (%d,%d): E=[0,%d,0,%d,%d], k=%s, |tors|=%d, G=(%s,%s), %.5f<=hhat(G)<=%.5f, B+U+log(|k|+1)<=%.2f, amax=%d, '
        '%d candidate X, %d values of x; source-curve points x: %s; non-degenerate points of F_tau: %s'
        % (name, r, s, a2, a4, a6, k, len(tors), G[0], G[1], float(lo), float(hi), float(K), amax, len(cand), len(xs),
           sorted(srcpts), nondeg or 'none'))
    return dict(route=name, tau=[r, s], amax=amax, ncand=len(cand), nxs=len(xs), hhat=[float(lo), float(hi)], K=float(K),
                tors=len(tors), src_points=sorted(srcpts), nondeg=nondeg, G=[str(G[0]), str(G[1])],
                verdict='closed' if not nondeg else 'ALERT')

if __name__ == '__main__':
    r3 = json.load(open(os.path.join(HERE, 'ranks3.json')))
    res = []
    for key, row in r3.items():
        r, s = map(int, key.split(','))
        for name, (lo_, up_) in row.items():
            if lo_ == 1 and up_ == 1: res.append(run3(name[1], r, s))
    json.dump(res, open(os.path.join(HERE, 'wdm3.json'), 'w'), indent=1)
