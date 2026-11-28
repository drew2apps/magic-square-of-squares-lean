"""Written by an AI model, not read by a person.
Second sample beyond m = 15000: the non-degenerate ratios passing both tier-A tests that follow the first sample
(m ascending, n ascending), from (15176, 8636) up to m = 15700.  Writes ratios_sample2.txt.  Deterministic."""
import sys
from pathlib import Path
from math import gcd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import five as V
def cheap484(m, n): return any(n % p and (m*pow(n, -1, p)) % p in V.CL[p] for p in V.CL)
out = []; seen = 0
for m in range(15176, 15701):
    for n in range(1, m):
        if (m, n) <= (15176, 8635) or gcd(m, n) != 1: continue
        seen += 1
        if cheap484(m, n) or V.bad5(m, n) or V.degenerate(m, n): continue
        out.append((m, n))
open(HERE/'ratios_sample2.txt', 'w').write('# written by sample2.py\n' + ''.join('%d,%d\n' % r for r in out))
print('sample2: coprime ratios looked at %d; non-degenerate passing both tier-A tests: %d (from %s to %s)' % (seen, len(out), out[0], out[-1]))
print('# matches' if all(V.tierA_pass(*r) for r in out) else '# DIFFERS')
