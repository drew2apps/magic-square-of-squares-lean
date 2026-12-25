# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# f-side quartic D_f: 2v^2 = b^2 + a^2 x^4 (class f = 1 of the mixed corner pair Z3*conj(Z4)), its map to E_e0,
# the images of the 8 degenerate points (x^4 = 1, v = +-N), generator, conj action.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import cypari2, sys, itertools
pari = cypari2.Pari(); pari.allocatemem(10**9)
I = pari('Mod(w, w^2+1)')
def inv(r, s):
    s1, s2 = r*r - s*s, 2*r*s
    return dict(s1=s1, s2=s2, a=s1+s2, b=s1-s2, N=r*r+s*s)
def setup(r, s):
    d = inv(r, s); a, b, N = d['a'], d['b'], d['N']
    # V = 2v: V^2 = 2a^2 x^4 + 2b^2 ; u = x - 1 ; V^2 = A u^4 + B u^3 + C u^2 + D u + q^2
    A = 2*a*a; B = 4*A; C = 6*A; D = 4*A; q = 2*N
    assert A + 2*b*b == q*q
    a1 = pari(D)/q; a2 = C - pari(D)**2/(4*q*q); a3 = 2*q*B; a4 = -4*q*q*A; a6 = a2*a4
    EW = pari.ellinit([a1, a2, a3, a4, a6])
    def fwd(x, V):
        u = x - 1
        X = (2*q*(V + q) + D*u)/u**2
        Y = (4*q*q*(V + q) + 2*q*(D*u + C*u**2) - pari(D)**2*u**2/(2*q))/u**3
        return [X, Y]
    # short model y^2 = x^3 + A4 x : x' = 36X + 3b2, y' = 108(2Y + a1 X + a3); then scale
    b2 = a1*a1 + 4*a2
    c4 = EW[9]
    ES = pari.ellinit([0, 0, 0, -27*c4, 0])
    def toS(P):
        if P == [0] or len(P) == 1: return [0]
        X, Y = P; return [36*X + 3*b2, 108*(2*Y + a1*X + a3)]
    def R(x, V): return toS(fwd(x, V))
    return d, EW, ES, R
def mulI(P):
    if len(P) == 1: return P
    return [-P[0], I*P[1]]
def conjp(P):
    if len(P) == 1: return P
    return [pari.subst(pari.lift(z), 'w', pari('-w')) * pari(1) if False else conjz(z) for z in P]
def conjz(z):
    l = pari.lift(pari(z)*pari('Mod(1, w^2+1)'))
    return pari.Mod(pari.subst(l, 'w', pari('-w')), pari('w^2+1'))
def eq(E, P, Q):
    if len(P) == 1 or len(Q) == 1: return len(P) == len(Q) == 1 or (len(P)==1 and Q == [0]) or (len(Q)==1 and P==[0])
    return pari.lift(pari(P[0]) - Q[0]) == 0 and pari.lift(pari(P[1]) - Q[1]) == 0
def add(E, P, Q): return list(pari.elladd(E, P, Q))
def lin(E, al, G, T):
    x, y = al
    P = list(pari.ellmul(E, G, x)); Q = mulI(list(pari.ellmul(E, G, y)))
    return add(E, add(E, P, Q), T)
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    d, EW, ES, R = setup(r, s)
    a, b, N = d['a'], d['b'], d['N']
    print(d, 'ES a4 =', ES[3], 'core check', pari.core(abs(a*b)))
    pts = {}
    for k in range(4):
        x = I**k
        for sg in (1, -1):
            V = sg*2*N
            if k == 0 and sg == 1: pts[(k, sg)] = [0]; continue
            if k == 0 and sg == -1: continue
            pts[(k, sg)] = R(x, V)
    kap = add(ES, pts[(2, 1)], pts[(2, -1)])
    pts[(0, -1)] = kap
    for k, P in pts.items(): print(k, [str(pari.lift(z)) for z in P] if len(P) > 1 else P, 'on curve', pari.ellisoncurve(ES, P) if len(P)>1 else True)
    rk = pari.ellrank(ES); print('rank', rk[0], rk[1], 'gens', rk[3])
