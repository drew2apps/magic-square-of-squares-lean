# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Per-fibre box over Q(i) on fibres where the two M4a twists have proved ranks {1, 2} (rank over Q(i) = 3 < 4 = the
# Q(i)-multiplicity of the M4a class, so Demjanenko-Manin over Q(i) applies). Lattice: G_+, G_-' and one extra generator
# H of the rank-2 twist (saturated with the half-trace point). Same necessary conditions as b3box.py on the piece
# 1.2.3.4. Written with Claude (an AI model), agent RANKSTONES, 23 Dec 2026. Tier D (exact PARI arithmetic over Q(i)).
import sys
sys.argv = [sys.argv[0], '0', '2+1'] + sys.argv[1:]
src = open('b3box.py').read().split("if __name__ == '__main__':")[0]
exec(src)
def run3(R, S, KB):
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S; s1 = R*R - S*S; s2 = 2*R*S
    Lf = {'1': (gq((s1, 0)), gq((s2, 0))), '2': (gq((s1, 0)), gq((-s2, 0))), '1b': (gq((s2, 0)), gq((s1, 0))),
          '2b': (gq((-s2, 0)), gq((s1, 0))),
          '3': ((1+W)*(-W*b), (1+W)*a), '4': ((1-W)*(W*a), (1-W)*b), '3b': ((1+W)*(-W*a), (1+W)*b), '4b': ((1-W)*(W*b), (1-W)*a)}
    Lv = lambda k, X: Lf[k][0] + Lf[k][1]*X
    T = pari('x'); hT = pari(1)
    for k in '1234':
        al, be = Lf[k]; hT = hT * ((al + be)*T + be) / (al + be)
    c = [pari.polcoef(hT, 4 - i, 'x') for i in range(5)]; c1, c2, c3, c4 = c[1:]
    Zs = pari('y'); Fz = (c3 - c1*Zs)**2 - 4*(c2 - c1**2/4 - 2*Zs)*(c4 - Zs**2)
    a2 = pari.polcoef(Fz, 2, 'y')/4
    mu = 6*(pari(R) + pari(S)*W)**2 * a*b
    C = curves(R, S); Ep = C[('M4a', 1)]; Em = C[('M4a', -1)]
    EK = pari.ellinit([0, 0, 0, Ep[3], Ep[4]], K)
    Gp = [pari(24*(R**4 + S**4)*(a*b)**2) + 0*W, pari(108*(R*R - S*S)*(R*R + S*S)**4*(a*b)**2) + 0*W]
    Gmq = [pari(12*(a*b)**2*(R**4 + 6*R*R*S*S + S**4)), pari(216*R*S*(R*R + S*S)**4*(a*b)**2)]
    Gpq = [pari(24*(R**4 + S**4)*(a*b)**2), pari(108*(R*R - S*S)*(R*R + S*S)**4*(a*b)**2)]
    gens = []
    for Eq, G0, nm in ((Ep, Gpq, '+'), (Em, Gmq, '-')):
        rk = pari.ellrank(Eq, 1)
        if int(rk[0]) != int(rk[1]): return dict(err='rank not proved')
        # basis of Eq(Q)/tors containing G0 (rank 1: G0; rank 2: G0 and a complement found by trying the saturated points)
        L = [G0]
        if int(rk[0]) > 1:
            for Pc in rk[3]:
                M = pari.ellheightmatrix(Eq, [G0, Pc])
                if abs(float(pari.matdet(M))) > 1e-6: L = [G0, Pc]; break
        gens.append((nm, int(rk[0]), L))
    lat = []
    for nm, rkk, L in gens:
        for P in L[:rkk]:
            if nm == '+': lat.append([P[0] + 0*W, P[1] + 0*W])
            else: lat.append([-P[0] + 0*W, W*P[1]])
    assert all(pari.ellisoncurve(EK, P) for P in lat)
    rts = pari.nfroots(K, pari(f'x^3 + ({Ep[3]})*x + ({Ep[4]})'))
    tors = [pari('[0]')] + [[pari(f'Mod({pari.lift(t)}, w^2+1)'), pari('Mod(0, w^2+1)')] for t in rts]
    import itertools
    hits = []
    for co in itertools.product(range(-KB, KB+1), repeat=len(lat)):
        Pt = pari('[0]')
        for cc, G in zip(co, lat): Pt = pari.elladd(EK, Pt, pari.ellmul(EK, G, cc))
        for ti, Tt in enumerate(tors):
            Rp = pari.elladd(EK, Pt, Tt)
            if len(Rp) == 1: Xs = [pari(1)]
            else:
                u = Rp[0]/mu**2 - a2/3; Wv = Rp[1]/mu**3; Zv = -u/2
                Aq = c2 - c1**2/4 - 2*Zv; Bq = c3 - c1*Zv
                Xs = [pari(1)] if Aq == 0 else [1 + 2*Aq/(sg*Wv - Bq) for sg in (1, -1) if (sg*Wv - Bq) != 0]
            for X in Xs:
                X = X + 0*W
                if pari.norm(X) != 1: continue
                sq = issq(X) and all(issq(Lv(k, X)/Lv(k, pari(1))) for k in Lf)
                hits.append((co, ti, str(pari.lift(X)), sq))
    return dict(hits=hits, ranks=[g[1] for g in gens])
for arg in sys.argv[3:]:
    KB = int(arg.split(':')[1]); R, S = map(int, arg.split(':')[0].split('+'))
    o = run3(R, S, KB)
    if 'err' in o: print(R, S, o, flush=True); continue
    nd = [h for h in o['hits'] if h[2] not in ('1', '-1')]
    print(R, S, 'ranks', o['ranks'], '| N(X)=1 points:', len(o['hits']), '| X not in {1,-1}:', nd[:5], '| all-square:', sorted(set(h[2] for h in o['hits'] if h[3])), flush=True)
