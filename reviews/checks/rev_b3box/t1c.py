# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import sys; sys.path.insert(0, '.')
from rb import *
setup('2', '1')
print(gp('lift(m2)'))
print(gp('KK = nfinit(y^2+1); nfroots(KK, x^2 - subst(lift(m2), w, y))'))
print('jE', gp('lift(ellinit([0,0,0,pp,qq]).j)') , 'jM', gp('ellinit([MA,MB]).j'))
