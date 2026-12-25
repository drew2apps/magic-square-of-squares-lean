# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (PARI exact arithmetic over K = Q(i)).
# Own construction of the degenerate point, by the 2-covering (covariant) map, not by the authors' base-point method:
# on C: y^2 = g(X) = prod_{k=1..4} L_k(X)/L_k(1) the map pi(X, y) = (3H(X)/(4y^2), 27 g6(X)/(8y^3)) to
# Jac(C): y^2 = x^3 - 27 I x - 27 J satisfies pi(Q) = [2Q - D_X], so pi(1, 1) - pi(1, -1) = 2 [Q1 - Q2] = 2P and
# pi(1, -1) = -pi(1, 1); hence P = pi(1, 1) mod E[2](K). Transport to M4a^{ab} by (x, y) -> (l^2 x, l^3 y), l = 2/(r+is)^2.
# Checks: (i) points on curves; (ii) P + P^c - 2G+ in E[2]; (iii) phi^{-1}(P - P^c) - 2G- in E[2] on M4a^{-ab}, phi(x,y) = (-x, iy);
# (iv) P - (G-' - G+) in E[2]  (G-' = phi(G-)); also with -G+ (sign conventions).
import sys, random, math, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(10**9)
XX = pari('X'); K = pari('nfinit(t^2+1)'); i_ = pari('Mod(t, t^2+1)')
def conj(z): return pari.Mod(pari.subst(pari.lift(z), 't', pari('-t')), pari('t^2+1'))
def cpt(P): return P if len(P) == 1 else [conj(P[0]), conj(P[1])]
def run(R, S):
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S; N = R*R + S*S; ab = a*b
    T2 = (R + i_*S)**2; Tb2 = (R - i_*S)**2
    s1, s2 = R*R - S*S, 2*R*S
    X = XX
    # corner forms as linear forms in X (same derivation as rp_link.py)
    L1 = s1 + s2*X; L2 = s1 - s2*X
    half = pari('1/2')
    # Z3 = t1 T2 + t2 Tb2 with t1 = (U^2+V^2)/2, t2 = (U^2-V^2)/(2i); divide by U^2, V^2 = X U^2
    L3 = half*(1 + X)*T2 + (1 - X)/(2*i_)*Tb2
    L4 = half*(1 + X)*T2 - (1 - X)/(2*i_)*Tb2
    g = L1*L2*L3*L4 / pari.subst(L1*L2*L3*L4, 'X', 1)
    c = [pari.polcoef(g, 4 - j, 'X') for j in range(5)]
    A_, B_, C_, D_, E_ = c
    I = 12*A_*E_ - 3*B_*D_ + C_**2
    J = 72*A_*C_*E_ + 9*B_*C_*D_ - 27*A_*D_**2 - 27*E_*B_**2 - 2*C_**3
    # H(1), g6(1) via derivatives at (X, Z) = (1, 1)
    Hc = [(3*B_**2 - 8*A_*C_), 4*(B_*C_ - 6*A_*D_), 2*(2*C_**2 - 24*A_*E_ - 3*B_*D_), 4*(C_*D_ - 6*B_*E_), (3*D_**2 - 8*C_*E_)]
    gc = [A_, B_, C_, D_, E_]
    def dX(cs): return sum(cs[j]*(4 - j) for j in range(5))
    def dZ(cs): return sum(cs[j]*j for j in range(5))
    H1 = sum(Hc); g1 = sum(gc)
    assert g1 == 1
    g6 = (dX(gc)*dZ(Hc) - dZ(gc)*dX(Hc))/12
    Ej = pari.ellinit([0, 0, 0, -27*I, -27*J], K)
    Pj = [3*H1/4, 27*g6/8]
    assert pari.ellisoncurve(Ej, Pj)
    C = coeffs(R, S)
    AM, BM = C[('M4a', 1)][3], C[('M4a', 1)][4]
    lam2 = BM*(-27*I)/(AM*(-27*J))
    rts = pari.nfroots(K, pari('x^2') - pari.lift(lam2))
    assert len(rts) == 2, 'lambda^2 not a square in K'
    lam = pari.Mod(pari.lift(pari.nfbasistoalg(K, rts[0])) if False else rts[0], pari('t^2+1'))
    Ep = pari.ellinit(C[('M4a', 1)], K); Em = pari.ellinit(C[('M4a', -1)], K)
    P = [lam**2*Pj[0], lam**3*Pj[1]]
    on = bool(pari.ellisoncurve(Ep, P))
    Gp = [24*(R**4 + S**4)*ab**2, 108*(R*R - S*S)*N**4*ab**2]
    Gm = [12*(R**4 + 6*R*R*S*S + S**4)*ab**2, 216*R*S*N**4*ab**2]
    assert pari.ellisoncurve(Ep, Gp) and pari.ellisoncurve(Em, Gm)
    def tors2(E, Q): return pari.ellmul(E, Q, 2) == [0]
    Pc = cpt(P)
    Splus = pari.elladd(Ep, P, Pc)
    Sminus = pari.ellsub(Ep, P, Pc)
    Sm_on_minus = [-Sminus[0], -i_*Sminus[1]] if len(Sminus) > 1 else [0]   # phi^{-1}(x, y) = (-x, -i y)
    if not on: print('P not on M4a^ab', R, S, pari.ellisoncurve(Ej, Pj)); return {'P on M4a^ab': False}
    assert len(Sm_on_minus) == 1 or pari.ellisoncurve(Em, Sm_on_minus)
    out = {}
    out['P on M4a^ab'] = on
    out['S+ rational'] = all(pari.lift(z).poldegree('t') <= 0 for z in Splus) if len(Splus) > 1 else True
    for sg in (1, -1):
        out[f'P+Pc - 2({sg})G+ in E[2]'] = tors2(Ep, pari.ellsub(Ep, Splus, pari.ellmul(Ep, Gp, 2*sg)))
        out[f'P+Pc == 2({sg})G+ exactly'] = (pari.ellsub(Ep, Splus, pari.ellmul(Ep, Gp, 2*sg)) == [0])
        out[f'phi^-1(P-Pc) - 2({sg})G- in E[2]'] = tors2(Em, pari.ellsub(Em, Sm_on_minus, pari.ellmul(Em, Gm, 2*sg)))
    Gmp = [-Gm[0], i_*Gm[1]]       # phi(G-) on M4a^{ab}
    assert pari.ellisoncurve(Ep, Gmp)
    for s_a in (1, -1):
        for s_b in (1, -1):
            Q = pari.elladd(Ep, pari.ellmul(Ep, Gmp, s_a), pari.ellmul(Ep, Gp, s_b))
            out[f'P - ({s_a}G-\' + {s_b}G+) in E[2]'] = tors2(Ep, pari.ellsub(Ep, P, Q))
            out[f'P == {s_a}G-\' + {s_b}G+ exactly'] = (pari.ellsub(Ep, P, Q) == [0])
    # E[2](K): full?
    out['P in 2E(K)'] = bool(pari.ellisdivisible(Ep, P, 2))
    out['#E[2](K)'] = len(pari.nfroots(K, pari('x^3') + C[('M4a', 1)][3]*pari('x') + C[('M4a', 1)][4]))
    return out
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); agg = {}
    taus = [(2, 1), (3, 2), (4, 1), (5, 2), (8, 1), (13, 12), (28, 11), (1, 2), (-3, 2), (2, -7), (16, 3), (27, 4)]
    while len(taus) < n:
        R, S = rng.randrange(-200, 201), rng.randrange(-200, 201)
        if R*S*(R*R - S*S) == 0 or math.gcd(R, S) != 1 or (R - S) % 2 == 0: continue
        taus.append((R, S))
    for R, S in taus:
        o = run(R, S)
        for kk, v in o.items(): agg.setdefault(kk, {}); agg[kk][v] = agg[kk].get(v, 0) + 1
    for kk, v in agg.items(): print(kk, v)
def signs(R, S):
    o = run(R, S)
    sp_ = 1 if o['P+Pc - 2(1)G+ in E[2]'] else (-1 if o['P+Pc - 2(-1)G+ in E[2]'] else 0)
    sm_ = 1 if o['phi^-1(P-Pc) - 2(1)G- in E[2]'] else (-1 if o['phi^-1(P-Pc) - 2(-1)G- in E[2]'] else 0)
    rel = [k for k, v in o.items() if k.startswith('P - (') and v]
    return sp_, sm_, rel
def exact(R, S):
    # exact (not mod E[2]) comparison of P = pi(Q1) with +-(G-' - G+), and of P + P^c with -+2G+
    import rp_halfnum as h
    o = {}
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S; N = R*R + S*S; ab = a*b
    return o
def halving(R, S):
    """b3box's P_M = 2H: is P (= pi(1,1), exact) divisible by 2 in M4a^{ab}(K)? (one-line proof: P = [Q1 - Q2] =
    [D_X - 2 Q2] = 2 [W - Q2] for a K-rational Weierstrass point W, since Q1 + Q2 ~ D_X.)"""
    C = coeffs(R, S); Ep = pari.ellinit(C[('M4a', 1)], K)
    o = run.__globals__  # reuse run() to rebuild P
    return None
