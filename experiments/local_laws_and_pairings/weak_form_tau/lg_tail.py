"""Written by an AI model, not read by a person.

lg_tail.py: Monte Carlo estimate of the factor that the primes above 1153 contribute at ratios of the size of the sieve
(m about 3*10^8): beta = frequency with which every bad prime > 1153 of m, n, m-n, m+n, m^2+n^2, Q1, Q2 satisfies the
closed forms LG-C; gamma = frequency with which every good prime p = 1 mod 4, 1153 < p < 67,583, passes (enumeration of
P^1(F_p)).  Random admissible ratios (4 | m, 25 | m^2+n^2, 7 | m^2-n^2, coprime), seed 11.  These are sampling estimates.
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_tail.py
Last line: # matches (the run completed).
"""
import sys, random
from math import gcd
from pathlib import Path
import cypari2
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lg_lib import bad_rule, good_rows, primes_upto, Q1, Q2, WIN1
pari = cypari2.Pari(); rng = random.Random(11)
def sample():
    while True:
        m = 4*rng.randrange(25*10**6, 75*10**6); n = rng.randrange(1, m) | 1
        if gcd(m, n) == 1 and (m*m + n*n) % 25 == 0 and (m*m - n*n) % 7 == 0: return m, n
NB, NG = 20000, 30
okb = 0; cls = dict.fromkeys(['mn', 'm2-n2', 'm2+n2', 'Q1', 'Q2'], 0)
for _ in range(NB):
    m, n = sample(); allok = True
    for name, N in (('mn', m*n), ('m2-n2', m*m - n*n), ('m2+n2', m*m + n*n), ('Q1', Q1(m, n)), ('Q2', Q2(m, n))):
        f = pari.factor(N); good = all(bad_rule(int(p), m, n) for p in f[0] if int(p) > 1153)
        cls[name] += good; allok &= good
    okb += allok
print('beta: %d of %d random ratios (10^8 <= m < 3*10^8) have every bad prime > 1153 passing: %.5f' % (okb, NB, okb/NB))
print('   per class:', ', '.join('%s %.3f' % (k, v/NB) for k, v in cls.items()))
PR = [p for p in primes_upto(WIN1) if p > 1153 and p % 4 == 1]; okg = 0; firsts = []
for _ in range(NG):
    m, n = sample(); first = 0
    for p in PR:
        if (m*n*(m**4 - n**4)*Q1(m, n)*Q2(m, n)) % p == 0: continue
        if not good_rows(p, [m], [n])[0]: first = p; break
    okg += first == 0; firsts.append(first)
print('gamma: %d of %d random ratios pass every good prime p = 1 mod 4 in (1153, 67583); first killing primes: %s' % (okg, NG, sorted(x for x in firsts if x)))
print('# matches')
