# Written with Claude (an AI model). push4_allclass (c): generator search through 2-coverings: ell2cover(E) gives the
# everywhere locally soluble 2-covers y^2 = q(x) of E with their maps; hyperellratpoints (ratpoints, exhaustive to
# the given height) searches each. Test on one class. Tier D.
import cypari2, sys, time
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,38)')
n0 = int(sys.argv[1]); H = int(sys.argv[2])
pari(f'E=ellinit([0,0,0,-({n0})^2,0])')
t = time.time(); C = pari('C=ell2cover(E)'); print('covers', len(C), f'{time.time()-t:.1f}s', flush=True)
for k in range(len(C)):
    q = pari(f'C[{k+1}][1]'); print(' cover', k+1, 'quartic', str(q)[:150], flush=True)
    t = time.time()
    pts = pari(f'hyperellratpoints(C[{k+1}][1], {H})')
    print('   points', len(pts), f'{time.time()-t:.1f}s', flush=True)
    for P in list(pts)[:3]:
        R = pari(f'my(m=C[{k+1}][2], P={P}); ellmul(E, [subst(m[1],x,P[1]), subst(m[2],x,P[1])*P[2]],1)') if False else None
    if len(pts):
        # map to E: ell2cover returns [q, map] with map [X(x), Y(x)] such that (X(x), y*Y(x)) in E ? print it
        print('   map', str(pari(f'C[{k+1}][2]'))[:200])
        for P in list(pts)[:4]:
            Pt = pari(f'my(m=C[{k+1}][2], u={P}[1], v={P}[2]); [subst(subst(m[1],x,u),y,v), subst(subst(m[2],x,u),y,v)]')
            tor = int(pari(f'ellorder(E,{Pt})'))
            print('   pt', P, 'on E', pari(f'ellisoncurve(E,{Pt})'), 'order', tor, 'hhat', 0 if tor else float(pari(f'ellheight(E,{Pt})')), flush=True)
