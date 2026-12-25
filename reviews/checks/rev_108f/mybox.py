# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_108f. INT094 added this line and made the machine paths relative; nothing else changed.
# rev_108f: own re-check of B1's exact box over Q(t) (Theorem 108-f), for chosen (alpha, T). Own Jacobian map
# (w^2 = alpha x^4 + beta, base point at infinity, U = 2 s m, Y = 4 alpha x m, m = s x^2 + w, s = a sqrt2), own group law.
# Written with Claude (an AI model), reviewer rev_108f, 23 Dec 2026. Tier D.
import cypari2, sys, json, time, random
pari = cypari2.Pari(); pari.allocatemem(3*10**9)
Z = pari('z'); t = pari('t')        # z created first: higher priority than t
MOD8 = pari('z^4+1')
def g8(e): return pari.Mod(e, MOD8)
I8 = g8(Z**2); SQ2 = g8(Z - Z**3)
assert pari.lift(SQ2**2 - 2) == 0 and pari.lift(I8**2 + 1) == 0
s1 = t**2 - 1; s2 = 2*t; a = s1 + s2; b = s1 - s2; N = t**2 + 1
al = 2*a*a; be = 2*b*b; k = 4*al*be; sA = a*SQ2
def simp(e): return g8(pari.simplify(pari.lift(g8(e))))
def iszero(e): return pari.lift(g8(e)) == 0
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (u1, y1), (u2, y2) = P, Q
    if iszero(u1 - u2):
        if iszero(y1 + y2): return None
        lam = simp((3*u1**2 - k)/(2*y1))
    else: lam = simp((y2 - y1)/(u2 - u1))
    u3 = simp(lam**2 - u1 - u2); return [u3, simp(lam*(u1 - u3) - y1)]
def neg(P): return None if P is None else [P[0], simp(-P[1])]
def mul(P, n):
    if n < 0: return mul(neg(P), -n)
    R = None; B = P
    while n:
        if n & 1: R = add(R, B)
        B = add(B, B); n >>= 1
    return R
def mI(P): return None if P is None else [simp(-P[0]), simp(I8*P[1])]
def phi(x, w):
    m = simp(sA*x**2 + w); return [simp(2*sA*m), simp(4*al*x*m)]
def oddpart(e):   # part with odd powers of z (sqrt2-odd): must vanish for elements of Q(i)(t)
    l = pari.lift(g8(e)); return pari.substpol(l, 'z', -Z) != l and pari.simplify(l - pari.subst(l, 'z', -Z)) != 0
PO = phi(pari(1), 2*N)
def R(x, w):
    P = add(phi(x, w), neg(PO))
    if P is not None: assert not oddpart(P[0]) and not oddpart(P[1]), 'R not over Q(i)(t)'
    return P
def onE(P): return P is None or iszero(P[1]**2 - P[0]**3 + k*P[0])
def xD(Rp):
    P = add(Rp, PO)
    if P is None: return None            # x = infinity
    if iszero(P[0]): return None
    x = simp(sA*P[1]/(2*al*P[0])); assert not oddpart(x), 'x_D not in Q(i)(t)'
    return x
def conj(e): return g8(pari.subst(pari.lift(g8(e)), 'z', -Z**3))   # z -> z^-1 = -z^3 (complex conjugation)
def ratroots_gt1(pol):
    pol = pari.simplify(pol)
    if pari.poldegree(pol, 't') <= 0: return []
    rts = pari.nfroots(pari('x').__class__ and None, pari.substpol(pol, 't', pari('x'))) if False else pari.nfroots(None, pari.subst(pol, 't', pari('x')))
    return [str(r) for r in rts]
def real_test(Rp):
    x = xD(Rp)
    if x is None: return dict(x='oo', real=False, roots=[])
    nx = simp(x*conj(x) - 1); l = pari.lift(nx)
    assert pari.poldegree(l, 'z') <= 0, 'N(x) - 1 not rational'
    l = pari.simplify(pari.polcoef(l, 0, 'z')) if pari.poldegree(l, 'z') == 0 else l
    if l == 0: return dict(x=str(pari.lift(x)) if len(str(pari.lift(x))) < 60 else 'big', real=True, roots=[])
    num = pari.numerator(l); den = pari.denominator(l)
    ln = pari.lift(x)
    return dict(real=False, deg=int(pari.poldegree(num, 't')), roots=ratroots_gt1(num), denroots=ratroots_gt1(den),
                xden_roots=ratroots_gt1(pari.denominator(pari.simplify(pari.polcoef(ln, 0, 'z') if pari.poldegree(ln,'z')<=0 else ln))) if False else None)
if __name__ == '__main__':
    t0 = time.time()
    G = R(I8, 2*N); assert onE(G)
    GQ = [4*N**2, 16*N*s1*s2]
    assert onE([g8(GQ[0]), g8(GQ[1])])
    oneI = add(G, mI(G))
    print('(1+i)G_f == G_Q ?', iszero(oneI[0] - GQ[0]) and iszero(oneI[1] - GQ[1]),
          '| == -G_Q ?', iszero(oneI[0] - GQ[0]) and iszero(oneI[1] + GQ[1]))
    cG = [conj(G[0]), conj(G[1])]; iG = mI(G)
    print('conj(G_f) == iG_f ?', iszero(cG[0] - iG[0]) and iszero(cG[1] - iG[1]))
    T1 = R(pari(-1), -2*N)
    Ts = {'O': None, '(0,0)': [g8(0), g8(0)], '(4ab,0)': [g8(4*a*b), g8(0)], '(-4ab,0)': [g8(-4*a*b), g8(0)]}
    for nm, T in Ts.items():
        if T is not None and T1 is not None and iszero(T[0] - T1[0]) and iszero(T[1] - T1[1]): print('T1 = R(-1,-2N) =', nm)
    # Lemma F1 table
    for nm, P in (('O', None), ('G', G), ('iG', iG), ('(1+i)G', oneI)):
        for tn in ('O', 'T1'):
            Q = P if tn == 'O' else add(P, T1)
            x = xD(Q); print('x_D(%s + %s) =' % (nm, tn), None if x is None else pari.lift(x))
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 108)
    cases = [(random.randint(-8, 8), random.randint(-8, 8), random.choice(list(Ts))) for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 6)]
    cases += [tuple(json.loads(c)) for c in sys.argv[3:]]
    for (p_, q_, tn) in cases:
        t1 = time.time()
        P = add(add(mul(G, p_), mul(iG, q_)), Ts[tn])
        res = real_test(P)
        print(json.dumps(dict(alpha=[p_, q_], T=tn, **res, sec=round(time.time() - t1, 1))), flush=True)
    print('total', round(time.time() - t0, 1), 's')
