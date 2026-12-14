# Written with Claude (an AI model). push4_allclass (c): reduce the non-torsion 2-cover (hyperellred) and search it
# with hyperellratpoints to growing height; map points back to E and report hhat. Tier D.
import cypari2, sys, time
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,38)')
n0 = int(sys.argv[1]); Hs = [int(h) for h in sys.argv[2].split(',')]
pari(f'E=ellinit([0,0,0,-({n0})^2,0]); C=ell2cover(E)')
for k in range(int(pari('#C'))):
    q = pari(f'C[{k+1}][1]')
    tors = int(pari(f'#select(P->ellorder(E,[subst(subst(C[{k+1}][2][1],x,P[1]),y,P[2]),subst(subst(C[{k+1}][2][2],x,P[1]),y,P[2])]), hyperellratpoints(C[{k+1}][1],100))'))
    if tors: continue
    try:
        R = pari(f'R=hyperellred(C[{k+1}][1],&M); R'); red = True
    except Exception as e:
        print('hyperellred failed', e); pari(f'R=C[{k+1}][1]'); red = False
    print('cover', k+1, 'reduced:', red, str(pari('R'))[:160], flush=True)
    for H in Hs:
        t = time.time(); pts = pari(f'hyperellratpoints(R,{H})'); dt = time.time() - t
        print('   H', H, 'points', len(pts), f'{dt:.1f}s', flush=True)
        if len(pts): print('   ', pts[:4]); break
