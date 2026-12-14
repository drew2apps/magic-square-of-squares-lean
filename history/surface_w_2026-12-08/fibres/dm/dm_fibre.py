# Written with Claude (an AI model). Demjanenko-Manin on the bad fibres F_tau of the surface W (conditional on the
# corner law, NOTE.md / NOTE2.md), in the style of experiments/census/ea_dm/ea_dm.py of the repository (whose exact
# helpers are imported read-only from <workspace>/int32): a quotient of F_tau with two maps phi1, phi2 to
# one elliptic curve E of rank 1, X(phi1 P) * X(phi2 P) = c^2.  For a point P: phi1 P = aG + T1, phi2 P = a'G + T2,
#   |(a^2 - a'^2)| hhat(G) <= B + U + 2 log c        (Silverman's bounds B, U on this model; PARI normalisation)
# so |a| != |a'| gives max(|a|,|a'|) <= amax and the points aG + T are listed; |a| = |a'| gives X(Q) X(Q + T) = c^2
# for a torsion T, a finite set (exact roots of a polynomial; identically zero would mean phi2 = +-phi1 + T).
# Every candidate X gives t = +-sqrt(X/c) or +-sqrt(c/X); x = x(t); the five forms are tested exactly.
# Inputs not proved here: rank 1 (PARI ellrank [1,1]; for the curves with torsion E[2] also the repository's complete
# 2-descent with the Cassels-Tate pairing, rank_exact.py) and that G generates E(Q)/tors (PARI ellsaturation at every
# prime <= 1000; own exact check at odd primes <= 97 as a cross-check; no index bound proved here).
# usage: python3 -I dm_fibre.py [--negative]
import os, sys, io, json, contextlib
from fractions import Fraction as Fr
from math import gcd, isqrt
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EA = '../../../../../experiments/census/ea_dm'
sys.path.insert(0, EA)
argv_save = sys.argv; sys.argv = [sys.argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    import ea_dm as EAD              # enclose, saturation_odd; and through it SE, RI, X (exact helpers)
sys.argv = argv_save
SE, RI, X = EAD.SE, EAD.RI, EAD.X
from routes import route, ainv, five, tx, params
import cypari2
P = cypari2.Pari(); P.allocatemem(10 ** 9, silent=True)

def issq(q):
    q = Fr(q); return q >= 0 and isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator
def sqrt_fr(q): q = Fr(q); return Fr(isqrt(q.numerator), isqrt(q.denominator))

def check_identities():
    """The maps of routes.py, as identities in Z[A,B,s1,s2,x] / Z[z] (sympy)."""
    import sympy as sp
    A, B, x, z, s1, s2 = sp.symbols('A B x z s1 s2')
    N = s1 ** 2 + s2 ** 2; M = s1 ** 2 - s2 ** 2
    C1 = A ** 2 * x ** 2 + B ** 2; C2 = B ** 2 * x ** 2 + A ** 2; Wt = x ** 2 + 1
    C3 = N * (x ** 2 + 1) + 2 * M * x; C4 = N * (x ** 2 + 1) - 2 * M * x
    cub = lambda X_, es: (X_ - es[0]) * (X_ - es[1]) * (X_ - es[2])
    # E1: X = A^2 x^2, Y = A^2 x sqrt(C1 Wt); and X = A^2/x^2, Y = A^2 sqrt(C2 Wt)/x^3
    es = (0, -A ** 2, -B ** 2)
    assert sp.expand(cub(A ** 2 * x ** 2, es) - A ** 4 * x ** 2 * C1 * Wt) == 0
    assert sp.expand(sp.cancel(x ** 6 * cub(A ** 2 / x ** 2, es)) - A ** 4 * C2 * Wt) == 0
    # H12: X = A^2B^2 x^2, Y = A^2 B^2 sqrt(C1 C2 Wt); X = A^2B^2/x^2, Y = A^2B^2 sqrt(C1C2Wt)/x^3
    c = A ** 2 * B ** 2; es = (-c, -A ** 4, -B ** 4)
    assert sp.expand(cub(c * x ** 2, es) - c ** 2 * C1 * C2 * Wt) == 0
    assert sp.expand(sp.cancel(x ** 6 * cub(c / x ** 2, es)) - c ** 2 * C1 * C2 * Wt) == 0
    # E3: x = (z-1)/(z+1): C3 (z+1)^2 = 4(s1^2 z^2 + s2^2), C4 (z+1)^2 = 4(s2^2 z^2 + s1^2), Wt (z+1)^2 = 2(z^2+1)
    xs = (z - 1) / (z + 1)
    assert sp.simplify(C3.subs(x, xs) * (z + 1) ** 2 - 4 * (s1 ** 2 * z ** 2 + s2 ** 2)) == 0
    assert sp.simplify(C4.subs(x, xs) * (z + 1) ** 2 - 4 * (s2 ** 2 * z ** 2 + s1 ** 2)) == 0
    assert sp.simplify(Wt.subs(x, xs) * (z + 1) ** 2 - 2 * (z ** 2 + 1)) == 0
    es = (0, -2 * s1 ** 2, -2 * s2 ** 2); cc = 2 * s1 ** 2
    q3 = 2 * (s1 ** 2 * z ** 2 + s2 ** 2) * (z ** 2 + 1); q4 = 2 * (s2 ** 2 * z ** 2 + s1 ** 2) * (z ** 2 + 1)
    assert sp.expand(cub(cc * z ** 2, es) - 4 * s1 ** 4 * z ** 2 * q3) == 0
    assert sp.expand(sp.cancel(z ** 6 * cub(cc / z ** 2, es)) - 4 * s1 ** 4 * q4) == 0
    # the five forms of NOTE2 with s1, s2 and A = s1 + s2, B = s1 - s2
    return True

def torsion_from(E, pts):
    """the torsion points given (strings), checked on E, closed under addition; order = gcd of #E(F_q), q good 17..997"""
    T = [None] + [(Fr(a), Fr(b)) for a, b in pts]
    for Q in T: assert E.on(Q)
    S = set(T)
    for Q in T:
        for R in T: assert E.add(Q, R) in S, 'torsion list not a group'
    g = 0
    for q in range(17, 1000):
        if RI.is_prime_td(q) and E.D % q: g = gcd(g, X.count_mod(E, q))
    assert g == len(T), ('torsion order not pinned', g, len(T))
    return T

def pol_roots_Q(coeffs):
    """rational roots of sum coeffs[i] X^i (Fractions), exactly (PARI factor over Q; each root re-checked)"""
    if all(v == 0 for v in coeffs): return None
    f = P('Pol([%s])' % ','.join(str(v) for v in reversed(coeffs)))
    roots = []
    F = P.factor(f)
    for i in range(int(P.matsize(F)[0])):
        g = F[0][i]
        if int(P.poldegree(g)) == 1:
            r = -Fr(str(P.polcoef(g, 0))) / Fr(str(P.polcoef(g, 1)))
            assert sum(cf * r ** k for k, cf in enumerate(coeffs)) == 0
            roots.append(r)
    return roots

def pmul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x * y
    return out
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def psc(a, k): return [k * x for x in a]

def same_abs_roots(E, c, tors):
    """X with X(Q) X(Q+T) = c^2 for some torsion T (Q = phi1 P when |a| = |a'|). T = O: X = +-c."""
    out = {Fr(c), Fr(-c), Fr(0)}
    f = [Fr(E.a6), Fr(E.a4), Fr(E.a2), Fr(1)]
    for T in tors[1:]:
        xT, yT = T
        # X[(Y-yT)^2 - (a2+X+xT)(X-xT)^2] = c^2 (X-xT)^2, (Y-yT)^2 = f(X) - 2 yT Y + yT^2
        sq = pmul([-xT, 1], [-xT, 1])
        inner = padd(padd(f, [yT * yT]), psc(pmul([E.a2 + xT, 1], sq), -1))
        P0 = padd(pmul([0, 1], inner), psc(sq, -c * c))            # P0(X) = 2 yT X Y
        if yT == 0:
            rr = pol_roots_Q(P0)
            assert rr is not None, 'phi2 = +-phi1 + T: the maps are dependent'
        else:
            # Y = P0 / (2 yT X)  =>  P0^2 - 4 yT^2 X^2 f(X) = 0
            poly = padd(pmul(P0, P0), psc(pmul([0, 0, 1], f), -4 * yT * yT))
            rr = pol_roots_Q(poly)
            assert rr is not None, 'phi2 = +-phi1 + T: the maps are dependent'
        out.update(rr)
        out.add(xT)
    return out

def ts_from_X(Xv, c):
    out = set()
    if Xv == 0: out.update([Fr(0), None])
    else:
        for w in (Xv / c, c / Xv):
            if issq(w):
                rt = sqrt_fr(w)
                if w == Xv / c: out.update([rt, -rt])
                else: out.update([Fr(1) / rt, -Fr(1) / rt] if rt else [None])
    return out

def run(name, r, s, mw, say=print, Gforce=None, skip_inputs=False):
    R = route(name, r, s); es = R['es']; c = R['c']
    a2, a4, a6 = ainv(es); E = X.Ell(a2, a4, a6)
    for e in es: assert E.f(e) == 0
    rec = mw['%s %d,%d' % (name, r, s)]
    if not skip_inputs:
        assert rec['rank'] == 1 and len(rec['gens']) == 1, 'rank is not 1 (PARI)'
        pr = P.ellrank(P.ellinit([0, a2, 0, a4, a6]))
        assert int(pr[0]) == 1 and int(pr[1]) == 1, ('PARI ellrank does not give [1,1]', pr)
    G = (Fr(rec['gens'][0][0]), Fr(rec['gens'][0][1])) if Gforce is None else Gforce
    assert E.on(G)
    tors = torsion_from(E, rec['torspts'])
    lo, hi, B, U, k = EAD.enclose(E, G)
    assert lo > 0
    if not skip_inputs:
        sat = EAD.saturation_odd(E, G, 97)
    logc = SE.ln_bounds(c)[1]
    K = B + U + 2 * logc
    Xb = K / lo; amax = int((Xb + 1) / 2)
    cand = {}
    Q = None
    for a in range(0, amax + 1):
        for T in tors:
            Z = E.add(Q, T)
            if Z is not None: cand.setdefault(Z[0], 'a=%d' % a)
        Q = E.add(Q, G)
    for x0 in same_abs_roots(E, Fr(c), tors): cand.setdefault(x0, '|a|=|a\'|')
    ts = set([Fr(0), None]); nchk = [0]
    for Xv, how in cand.items():
        tt = ts_from_X(Xv, Fr(c))
        if how.startswith('a=') and Xv != 0:
            # a check of the maps: a listed point with X = c t^2 lies over a point of the quartic of phi1 at x(t), and
            # one with X = c / t^2 over a point of the quartic of phi2 at x(t)
            for t in tt:
                if t is None or t == 0: continue
                v = five(r, s, tx(t, R['xmap']))
                q1 = {'E1': v[0] * v[4], 'E3': v[2] * v[4], 'H12': v[0] * v[1] * v[4]}[name]
                q2 = {'E1': v[1] * v[4], 'E3': v[3] * v[4], 'H12': v[0] * v[1] * v[4]}[name]
                if Xv == c * t * t: assert issq(q1), 'a listed point does not lift through phi1: the map is wrong'
                if Xv == c / (t * t): assert issq(q2), 'a listed point does not lift through phi2: the map is wrong'
                nchk[0] += 1
        ts |= tt
    found_src, nondeg = [], []
    for t in ts:
        x = tx(t, R['xmap'])
        v = five(r, s, x)
        sqs = [issq(w) for w in v]
        src = {'E1': issq(v[0] * v[4]) and issq(v[1] * v[4]), 'E3': issq(v[2] * v[4]) and issq(v[3] * v[4]),
               'H12': issq(v[0] * v[1] * v[4])}[name]
        deg = x is None or x == 0
        if src: found_src.append(('inf' if x is None else str(x)))
        if all(sqs) and not deg: nondeg.append(str(x))
    say('%s (%d,%d): E=[0,%d,0,%d,%d], c=%d, |tors|=%d, G=(%s,%s), %.5f<=hhat(G)<=%.5f, B+U+2log c<=%.2f, amax=%d, '
        '%d candidate X, %d values of t (%d lift checks); source-curve points x: %s; non-degenerate points of F_tau: %s'
        % (name, r, s, a2, a4, a6, c, len(tors), G[0], G[1], float(lo), float(hi), float(K), amax, len(cand), len(ts), nchk[0],
           sorted(set(found_src)), nondeg or 'none'))
    return dict(route=name, tau=[r, s], amax=amax, ncand=len(cand), nts=len(ts), hhat=[float(lo), float(hi)],
                K=float(K), tors=len(tors), src_points=sorted(set(found_src)), nondeg=nondeg,
                verdict='closed' if not nondeg else 'ALERT')

if __name__ == '__main__':
    assert check_identities()
    print('identities of the three routes: OK (sympy)')
    mw = json.load(open(os.path.join(HERE, 'mw.json')))
    res = []
    for key, rec in mw.items():
        if 'error' in rec or rec.get('rank') != 1: continue
        name, rs = key.split(); r, s = map(int, rs.split(','))
        res.append(run(name, r, s, mw))
    json.dump(res, open(os.path.join(HERE, 'dm_fibre.json'), 'w'), indent=1)
