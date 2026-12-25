# Written with Claude (an AI model), agent C4K, 23 Dec 2026. Tier D.
# Exact box over Q(t) for Theorem 108-f^k (class f = 1 of the corner-law twist W_k), k fixed, pi = alpha + i beta fixed:
#   s1 + i s2 = pi (t + i)^2, a = s1 + s2, b = s1 - s2, N = t^2 + 1, s1^2 + s2^2 = k N^2;
#   E'_k: y^2 = x^3 + A x, A = (a b k / 2)^2;  P1' = (k b^2/2, k^2 b^2 N/2);  E'[2] = {O, (0,0), (+-i abk/2, 0)}.
# A point R of E'_k(Q(i)) is "real" iff N(x(R)) = (k b^2/2)^2 (wildD: image of a W_k point of class f = 1).
# For R = mu P1' + T, N(mu) < MU2 (mu up to units and complex conjugation, every T), compute e(t) = x(R) conj(x(R)) - (kb^2/2)^2
# in Q(t) exactly and list its rational roots.  Units and conjugation preserve reality, so the representatives
# m > 0, 0 <= n <= m (and mu = 0) with all four T cover every (mu, T).
import cypari2, sys, json, time
pari = cypari2.Pari(); pari.allocatemem(3*10**9)
W = pari('w'); T_ = pari('t')
MOD = pari('w^2+1')
def gi(z): return pari.Mod(z, MOD)
I = gi(W); t = T_
def simp(z):
    z = gi(z); return gi(pari.simplify(pari.lift(z)))
def iszero(z): return pari.lift(gi(z)) == 0
def setup(alpha, beta):
    global A, s1, s2, a, b, N, k
    k = alpha*alpha + beta*beta
    s1 = alpha*(t**2 - 1) - 2*beta*t; s2 = beta*(t**2 - 1) + 2*alpha*t
    a = s1 + s2; b = s1 - s2; N = t**2 + 1
    assert pari.simplify(s1**2 + s2**2 - k*N**2) == 0
    A = (a*b*k/2)**2
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if iszero(x1 - x2):
        if iszero(y1 + y2): return None
        lam = (3*x1**2 + A)/(2*y1)
    else: lam = (y2 - y1)/(x2 - x1)
    lam = simp(lam); x3 = simp(lam**2 - x1 - x2); return [x3, simp(lam*(x1 - x3) - y1)]
def neg(P): return None if P is None else [P[0], simp(-P[1])]
def mI(P): return None if P is None else [simp(-P[0]), simp(I*P[1])]
def conjz(z): return gi(pari.subst(pari.lift(gi(z)), 'w', -W))
VERB = False
PRIMES = [int(q) for q in pari.primes(200)][2:]
def ratroots(g):
    """rational roots of g in Q[t]. Fast exact exit: if g mod l has no root in F_l for a prime l not dividing the leading
    coefficient (and l-integral), g has no rational root (a rational root u/v reduces to a root mod l: l | v forces l | lc)."""
    g = g / pari.content(g)
    lc = pari.pollead(g)
    for l in PRIMES[:60]:
        if lc % l == 0: continue
        if len(pari.polrootsmod(g, l)) == 0: return []
    out = []
    fl = pari.factor(g)
    for i in range(len(fl[0])):
        f = fl[0][i]
        if pari.poldegree(f, 't') == 1: out.append(str(-pari.polcoef(f, 0)/pari.polcoef(f, 1)))
    return out
def main(alpha, beta, MU2):
    setup(alpha, beta)
    P = [gi(k*b*b/2), gi(k*k*b*b*N/2)]
    assert iszero(P[1]**2 - P[0]**3 - A*P[0])
    c2 = (k*b*b/2)**2
    Ap = a*b*k/2
    Ts = [None, [gi(0), gi(0)], [simp(I*Ap), gi(0)], [simp(-I*Ap), gi(0)]]
    for Tj in Ts[1:]: assert iszero(Tj[1]**2 - Tj[0]**3 - A*Tj[0])
    reps = [(0, 0)] + [(m, n) for m in range(1, 13) for n in range(0, m + 1) if m*m + n*n < MU2]
    mx = max(m for m, n in reps)
    mult = [None, P]
    for j in range(2, mx + 1): mult.append(add(mult[-1], P))
    imult = [None] + [mI(Q) for Q in mult[1:]]
    out = []
    tq = time.time()
    for (m, n) in reps:
        if VERB: print('mu', (m, n), 'elapsed', round(time.time() - tq, 1), flush=True)
        base = add(mult[m] if m else None, imult[n] if n else None)
        for j, Tj in enumerate(Ts):
            R = add(base, Tj)
            if R is None: out.append(dict(mu=[m, n], T=j, point='O', real=False)); continue
            x = R[0]
            e = pari.simplify(pari.lift(simp(x*conjz(x))) - c2)
            if e == 0: out.append(dict(mu=[m, n], T=j, identically_real=True)); continue
            assert pari.poldegree(pari.numerator(e), 'w') <= 0
            g = pari.numerator(e)
            out.append(dict(mu=[m, n], T=j, identically_real=False, deg=int(pari.poldegree(g, 't')), rational_roots=ratroots(g)))
    return out
if __name__ == '__main__':
    alpha, beta, MU2 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); t0 = time.time()
    VERB = len(sys.argv) > 4
    res = main(alpha, beta, MU2)
    kk = alpha*alpha + beta*beta
    print('k =', kk, 'pi =', (alpha, beta), 'N(mu) <', MU2, 'cases', len(res), 'time', round(time.time() - t0, 1))
    print('identically real:', [(r['mu'], r['T']) for r in res if r.get('identically_real')])
    print('with rational roots:', [(r['mu'], r['T'], r['rational_roots']) for r in res if r.get('rational_roots')])
    print('max degree of e:', max(r.get('deg', 0) for r in res))
    json.dump(res, open(f'./boxk_qt_k{kk}_{MU2}.json', 'w'), indent=0)
