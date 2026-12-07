# Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 (release 0.9.1), from round 30's
# test_dfull_patch.py (mode repro). Not checked by a person.
"""Regression test of the opt-in fallback of DFull.local_xs (rank_second.WIDE_LOCAL_XS, release 0.9.1).

The 107 rows of local_xs_reproducers.tsv (research round 28) are the (ratio, class, place, seed) at which DFull.local_xs
found no local point: two roots of the curve are p-adically close (v_p(e_i - e_j) between 15 and 25), and the sampler's
exponent window [-6, 14) does not reach the local points. For every row, with WIDE_LOCAL_XS = True, local_xs must return
NPTS distinct x, and each x is checked here, without rank_second's own square test, to give a point of the covering over
Q_p: (x - e_i)·a_i is a non-zero square in Q_p for i = 1, 2, 3 (a = (a1, a2, a1·a2), the class as DFull reads it).

  python3 -I -B local_xs_wide_test.py              all 107 rows (about 5 minutes); last line "local_xs_wide_test: OK ..."
  python3 -I -B local_xs_wide_test.py --negative   control: with WIDE_LOCAL_XS = False (the default) the first 3 rows
                                                   still raise "no local point found", and a planted non-point is refused

Run from any directory; it reads rank_second.py and the table from its own folder.
"""
import os, sys, random, time
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import rank_second as RS

def vp(n, p):
    n = abs(n); k = 0
    while n % p == 0: n //= p; k += 1
    return k

def is_padic_square(r, p):
    """r a non-zero rational: is it a square in Q_p? (own test: valuation even, unit part a square mod p or 1 mod 8)"""
    r = Fr(r)
    if r == 0: return False
    v = vp(r.numerator, p) - vp(r.denominator, p)
    if v % 2: return False
    u = Fr(r.numerator // p ** vp(r.numerator, p), r.denominator // p ** vp(r.denominator, p))
    if p == 2:
        return (u.numerator * u.denominator) % 8 == 1
    return pow(u.numerator * u.denominator % p, (p - 1) // 2, p) == 1

def setup(m, n):
    b = m * m + n * n
    return [-2 * b * m * m * n * n, -2 * b * m ** 4, -2 * b * n ** 4]

rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(here, 'local_xs_reproducers.tsv')) if not l.startswith('#')][1:]
t0 = time.time()
if '--negative' in sys.argv:
    RS.WIDE_LOCAL_XS = False
    bad = 0
    for r in rows[:3]:
        m, n, p, seed = int(r[0]), int(r[1]), int(r[3]), int(r[4]); cls = eval(r[2], {})
        try:
            RS.DFull(setup(m, n), cls).local_xs(p, random.Random(seed)); bad += 1
            print(m, n, 'p', p, 'default local_xs returned points: the failure did not reproduce')
        except AssertionError as e:
            print(m, n, 'p', p, 'default local_xs raises', e.args[0][0] if e.args else '')
    es = setup(5, 3); a = (1, 17); x = Fr(es[0] + 2)   # (x - e1)·a1 = 2 has odd 2-adic valuation
    planted = all(is_padic_square((x - e) * ai, 2) for e, ai in zip(es, (a[0], a[1], a[0] * a[1])))
    print('planted non-point x = e1 + 2 at (5,3), p = 2, accepted:', planted)
    ok = bad == 0 and not planted
    print('local_xs_wide_test --negative:', 'OK (3 failures reproduced with the default; planted non-point refused)' if ok else 'FAILED')
    sys.exit(0 if ok else 1)

RS.WIDE_LOCAL_XS = True
bad = 0
for r in rows:
    m, n, p, seed = int(r[0]), int(r[1]), int(r[3]), int(r[4]); cls = eval(r[2], {})
    es = setup(m, n); D = RS.DFull(es, cls)
    try:
        xs = D.local_xs(p, random.Random(seed))
    except AssertionError:
        xs = []
    a = (cls[0], cls[1], cls[0] * cls[1])
    good = len(xs) == RS.NPTS and len(set(xs)) == len(xs) and all(
        all(is_padic_square((Fr(x) - e) * ai, p) for e, ai in zip(es, a)) for x in xs)
    bad += not good
    print(m, n, 'p', p, 'seed', seed, 'points', len(xs), 'all on the covering over Q_%d' % p if good else 'FAIL', flush=True)
print('local_xs_wide_test: %s (%d rows, %d failures)' % ('OK' if bad == 0 else 'FAILED', len(rows), bad))
sys.exit(0 if bad == 0 else 1)
