"""Written by an AI model, not read by a person.

Draws the ratio lists (deterministic, no randomness).  Run from the repository root:
    python3 -I experiments/local_laws_and_pairings/five_form_pairing/sample.py > .../sample.txt
ratios71.txt      the ratios of reviews/checks/z16/ratios937.txt that pass both tier-A tests (five.tierA_pass:
                  outside the 484 residue classes of scripts/census/g1_full/modp_classes.txt, and no prime = 5 mod 8 to an
                  odd power in m^2 + n^2).
ratios_sample.txt the FIRST 800 coprime, non-degenerate ratios m > n > 0 in the order (m ascending from 15001,
                  n ascending) that pass both tier-A tests.  No other condition (no parity condition, no four-form test).
ratios_deg.txt    controls: every coprime degenerate ratio with m <= 200, and the first 20 with m >= 15001
                  (same order)."""
import sys
from math import gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import five as V
HDR = '# Written by an AI model, not read by a person. Made by sample.py.\n'
rs = [tuple(int(x) for x in l.split()[0].split(',')) for l in open(V.REPO/'reviews'/'checks'/'z16'/'ratios937.txt') if l.strip() and not l.startswith('#')]
keep = [r for r in rs if V.tierA_pass(*r)]
open(HERE/'ratios71.txt', 'w').write(HDR + ''.join('%d,%d\n' % r for r in keep))
print('ratios937.txt: %d ratios; pass both tier-A tests: %d' % (len(rs), len(keep)))
def cheap484(m, n): return any(n % p and (m*pow(n, -1, p)) % p in V.CL[p] for p in V.CL)
K = 800; out = []; deg = []; m = 15001; seen = 0; p484 = 0
while len(out) < K:
    for n in range(1, m):
        if gcd(m, n) != 1: continue
        seen += 1
        if cheap484(m, n): continue
        p484 += 1
        if V.bad5(m, n): continue
        if V.degenerate(m, n): deg.append((m, n)); continue
        out.append((m, n))
        if len(out) == K: break
    m += 1
open(HERE/'ratios_sample.txt', 'w').write(HDR + ''.join('%d,%d\n' % r for r in out))
print('sample: coprime ratios looked at %d (m from 15001 to %d,%d); outside the 484 classes %d; first %d non-degenerate ones passing both tests kept; degenerate ones met: %d'
      % (seen, out[-1][0], out[-1][1], p484, K, len(deg)))
small = [(m, n) for m in range(2, 201) for n in range(1, m) if gcd(m, n) == 1 and V.degenerate(m, n)]
big = list(deg); m = out[-1][0] + 1
while len(big) < 20:
    big += [(m, n) for n in range(1, m) if gcd(m, n) == 1 and V.degenerate(m, n)]; m += 1
big = big[:20]
assert all(V.tierA_pass(*r) for r in small + big)
open(HERE/'ratios_deg.txt', 'w').write(HDR + ''.join('%d,%d\n' % r for r in small + big))
print('degenerate controls: %d with m <= 200, %d with m >= 15001; all pass both tier-A tests: True' % (len(small), len(big)))
print('# matches' if len(keep) == 71 else '# DIFFERS')
