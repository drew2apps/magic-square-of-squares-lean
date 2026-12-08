# Written with Claude (an AI model). rev010_B: independent fake-2-Selmer-set descent on a fibre of W_k
# (k = 1 gives W). Own code from the definitions (not derived from sel.py / twist_sel.py):
#   T = pi*tau^2 = s1 + i s2, S = t1 + i t2, fibre = {(t1:t2): N(Z_j) squares, j = 1..5}
#   Z1 = s1 S + s2 conj(S), Z2 = s1 S - s2 conj(S), Z3 = t1 T + t2 conj(T), Z4 = t1 T - t2 conj(T), Z5 = conj(pi) S.
# Class kappa(z) in Q*/(+-Q*^2), z in kappa(z) * (Q(i) (x) Q_l)^{*2}.
#   split l: kappa = class of the component X + iota Y; inert l: l^{v(z)}; l = 2: class of 2(w+X), sign of w chosen
#   so that v(w+X) is minimal.  Discs refined until every form's class is constant (ratio 1 + l*(..) at odd l,
#   1 + 8*(..) at 2); a disc with a single undetermined split component (a simple root inside) contributes the one
#   tuple forced by the other component.  Local images closed under a common unit (scaling (t1,t2)).
import cypari2, math, itertools, sys, json, time
pari = cypari2.Pari(); pari.allocatemem(10**9)
P_PREC = 80
def vl(n, l):
    if n == 0: return 10**9
    v = 0
    while n % l == 0: n //= l; v += 1
    return v
_iota = {}
def iota(l):
    if l not in _iota:
        _iota[l] = int(pari('lift(sqrt(-1+O(%d^%d)))' % (l, P_PREC)))
    return _iota[l]
def leg(a, l): return int(pari.kronecker(a, l))
def uclass(u, l):
    # unit class modulo +- squares, encoded 0/1
    if l == 2:
        return 0 if u % 8 in (1, 7) else 1
    if l % 4 == 3: return 0
    return 0 if leg(u % l, l) == 1 else 1
def rclass(d, l):
    v = vl(d, l); u = d // l**v
    return (v % 2, uclass(u, l))
def sq2(u, prec=40):
    return int(pari('lift(sqrt(%d+O(2^%d)))' % (u, prec)))
# ---- per-form local evaluation at an integer point (t1,t2) (one of them a unit) -------------------------------
def form_val(F, t1, t2):
    (ar, ai), (br, bi) = F
    return (ar*t1 + br*t2, ai*t1 + bi*t2)
def evalform(l, F, c, slope, n):
    """return None (undetermined), 'ns' (non-square norm, constant on disc), ('half', cls) (one split component
    undetermined, other has class cls), or cls (determined class) ; c=(X,Y) value at centre, slope=(Re,Im) of the
    coefficient multiplying l^n t."""
    X, Y = c
    sr, si = slope
    if l == 2:
        N = X*X + Y*Y
        vN = vl(N, 2); vA = vl(sr*sr + si*si, 2)
        if N == 0 or vN + 6 > 2*n + vA: return None
        if vN % 2: return 'ns'
        u = N >> vN
        if u % 8 != 1: return 'ns'
        w = (sq2(u) % (1 << 40)) << (vN // 2)
        best = None
        for sgn in (1, -1):
            z = sgn*w + X
            vz = vl(z, 2) if z % (1 << (vN//2 + 30)) else 10**9
            if best is None or vz < best[0]: best = (vz, z)
        vz, z = best
        assert vz < vN//2 + 20
        z2 = 2*z; v2 = vl(z2, 2); u2 = (z2 >> v2)
        return (v2 % 2, uclass(u2, 2))
    if l % 4 == 3:
        vz = min(vl(X, l), vl(Y, l)); vA = min(vl(sr, l), vl(si, l))
        if vz >= 10**8 or vz >= n + vA: return None
        Nu = (X*X + Y*Y) // l**(2*vz)
        if leg(Nu % l, l) != 1: return 'ns'
        return (vz % 2, 0)
    io = iota(l); M = l**P_PREC
    comps = []
    for sg in (1, -1):
        z = (X + sg*io*Y) % M; a = (sr + sg*io*si) % M
        vz = vl(z, l) if z else 10**9; va = vl(a, l) if a else 10**9
        if vz >= P_PREC - 5 or vz >= n + va: comps.append(None)
        else:
            u = z // l**vz
            comps.append((vz % 2, uclass(u, l)))
    if comps[0] is None and comps[1] is None: return None
    if comps[0] is None: return ('half', comps[1])
    if comps[1] is None: return ('half', comps[0])
    if comps[0] != comps[1]: return 'ns'
    return comps[0]
def local_image(l, forms, maxdepth=60):
    img = set(); undet = 0
    # chart A: (x : 1), x in Z_l ; chart B: (1 : y), y in l Z_l
    stack = [('A', x0, 1) for x0 in range(l)] + [('B', 0, 1)]
    while stack:
        ch, x0, n = stack.pop()
        res = []
        dead = False
        for F in forms:
            (ar, ai), (br, bi) = F
            if ch == 'A':
                c = (ar*x0 + br, ai*x0 + bi); slope = (ar*l**n, ai*l**n)
            else:
                c = (ar + br*x0, ai + bi*x0); slope = (br*l**n, bi*l**n)
            # slope passed as l^n * coefficient; evalform compares with n=0
            r = evalform(l, F, c, slope, 0)
            if r == 'ns': dead = True; break
            res.append(r)
        if dead: continue
        nund = sum(1 for r in res if r is None); nhalf = sum(1 for r in res if isinstance(r, tuple) and r and r[0] == 'half')
        if nund == 0 and nhalf == 0:
            img.add(tuple(res)); continue
        if nund == 0 and nhalf == 1:
            img.add(tuple(r[1] if (isinstance(r, tuple) and r[0] == 'half') else r for r in res)); continue
        if n >= maxdepth:
            undet += 1; continue
        for c in range(l):
            stack.append((ch, x0 + c*l**n, n+1))
    # closure under a common unit class
    if l == 2 or l % 4 == 1:
        img |= {tuple((v, u ^ 1) for (v, u) in t) for t in img}
    return img, undet
def primes_of(n):
    f = pari.factor(abs(n)); return [int(p) for p in f[0]]
def fibre_forms(s1, s2, p0, q0):
    return [((s1+s2, 0), (0, s1-s2)), ((s1-s2, 0), (0, s1+s2)), ((s1, s2), (s1, -s2)), ((s1, s2), (-s1, s2)),
            ((p0, -q0), (q0, p0))]
def det(F):
    (ar, ai), (br, bi) = F; return ar*bi - ai*br
def selmer(s1, s2, p0, q0, good_bound=200, bad_bound=3000, verbose=False):
    forms = fibre_forms(s1, s2, p0, q0)
    cand_primes = [sorted(set([2] + primes_of(det(F)))) for F in forms]
    allbad = sorted(set(itertools.chain(*cand_primes)))
    primes = sorted(set([p for p in allbad if p <= bad_bound] + [int(p) for p in pari.primes(int(pari.primepi(good_bound)))]))
    images = {}; undet = {}
    for l in primes:
        im, u = local_image(l, forms)
        if u: undet[l] = u; continue          # conservative: drop the prime
        images[l] = im
        if not im:
            return {'sel': [], 'insol': l, 'primes': primes, 'undet': undet, 'cand_primes': cand_primes}
    # global enumeration, coordinate by coordinate, pruning with prefix projections
    prefixes = {l: [set(t[:j] for t in im) for j in range(6)] for l, im in images.items()}
    cands = []
    for P in cand_primes:
        cs = []
        for m in range(1 << len(P)):
            d = 1
            for i, p in enumerate(P):
                if m >> i & 1: d *= p
            cs.append(d)
        cands.append(cs)
    out = []
    lcls = {l: [{d: rclass(d, l) for d in cs} for cs in cands] for l in images}
    def rec(j, tup, loc):
        if j == 5:
            out.append(tuple(tup)); return
        for d in cands[j]:
            ok = True; newloc = {}
            for l in images:
                t = loc[l] + (lcls[l][j][d],)
                if t not in prefixes[l][j+1]: ok = False; break
                newloc[l] = t
            if ok: rec(j+1, tup + [d], newloc)
    rec(0, [], {l: () for l in images})
    return {'sel': out, 'insol': None, 'primes': primes, 'undet': undet, 'cand_primes': cand_primes}
if __name__ == '__main__':
    k, p0, q0, r, s = [int(x) for x in sys.argv[1:6]]
    T = complex(0)
    tr, ti = r*r - s*s, 2*r*s
    s1, s2 = p0*tr - q0*ti, p0*ti + q0*tr
    t0 = time.time(); R = selmer(s1, s2, p0, q0)
    print(json.dumps({'k': k, 'pi': [p0, q0], 'tau': [r, s], 's': [s1, s2], 'sel': R['sel'], 'insol': R['insol'],
                      'undet': R['undet'], 'secs': round(time.time()-t0, 2)}))
