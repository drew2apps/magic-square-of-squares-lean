# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/proportion/check_rho2.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r30 (AI-written, unreviewed): the tier-A tests at 2 (cond8, cond32 from gen_census1000.py closed()) on both members of
a partner class {m = r + s, n = |r - s|; (R, S) = (max, min)(r, s)}, r odd, s even, enumerated mod 256.
Usage: python3 -I check_rho2.py <repo>"""
import sys, re
src = open(sys.argv[1] + '/scripts/census/g1_full/gen_census1000.py').read()
exec('\n'.join(l for l in src.splitlines() if l.startswith('def cond8') or l.startswith('def cond32')))
from collections import Counter; C = Counter()
for r in range(1, 256, 2):
    for s in range(2, 256, 2):
        m, n = r + s, abs(r - s); R, S = max(r, s), min(r, s)
        C[('s mod 4 = %d' % (s % 4), 'OP member closed', cond8(R, S) or cond32(R, S), 'odd member closed', cond8(m, n) or cond32(m, n))] += 1
for k, v in sorted(C.items()): print(*k, 'count', v)
