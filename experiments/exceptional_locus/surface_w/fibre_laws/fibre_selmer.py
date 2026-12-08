# Written with Claude (an AI model). Fake 2-Selmer set of the fibre F_tau of W (five norm forms).
# Local images by p-adic discs (refined where undetermined); global candidates supported on rad(2 det_j).
import sys, itertools
from math import gcd

def forms(r, s):
    s1, s2 = r*r - s*s, 2*r*s
    # each form: (a,b,c,d) meaning X = a t1 + b t2, Y = c t1 + d t2
    return s1, s2, [((s1+s2), 0, 0, (s1-s2)),
                    ((s1-s2), 0, 0, (s1+s2)),
                    (s1, s1, s2, -s2),
                    (s1, -s1, s2, s2),
                    (1, 0, 0, 1)]

def vp(n, p):
    if n == 0: return 10**9
    v = 0
    while n % p == 0: n //= p; v += 1
    return v

def leg(u, p):  # u unit mod p, p odd -> 0 square, 1 non-square
    return 0 if pow(u % p, (p-1)//2, p) == 1 else 1

def ucls(u, p):  # unit class
    return leg(u, p) if p != 2 else (u % 8)

_SQ = {}
def _sq1(u, p):
    if (u, p) not in _SQ:
        import cypari2
        global _pari
        try: _pari
        except NameError: _pari = cypari2.Pari()
        _SQ[(u, p)] = int(_pari.lift(_pari.sqrt(_pari.Mod(u, p))))
    return _SQ[(u, p)]

def sqrt_mod(u, p, m):
    """a square root of unit u mod p^m (p odd) or mod 2^(m-1) (p=2, u=1 mod 8); returns (root, precision exponent)"""
    if p != 2:
        x = _sq1(u % p, p)
        k = 1
        while k < m:
            k = min(2*k, m); mod = p**k
            x = (x - (x*x - u) * pow(2*x, -1, mod)) % mod
        return x, m
    # p = 2: u = 1 mod 8, m >= 3
    x, k = 1, 3
    while k < m:  # x^2 = u mod 2^k  ->  lift to mod 2^(k+1)
        if (x*x - u) % (2**(k+1)) != 0: x += 2**(k-1)
        k += 1
    return x % (2**(m-1)), m-1

def cls_of(n, p):
    v = vp(n, p); return (v % 2, ucls(n // p**v, p))

def disc_classes(fs, p, chart, a, e):
    """Disc: chart 1: (t1,t2)=(a+p^e z, 1); chart 2: (1, a+p^e z), a=0 mod p.
    Returns ('empty',), ('ok', tuple_of_classes) or ('split',)."""
    mod = p**e
    if chart == 1: t1, t2 = a, 1
    else: t1, t2 = 1, a
    need = 1 if p != 2 else 3
    out = []; undets = []
    for (A, B, C, D) in fs:
        X = A*t1 + B*t2; Y = C*t1 + D*t2
        N = X*X + Y*Y
        Nm = N % mod
        v = vp(Nm, p) if Nm else 10**9
        if v > e - need:
            # near a simple zero of N: w is small on the disc, so w+X = X(a) to the needed precision
            Xm = X % mod
            vx = vp(Xm, p) if Xm else 10**9
            if BRANCH and vx + need <= (e - need + 2) // 2:
                undets.append(1); out.append((vx % 2, ucls(Xm // p**vx, p))); continue
            return ('split',)
        if v % 2: return ('empty',)
        u = (Nm // p**v)
        if p != 2 and leg(u, p): return ('empty',)
        if p == 2 and u % 8 != 1: return ('empty',)
        rt, prec = sqrt_mod(u % p**(e - v), p, e - v)
        wprec = prec + v//2                      # w known mod p^wprec
        w = rt * p**(v//2)
        M = p**wprec
        best = None
        for sgn in (1, -1):
            z = (w + sgn*X) % M
            if z == 0: continue
            vz = vp(z, p)
            if vz <= wprec - need - 0 and (best is None or vz < best[0]):
                if vz + need <= wprec:
                    best = (vz, z)
        if best is None: return ('split',)
        vz, z = best
        out.append((vz % 2, ucls(z // p**vz, p)))
    if len(undets) > 1: return ('split',)
    return ('ok', tuple(out))

BRANCH = True

def units(p):
    return [0, 1] if p != 2 else [1, 3, 5, 7]

def mulcls(c, lam, p):
    par, u = c
    if p != 2: return (par, u ^ lam)
    return (par, (u * lam) % 8)

def negcls(c, p):
    par, u = c
    if p != 2: return (par, u ^ leg(p-1, p))
    return (par, (-u) % 8)

def local_image(fs, p, maxdepth=12, maxdiscs=400000):
    stack = [(1, a, 1) for a in range(p)] + [(2, p*a, 2) for a in range(p)]
    raw, undet, ndisc = set(), 0, 0
    while stack:
        chart, a, e = stack.pop(); ndisc += 1
        res = disc_classes(fs, p, chart, a, e)
        if res[0] == 'ok': raw.add(res[1])
        elif res[0] == 'split':
            if e >= maxdepth or ndisc > maxdiscs: undet += 1; continue
            stack.extend((chart, a + p**e * b, e+1) for b in range(p))
    # close under per-coordinate sign and common unit scaling
    img = set()
    for t in raw:
        for lam in units(p):
            base = [mulcls(c, lam, p) for c in t]
            opts = [(c, negcls(c, p)) for c in base]
            for choice in itertools.product(*opts): img.add(choice)
    return img, undet, ndisc

def primes_of(n):
    n = abs(n); ps = []; q = 2
    while q*q <= n:
        if n % q == 0:
            ps.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: ps.append(n)
    return ps

def sqfree(n):
    n = abs(n); out = 1
    for q in primes_of(n):
        if vp(n, q) % 2: out *= q
    return out

def bad_primes(fs):
    # primes where two of the 10 branch points collide or a form degenerates: resultants of pairs + 2 + coefficients
    bad = {2}
    import cypari2; pari = cypari2.Pari()
    x = pari('x')
    polys = []
    for (A, B, C, D) in fs:
        X = A*x + B; Y = C*x + D
        polys.append(X*X + Y*Y)
    for P in polys:
        bad |= set(int(q) for q in pari.factor(pari.poldisc(P))[0]) if pari.poldisc(P) != 0 else set()
        bad |= set(int(q) for q in pari.factor(pari.pollead(P))[0])
    for P, Q in itertools.combinations(polys, 2):
        R = pari.polresultant(P, Q)
        if R != 0: bad |= set(int(q) for q in pari.factor(R)[0])
    return sorted(q for q in bad if q > 1)

def candidates(fs, s1, s2):
    sup = [primes_of(2*(s1*s1 - s2*s2))]*2 + [primes_of(2*s1*s2)]*2 + [[2]]
    lists = []
    for ps in sup:
        L = []
        for k in range(len(ps)+1):
            for c in itertools.combinations(ps, k):
                m = 1
                for q in c: m *= q
                L.append(m)
        lists.append(L)
    return lists

def gcls(d, p):
    return cls_of(d, p)

PMAX = 5000

def selmer(r, s, goodbound=200, verbose=False):
    s1, s2, fs = forms(r, s)
    bad = bad_primes(fs)
    lists = candidates(fs, s1, s2)
    skipped = [q for q in bad if q > PMAX]
    primes = [q for q in bad if q <= PMAX] + [q for q in range(3, goodbound) if all(q % k for k in range(2, int(q**.5)+1)) and q % 4 == 1 and q not in bad]
    cands = [tuple(c) for c in itertools.product(*lists)]
    info = {}
    for p in primes:
        img, undet, nd = local_image(fs, p)
        info[p] = (len(img), undet)
        cands = [c for c in cands if tuple(gcls(d, p) for d in c) in img]
    deg = {tuple(sqfree(v) for v in (2*abs(s1+s2), 2*abs(s1-s2), 2, 2, 2)),
           tuple(sqfree(v) for v in (abs(s1-s2), abs(s1+s2), 2, 2, 1))}
    return dict(skipped=skipped, s1=s1, s2=s2, bad=bad, ncand=len(list(itertools.product(*lists))), sel=sorted(cands), deg=sorted(deg), info=info)

if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    R = selmer(r, s)
    print(R['s1'], R['s2'], 'bad', R['bad'], 'ncand', R['ncand'])
    print('sel', R['sel']); print('deg', R['deg'])
    print('undet', {p: v for p, v in R['info'].items() if v[1]})
