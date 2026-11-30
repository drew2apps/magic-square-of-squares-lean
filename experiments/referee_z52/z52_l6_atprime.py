# Written by an AI model (z52), not read by a person.
"""z52: the independent local test (z52_l6_local.excluded) at a given prime for given pairs, both tuples.
usage: python3 -I -B z52_l6_atprime.py m,n,p [m,n,p ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z52_l6_local import excluded, depth_for
ok = True
for a in sys.argv[1:]:
    m, n, p = (int(x) for x in a.split(','))
    r = [excluded(t, m, n, p, depth_for(p)) for t in [(2, 1, 1, 7), (2, 1, 14, 2)]]
    ok &= all(r)
    print('m=%d n=%d p=%d: excluded for tau+ %s, tau- %s' % (m, n, p, r[0], r[1]))
print('all excluded' if ok else 'NOT ALL EXCLUDED')
sys.exit(0 if ok else 1)
