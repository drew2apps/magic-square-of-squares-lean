# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import sys; sys.path.insert(0, '.')
from rb import *
setup()
A = gp('polcoef(lift(m2), 0, w)'); B = gp('polcoef(lift(m2), 1, w)')
print('A =', gp(f'factor({A})')); print('B =', gp(f'factor({B})'))
print('N =', gp(f'factor({A}^2+{B}^2)'))
