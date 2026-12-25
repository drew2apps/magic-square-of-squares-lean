# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# sat2: can G+ + T be divisible by 2 in M(K(t)) at a special t?  Needs x(G+ + T) - e_i in K^2 for all i.
import sys; sys.path.insert(0, '.')
from rb import *
import cypari2
setup(); maps()
q = cypari2.Pari(); q.allocatemem(500*10**6); q('tt = varhigher("tt"); KK = nfinit(y^2+1)')
for k in range(1, 5):
    Q = gp(f'elladd(M, Gp, TT[{k}])')
    out = []
    for i in range(2, 5):
        v = str(gp(f'lift({Q}[1] - TT[{i}][1])'))
        q(f'z = subst(subst({v}, w, Mod(y, y^2+1)), t, tt); zn = numerator(z); zd = denominator(z)')
        q('fn = nffactor(KK, zn); fd = nffactor(KK, zd); odd = 1; for(j=1, #fn~, if(fn[j,2]%2, odd *= fn[j,1])); for(j=1, #fd~, if(fd[j,2]%2, odd *= fd[j,1]))')
        q('c = pollead(zn)/pollead(zd)')
        out.append((str(q('lift(odd)'))[:90], str(q('lift(c)')), int(q('#nfroots(KK, x^2 - c) > 0'))))
    print('T =', k, ':'); [print('    x - e%d: odd part %s | const %s sq %d' % (i + 1, *o)) for i, o in enumerate(out)]
