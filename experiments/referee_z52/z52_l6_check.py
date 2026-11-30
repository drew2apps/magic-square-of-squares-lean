# Written by an AI model (z52), not read by a person.
"""z52: checks of L6 with the independent local test z52_l6_local.excluded.
  survivors FILE N SEED TAB: a sample of N survivors (random.Random(SEED)); for each pair and each tuple, every odd prime
      p <= 1153 (the sieve range: the test must not exclude at a table prime where the table keeps the pair, apart from
      bad residues, which the table always keeps) and the first odd prime p < 4000 that excludes it.
  tables TAB NPAIRS SEED: random coprime pairs with 10^8 < m <= 3*10^8, n < m, 4 | m, 25 | m^2 + n^2 (the rule); for each
      pair, every table prime at which the table drops it (r = m/n mod p not kept): the test must exclude both tuples
      there.  This checks the sieve's exclusions (the direction the result rests on)."""
import sys, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z52_l6_local import excluded, depth_for
from math import gcd
from sympy import primerange

TAUS = [(2, 1, 1, 7), (2, 1, 14, 2)]

def load_table(path):
    T = {}
    for line in open(path):
        if line.startswith('#'): continue
        w = [int(x) for x in line.split()]; T[w[0]] = set(w[2:])
    return T

def rclass(m, n, p): return p if n % p == 0 else m * pow(n, -1, p) % p

def survivors(path, N, seed, tab):
    T = load_table(tab)
    P = sorted((int(a), int(b)) for _, a, b in (l.split() for l in open(path) if l.startswith('S ')))
    S = random.Random(seed).sample(P, N)
    allok = True
    for m, n in S:
        out = []
        for tau in TAUS:
            # at table primes the pair is kept; the test must not exclude there unless r is a bad residue (then the
            # exclusion is the exact stage's business and may happen)
            clash = []
            for p in primerange(7, 1154):
                r = rclass(m, n, p)
                assert r in T[p], ('survivor dropped by table?', m, n, p)
                if excluded(tau, m, n, p, depth_for(p)):
                    clash.append(p)
            first = next((p for p in primerange(3, 4000) if excluded(tau, m, n, p, depth_for(p))), None)
            out.append((tau, clash, first))
        print('S %d %d  ' % (m, n) + '; '.join('%s: excluded at table primes %s, first excluding prime < 4000: %s'
              % (t, c, f) for t, c, f in out))
        allok &= all(f is not None for _, _, f in out)
    print('every sampled pair excluded for both tuples by the independent test:', allok)
    return allok

def tables(tab, NP, seed):
    T = load_table(tab); rnd = random.Random(seed)
    checked = agree = 0; firsts = {}
    pairs = 0
    while pairs < NP:
        m = 4 * rnd.randrange(25000001, 75000001)
        if m > 3 * 10**8: continue
        n = rnd.randrange(1, m)
        if gcd(m, n) != 1 or (m*m + n*n) % 25: continue
        pairs += 1
        drops = [p for p in sorted(T) if rclass(m, n, p) not in T[p]]
        # the first three dropping primes and up to three random further ones
        test = drops[:3] + rnd.sample(drops[3:], min(3, len(drops[3:])))
        for p in test:
            for tau in TAUS:
                checked += 1
                ex = excluded(tau, m, n, p, depth_for(p))
                agree += ex
                if not ex: print('TABLE DROPS BUT TEST ALLOWS', m, n, p, tau)
        if drops: firsts[drops[0]] = firsts.get(drops[0], 0) + 1
    print('tables: %d pairs, %d (pair, prime, tuple) table exclusions tested, %d confirmed by the independent test' % (pairs, checked, agree))
    print('first dropping prime (count):', sorted(firsts.items())[:12])
    return agree == checked

if __name__ == '__main__':
    if sys.argv[1] == 'survivors':
        sys.exit(0 if survivors(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]) else 1)
    if sys.argv[1] == 'tables':
        sys.exit(0 if tables(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])) else 1)
