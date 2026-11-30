"""z42, Part B: the 2/5 rule and the bad-prime exclusions of the L6 round-17 survivors, with z42's own local test.
Written by an AI model (z42), not read by a person.  Experiment; nothing here changes the census.
Reads the "S m n" lines of the given files (untrusted data: only integers are parsed).
For every pair: own test at 2 (level 5: all primitive (u, v) mod 32 against (m, n) mod 32) and at 5 (level 5,
reduced discs with unit closure), both tuples, against the rule.  Then, for the pairs that pass at 2 and at 5, own
test at every bad prime q <= 61 (levels 2..5 until decided), and the list of those that fail somewhere."""
import sys, re
from math import gcd
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z42_local as Z
import z42_enum_odd as E
from sympy import factorint

TAUS = [(2, 1, 1, 7), (2, 1, 14, 2)]
INT = re.compile(r'^S (\d+) (\d+)\s*$')

def read(files):
    pairs = []; summ = []
    for f in files:
        for line in open(f):
            mt = INT.match(line)
            if mt: pairs.append((int(mt.group(1)), int(mt.group(2))))
            elif line.startswith('SUMMARY'): summ.append(dict(kv.split('=') for kv in line.split()[1:]))
            elif line.startswith('S '): raise ValueError('malformed S line in %s: %r' % (f, line))
    return pairs, summ

L2 = Z.Two(5); UV2 = Z.primitive_pairs(2, 5)
def test2(m, n):
    obs = set(Z.disc_obs(L2, m % 32, n % 32, u, v) for u, v in UV2)
    return [Z.status(obs, tuple(L2.rat(d) for d in t)) for t in TAUS]

_cache = {}
def test_odd(p, N, m, n):
    key = (p, N)
    if key not in _cache:
        U, V = E.disc_arrays(p, N, full=False)
        iota = Z.sqrt_m1(p, N) if p % 4 == 1 else None
        sq = None if p % 4 == 1 else np.array(sorted({((x*x - y*y) % p) * p + (2*x*y) % p for x in range(p) for y in range(p) if (x, y) != (0, 0)}))
        _cache[key] = (U, V, iota, sq)
    U, V, iota, sq = _cache[key]; M = p**N
    C = np.unique(E.codes(p, N, m % M, n % M, U, V, iota, sq), axis=0)
    st = E.analyse(p, C, closure=True)
    return [st[tuple(E.lab_of(p, d) for d in t)] for t in TAUS]

def decide_odd(p, m, n, Nmax=5):
    for N in range(2, Nmax + 1):
        if p**N > 2 * 10**5: break
        r = test_odd(p, N, m, n)
        if '?' not in r: return r, N
    return r, N

def bad_primes(m, n):
    s = set()
    for x in (2 * m * n * (m * m - n * n), m * m + n * n, m**8 + 14 * m**4 * n**4 + n**8): s |= set(factorint(x))
    return sorted(s)

if __name__ == '__main__':
    neg = '--neg' in sys.argv; files = [f for f in sys.argv[1:] if f != '--neg']
    pairs, summ = read(files)
    print('files: %d; S lines: %d; distinct: %d; coprime: %d' % (len(files), len(pairs), len(set(pairs)), sum(gcd(m, n) == 1 for m, n in pairs)))
    if summ:
        tot = {k: sum(int(s[k]) for s in summ) for k in ('points', 'skipped_both_even_or_3', 'noncoprime', 'survivors')}
        print('SUMMARY totals:', tot, '; H, M0:', sorted({(s['H'], s.get('M0', '0')) for s in summ}))
    lo = min(m for m, n in pairs); hi = max(m for m, n in pairs)
    print('m range: %d..%d; all 1 <= n < m: %s' % (lo, hi, all(1 <= n < m for m, n in pairs)))
    pairs = sorted(set(p for p in pairs if gcd(*p) == 1))
    cnt = {'2pass': 0, '5pass': 0, 'both': 0}; diff = 0; both = []
    for m, n in pairs:
        r2 = test2(m, n); r5, N5 = decide_odd(5, m, n)
        rule2 = 'pass' if (n if neg else m) % 4 == 0 else 'fail'; rule5 = 'pass' if (m * m + (-1 if neg else 1) * n * n) % 25 == 0 else 'fail'
        diff += (r2 != [rule2] * 2) + (r5 != [rule5] * 2)
        cnt['2pass'] += r2[0] == 'pass'; cnt['5pass'] += r5[0] == 'pass'
        if r2[0] == 'pass' and r5[0] == 'pass': cnt['both'] += 1; both.append((m, n))
    print('own test, %d coprime pairs: pass at 2: %d pairs; pass at 5: %d pairs; both: %d; pairs where own test != rule: %d'
          % (len(pairs), cnt['2pass'], cnt['5pass'], cnt['both'], diff))
    print('rule counts: 4|m: %d; 25|m^2+n^2: %d' % (sum(m % 4 == 0 for m, n in pairs), sum((m*m + n*n) % 25 == 0 for m, n in pairs)))
    for m, n in both:
        bp = bad_primes(m, n); first = None; detail = []
        for q in bp:
            if q in (2, 5): continue
            if q > 61: detail.append('%d:not tested' % q); continue
            r, N = decide_odd(q, m, n)
            detail.append('%d:%s/%s(N=%d)' % (q, r[0], r[1], N))
            if first is None and 'fail' in r: first = q
        print('  pass 2 and 5: (%d, %d) bad primes %s; own verdicts %s; first own failure: %s' % (m, n, bp[:12], detail, first))
    print('# matches' if diff == 0 else '# DIFFERS'); sys.exit(0 if diff == 0 else 1)
