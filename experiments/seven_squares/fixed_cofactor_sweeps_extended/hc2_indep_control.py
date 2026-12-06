# Written by an AI model, not read by a person.
"""L8 (round 18, after review z48), (HC2): planted controls of hc2_indep.search.  Experiment (tier D), not counted.
For random p != q from a list of small primes = 1 (mod 4), k in 1..3, l in 1..3, a random configuration of shape (2a)
([(k, l), (k, -l), (m, n)], 0 <= n <= l) or (2b) ([(k, l), (k, n2), (m3, l)], |n2| < l, |m3| < k) and random signs,
the third line is weighted by the rational number w that makes the relation hold for (q, l, sigma); then
search(p, k, w, {q: l}) must return that configuration.  Instances where the weighted relation holds identically
(a zero C) are counted apart.  Uses only hc2_indep's own arithmetic, not hgfix.py or PARI.
usage (repository root): python3 -I experiments/seven_squares/fixed_cofactor_sweeps_extended/hc2_indep_control.py N   (exits 1 on a miss)"""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hc2_indep import search, two_squares, powers, mul, conj, SIGNS
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
N = int(sys.argv[1]); random.seed(20261129)
found = miss = ident = 0; by = {}
while found + miss + ident < N:
    p, q = random.sample(PR, 2); k = random.choice((1, 2, 3)); l = random.choice((1, 2, 3))
    s0 = two_squares(q); sg = random.choice((s0, conj(s0)))
    a2 = [[(k, l), (k, -l), (m, n)] for m in range(-k, k + 1) for n in range(0, l + 1)
          if (m, n) != (0, 0) and not (abs(m) == k and n == l) and not (n == 0 and m < 0)]
    b2 = [[(k, l), (k, n2), (m3, l)] for n2 in range(-l + 1, l) for m3 in range(-k + 1, k)]
    shape = random.choice(('2a', '2b')) if b2 else '2a'
    lines = random.choice(a2 if shape == '2a' else b2); e = random.choice(SIGNS)
    PW = powers(two_squares(p), 4 * k); SW = powers(sg, 4 * l)
    Pi = lambda m: PW[4 * m] if m >= 0 else conj(PW[-4 * m])
    Sg = lambda n: SW[4 * n] if n >= 0 else conj(SW[-4 * n])
    x = [p ** (2 * (k - abs(m))) * q ** (2 * (l - abs(n))) * mul(Pi(m), Sg(n))[1] for (m, n) in lines]
    if 0 in x: continue
    w = Fr(-(e[0] * x[0] + e[1] * x[1]), e[2] * x[2])
    if w == 0: continue
    sols, st = search(p, k, (w.numerator, w.denominator), {q: l})
    key = (shape, 'n=0' if any(n == 0 for _, n in lines) else ('all |n|=l' if all(abs(n) == l for _, n in lines) else '|n|<l'))
    if (p, k, q, l, sg, lines, e) in sols: found += 1; by[key] = by.get(key, 0) + 1
    elif st['zeroC']: ident += 1
    else: miss += 1; print('MISS', p, k, q, l, sg, lines, e, w)
print('Written by an AI model, not read by a person.')
print('planted instances %d: recovered %d, identity (zero C) %d, missed %d' % (N, found, ident, miss))
print('recovered by shape and kind:', sorted(by.items()))
print('# matches' if miss == 0 and found > 0 else '# DIFFERS')
sys.exit(1 if miss or not found else 0)
