"""Written by an AI model, not read by a person.

ck_tail.py: how far do good primes p = 1 (mod 4) above 3000 still obstruct tau+ = (2,1,1,7) and tau5+ = (2,1,1,7;2)?
A SAMPLE: for every prime p = 1 (mod 4) in (3000, 20000], 300 random good residues m/n (seed fixed), exact local test
of ck_lib.  Output by sub-range: residues tested, failing residues, the estimate prod_p (1 - k_p/300) of the factor
that the range contributes to the density model M1-D (k_p = failures at p), and the largest prime with a failure.
(The primes below 3000 are treated exactly in ck_density.py.)  Sampling error: a prime with true failure rate below
about 1/1000 is usually seen with k_p = 0.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_tail.py   (about 10 min)
"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L

random.seed(1621)
T5 = (2, 1, 1, 7, 2)
F4 = (0, 1, 2, 3)


def Q1(m, n):
    return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n):
    return Q1(m, n) + 4*m*n*(m*m - n*n)


RANGES = [(3000, 5000), (5000, 10000), (10000, 20000)]
PR = [p for p in L.primes_upto(20000) if p > 3000 and p % 4 == 1]
acc = {r: [0, 0, 0, 1.0, 1.0, None, None, 0] for r in RANGES}
for p in PR:
    k4 = 0; k5 = 0; cnt = 0
    while cnt < 300:
        t = random.randrange(2, p - 1)
        if (t*(t**4 - 1)*Q1(t, 1)*Q2(t, 1)) % p == 0:
            continue
        cnt += 1
        s5 = L.soluble(t, 1, T5, p)
        s4 = True if s5 else L.soluble(t, 1, T5, p, F4)
        k4 += not s4; k5 += not s5
    r = next(x for x in RANGES if x[0] < p <= x[1])
    a = acc[r]
    a[0] += cnt; a[1] += k4; a[2] += k5; a[3] *= 1 - k4/cnt; a[4] *= 1 - k5/cnt; a[7] += 1
    if k4:
        a[5] = p
    if k5:
        a[6] = p
for r in RANGES:
    a = acc[r]
    print('primes = 1 (mod 4) in (%d, %d]: %d primes, %d good residues sampled; failing: four classes %d, five classes %d; estimated factor: four %.3f, five %.3f; largest prime with a failure seen: four %s, five %s'
          % (r[0], r[1], a[7], a[0], a[1], a[2], a[3], a[4], a[5], a[6]))
    sys.stdout.flush()
print('# matches')
