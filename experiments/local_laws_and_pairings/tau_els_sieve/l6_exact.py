"""L6 (round 15): the exact stage after l6_sieve.c. Written by an AI model; not read by a person. Experiment (tier D),
not counted; nothing here changes the census.

Input: the "S m n" lines of l6_sieve output files (pairs that pass, for the tuple's table, every prime 7..1153 that
can exclude it there; the tables of tau+ = (2,1,1,7) and tau- = (2,1,14,2) are identical at these primes, so one sieve
serves both). For each pair and each tuple TAU given, in this order, counting what is left after each step:
  1. degenerate (m^2 + n^2 a square or twice a square: a trivial point exists) or not; both kinds are carried on and
     reported apart;
  2. support: every prime of d0, d8 in {2} + primes(mn), of dL, dU in {2} + primes(m - n) + primes(m + n)
     (tuple_descent.magic);
  3. good primes 1153 < p < 67,583, p = 1 (mod 4), not dividing 2mn(m^2 - n^2)(m^2 + n^2)(m^8 + 14 m^4 n^4 + n^8):
     the tuple's label must be in good_model.allowed_masks (an enumeration of P^1(F_p), the same model as the sieve's
     tables; checked against exact_local by good_direct.py and by l6_tables.py --check). Above 67,583 every good
     p = 1 (mod 4) allows every tuple, and above 1153 every good p = 3 (mod 4) does (GOOD_PRIME.md section 1: the
     Hasse-Weil window, quoted);
  4. every bad prime (z16_five.bad_primes: the factors of the octic by PARI, each checked prime by PARI isprime):
     the repository's exact local test (g1/exact_local.allowed_at; at 2 the repository's test of depth 12).
A tuple left after step 4 is everywhere locally soluble (as far as these tests decide; the window above 67,583 and
above 1153 for p = 3 (mod 4) is quoted, not computed). For such a tuple at a non-degenerate ratio the ten pairings of
five_form_pairing/run5.run (unchanged, unreviewed) are applied and printed: that is a stop-and-report result.
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_els_sieve/l6_exact.py TAU[;TAU...] FILE...   (TAU like 2,1,1,7)"""
import sys, json
from math import gcd, isqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / 'experiments' / 'local_laws_and_pairings' / 'good_prime_mechanism'))
sys.path.insert(0, str(REPO / 'reviews' / 'checks' / 'z16'))
import good_model as GM
import z16_five as Z
X = Z.X
from sympy import primerange, factorint

GOODP = [p for p in primerange(1154, 67583) if p % 4 == 1]


def leg(d, p): return 0 if pow(d % p, (p - 1) // 2, p) == 1 else 1


def degenerate(m, n):
    C = m * m + n * n; return isqrt(C) ** 2 == C or isqrt(2 * C) ** 2 == 2 * C


def support_ok(tau, m, n):
    P0 = {2} | set(factorint(m)) | set(factorint(n)); PL = {2} | set(factorint(m - n)) | set(factorint(m + n))
    return all(set(factorint(d)) <= S for d, S in zip(tau, (P0, P0, PL, PL)))


def good_kill(tau, m, n, octic):
    """The first good prime 1153 < p < 67,583, p = 1 (mod 4), excluding tau, or None."""
    for p in GOODP:
        if (m * n * (m * m - n * n) * (m * m + n * n) * octic) % p == 0: continue
        r = m * pow(n, -1, p) % p
        mk = int(GM.allowed_masks(p, [r])[0])
        if not mk >> sum(leg(d, p) << j for j, d in enumerate(tau)) & 1: return p
    return None


def main():
    taus = [tuple(int(x) for x in t.split(',')) for t in sys.argv[1].split(';')]
    pairs = []
    for f in sys.argv[2:]:
        for line in open(f):
            if line.startswith('S '): pairs.append(tuple(int(x) for x in line.split()[1:3]))
    pairs = sorted(set(pairs))
    print('L6 exact stage: %d pairs from %s. Written by an AI model; not read by a person. Experiment, not counted.'
          % (len(pairs), ' '.join(Path(f).name for f in sys.argv[2:])))
    for tau in taus:
        cnt = {k: [0, 0] for k in ('pairs', 'coprime', 'support', 'good', 'bad')}   # [non-degenerate, degenerate]
        firstgood = {}; firstbad = {}; els = []
        for m, n in pairs:
            dg = int(degenerate(m, n)); cnt['pairs'][dg] += 1
            if gcd(m, n) != 1: continue
            cnt['coprime'][dg] += 1
            if not support_ok(tau, m, n): continue
            cnt['support'][dg] += 1
            octic = m ** 8 + 14 * m ** 4 * n ** 4 + n ** 8
            p = good_kill(tau, m, n, octic)
            if p is not None:
                firstgood[p] = firstgood.get(p, 0) + 1; continue
            cnt['good'][dg] += 1
            forms = Z.TD.magic(m, n)[0]; killer = None
            for q in Z.bad_primes(m, n):
                L, al = X.allowed_at(forms, q)
                if tuple(L.dlabel(d) for d in tau) not in al: killer = q; break
            if killer is not None:
                firstbad[killer] = firstbad.get(killer, 0) + 1; continue
            cnt['bad'][dg] += 1; els.append((m, n, dg))
        print('tuple %s: counts [non-degenerate, degenerate] after each step:' % (tau,))
        for k, v in cnt.items(): print('  %-8s %s' % (k, v))
        print('  first good prime above 1153 that excludes it: %s' % sorted(firstgood.items()))
        print('  first bad prime that excludes it (of those past the good primes): %s' % sorted(firstbad.items()))
        for m, n, dg in els:
            print('  EVERYWHERE LOCALLY SOLUBLE: m=%d n=%d %s' % (m, n, 'degenerate' if dg else 'NON-DEGENERATE'))
            if not dg:
                sys.path.insert(0, str(REPO / 'experiments' / 'local_laws_and_pairings' / 'five_form_pairing'))
                import run5
                rec = run5.run(m, n); rec.pop('time', None)
                mine = {'t4': [x for x in rec['t4'] if tuple(x[0]) == tau],
                        't5': [x for x in rec['t5'] if tuple(x[0][:4]) == tau]}
                print('  PAIRINGS (five_form_pairing, unreviewed): ' + json.dumps(mine))
    return 0


if __name__ == '__main__':
    sys.exit(main())
