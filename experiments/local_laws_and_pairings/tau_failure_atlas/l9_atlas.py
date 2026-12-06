"""L9 (round 18): the failure-prime atlas of tau+ = (2,1,1,7) and tau- = (2,1,14,2) from the outputs of l9_bad.py and
l9_good.c (parts 0..NP-1 of the same B). Written by an AI model, not read by a person. Experiment (tier D), not
counted; nothing here changes the census.  Every statement printed is about the ratios of the data range only.

TSV (gzip, deterministic: mtime 0), one row per ratio and tuple:
  m  n  tuple  #failing  failing primes
with the failing primes in increasing order as  q:k:m mod q:n mod q:s  where k is b (bad for the ratio), 7g (q = 7,
good for the ratio: it fails there exactly when the support condition fails, see l9_bad.py) or g (good), and s is the
string of the Legendre symbols (-1/q) (2/q) (m/q) (n/q) (m-n/q) (m+n/q) (m^2+n^2/q) as + - 0 ('.' for q = 2).
Summary (stdout): counts, the smallest failing prime (bad / good), the ratios failing at exactly one prime and which,
whether tau+ and tau- fail at the same primes, and parity counts.
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_failure_atlas/l9_atlas.py B NP DIR OUT.tsv.gz"""
import sys, gzip, io
from collections import Counter, defaultdict
B, NP, DIR, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
PARTS = [int(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else list(range(NP))


def leg(a, q):
    if q == 2: return '.'
    a %= q
    if a == 0: return '0'
    return '+' if pow(a, (q - 1) // 2, q) == 1 else '-'


def syms(m, n, q):
    return ''.join(leg(x, q) for x in (-1, 2, m, n, m - n, m + n, m * m + n * n))


def parts(k):
    """yields (m, n, badlist, {T: set of failing primes}) for part k, in order."""
    good = defaultdict(lambda: {'+': set(), '-': set()}); gc = None
    for line in open('%s/good_%d.txt' % (DIR, k)):
        f = line.split()
        if f[0] == 'G': good[(int(f[1]), int(f[2]))][f[3]].add(int(f[4]))
        elif f[0] == 'COUNTS': gc = line
    assert gc and ('B=%d ' % B) in gc, k
    cur = None; bc = None
    for line in open('%s/bad_%d.txt' % (DIR, k)):
        f = line.split()
        if f[0] == 'R':
            if cur: yield cur
            m, n = int(f[1]), int(f[2]); qs = f[3].split(',')
            cur = (m, n, qs, {'+': set(good[(m, n)]['+']), '-': set(good[(m, n)]['-'])}); good.pop((m, n), None)
        elif f[0] == 'F':
            assert (int(f[1]), int(f[2])) == cur[:2]; cur[3][f[3]].add(int(f[4]))
        elif f[0] == 'COUNTS': bc = line
    if cur: yield cur
    assert bc and ('B=%d ' % B) in bc and 'mismatch=0' in bc, k
    assert not good, ('good failures for ratios not in the bad file', k)


st = Counter(); smallest = {T: Counter() for T in '+-'}; single = {T: Counter() for T in '+-'}
par = {T: Counter() for T in '+-'}; nfail = {T: Counter() for T in '+-'}; els = []
raw = open(OUT, 'wb'); gz = gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0); w = io.TextIOWrapper(gz, encoding='ascii')
w.write('# L9 atlas, B=%d. Written by an AI model, not read by a person. Experiment, not counted.\n' % B)
w.write('# m\tn\ttuple\tnfail\tfailing primes (q:kind:m mod q:n mod q:symbols (-1|2|m|n|m-n|m+n|m2+n2))\n')
for k in PARTS:
    for m, n, qs, F in parts(k):
        st['ratios'] += 1
        bad = {int(x) for x in qs if not x.endswith('g')}
        if F['+'] == F['-']: st['same_set'] += 1
        for T in '+-':
            fl = sorted(F[T]); nfail[T][min(len(fl), 99)] += 1
            if not fl: els.append((m, n, T)); continue
            kind = lambda q: 'b' if q in bad else ('7g' if q == 7 else 'g')
            w.write('%d\t%d\t%s\t%d\t%s\n' % (m, n, T, len(fl), ' '.join('%d:%s:%d:%d:%s' % (q, kind(q), m % q, n % q, syms(m, n, q)) for q in fl)))
            q0 = fl[0]; smallest[T][kind(q0)] += 1
            if len(fl) == 1: single[T][(q0, kind(q0))] += 1
            nb = sum(1 for q in fl if q in bad); nb7 = nb - (7 in bad and 7 in F[T]) - (3 in F[T])
            ng = len(fl) - nb
            par[T]['bad odd' if nb % 2 else 'bad even'] += 1
            par[T]['bad without 3, 7 odd' if nb7 % 2 else 'bad without 3, 7 even'] += 1
            par[T]['good odd' if ng % 2 else 'good even'] += 1
            par[T]['all odd' if len(fl) % 2 else 'all even'] += 1
            par[T]['fails at 3' if 3 in F[T] else 'passes at 3'] += 1
            b1 = sum(1 for q in fl if q in bad and q % 4 == 1); b3 = sum(1 for q in fl if q in bad and q % 4 == 3)
            par[T]['bad 1 mod 4 odd' if b1 % 2 else 'bad 1 mod 4 even'] += 1
            par[T]['bad 3 mod 4 odd' if b3 % 2 else 'bad 3 mod 4 even'] += 1
            if 7 not in F[T]:
                par[T]['passes at 7: bad odd' if nb % 2 else 'passes at 7: bad even'] += 1
                par[T]['passes at 7: all odd' if len(fl) % 2 else 'passes at 7: all even'] += 1
            par[T]['fails at 7' if 7 in F[T] else 'passes at 7'] += 1
w.close(); raw.close()
print('L9 atlas summary, B = %d (%d parts). Written by an AI model, not read by a person. Experiment, not counted.' % (B, NP))
print('ratios (coprime, non-degenerate, 1 <= n < m <= B, 4 | m, 25 | m^2 + n^2):', st['ratios'])
print('ratios where tau+ and tau- fail at exactly the same primes:', st['same_set'])
print('tuples failing at no prime tested (would be everywhere locally soluble; stop-and-report):', len(els))
for x in els: print('  ELS', x)
for T, name in (('+', 'tau+ = (2,1,1,7)'), ('-', 'tau- = (2,1,14,2)')):
    print(name)
    print('  number of failing primes: %s' % sorted(nfail[T].items()))
    print('  smallest failing prime is bad / 7 (good for the ratio) / good: %d / %d / %d'
          % (smallest[T]['b'], smallest[T]['7g'], smallest[T]['g']))
    print('  ratios failing at exactly one prime: %d; that prime: %s' % (sum(single[T].values()), sorted(single[T].items())))
    print('  parity counts: %s' % sorted(par[T].items()))
