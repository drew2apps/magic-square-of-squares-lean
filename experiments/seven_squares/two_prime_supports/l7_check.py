"""L7 (round 16): decide the candidates of l7_find.c in exact integers. Written by an AI model; not read by a person.
Experiment (tier D), not counted; nothing here changes the census.

For each distinct pair {t, r} of the "C" lines (and, with --plant, of the "P" lines) and every exponent pair (a, b),
a, b >= 1, a + b <= 4, the centre e = t^a r^b: its whole deviation set exactly (experiments/seven_squares/few_centre_primes_search/l4_exact.py,
dev_set, which checks every value is a deviation) and every exact relation u + v = w in it (relations; nondegenerate
and degenerate apart). The orders (t^a r^b and r^a t^b) are both covered because (a, b) runs over all pairs.
Then the SUMMARY lines added up. Exits 1 if any exact relation was found (a hit: stop and report).
--selftest (positive control of the relation test): for the centres 5^2 * 13, 5 * 13^2, 17^2 * 29, the value x0 + x1 of
two deviations of distinct classes is added to the set under an index of its own; the same relation search must find it.
usage (repository root): python3 -I experiments/seven_squares/two_prime_supports/l7_check.py [--plant] FILE... | --selftest"""
import sys, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'few_centre_primes_search'))
import l4_exact

EXPS = [(a, b) for a in range(1, 4) for b in range(1, 4) if a + b <= 4]


def relations(fac, D):
    """l4_exact.relations, except that an index outside the box (the planted one) is a class of its own."""
    box = lambda i: all(0 <= k <= 2 * a for k, (_, a) in zip(i, fac))
    cls = {i: (min(i, l4_exact.mirror(fac, i)) if box(i) else i) for i in D}; byval = {x: i for i, x in D.items()}
    nd, dg = [], []
    for i, x in D.items():
        for j, y in D.items():
            k = byval.get(x + y)
            if k is None: continue
            (nd if len({cls[i], cls[j], cls[k]}) == 3 else dg).append((x, y, x + y))
    return nd, dg


def selftest():
    hits = tries = 0
    for fac in ([(5, 2), (13, 1)], [(5, 1), (13, 2)], [(17, 2), (29, 1)]):
        e, D = l4_exact.dev_set(fac); it = sorted(D)
        c0 = min(it[0], l4_exact.mirror(fac, it[0]))
        j = next(k for k in it if min(k, l4_exact.mirror(fac, k)) != c0)
        assert relations(fac, D) == l4_exact.relations(fac, D)
        D2 = dict(D); D2[(99, 99)] = D[it[0]] + D[j]; tries += 1
        nd, dg = relations(fac, D2)
        hits += (D[it[0]], D[j], D[it[0]] + D[j]) in nd
    print('selftest: planted relations found at %d of %d centres' % (hits, tries))
    return 0 if hits == tries else 1


def main(argv):
    if argv == ['--selftest']: return selftest()
    plant = '--plant' in argv; files = [f for f in argv if f != '--plant']
    tags = ('C', 'P') if plant else ('C',)
    pairs = set(); lines = 0; summ = {}
    for f in files:
        for line in open(f):
            w = line.split()
            if not w: continue
            if w[0] == 'SUMMARY':
                for k, v in re.findall(r'(\w+)=(\d+)', line):
                    if k in ('primes_r', 'factors', 'candidates', 'planted'): summ[k] = summ.get(k, 0) + int(v)
                continue
            if w[0] in tags:
                lines += 1; t, r = int(w[1]), int(w[2]); pairs.add((min(t, r), max(t, r)))
    found = []; centres = 0
    for p, q in sorted(pairs):
        for a, b in EXPS:
            fac = [(p, a), (q, b)]
            e, D = l4_exact.dev_set(fac); centres += 1
            nd, dg = l4_exact.relations(fac, D)
            for x in nd: found.append(('nondegenerate', fac, x))
            for x in dg: found.append(('degenerate', fac, x))
    print('L7 exact check of %s. Written by an AI model; not read by a person. Experiment, not counted.'
          % ' '.join(Path(f).name for f in files))
    print('summary lines added up: ' + ' '.join('%s=%d' % kv for kv in sorted(summ.items())))
    print('candidate lines: %d; distinct prime pairs: %d; centres decided exactly (exponents a + b <= 4): %d'
          % (lines, len(pairs), centres))
    if found:
        for x in found: print('EXACT RELATION', x)
    else:
        print('exact relations u + v = w found at these centres: none (nondegenerate 0, degenerate 0)')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
