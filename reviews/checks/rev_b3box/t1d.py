# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import sys; sys.path.insert(0, '.')
from rb import *
setup()
print(gp('lift(m2)'))
print(gp('subst(lift(m2), t, 2)'))
A = gp('polcoef(lift(m2), 0, w)'); B = gp('polcoef(lift(m2), 1, w)')
print(gp(f'factor({A}^2+{B}^2)'), gp(f'{A}^2+{B}^2'))
