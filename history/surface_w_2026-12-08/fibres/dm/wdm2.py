# Written with Claude (an AI model). The engine of dm_fibre.py for the four curves of routes2.py (torsion Z/2):
# rank (PARI ellrank [1,1]), generator (PARI ellsaturation at primes <= 1000, own exact check at odd primes <= 97),
# exact height enclosure, the Demjanenko-Manin listing with X1 * X2 = c^2, the |a| = |a'| equation, and the five
# forms tested exactly at every candidate.  The maps are checked as identities at 30 random rational points per
# curve (a polynomial identity of bounded degree; a check, not a proof by itself).
import os, sys, json, random
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
from routes import BAD, five
from routes2 import route2, t_to_x
P, X, RI, SE, EAD = D.P, D.X, D.RI, D.SE, D.EAD
tp = P('(E)->my(T=elltors(E),L=List()); if(T[1]==1,return([]));' +
       'if(#T[2]==1, for(i=1,T[2][1]-1, listput(L, ellmul(E,T[3][1],i))),' +
       'for(i=0,T[2][1]-1, for(j=0,T[2][2]-1, if(i||j, listput(L, elladd(E, ellmul(E,T[3][1],i), ellmul(E,T[3][2],j))))))); Vec(L)')

def src_ok(rt, r, s, x):
    v = five(r, s, x)
    return [D.issq(v[i] * v[j] * v[k]) for (i, j, k) in rt['src']]

def check_maps(rt, r, s, E, rng):
    """phi1: X1 = c t^2 must satisfy f(X1) = (rational)^2 * F1(x(t)), F1 the first source product, and
    phi2: X2 = c / t^2 likewise with F2; tested at 30 random t (squares up to the square factors of the maps)."""
    for _ in range(30):
        t = Fr(rng.randrange(-50, 50), rng.randrange(1, 50))
        x = t_to_x(t, rt)
        if t == 0 or x is None or x == 0: continue
        v = five(r, s, x)
        F1 = v[rt['src'][0][0]] * v[rt['src'][0][1]] * v[rt['src'][0][2]]
        F2 = v[rt['src'][1][0]] * v[rt['src'][1][1]] * v[rt['src'][1][2]]
        X1 = rt['c'] * t * t; X2 = rt['c'] / (t * t)
        assert D.issq(E.f(X1) / F1) or E.f(X1) == 0 == F1, 'phi1 is not a map'
        assert D.issq(E.f(X2) / F2) or E.f(X2) == 0 == F2, 'phi2 is not a map'

def saturation_odd2(E, G, lmax, qmax=60000, tries=40):
    """ea_dm.saturation_odd with E(Q)[2] = Z/2: (N/l) kills the torsion since |tors| divides N (checked) and l is odd."""
    den = G[0].denominator * G[1].denominator
    ls = [l for l in range(3, lmax + 1) if RI.is_prime_td(l)]
    done = {}; fails = {l: 0 for l in ls}
    for q in range(5, qmax):
        if len(done) + sum(1 for l in ls if fails[l] >= tries) == len(ls): break
        if not RI.is_prime_td(q) or E.D % q == 0 or den % q == 0: continue
        N = X.count_mod(E, q); assert N % 2 == 0
        for l in ls:
            if l in done or fails[l] >= tries or N % l: continue
            if X.mulmod(E, N // l, X.red(G, q), q) is not None: done[l] = q
            else: fails[l] += 1
    missing = [l for l in ls if l not in done]
    assert not missing, ('saturation not shown at', missing)
    return done

def run2(name, r, s, say=print, Gforce=None, rt=None, check_rank=True):
    rt = rt or route2(name, r, s)
    a2, a4, a6 = rt['ainv']; c = Fr(rt['c'])
    E = X.Ell(a2, a4, a6)
    check_maps(rt, r, s, E, random.Random(1))
    Ep = P.ellinit([0, a2, 0, a4, a6])
    if check_rank:
        R = P.ellrank(Ep, 4)
        assert int(R[0]) == 1 and int(R[1]) == 1, ('rank not [1,1]', R[0], R[1])
        Gs = [g for g in P.ellsaturation(Ep, R[3], 1000) if P.ellorder(Ep, g) == 0]
        G = (Fr(str(Gs[0][0])), Fr(str(Gs[0][1])))
    if Gforce is not None: G = Gforce
    assert E.on(G)
    tors = D.torsion_from(E, [[str(Q[0]), str(Q[1])] for Q in tp(Ep)])
    if check_rank: saturation_odd2(E, G, 97)
    lo, hi, B, U, k = EAD.enclose(E, G); assert lo > 0
    K = B + U + 2 * SE.ln_bounds(c)[1]; amax = int((K / lo + 1) / 2)
    cand = {}; Q = None
    for a in range(0, amax + 1):
        for T in tors:
            Z = E.add(Q, T)
            if Z is not None: cand.setdefault(Z[0], 'a=%d' % a)
        Q = E.add(Q, G)
    for x0 in D.same_abs_roots(E, c, tors): cand.setdefault(x0, "|a|=|a'|")
    ts = set([Fr(0), None])
    for Xv in cand: ts |= D.ts_from_X(Xv, c)
    srcpts, nondeg = set(), []
    for t in ts:
        x = t_to_x(t, rt)
        if x is not None and x.denominator == 0: continue
        ok = src_ok(rt, r, s, x)
        if all(ok): srcpts.add('inf' if x is None else str(x))
        v = five(r, s, x)
        if all(D.issq(w) for w in v) and not (x is None or x == 0): nondeg.append(str(x))
    say('%s (%d,%d): E=[0,%d,0,%d,%d], c=%s, |tors|=%d, G=(%s,%s), %.5f<=hhat(G)<=%.5f, B+U+2log c<=%.2f, amax=%d, '
        '%d candidate X, %d values of t; source-curve points x: %s; non-degenerate points of F_tau: %s'
        % (name, r, s, a2, a4, a6, c, len(tors), G[0], G[1], float(lo), float(hi), float(K), amax, len(cand), len(ts),
           sorted(srcpts), nondeg or 'none'))
    return dict(route=name, tau=[r, s], amax=amax, ncand=len(cand), nts=len(ts), hhat=[float(lo), float(hi)],
                K=float(K), tors=len(tors), src_points=sorted(srcpts), nondeg=nondeg, G=[str(G[0]), str(G[1])],
                verdict='closed' if not nondeg else 'ALERT')

if __name__ == '__main__':
    r2 = json.load(open(os.path.join(HERE, 'ranks2.json')))
    res = []
    for key, row in r2.items():
        r, s = map(int, key.split(','))
        for name, (lo_, up_, _) in row.items():
            if lo_ == 1 and up_ == 1: res.append(run2(name, r, s))
    json.dump(res, open(os.path.join(HERE, 'wdm2.json'), 'w'), indent=1)
