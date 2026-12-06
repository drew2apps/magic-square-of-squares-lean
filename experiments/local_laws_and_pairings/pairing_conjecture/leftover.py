"""Written by an AI model, not read by a person.

What Theorems E and G leave among the tier-A passers: for every coprime non-degenerate ratio m <= M (default 5000)
that passes both tier-A tests and is covered by neither E nor G on either side, the number of residual four-form
and five-form tuples (reviews/checks/z16/z16_five.residual).  Also: of the passers that have a residual
four-form tuple, how many are covered by G.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/pairing_conjecture/leftover.py [M]"""
import sys, math, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import famlib as F
sys.path.insert(0, str(F.REPO / 'reviews' / 'checks' / 'z16'))
import z16_five as Z
M = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
PR = sorted(F.CL)
TAB = {p: [[bool(b) and (a * pow(b, -1, p)) % p in F.CL[p] for b in range(p)] for a in range(p)] for p in PR}
c = collections.Counter(); left4 = []; left5 = []
for m in range(2, M + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or any(TAB[p][m % p][n % p] for p in PR): continue
        if F.degenerate(m, n) or F.bad5(m, n): continue
        c['pass tier A'] += 1
        s = F.crit(m, n)
        if s != (None, None): c['covered by E or G'] += 1; continue
        c['not covered'] += 1
        T4 = Z.residual(m, n, five=False)
        if not T4: c['not covered, no residual four-form tuple'] += 1; continue
        c['not covered, with a residual four-form tuple'] += 1; c['their four-form tuples'] += len(T4); left4.append((m, n))
        T5 = Z.residual(m, n, five=True)
        if T5: c['not covered, with a residual five-form tuple'] += 1; c['their five-form tuples'] += len(T5); left5.append((m, n))
print('ratios m <= %d: %s' % (M, dict(c)))
print('not covered, with a residual four-form tuple: %s' % left4)
print('not covered, with a residual five-form tuple: %s' % left5)
ok = c['pass tier A'] == c['covered by E or G'] + c['not covered']
print('# matches' if ok else '# DIFFERS')
