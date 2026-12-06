"""Written by an AI model, not read by a person.

Cross-check of ll_lib.exact_allowed (own code) against the repository's local code
(experiments/census_extended/stress_test_and_degenerate_types/g1/exact_local.allowed_at: exact at odd primes, tuple_descent.Local of depth 12 at 2).

Sample A: every coprime ratio m > n > 0 with m <= 40 (489 ratios).  Sample B: 300 ratios drawn with a fixed seed from
m < 10^6.  Sample C: the 51 coprime ratios m > n among 60 pairs (4, 3) + 2^a 5^b 7^c (x, y) close to the ratio 4:3 of Proposition N.
For each ratio and each p in {2, 3, 5, 7, 13}: the full sets of allowed label tuples must be equal; and the decisions
for tau+ = (2,1,1,7) and tau- = (2,1,14,2) at 2 and 5 are compared with "4 | m" and "25 | m^2 + n^2".
Then the labels themselves: a brute-force comparison of ll_lib.status2 with a list of all squares of Z[i] modulo 2^7.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_crosscheck.py"""
import sys, os, math, random
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parent.parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g1'))
os.environ['MSS_REPO'] = str(REPO)
import ll_lib as LL
print('# Written by an AI model, not read by a person. Output of ll_crosscheck.py.')
import exact_local as X
TD = X.TD

PR = [2, 3, 5, 7, 13]
def repo_allowed(m, n, p):
    forms = [((0, n), (m, 0)), ((0, -m), (n, 0)), (TD.gmul((1, 1), (m, -n)), TD.gmul((1, 1), (-n, m))), (TD.gmul((1, 1), (m, n)), TD.gmul((1, 1), (n, m)))]
    assert forms == TD.magic(m, n)[0] if m < 10**4 else True
    L, al = X.allowed_at(forms, p)
    if p == 2: conv = {L.dlabel(d): LL.dlabel(d, 2) for d in (1, 2, 3, 6)}
    elif p % 4 == 1: conv = {(v, c): v + 2*c for v in (0, 1) for c in (0, 1)}
    else: conv = {(v, 0): v for v in (0, 1)}
    return set(tuple(conv[l] for l in t) for t in al)

A = [(m, n) for m in range(2, 41) for n in range(1, m) if math.gcd(m, n) == 1]
rnd = random.Random(20261128); B = []
while len(B) < 300:
    m = rnd.randrange(2, 10**6); n = rnd.randrange(1, m)
    if math.gcd(m, n) == 1 and (m, n) not in B: B.append((m, n))
C = []
for a, b, c in [(3, 3, 2), (5, 2, 1), (2, 4, 1), (4, 2, 3), (6, 5, 2), (3, 2, 2)]:
    q = 2**a*5**b*7**c
    for x, y in [(1, 0), (1, 1), (2, 1), (3, 1), (3, 2), (5, 2), (5, 3), (7, 4), (9, 2), (11, 6)]:
        m, n = 4 + q*x, 3 + q*y
        if m > n and math.gcd(m, n) == 1: C.append((m, n))
ok = True
for name, S in (('A (all m <= 40)', A), ('B (300 random, m < 10^6)', B), ('C (near 4:3)', C)):
    eq = {p: 0 for p in PR}; law = [0, 0, 0, 0]
    for m, n in S:
        for p in PR:
            mine = LL.exact_allowed(p, m, n); eq[p] += mine == repo_allowed(m, n, p)
            if p in (2, 5):
                want = (m % 4 == 0) if p == 2 else ((m*m + n*n) % 25 == 0)
                for t in LL.TAU.values():
                    law[0 if p == 2 else 2] += 1; law[1 if p == 2 else 3] += (LL.tuple_label(t, p) in mine) == want
    print('sample %s: %d ratios; equal allowed sets (own code = repository): %s' % (name, len(S), ' '.join('p=%d: %d' % (p, eq[p]) for p in PR)))
    print('   tau+, tau- at 2 against "4 | m": %d of %d;  at 5 against "25 | m^2+n^2": %d of %d' % (law[1], law[0], law[3], law[2]))
    ok &= all(eq[p] == len(S) for p in PR) and law[0] == law[1] and law[2] == law[3]

# the labels at 2 against a list of all squares modulo 2^7 (Hensel: a unit of Z_2[i] that is 1 modulo 4(1+i) is a square, so
# for z = 2^b (x + i y) with b <= 1, and d in {1, 2, 3, 6}, d z is a square of Q_2(i) iff it is a square modulo 2^7)
Mq = 128; SQ = set(((x*x - y*y) % Mq, (2*x*y) % Mq) for x in range(Mq) for y in range(Mq))
tested = bad = 0
for x in range(-40, 41):
    for y in range(-40, 41):
        if (x, y) == (0, 0): continue
        b = min(v for v in (LL.vp(x, 2), LL.vp(y, 2)) if v is not None)
        if b > 1: continue
        good = [d for d in (1, 2, 3, 6) if ((d*x) % Mq, (d*y) % Mq) in SQ]
        st = LL.status2((x, y), 12); mine = [] if st == LL.DEAD else [d for d in (1, 2, 3, 6) if LL.dlabel(d, 2) == st]
        tested += 1; bad += good != mine
print('labels at 2: %d Gaussian integers x + iy, |x|, |y| <= 40, content at most 2: disagreements with the list of squares modulo 2^7: %d' % (tested, bad))
ok &= bad == 0
print('# matches' if ok else '# DIFFERS')
