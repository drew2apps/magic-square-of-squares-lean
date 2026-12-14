# Written with Claude (an AI model). push4_allclass (c): calibration of the 2-cover search on classes WITH a known
# generator: smallest ratpoints height bound H at which a non-torsion point appears, versus hhat(P0). Tier D.
import json, sys, time
sys.path.insert(0, '.')
import box_known as bk
pari = bk.pari
rows = [json.loads(l) for l in open('box_known.jsonl')][1:]
rows = sorted([r for r in rows if 'hhat_P0' in r], key=lambda r: r['hhat_P0'])
pick = [rows[int(k*(len(rows)-1)/11)] for k in range(12)]
for r in pick:
    n0 = r['n0']; res = None
    for H in [10**2, 10**3, 10**4, 10**5]:
        try:
            v = pari(f'my(E=ellinit([0,0,0,-({n0})^2,0]), C=ell2cover(E), best=0); alarm(20, for(k=1,#C, my(m=C[k][2]); '
                     f'foreach(hyperellratpoints(C[k][1],{H}), P, my(Q=[subst(subst(m[1],x,P[1]),y,P[2]), subst(subst(m[2],x,P[1]),y,P[2])]); '
                     f'if(ellorder(E,Q)==0, best=ellheight(E,Q); break(2))))); best')
        except BaseException:
            v = 'timeout'
        if str(v) != '0': res = (H, str(v)[:10]); break
    print(r['tau'], r['d'], 'n0', n0, 'hhat(P0) %.2f' % r['hhat_P0'], ' first H with a non-torsion point, its hhat:', res, flush=True)
