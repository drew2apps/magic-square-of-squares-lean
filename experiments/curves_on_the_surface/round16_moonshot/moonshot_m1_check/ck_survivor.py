"""Written by an AI model, not read by a person.

ck_survivor.py: the exact stage of M1-S1 redone with the reviewer's local test.  MOONSHOT_M1.md section 6 says that
the sieve survivor (m, n) = (376037264, 192464677) "fails at exactly one bad prime, 125221 | n, and at exactly one
good prime, 1949" for tau+ = (2,1,1,7), tau- = (2,1,14,2) (four classes), and that with five classes it fails also at
29 and 53.

Here: (1) the factorisations quoted there are multiplied back; (2) every prime p < 70,000 (this covers the four-class
window 67,583 of the good primes) is tested exactly, four and five forms, both tuples; (3) the bad primes above 70,000
are tested: 125221 and 660281 exactly; at the larger ones (23502329, 7137867032372801, the 35-digit prime Q1 and the
two large primes of Q2) a unit witness modulo q is searched at random (four forms: all eight components times their
d_j are non-zero squares modulo q).  Primality of the large factors is by sympy.isprime (probable primes).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_survivor.py   (about 4 min)
"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L
from sympy import isprime

random.seed(1620)
m, n = 376037264, 192464677
TP = (2, 1, 1, 7, 2); TM = (2, 1, 14, 2, 1)
F4 = (0, 1, 2, 3)
ok = True


def Q1(m, n):
    return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n):
    return Q1(m, n) + 4*m*n*(m*m - n*n)


def chi(a, q):
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1)//2, q) == 1 else -1)


S = m*m + n*n
fact = {'m': (m, [2]*4 + [23502329]), 'n': (n, [29, 53, 125221]), 'm-n': (m - n, [11, 401, 41617]), 'm+n': (m + n, [3, 7, 41, 660281]),
        'S': (S, [5, 5, 7137867032372801])}
good_fact = True
for k, (val, fs) in fact.items():
    pr = 1
    for f in fs:
        pr *= f
        good_fact &= isprime(f)
    good_fact &= pr == val
q1 = Q1(m, n); q2 = Q2(m, n)
good_fact &= isprime(q1) and len(str(q1)) == 35
good_fact &= q2 == 13*93398872496689*38667319971592789861 and isprime(93398872496689) and isprime(38667319971592789861)
print('factorisations of m, n, m-n, m+n, S, Q1, Q2 as printed in MOONSHOT_M1.md section 6 (probable primes): %s' % good_fact)
ok &= good_fact
badset = {2, 23502329, 29, 53, 125221, 11, 401, 41617, 3, 7, 41, 660281, 5, 7137867032372801, 13, 93398872496689, 38667319971592789861, q1}

fail4 = {'bad': [], 'good': []}; fail5 = {'bad': [], 'good': []}; differ = []
PR = L.primes_upto(70000)
for p in PR:
    r = []
    for tau in (TP, TM):
        s5 = L.soluble(m, n, tau, p)
        s4 = True if s5 else L.soluble(m, n, tau, p, F4)
        r.append((s4, s5))
    if r[0] != r[1]:
        differ.append(p)
    kind = 'bad' if p in badset else 'good'
    if not r[0][0]:
        fail4[kind].append(p)
    if not r[0][1]:
        fail5[kind].append(p)
print('primes below 70,000 tested exactly: %d; primes at which tau+ and tau- differ: %s' % (len(PR), differ if differ else 'none'))
print('four classes: failing bad primes below 70,000: %s; failing good primes below 70,000: %s' % (fail4['bad'], fail4['good']))
print('five classes: failing bad primes below 70,000: %s; number of failing good primes below 70,000: %d (first ten: %s)' % (fail5['bad'], len(fail5['good']), fail5['good'][:10]))
big = []
for p in (125221, 660281):
    s4 = L.soluble(m, n, TP, p, F4); s5 = L.soluble(m, n, TP, p)
    big.append('%d (%d mod 8, (7/q) = %d): four %s, five %s' % (p, p % 8, chi(7, p), 'pass' if s4 else 'FAIL', 'pass' if s5 else 'FAIL'))
print('bad primes tested exactly: ' + '; '.join(big))
res = []
for q in (23502329, 7137867032372801, q1, 93398872496689, 38667319971592789861):
    g = 2
    while pow(g, (q - 1)//2, q) != q - 1:
        g += 1
    if q % 4 == 1:
        io = pow(g, (q - 1)//4, q)
        co = L.coeffs(m, n); comps = []
        for j in range(4):
            (ar, ai), (br, bi) = co[j]
            for s in (1, -1):
                comps.append(((TP[j]*(ar + s*io*ai)) % q, (TP[j]*(br + s*io*bi)) % q))
        wit = False
        for _ in range(20000):
            uu = random.randrange(q); vv = random.randrange(1, q)
            if all(chi(a*uu + b*vv, q) == 1 for (a, b) in comps):
                wit = True; break
    else:
        wit = False
        for _ in range(20000):
            uu = random.randrange(q); vv = random.randrange(1, q)
            if all(chi(sum(c*c for c in L.gval(m, n, j, uu, vv)), q) == 1 for j in range(4)):
                wit = True; break
    res.append('%d-digit prime (%d mod 8, (7/q) = %d, (2/q) = %d): %s' % (len(str(q)), q % 8, chi(7, q), chi(2, q), 'unit witness found' if wit else 'NO unit witness in 20000 tries'))
    ok &= wit
print('bad primes above 10^6, four classes, random search: ' + '; '.join(res))
claim = fail4['good'] == [1949] and fail4['bad'] == [] and not differ
print('the statement of M1-S1 ("fails at exactly one bad prime, 125221, and exactly one good prime, 1949", four classes) is reproduced for the primes tested: %s' % claim)
print('five classes fail at 29 and 53 as stated: %s' % (29 in fail5['bad'] and 53 in fail5['bad']))
ok &= claim
print('# matches' if ok else '# DIFFERS')
