# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import sys, time; sys.path.insert(0, '.')
from rb import *
t0 = time.time()
print('Jac(C_A) = M over K(t) (mu^2 consistent):', setup())
mu = maps(); print('mu =', gp('factor(lift(mu))') if False else gp('lift(mu)'))
print('G+, G-\' on M:', gp('ellisoncurve(M, Gp)'), gp('ellisoncurve(M, Gm)'))
print('T on M:', [bool(gp(f'ellisoncurve(M, TT[{k}])')) for k in (2,3,4)])
print('2H == PM:', gp('ellmul(M, H, 2) == PM'))
for sg in (1, -1):
    for k in range(1, 5):
        if gp(f'ellsub(M, ellsub(M, PM, ellmul(M, Gp, {sg})), Gm) == TT[{k}]'): print('PM = %d G+ + G-\' + TT[%d]' % (sg, k))
        if gp(f'elladd(M, ellsub(M, PM, ellmul(M, Gp, {sg})), Gm) == TT[{k}]'): print('PM = %d G+ - G-\' + TT[%d]' % (sg, k))
print('conj(G-\') == -G-\':', gp('[subst(lift(Gm[1]),w,-w), subst(lift(Gm[2]),w,-w)]*one == ellneg(M, Gm)'))
print(round(time.time()-t0,1),'s')
