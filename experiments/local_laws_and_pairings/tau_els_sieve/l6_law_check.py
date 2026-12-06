"""L6 (round 17): the sampled 2/5 class rule tested directly on sieve survivors. Written by an AI model; not read by a
person. Experiment (tier D), not counted; nothing here changes the census.
For every coprime pair (m, n) of the "S m n" lines of the files (no support or good-prime step), and each of the
tuples tau+ = (2,1,1,7) and tau- = (2,1,14,2): the repository's exact local test (g1/exact_local.allowed_at, at 2 of
depth 12) at 2 and at 5, compared with the rule of NOTES_L6.md (passes at 2 iff 4 | m; at 5 iff 25 | m^2 + n^2).
Prints the pairs where they differ and the counts. A test of the repository's local code against LL-2/LL-5 on these pairs.
usage (repository root): python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_law_check.py FILE..."""
import sys
from math import gcd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import l6_exact as E

TAUS = [(2, 1, 1, 7), (2, 1, 14, 2)]


def main():
    pairs = sorted({tuple(int(x) for x in l.split()[1:3]) for f in sys.argv[1:] for l in open(f) if l.startswith('S ')})
    pairs = [(m, n) for m, n in pairs if gcd(m, n) == 1]
    print('L6 2/5 rule check: %d coprime pairs from %s. Written by an AI model; not read by a person. Experiment, not '
          'counted.' % (len(pairs), ' '.join(Path(f).name for f in sys.argv[1:])))
    cnt = {(p, ok): 0 for p in (2, 5) for ok in (True, False)}; bad = 0
    for m, n in pairs:
        forms = E.Z.TD.magic(m, n)[0]
        for p, rule in ((2, m % 4 == 0), (5, (m * m + n * n) % 25 == 0)):
            L, al = E.X.allowed_at(forms, p)
            for tau in TAUS:
                ok = tuple(L.dlabel(d) for d in tau) in al
                cnt[(p, ok)] += 1
                if ok != rule:
                    bad += 1; print('DIFFER p=%d m=%d n=%d tau=%s test=%s rule=%s' % (p, m, n, tau, ok, rule))
    for p in (2, 5):
        print('at %d: (pair, tuple) cases passing %d, failing %d' % (p, cnt[(p, True)], cnt[(p, False)]))
    print('cases where the test and the rule differ: %d' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
