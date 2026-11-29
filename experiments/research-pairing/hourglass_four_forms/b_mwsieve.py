"""Written by an AI model, not read by a person.

Task (B'): Mordell-Weil sieve on D_P through one elliptic quotient.  Statement and proof: FOUR_FORMS.md section 5.

For a Gaussian P and a quotient E in {E3, E1, E4} (roots as in dplib.curves; xi = X/const; the one of smallest
certified rank is used):
  * rank: PARI ellrank with lower bound = upper bound = number of points returned ("certified (PARI)"), else the
    quotient is not used; the points are saturated with ellsaturation(E, pts, 100), so the index of the subgroup
    Lambda + torsion they generate in E(Q) is prime to every prime <= 100 (computed (PARI)).
  * the image M of a rational point of D_P lies in M0 + 2E(Q) (prescribed 2-descent class), M0 = image of the trivial
    point xi = (P1/P2)^2.  Elements of M0 + 2(Lambda + torsion) are written M0 + s + sum_i 2 b_i G_i, s in 2*torsion.
  * sieve primes l: good reduction, l prime to the denominators, #E(F_l) 47-smooth, orders of 2 G_i mod l dividing
    the current modulus L.  Test at l: if M mod l is not O, xi(M) mod l is finite and f(xi) mod l is nonzero for the
    four functions f = xi, d(xi+1), A xi + B, B xi + A, then all four are squares mod l.
  * L starts at 720720 / 2520 / 120 (rank 1 / 2 / 3: all classes b mod L are enumerated) and grows by one prime
    factor q <= 47 at a time (three rounds); a factor is accepted when the number of surviving classes does not grow.
Output per case: quotient, rank, L, number of sieve primes, number of surviving classes (b mod L, s), number of
trivial points, and "clean" when every surviving class is congruent to a trivial point modulo L/2 in every b_i, i.e.
modulo L*Lambda.  Then (section 5): M - M_triv = L R with R in E(Q) of infinite order for every non-trivial point, and
    sqrt(hhat(M)) >= L sqrt(hmin) - sqrt(hmax),     hmin = min of hhat on non-torsion points of E(Q),
with hhat in PARI's normalisation (hhat ~ Weil height of x).  The printed numbers use hmin = lambda1 = the minimum on
Lambda, which is hmin IF Lambda + torsion = E(Q) (assumption G; not certified beyond the primes <= 100), and
log N(Q) > hhat - c(P), c(P) from Silverman's bound (FOUR_FORMS.md section 5.3).
Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_four_forms/b_mwsieve.py [PMAX KMAX NRANDOM LMAXPRIME]
defaults 200 2 30 60000 (saved as b_mwsieve.txt).  Two worker processes; rows are printed in a fixed order.
"""
import sys, pathlib, random, math, itertools, signal
from fractions import Fraction as Fr
from math import gcd
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dplib import gmul, gpow, gprime, primes_1mod4, ABd, curves, trivial_xi, on_DP, ell, gen, pari

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 2
NRANDOM = int(sys.argv[3]) if len(sys.argv) > 3 else 30
LMAXPRIME = int(sys.argv[4]) if len(sys.argv) > 4 else 60000
SATB = 100
QS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
BASE = {1: 2**4*3**2*5*7*11*13, 2: 2**3*3**2*5*7, 3: 2**3*3*5}
SMALLP = [l for l in range(5, LMAXPRIME) if all(l % q for q in range(2, math.isqrt(l)+1))]
CAP = 200000          # more surviving classes than this after the base stage: case skipped
LIFTCAP = 20000       # a lifting step is tried only if it creates at most this many candidate classes

# ---------------------------------------------------------------- arithmetic on y^2 = x^3 + a2 x^2 + a4 x + a6 mod l
def add(Pt, Qt, l, a2, a4):
    if Pt is None: return Qt
    if Qt is None: return Pt
    x1, y1 = Pt; x2, y2 = Qt
    if x1 == x2:
        if (y1+y2) % l == 0: return None
        lam = (3*x1*x1+2*a2*x1+a4)*pow(2*y1, -1, l) % l
    else:
        lam = (y2-y1)*pow(x2-x1, -1, l) % l
    x3 = (lam*lam-a2-x1-x2) % l
    return (x3, (lam*(x1-x3)-y1) % l)
def mul(n, Pt, l, a2, a4):
    if n < 0: n = -n; Pt = None if Pt is None else (Pt[0], (-Pt[1]) % l)
    R = None
    while n:
        if n & 1: R = add(R, Pt, l, a2, a4)
        Pt = add(Pt, Pt, l, a2, a4); n >>= 1
    return R
def redpt(pt, l):
    """reduce a PARI rational point mod l (None if a denominator is divisible by l)"""
    x, y = pt[0], pt[1]
    dx, dy = int(x.denominator()), int(y.denominator())
    if dx % l == 0 or dy % l == 0: return 'bad'
    return (int(x.numerator())*pow(dx, -1, l) % l, int(y.numerator())*pow(dy, -1, l) % l)

class Timeout(Exception): pass
def _alarm(*a): raise Timeout()

def certified(e, effort_list=(1, 3)):
    """(rank, saturated points) if PARI's bounds agree and enough points are returned, else None"""
    E = ell(e)
    for eff in effort_list:
        r = pari.ellrank(E, eff)
        lo, hi, pts = int(r[0]), int(r[1]), r[3]
        if lo == hi == len(pts):
            if lo: pts = pari.ellsaturation(E, pts, SATB)
            return E, lo, [pts[i] for i in range(lo)]
    return None

def run_case(name, P, control=False):
    signal.signal(signal.SIGALRM, _alarm)
    pari.setrand(1)                # same PARI random state for every case, whichever worker runs it
    A, B, d = ABd(P); cs = curves(P); triv_xi = trivial_xi(P)
    best = None
    for nm in ('E3', 'E1', 'E4'):
        roots, cl, xm = cs[nm]; e = tuple(sorted(roots))
        try:
            signal.alarm(60); c = certified(e); signal.alarm(0)
        except BaseException as ex:
            signal.alarm(0); c = None
        if c is None: continue
        if best is None or c[1] < best[2]: best = (nm, e, c[1], c[0], c[2])
    if best is None or best[2] == 0 or best[2] > 3:
        return name, P, None, 'skipped: no quotient with certified rank between 1 and 3'
    nm, e, r, E, G = best
    const = {'E1': d*A, 'E3': A*B, 'E4': d*A*B}[nm]
    dropped = {'E1': 3, 'E3': 1, 'E4': 0}[nm]      # the one condition not implied by the 2-descent class on this quotient
    a2 = -(e[0]+e[1]+e[2]); a4 = e[0]*e[1]+e[0]*e[2]+e[1]*e[2]
    # torsion, 2T
    tg = pari.elltors(E)[2]; T = [pari('[0]')]
    for g in tg:
        o = int(pari.ellorder(E, g)); T = [pari.elladd(E, t, pari.ellmul(E, g, j)) for t in T for j in range(o)]
    twoT = []
    for t in T:
        t2 = pari.ellmul(E, t, 2)
        if all(t2 != u for u in twoT): twoT.append(t2)
    X0 = cs[nm][2](triv_xi[0]); M0 = [gen(X0), pari.ellordinate(E, gen(X0))[0]]
    twoG = [pari.ellmul(E, g, 2) for g in G]
    # trivial points in coordinates (b, s), box K
    K = 4; triv = {}; magic = []
    for b in itertools.product(range(-K, K+1), repeat=r):
        base = M0
        for bi, g in zip(b, twoG): base = pari.elladd(E, base, pari.ellmul(E, g, bi))
        for si, s in enumerate(twoT):
            M = pari.elladd(E, base, s)
            if len(M) < 2: continue
            x = M[0]; xi = Fr(int(x.numerator()), int(x.denominator()))/const
            if xi in triv_xi: triv[(b, si)] = float(pari.ellheight(E, M))
            elif on_DP(P, xi): magic.append((b, si, xi))
    if len(triv) != 2*len(triv_xi):
        return name, P, None, 'skipped: %d trivial points found in the box, expected %d' % (len(triv), 2*len(triv_xi))
    # lattice minimum
    Hm = pari.ellheightmatrix(E, G); Hm = [[float(Hm[i][j]) for j in range(r)] for i in range(r)]
    lam1 = min(sum(Hm[i][j]*b[i]*b[j] for i in range(r) for j in range(r))
               for b in itertools.product(range(-12, 13), repeat=r) if any(b))
    hmax = max(triv.values())
    # ---------------- sieve primes
    badnum = 6*d*A*B*(A-B)*(A+B)
    info = []                      # (l, a2, a4, m0, g (2G_i mod l), s points, orders, exponent)
    cond_cache = {}
    def passes(pt, l):
        if pt is None: return True
        xi = pt[0]*pow(const, -1, l) % l
        for idx, f in enumerate((xi, d*(xi+1), A*xi+B, B*xi+A)):
            if control and idx == dropped: continue
            f %= l
            if f and pow(f, (l-1)//2, l) != 1: return False
        return True
    for l in SMALLP:
        if badnum % l == 0: continue
        red = [redpt(pt, l) for pt in [M0]+twoG]
        if 'bad' in red: continue
        sred = []
        for s in twoT:
            sred.append(None if len(s) < 2 else redpt(s, l))
        if 'bad' in sred: continue
        Nl = l+1-int(pari.ellap(E, l))
        S = 1; cof = Nl
        for q in QS:
            while cof % q == 0: cof //= q; S *= q
        g = red[1:]
        if cof > 1: continue          # #E(F_l) must be 47-smooth (so that an index prime to 2..47 does no harm)
        orders = []
        for gi in g:
            o = S
            for q in QS:
                while o % q == 0 and mul(o//q, gi, l, a2 % l, a4 % l) is None: o //= q
            orders.append(o)
        ex = 1
        for o in orders: ex = ex*o//gcd(ex, o)
        info.append((l, a2 % l, a4 % l, red[0], g, sred, orders, ex))
    used = set()
    # ---------------- base stage: full grid mod L0
    L = BASE[r]
    grids = np.meshgrid(*[np.arange(L, dtype=np.int64)]*r, indexing='ij')
    surv = []
    for si in range(len(twoT)):
        bs = [gr.ravel() for gr in grids]
        for idx, (l, A2, A4, m0, g, sred, orders, ex) in enumerate(info):
            if L % ex: continue
            if control and len(used) >= 40 and l not in used: continue      # control: 40 base primes suffice
            used.add(l)
            # Hermite form of the relation lattice of g_1..g_r in E(F_l)
            start = add(m0, sred[si], l, A2, A4)
            n = []; cmat = []; index = {None: ()}; elems = [((), None)]
            for i in range(r):
                # walk multiples of g_i until we land in the group generated so far
                cur = g[i]; k = 1
                while cur not in index: cur = add(cur, g[i], l, A2, A4); k += 1
                n.append(k); cmat.append(index[cur])          # k g_i = sum_j c_j g_j  (j < i)
                # extend the element list
                new = []
                for (co, pt) in elems:
                    cur = pt
                    for t in range(k):
                        new.append((co+(t,), cur)); cur = add(cur, g[i], l, A2, A4)
                elems = new
                index = {pt: co+(0,)*0 for (co, pt) in elems}
            tab = np.zeros(n, dtype=bool)
            for (co, pt) in elems:
                tab[co] = passes(add(start, pt, l, A2, A4), l)
            c = [b % ex for b in bs]
            for i in range(r-1, -1, -1):
                qv = c[i]//n[i]; c[i] = c[i]-qv*n[i]
                for j in range(i): c[j] = (c[j]+qv*cmat[i][j]) % ex
            keep = tab[tuple(c)]
            bs = [b[keep] for b in bs]
            if len(bs[0]) == 0: break
        if control: ncontrol = (ncontrol if si else 0)+len(bs[0]); continue
        surv += [(tuple(int(b[t]) for b in bs), si) for t in range(len(bs[0]))]
        if len(surv) > CAP:
            return name, P, None, 'skipped: more than %d classes survive the base stage (%s, rank %d)' % (CAP, nm, r)
    if control: return name, P, dict(curve=nm, rank=r, nsurv=ncontrol, total=len(twoT)*BASE[r]**r, nprimes=len(used)), ''
    # ---------------- lifting
    for rnd in range(3):
        for q in QS:
            Ln = L*q
            newp = [t for t in info if t[0] not in used and Ln % t[7] == 0]
            if not newp: continue
            if len(surv)*q**r > LIFTCAP: continue
            alive = [(b, si, j) for (b, si) in surv for j in itertools.product(range(q), repeat=r)]
            for (l, A2, A4, m0, g, sred, orders, ex) in newp:
                step = [mul(L % o, gi, l, A2, A4) for gi, o in zip(g, orders)]
                mult = []
                for st in step:
                    row = [None]
                    for t in range(q-1): row.append(add(row[-1], st, l, A2, A4))
                    mult.append(row)
                basecache = {}
                nxt = []
                for (b, si, j) in alive:
                    key = (b, si)
                    if key not in basecache:
                        pt = add(m0, sred[si], l, A2, A4)
                        for bi, gi, o in zip(b, g, orders): pt = add(pt, mul(bi % o, gi, l, A2, A4), l, A2, A4)
                        basecache[key] = pt
                    pt = basecache[key]
                    for i in range(r): pt = add(pt, mult[i][j[i]], l, A2, A4)
                    if passes(pt, l): nxt.append((b, si, j))
                alive = nxt
            if len(alive) <= len(surv):
                surv = [(tuple(bi+L*ji for bi, ji in zip(b, j)), si) for (b, si, j) in alive]
                L = Ln; used |= {t[0] for t in newp}
    # ---------------- compare with the trivial points
    half = L//2                    # L is even (the base modulus is)
    def is_triv(b, si): return any(si == s0 and all((bi-b0i) % half == 0 for bi, b0i in zip(b, b0)) for (b0, s0) in triv)
    extra = [x for x in surv if not is_triv(*x)]
    clean = not extra              # every survivor is congruent to a trivial point modulo L*Lambda
    res = dict(curve=nm, rank=r, tors=len(T), L=L, nprimes=len(used), nsurv=len(surv), ntriv=len(triv), clean=clean,
               lam1=lam1, hmax=hmax, magic=magic)
    if clean:
        root = L*math.sqrt(lam1)-math.sqrt(hmax)
        hhat = root*root
        Dl = abs(int(E.disc())); j = E.j()
        jn, jd = abs(int(j.numerator())), abs(int(j.denominator()))
        hinf_j = max(0.0, math.log(jn)-math.log(jd)) if jn else 0.0
        b2 = 4*abs(a2)
        mu = math.log(Dl)/12+hinf_j/12+0.5*max(0.0, math.log(b2/12) if b2 else 0.0)+0.5*math.log(2)
        cP = 2*mu+2.14+math.log(abs(const))
        res.update(hhat=hhat, cP=cP, logNQ=hhat-cP)
    return name, P, res, ''

def safe_case(name, P):
    try:
        return run_case(name, P)
    except BaseException as ex:          # a failure in one case must not lose the others
        signal.alarm(0)
        return name, P, None, 'skipped: error %s' % type(ex).__name__

def safe_star(t): return safe_case(*t)

def cases():
    out = []
    for p in primes_1mod4(PMAX):
        for k in range(1, KMAX+1):
            P = gpow(gprime(p), 2*k)
            out.append(('p=%d k=%d D' % (p, k), P)); out.append(("p=%d k=%d D'" % (p, k), gmul(P, (1, 1))))
    rng = random.Random(20261128)              # the same random P as b_search.py / c_generic.py
    g = []
    while len(g) < 120:
        P = (rng.randint(1, 60), rng.randint(-60, 60))
        if P[1] == 0 or abs(P[0]) == abs(P[1]) or gcd(P[0], P[1]) != 1: continue
        if P in g: continue
        g.append(P)
    out += [('random P=(%d,%d)' % P, P) for P in g[:NRANDOM]]
    return out

def fmt(x):
    return '%.3g' % x

if __name__ == '__main__':
    import multiprocessing as mp
    cs = cases()
    ok = True; nclean = 0; nskip = 0; nextra = 0; nmagic = 0; minb = None; maxc = 0.0; minL = None
    with mp.Pool(2) as pool:
        for name, P, res, msg in pool.imap(safe_star, cs, chunksize=1):
            if res is None:
                nskip += 1; print('%-18s P=%s  %s' % (name, P, msg), flush=True); continue
            nmagic += len(res['magic'])
            s = '%-18s P=%s  %s rank %d tors %d | L = %d (%.1f digits), %d sieve primes | classes surviving %d, trivial %d' % (
                name, P, res['curve'], res['rank'], res['tors'], res['L'], math.log10(res['L']), res['nprimes'], res['nsurv'], res['ntriv'])
            if res['clean']:
                nclean += 1
                s += ' | clean | lambda1 %s hmax %s | non-trivial point: hhat(M) >= %s, c(P) = %s, log N(Q) > %s' % (
                    fmt(res['lam1']), fmt(res['hmax']), fmt(res['hhat']), fmt(res['cP']), fmt(res['logNQ']))
                minb = res['logNQ'] if minb is None else min(minb, res['logNQ']); maxc = max(maxc, res['cP'])
                minL = res['L'] if minL is None else min(minL, res['L'])
            else:
                nextra += 1; s += ' | NOT CLEAN: some surviving class is not congruent to a trivial point mod L*Lambda'
            print(s, flush=True)
    print()
    print('cases: %d;  sieve clean (every surviving class = a trivial point mod L*Lambda): %d;  not clean: %d;  skipped: %d' % (len(cs), nclean, nextra, nskip))
    if minb is not None: print('clean cases: smallest L has %.1f digits; smallest bound log N(Q) > %s; largest c(P) = %s' % (math.log10(minL), fmt(minb), fmt(maxc)))
    print('non-trivial rational points of D_P met in the small box (would be magic hourglasses): %d' % nmagic)
    ok = nmagic == 0 and nclean > 0
    print('# matches' if ok else '# DIFFERS')
