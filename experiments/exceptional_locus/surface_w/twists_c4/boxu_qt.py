# Written with Claude (an AI model), agent C4K, 23 Dec 2026. Tier D.
# k-free exact box for Theorem 108-f^k.  Scaling x = kX, y = k^(3/2) Y turns (E'_k, P1', real condition) into
# (E'(a,b): Y^2 = X^3 + (ab/2)^2 X, (b^2/2, b^2 M/2), N(X) = (b^2/2)^2) with M^2 = (a^2+b^2)/2 = kN^2: k enters only
# through M.  With u = a/b, c = (u^2+1)/2 and the twist by c (x' = cX, y' = c^2 Y, b = 1):
#   E_u: y^2 = x^3 + (u c/2)^2 x over Q(u),  P = (c/2, c^2/2),  real  <=>  N(x(R)) = (c/2)^2,
# all rational over Q(u)(i).  Every fibre of every W_k (and of W) is the specialisation at u = a/b.  We compute
# e = x(R) conj(x(R)) - (c/2)^2 in Q(u) for R = mu P + T (mu up to units and conjugation, all T in E[2]) and its rational
# roots.  A rational root u0 not in {0, +-1} would be a candidate (a, b) for some k; none means the box holds for all k.
import cypari2, sys, json, time
pari = cypari2.Pari(); pari.allocatemem(3*10**9)
W = pari('w'); U = pari('u')
MOD = pari('w^2+1')
def gi(z): return pari.Mod(z, MOD)
I = gi(W); u = U
def simp(z): return gi(pari.simplify(pari.lift(gi(z))))
def iszero(z): return pari.lift(gi(z)) == 0
c = (u**2 + 1)/2
A = (u*c/2)**2
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if iszero(x1 - x2):
        if iszero(y1 + y2): return None
        lam = (3*x1**2 + A)/(2*y1)
    else: lam = (y2 - y1)/(x2 - x1)
    lam = simp(lam); x3 = simp(lam**2 - x1 - x2); return [x3, simp(lam*(x1 - x3) - y1)]
def mI(P): return None if P is None else [simp(-P[0]), simp(I*P[1])]
def conjz(z): return gi(pari.subst(pari.lift(gi(z)), 'w', -W))
PRIMES = [int(q) for q in pari.primes(300)][2:]
def ratroots(g):
    g = g / pari.content(g); lc = pari.pollead(g)
    for l in PRIMES:
        if int(lc) % l == 0: continue
        if len(pari.polrootsmod(g, l)) == 0: return [], 'mod %d' % l
    out = []; fl = pari.factor(g)
    for i in range(len(fl[0])):
        f = fl[0][i]
        if pari.poldegree(f, 'u') == 1: out.append(str(-pari.polcoef(f, 0)/pari.polcoef(f, 1)))
    return out, 'factor'
if __name__ == '__main__':
    MU2 = int(sys.argv[1]); t0 = time.time()
    P = [gi(c/2), gi(c**2/2)]; assert iszero(P[1]**2 - P[0]**3 - A*P[0])
    c2 = (c/2)**2; m = u*c/2
    Ts = [None, [gi(0), gi(0)], [simp(I*m), gi(0)], [simp(-I*m), gi(0)]]
    for Tj in Ts[1:]: assert iszero(Tj[1]**2 - Tj[0]**3 - A*Tj[0])
    reps = [(0, 0)] + [(mm, n) for mm in range(1, 40) for n in range(0, mm + 1) if mm*mm + n*n < MU2]
    mx = max(mm for mm, n in reps)
    mult = [None, P]
    for j in range(2, mx + 1): mult.append(add(mult[-1], P))
    imult = [None] + [mI(Q) for Q in mult[1:]]
    res = []
    for (mm, n) in reps:
        base = add(mult[mm] if mm else None, imult[n] if n else None)
        for j, Tj in enumerate(Ts):
            R = add(base, Tj)
            if R is None: res.append(dict(mu=[mm, n], T=j, point='O')); continue
            e = pari.simplify(pari.lift(simp(R[0]*conjz(R[0]))) - c2)
            if e == 0: res.append(dict(mu=[mm, n], T=j, identically_real=True)); continue
            assert pari.poldegree(pari.numerator(e), 'w') <= 0
            g = pari.numerator(e); rr, how = ratroots(g)
            res.append(dict(mu=[mm, n], T=j, deg=int(pari.poldegree(g, 'u')), rational_roots=rr, how=how))
        print('mu', (mm, n), 'done', round(time.time() - t0, 1), flush=True)
    print('N(mu) <', MU2, 'cases', len(res), 'time', round(time.time() - t0, 1))
    print('identically real:', [(r['mu'], r['T']) for r in res if r.get('identically_real')])
    print('with rational roots:', len([r for r in res if r.get('rational_roots')]), 'cases; roots other than +-1:', [(r['mu'], r['T'], r['rational_roots']) for r in res if set(r.get('rational_roots', [])) - {'1', '-1'}])
    print('certified by factoring:', sum(1 for r in res if r.get('how') == 'factor'), ' by a root-free prime:', sum(1 for r in res if str(r.get('how', '')).startswith('mod')))
    print('max degree:', max(r.get('deg', 0) for r in res))
    json.dump(res, open(f'boxu_qt_{MU2}.json', 'w'), indent=0)
