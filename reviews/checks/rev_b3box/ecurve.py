# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# re: exceptional set E uniformly in tau. On the real locus X = (1+i th)/(1-i th) (th in Q u oo), psi_A(p) = 2[p - W1];
# psi_A = +-conj(psi_A) + T with T in E[2](K) forces T in {O, T0} (T0 the Q-rational 2-torsion point), and
#   T = O : Im x(psi_A) = 0;      T = T0 : |x(psi_A) - e0|^2 = f'(e0)   (one real equation each, since t, th are real).
# So E-type real points are the rational points (t, th) of two explicit plane curves.  Factor them over Q[t, th].
import sys, time; sys.path.insert(0, '.')
from rb import *
t0 = time.time()
setup(); maps(); gp('th')
gp('Xr = (1 + ii*th)/(1 - ii*th); xp = cc/(Xr - X0); b2 = 4*A2; b4 = 2*A4; b6 = 4*A6; b8 = 4*A2*A6 - A4^2')
gp('xd = (xp^4 - b4*xp^2 - 2*b6*xp - b8)/(4*xp^3 + b2*xp^2 + 2*b4*xp + b6); F = mu^2*(xd + A2/3)')
gp('FA = polcoef(lift(F), 0, w); FB = polcoef(lift(F), 1, w)')
# T0: the 2-torsion point with x in Q(t)
k0 = [k for k in (2, 3, 4) if gp(f'polcoef(lift(TT[{k}][1]), 1, w) == 0')]
print('rational 2-torsion index', k0, 'e0 =', gp(f'factor(lift(TT[{k0[0]}][1]))'))
gp(f'e0 = polcoef(lift(TT[{k0[0]}][1]), 0, w); fp = 3*e0^2 + MA')
gp('CO = numerator(FB); CT = numerator((FA - e0)^2 + FB^2 - fp)')
print('built', round(time.time()-t0, 1), 's; deg_th, deg_t:', gp('[poldegree(CO, th), poldegree(CO, t)]'), gp('[poldegree(CT, th), poldegree(CT, t)]'), flush=True)
for nm in ('CO', 'CT'):
    f = gp(f'factor({nm})')
    print(nm, 'factors:')
    for j in range(len(f[0])):
        p = f[0][j]
        print('  mult', f[1][j], 'deg_th', gp.poldegree(p, 'th'), 'deg_t', gp.poldegree(p, 't'), ':', str(p)[:300])
    gp(f'fac_{nm} = factor({nm})')
gp.writebin('efac.bin', gp('[fac_CO, fac_CT]'))
print('done', round(time.time()-t0, 1), 's')
