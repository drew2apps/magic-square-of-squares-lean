# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# B3 falsifier for a "Theorem 108-M4a": per-fibre box over Q(i). On a fibre where M4a^{+-ab} both have proved rank 1,
# with half-trace generators G+ (in M4a^{ab}(Q)) and G- (in M4a^{-ab}(Q), moved into E(K) by (x,y) -> (-x, iy)),
# enumerate R = m G+ + n G-' + T (|m|, |n| <= KB, T in E[2](K)), map R to the piece C: y^2 = prod_{1..4} L_k(X)/L_k(1)
# (base point oo- = (1,-1)), and test the necessary conditions of the degenerate class: N(X) = 1 (X = (conj(s)/s)^2),
# X a square, and each L_k(X)/L_k(1) (k = 1, 2, 3, 4, 1b, 2b, 3b, 4b) a square in Q(i). Degenerate points: X = 1.
# Written with Claude (an AI model), agent RANKSTONES, 23 Dec 2026. Tier D (exact PARI arithmetic over Q(i)).
import sys, json, pickle
import sympy as sp
sys.path.insert(0, 'inputs')
from cf46 import curves, pari
K = pari('nfinit(w^2+1)'); W = pari('Mod(w, w^2+1)')
r_, s_ = sp.symbols('r s')
st3 = pickle.load(open('s2_m4a_stage3.pkl', 'rb'))
PP = {k: (sp.Poly(n, r_, s_), sp.Poly(dn, r_, s_)) for k, (n, dn) in st3.items()}
def ev(P, R, S): return sum(int(c) * R**i * S**j for (i, j), c in P.terms())
def gq(z): return pari(z[0]) + pari(z[1]) * W        # Gaussian (re, im) -> polmod
def issq(z):
    z = pari.lift(z) if str(pari.type(z)) == 't_POLMOD' else z
    if z == 0: return True
    return len(pari.nfroots(K, pari('x')**2 - z)) > 0
def run(R, S, KB):
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S; s1 = R*R - S*S; s2 = 2*R*S
    Lf = {'1': (gq((s1, 0)), gq((s2, 0))), '2': (gq((s1, 0)), gq((-s2, 0))), '1b': (gq((s2, 0)), gq((s1, 0))),
          '2b': (gq((-s2, 0)), gq((s1, 0))),
          '3': ((1+W)*(-W*b), (1+W)*a), '4': ((1-W)*(W*a), (1-W)*b), '3b': ((1+W)*(-W*a), (1+W)*b), '4b': ((1-W)*(W*b), (1-W)*a)}
    Lv = lambda k, X: Lf[k][0] + Lf[k][1]*X
    # quartic h(T) = T^4 g(1 + 1/T): coefficients c1..c4 (monic)
    T = pari('x')
    hT = pari(1)
    for k in '1234':
        al, be = Lf[k]; hT = hT * ((al + be)*T + be) / (al + be)
    c = [pari.polcoef(hT, 4 - i, 'x') for i in range(5)]
    assert c[0] == 1
    c1, c2, c3, c4 = c[1:]
    # cubic W^2 = (c3 - c1 Z)^2 - 4 (c2 - c1^2/4 - 2 Z)(c4 - Z^2) = -8 Z^3 + f1 Z^2 + f2 Z + f3
    f1 = c1**2 - 4*(c2 - c1**2/4) * 0 + 0
    Zs = pari('y'); Fz = (c3 - c1*Zs)**2 - 4*(c2 - c1**2/4 - 2*Zs)*(c4 - Zs**2)
    f = [pari.polcoef(Fz, 3 - i, 'y') for i in range(4)]
    assert f[0] == -8
    a2 = f[1]/4
    mu = 6*(pari(R) + pari(S)*W)**2 * a*b
    C = curves(R, S); Ep = C[('M4a', 1)]; Em = C[('M4a', -1)]
    EK = pari.ellinit([0, 0, 0, Ep[3], Ep[4]], K)
    # half-trace generators
    def half(Eq, key):
        n_, d_ = PP[key]; x = pari(ev(n_, R, S)) / pari(ev(d_, R, S)); y = pari.ellordinate(Eq, x)[0]
        H = pari('0'); ok = pari.ellisdivisible(Eq, [x, y], 2)
        Q = pari.ellisdivisible(Eq, [x, y], 2, 1) if False else None
        return [x, y]
    Qp = half(Ep, 'plus'); Qm = half(Em, 'minus')
    Gp = pari('[0]'); Gm = pari('[0]')
    import cypari2
    hp = pari(f'my(E=ellinit({list(map(int, [Ep[0],Ep[1],Ep[2],Ep[3],Ep[4]]))}), Q); if(ellisdivisible(E, {pari.Vec(Qp)}, 2, &Q), Q, 0)')
    hm = pari(f'my(E=ellinit({list(map(int, [Em[0],Em[1],Em[2],Em[3],Em[4]]))}), Q); if(ellisdivisible(E, {pari.Vec(Qm)}, 2, &Q), Q, 0)')
    if hp == 0 or hm == 0: return dict(err='not divisible')
    Gp = [hp[0] + 0*W, hp[1] + 0*W]; Gm = [-hm[0] + 0*W, W*hm[1]]
    assert pari.ellisoncurve(EK, Gp) and pari.ellisoncurve(EK, Gm)
    # 2-torsion over K: roots of x^3 + A x + B
    rts = pari.nfroots(K, pari(f'x^3 + ({Ep[3]})*x + ({Ep[4]})'))
    tors = [pari('[0]')] + [[pari(f'Mod({pari.lift(t)}, w^2+1)') if True else t, pari('Mod(0, w^2+1)')] for t in rts]
    hits = []
    for m in range(-KB, KB+1):
        A_ = pari.ellmul(EK, Gp, m)
        for n in range(-KB, KB+1):
            B_ = pari.elladd(EK, A_, pari.ellmul(EK, Gm, n))
            for ti, Tt in enumerate(tors):
                Rp = pari.elladd(EK, B_, Tt)
                if len(Rp) == 1: Xs = [pari(1)]          # R = O  <->  oo- (X = 1)
                else:
                    u = Rp[0]/mu**2 - a2/3; Wv = Rp[1]/mu**3; Zv = -u/2
                    Aq = c2 - c1**2/4 - 2*Zv; Bq = c3 - c1*Zv
                    if Aq == 0: Xs = [pari(1)]              # oo+  (X = 1)
                    else: Xs = [1 + 2*Aq/(sg*Wv - Bq) if (sg*Wv - Bq) != 0 else None for sg in (1, -1)]
                for X in Xs:
                    if X is None: continue
                    X = X + 0*W
                    if pari.norm(X) != 1: continue
                    sq = issq(X) and all(issq(Lv(k, X)/Lv(k, pari(1))) for k in Lf)
                    hits.append((m, n, ti, str(pari.lift(X)), sq))
    return dict(hits=hits)
if __name__ == '__main__':
    KB = int(sys.argv[1]); fibres = [tuple(map(int, t.split('+'))) for t in sys.argv[2].split(',')]
    for R, S in fibres:
        o = run(R, S, KB)
        if 'err' in o: print(R, S, o, flush=True); continue
        nondeg = [h for h in o['hits'] if h[3] != '1']
        print(R, S, 'N(X)=1 candidates:', len(o['hits']), '| with X != 1:', len(nondeg), nondeg[:6],
              '| all-square:', [h for h in o['hits'] if h[4]][:8], flush=True)
