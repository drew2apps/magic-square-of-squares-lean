# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# eknown: square classes of q_A(X), q_B(X) at the four generic E-type roots X = +-i, (tb/t)^2, -(t/tb)^2 over Q(i)(t).
import sys; sys.path.insert(0, '.')
from rb import *
import cypari2
setup(); maps()
gp('LB = [LA[1], LA[2], [(1+ii)*(-ii*a), (1+ii)*b]*one, [(1-ii)*(ii*b), (1-ii)*a]*one]; gB(X) = prod(k=1,4, LB[k][1] + LB[k][2]*X)')
gp('tau = t + ii; taub = t - ii')
Xs = {'i': 'ii', '-i': '-ii', '(tb/t)^2': '(taub/tau)^2', '-(t/tb)^2': '-(tau/taub)^2'}
vals = {}
for k, X in Xs.items():
    for P in ('A', 'B'):
        vals[(k, P)] = str(gp(f'lift(g{P}({X})/g{P}(1))'))
q = cypari2.Pari(); q.allocatemem(500*10**6)
q('tt = varhigher("tt"); KK = nfinit(y^2+1)')
for (k, P), v in vals.items():
    q(f'z = subst(subst({v}, w, Mod(y, y^2+1)), t, tt)')
    num = q('factor(numerator(z)*Mod(1,y^2+1))') if False else None
    q('zn = numerator(z); zd = denominator(z)')
    q('fn = nffactor(KK, zn); fd = nffactor(KK, zd)')
    # odd-multiplicity factors (square class up to a constant), and the leading constant
    q('odd = 1; for(j=1, #fn~, if(fn[j,2]%2, odd *= fn[j,1])); for(j=1, #fd~, if(fd[j,2]%2, odd *= fd[j,1]))')
    q('c = pollead(zn)/pollead(zd)')
    print(k, P, 'odd part:', q('lift(odd)'), '| lead const:', q('lift(c)'), '| isSq(c in K):', q('#nfroots(KK, x^2 - lift(c)*Mod(1,y^2+1)) > 0'))
