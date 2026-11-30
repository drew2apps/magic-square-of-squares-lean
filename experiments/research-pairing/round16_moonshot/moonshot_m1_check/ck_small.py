"""Written by an AI model, not read by a person.

ck_small.py: the table of M1-C5 "at an odd bad prime q >= 11" against the reviewer's exact local test, at the small
primes 11 <= q <= 199 and at valuations 1, 2, 3 of the bad factor (the pseudo-instances of ck_pseudo.py do not reach
the primes <= 43 and rarely a valuation above 1).

For each prime q, each kind (m, n, m-n, m+n, S, Q1, Q2 where it occurs), each valuation e in {1, 2, 3}: 4 random
ratios with q^e exactly dividing the factor; both tuples tau5+ = (2,1,1,7;2), tau5- = (2,1,14,2;1); five forms and
four forms.  The table (function m1c5 of ck_pseudo.py, typed from MOONSHOT_M1.md section 3) has no entry for five
classes at q | S with even valuation: those cases are listed separately.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_small.py   (about 1 min)
"""
import sys, pathlib, random
from math import gcd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L
from ck_pseudo import m1c5, closed, Q1, Q2

random.seed(1613)
TUP = [(2, 1, 1, 7, 2), (2, 1, 14, 2, 1)]
F4 = (0, 1, 2, 3)


def hensel_root(f, df, r, q, e):
    M = q**(e + 2)
    for _ in range(8):
        r = (r - f(r)*pow(df(r), -1, M)) % M
    return r


def make(kind, q, e):
    """a coprime pair m > n > 0 with q^e exactly dividing the factor of that kind, or None"""
    for _ in range(200):
        a = random.randint(1, 5000); b = random.randint(1, 5000)
        if kind == 'm':
            m, n = q**e*a + (0 if a % q else q**e), b
        elif kind == 'n':
            m, n = a + q**(e + 1)*5000, q**e*b
        elif kind == 'm-n':
            m, n = b + q**e*a, b
        elif kind == 'm+n':
            m, n = q**(e + 1)*5000 + q**e*a - b, b
        else:
            if kind == 'S':
                if q % 4 != 1:
                    return None
                r = L.iota(q, e + 2)
            else:
                if q % 12 != 1:
                    return None
                Qf = Q1 if kind == 'Q1' else Q2
                rts = [x for x in range(q) if Qf(x, 1) % q == 0]
                if not rts:
                    return None
                s = 1 if kind == 'Q1' else -1
                f = lambda x: Qf(x, 1)
                df = lambda x: 4*x**3 - s*6*x*x + 4*x + s*2
                r = hensel_root(f, df, random.choice(rts), q, e)
            m, n = (r*b) % q**(e + 2) + q**e*a, b
        if n <= 0 or m <= n or gcd(m, n) != 1:
            continue
        val = {'m': m, 'n': n, 'm-n': m - n, 'm+n': m + n, 'S': m*m + n*n, 'Q1': Q1(m, n), 'Q2': Q2(m, n)}[kind]
        if L.vp(val, q) == e:
            return m, n
    return None


ok = True
PR = [p for p in L.primes_upto(199) if p >= 11]
stat = {}; dis = {}; nopred = {}
for q in PR:
    for kind in ('m', 'n', 'm-n', 'm+n', 'S', 'Q1', 'Q2'):
        for e in (1, 2, 3):
            for rep in range(4):
                r = make(kind, q, e)
                if r is None:
                    continue
                m, n = r
                for tau in TUP:
                    s5 = L.soluble(m, n, tau, q)
                    s4 = True if s5 else L.soluble(m, n, tau, q, F4)
                    for five, s in ((True, s5), (False, s4)):
                        pr = m1c5(kind, e, q, five)
                        if pr is None:
                            x = nopred.setdefault((kind, five, q % 8), [0, 0]); x[0] += 1; x[1] += s
                            continue
                        key = (five, kind, 'odd' if e % 2 else 'even')
                        x = stat.setdefault(key, [0, 0]); x[0] += 1; x[1] += (pr == s)
                        if pr != s:
                            dis.setdefault((five, kind, q, e, 'table says %s, exact test says %s' % ('pass' if pr else 'fail', 'pass' if s else 'fail')), [0])[0] += 1
                        # the reviewer's general closed form CK-C must agree with the table where both speak
                        pc = closed(kind, e, q, tau, five)
                        if pc is not None and pc != pr:
                            ok = False
                            print('CK-C differs from the table', kind, q, e, tau, five)
tot = 0; agr = 0
for key in sorted(stat):
    print('%s classes, q | %-3s, valuation %-4s: %4d cases, table agrees in %4d' % ('five' if key[0] else 'four', key[1], key[2], stat[key][0], stat[key][1]))
    tot += stat[key][0]; agr += stat[key][1]
print('total %d (prime, ratio, tuple, four/five) cases with a table entry, agreement %d' % (tot, agr))
print('disagreements by (classes, kind, q, valuation):')
for key in sorted(dis):
    print('   %s classes, q | %-3s, q = %3d, valuation %d: %s (%d cases)' % ('five' if key[0] else 'four', key[1], key[2], key[3], key[4], dis[key][0]))
if not dis:
    print('   none')
print('no table entry (five classes, q | S, even valuation), by q mod 8: ' + '; '.join('q = %d (8): soluble %d of %d' % (k[2], nopred[k][1], nopred[k][0]) for k in sorted(nopred)))
# the script reports; it "matches" when every disagreement is at q = 13 (the exception that LG-C itself lists)
only13 = all(k[2] == 13 for k in dis)
print('every disagreement is at q = 13: %s' % only13)
print('# matches' if ok and only13 else '# DIFFERS')
