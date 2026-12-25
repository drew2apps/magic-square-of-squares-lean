# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# tors4: when is a 2-torsion point of M divisible by 2 over K (i.e. M(K) has a point of order 4)?  T_j in 2M(K) iff
# e_j - e_k and e_j - e_l are squares in K.  Square classes over Q(i)(t) of the differences of the roots.
import sys; sys.path.insert(0, '.')
from rb import *
import cypari2
setup(); maps()
q = cypari2.Pari(); q.allocatemem(500*10**6); q('tt = varhigher("tt"); KK = nfinit(y^2+1)')
labels = ['T1', 'T2', 'T3']
for j in range(2, 5):
    for k in range(2, 5):
        if j == k: continue
        v = str(gp(f'lift(TT[{j}][1] - TT[{k}][1])'))
        q(f'z = subst(subst({v}, w, Mod(y, y^2+1)), t, tt); zn = numerator(z); zd = denominator(z)')
        q('fn = nffactor(KK, zn); fd = nffactor(KK, zd); odd = 1; for(i=1, #fn~, if(fn[i,2]%2, odd *= fn[i,1])); for(i=1, #fd~, if(fd[i,2]%2, odd *= fd[i,1]))')
        q('c = pollead(zn)/pollead(zd)')
        real = gp(f'polcoef(lift(TT[{j}][1]), 1, w) == 0')
        print(f'e{j-1} - e{k-1}', '(e%d rational)' % (j-1) if real else '', 'odd part:', q('lift(odd)'), '| const:', q('lift(c)'), 'square in K:', q('#nfroots(KK, x^2 - c) > 0'))
