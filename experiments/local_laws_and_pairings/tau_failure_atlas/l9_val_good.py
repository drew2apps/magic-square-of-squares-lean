"""L9 (round 18): compares the output of `l9_good check B K` with good_model (local_laws_and_pairings/good_prime_mechanism):
allowed_masks for p = 1 (mod 4) and all_or_nothing for p = 3 (mod 4). Written by an AI model, not read by a person.
Experiment (tier D), not counted.  Exits 1 on a difference or if nothing was compared.
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_failure_atlas/l9_val_good.py CHECK_OUTPUT"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'good_prime_mechanism'))
import good_model as G
bad = nM = nA = 0
for line in open(sys.argv[1]):
    f = line.split()
    if not f: continue
    if f[0] == 'M':
        m, n, p, mask = map(int, f[1:]); r = m * pow(n, -1, p) % p
        g = int(G.allowed_masks(p, [r])[0]); nM += 1
        if g != mask: bad += 1; print('DIFF', line.strip(), g)
    elif f[0] == 'A':
        m, n, p, a = map(int, f[1:]); r = m * pow(n, -1, p) % p
        g = int(bool(G.all_or_nothing(p, [r])[0])); nA += 1
        if g != a: bad += 1; print('DIFF', line.strip(), g)
print('compared masks', nM, 'all-or-nothing', nA, 'differences', bad)
sys.exit(1 if bad or not (nM and nA) else 0)
