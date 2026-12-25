# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# bscan: sampled sup of |B_AB| and |B_AC| (at K-points of the connectors) relative to h+-_K, on several fibres.
# Lower bounds for the constants C+- of the reduction. Written with Claude (an AI model), agent B3BOX. Tier D.
import sys, time, itertools, json; sys.path.insert(0, '.')
from conn import *
def scan(R, S, conn, ncomb, budget):
    X0, Y0, common = CONN[conn]
    setup(R, S)
    for n in 'ABCD': piece(n); iso_to_M(n)
    gens(); hp = float(gp('ellheight(MK, lift(Gp))')); hm = float(gp('ellheight(MK, lift(Gm))'))
    piece(conn)
    if not qmodel(conn): return dict(r=R, s=S, conn=conn, err='qmodel')
    G = []
    for tag, E in (('q', f'Eq_{conn}'), ('qm', f'Eqm_{conn}')):
        rk = gp(f'iferr(alarm(40, my(RK = ellrank(ellminimalmodel({E}, &chg), 1)); [RK[1], RK[2], ellchangepointinv(RK[4], chg)]), e, 0)')
        if str(gp.type(rk)) != 't_VEC': continue
        for j in range(len(rk[2])):
            if tag == 'q': gp(f'P0 = {rk[2][j]}*Mod(1, w^2+1)')
            else: gp(f'P0 = [-({rk[2][j]})[1], -ii*({rk[2][j]})[2]]*Mod(1, w^2+1)')
            G.append(gp(f'fromq_{conn}(P0)'))
    if not G: return dict(r=R, s=S, conn=conn, hp=hp, hm=hm, npts=0)
    combos = [c for c in itertools.product(range(-2, 3), repeat=len(G)) if any(c)]
    combos.sort(key=lambda c: (sum(x*x for x in c), c)); combos = combos[:ncomb]
    vals = []; t0 = time.time()
    for c in combos:
        if time.time() - t0 > budget: break
        gp('Qk = [0]')
        for ci, g in zip(c, G): gp('Qk = elladd(E_%s, Qk, ellmul(E_%s, %s, %d))' % (conn, conn, g, ci))
        if gp('#Qk == 1'): continue
        XX = gp(f'Xof_{conn}(Qk)'); yc = gp(f'yof_{conn}(Qk)')
        if str(gp.type(XX)) == 't_INFINITY': continue
        gp('alarm(30)')
        try: pr, hA, hB = cross(X0, Y0, common, XX, yc); vals.append((pr, hA))
        except Exception: pass
        gp('alarm(0)')
    if not vals: return dict(r=R, s=S, conn=conn, hp=hp, hm=hm, npts=0)
    mx = max(abs(v[0]) for v in vals)
    return dict(r=R, s=S, conn=conn, hp=round(hp, 3), hm=round(hm, 3), npts=len(vals), ngen=len(G),
                maxB=round(mx, 3), maxB_over_h=round(mx / min(hp, hm), 3), max_hpsi=round(max(v[1] for v in vals), 1))
if __name__ == '__main__':
    for f in sys.argv[1].split(','):
        R, S = map(int, f.split('+'))
        for conn in ('AB', 'AC'):
            try: o = scan(R, S, conn, 30, 40)
            except Exception as e: o = dict(r=R, s=S, conn=conn, err=str(e)[:100])
            print(json.dumps(o), flush=True)
