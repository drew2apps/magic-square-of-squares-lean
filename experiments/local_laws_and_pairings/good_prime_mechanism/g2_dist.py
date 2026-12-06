"""Written by an AI model, not read by a person.

GOOD_PRIME.md, item 2: the good primes in the irredundant kill sets of experiments/census_extended/stress_test_and_degenerate_types/g2 (g2_997_all.txt and
g2_15000_all.txt; tag g = good prime).  The kill sets were built by adding good primes in increasing order until the
four-class set is empty and then dropping every prime that is not needed, so the largest good prime of a kill set
is the cutoff the ratio needs (given all its bad primes) and the listed good primes are needed ones, not all the good
primes that remove something.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/g2_dist.py"""
import collections
from pathlib import Path
G2 = Path(__file__).resolve().parent.parent.parent / 'census_extended' / 'stress_test_and_degenerate_types' / 'g2'
ok = True
for name, n_all, n_need in (('g2_997_all.txt', 997, 101), ('g2_15000_all.txt', 8739, 836)):
    rows = [l.split() for l in open(G2 / name) if l.strip()]
    need = []; res3 = 0
    for w in rows:
        k = w.index('kill:'); g = [int(x[:-2]) for x in w[k + 1:] if x.endswith(':g')]
        left = 0 if w[3] == 'EMPTY' else int(w[3])
        assert (left > 0) == bool(g)
        if g: need.append((left, g)); res3 += any(p % 4 == 3 for p in g)
    sm = collections.Counter(min(g) for _, g in need); lg = collections.Counter(max(g) for _, g in need); ng = collections.Counter(len(g) for _, g in need)
    print('%s: %d ratios; %d need a good prime (tuples left by the bad primes: %d in all, largest %d); good primes = 3 (mod 4) in a kill set: %d' % (
        name, len(rows), len(need), sum(l for l, _ in need), max(l for l, _ in need), res3))
    print('  number of good primes in the kill set: %s' % dict(sorted(ng.items())))
    print('  smallest good prime of the kill set: %s' % ' '.join('%d:%d' % kv for kv in sorted(sm.items())))
    print('  largest good prime of the kill set:  %s' % ' '.join('%d:%d' % kv for kv in sorted(lg.items())))
    tot = len(need)
    for c in (17, 29, 41, 61, 101, 181):
        print('    kill sets whose largest good prime is <= %d: %d of %d' % (c, sum(v for p, v in lg.items() if p <= c), tot))
    ok &= len(rows) == n_all and len(need) == n_need and res3 == 0
print('# matches' if ok else '# DIFFERS')
