"""L9 (round 18): tallies over the atlas TSV of l9_atlas.py. Written by an AI model, not read by a person.
Experiment (tier D), not counted; nothing here changes the census.  Every line printed is a count on the ratios of
the data range only, not a claim beyond it.
For tuple '+' (the atlas shows tau+ and tau- failing at the same primes on every ratio; this script checks that again):
  failures by kind and q mod 4; failures at q < 60 by kind; for bad failures, which of m, n, m-n, m+n, m^2+n^2 q
  divides ('octic' when none); for each kind the symbol patterns (-1/q)(2/q) seen; the smallest failing prime.
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_failure_atlas/l9_tally.py ATLAS.tsv.gz"""
import sys, gzip
from collections import Counter
NAMES = ('m', 'n', 'm-n', 'm+n', 'm2+n2')
kmod, small, bdiv, pat, first, same, nrat = Counter(), Counter(), Counter(), Counter(), Counter(), 0, 0
prev = None
with gzip.open(sys.argv[1], 'rt') as fh:
    for line in fh:
        if line.startswith('#'): continue
        m, n, T, nf, *fl = line.rstrip('\n').split('\t')
        if T == '-':
            same += (prev == (m, n, fl)); continue
        prev = (m, n, fl); nrat += 1
        items = fl[0].split() if fl else []
        for j, it in enumerate(items):
            q, k, mq, nq, s = it.split(':'); q = int(q)
            kmod[(k, q % 4 if q > 2 else 2)] += 1
            if q < 60: small[(q, k)] += 1
            if j == 0: first[(k, q)] += 1
            if k == 'b':
                mm, nn = int(m), int(n)
                d = [nm for nm, v in zip(NAMES, (mm, nn, mm - nn, mm + nn, mm * mm + nn * nn)) if v % q == 0]
                bdiv['+'.join(d) or 'octic'] += 1
            pat[(k, s[:2])] += 1
print('L9 tallies. Written by an AI model, not read by a person. Experiment, not counted; counts on the data range only.')
print('ratios: %d; tau- failing at the same primes as tau+: %d' % (nrat, same))
print('failures by kind and q mod 4 (b bad, 7g seven good for the ratio, g good):', sorted(kmod.items()))
print('failures at q < 60 by (q, kind):', sorted(small.items()))
print('bad failures by what q divides:', sorted(bdiv.items(), key=lambda x: -x[1]))
print('failures by kind and ((-1/q),(2/q)):', sorted(pat.items()))
print('smallest failing prime (kind, q), 12 most common:', first.most_common(12))
