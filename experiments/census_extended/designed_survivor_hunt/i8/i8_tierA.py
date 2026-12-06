"""I8, round 12: which lines of i2_needgood_list.txt pass both tier-A tests, with their partner (EXPERIMENT, written by an
AI model; not read by a person; tier D; nothing here changes the census).
A ratio m:n is excluded for a magic square at tier A (Lean) if
  (a) it lies in one of the 484 residue classes of scripts/census/g1_full/modp_classes.txt (a line 'p r1 r2 ...': p does not
      divide n and m/n = r_k mod p), read as scripts/census/gauss_descent/scan.py reads them; or
  (b) a prime = 5 mod 8 divides m^2 + n^2 to an odd power (G1Primes.lean; the test of z16/z16_summary.py).
A magic square with ratio m:n gives one with its partner (m+n):(m-n), halved when both are odd (partner_forms), and the
partner of the partner is m:n again, so a ratio is kept only if neither it nor its partner is excluded.
Output: i8_tierA.txt, the kept lines in list order (line number, m,n, label), then counts.  usage: i8_tierA.py [--write]"""
import sys, os, re
from math import gcd
from sympy import factorint
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('MSS_REPO', os.path.join(HERE, '..', '..', '..', '..'))
I2 = os.environ.get('I2_DIR', os.path.join(HERE, '..', 'i2'))
cl = {}
for l in open(os.path.join(REPO, 'scripts', 'census', 'g1_full', 'modp_classes.txt')):
    if l.startswith('#') or not l.strip(): continue
    a = l.split(); cl.setdefault(int(a[0]), set()).update(int(x) for x in a[1:])
assert sum(map(len, cl.values())) == 484
def in484(m, n): return any(n % p and (m * pow(n, -1, p)) % p in rs for p, rs in cl.items())
def bad5(m, n): return any(q % 8 == 5 and e % 2 for q, e in factorint(m * m + n * n).items())
def partner(m, n):
    a, b = m + n, m - n
    if a % 2 == 0 and b % 2 == 0: a, b = a // 2, b // 2
    return a, b
def excluded(m, n): return in484(m, n) or bad5(m, n)
rows = []
for k, l in enumerate(open(os.path.join(I2, 'i2_needgood_list.txt'))):
    if not l.strip() or l.startswith('#'): continue
    m, n = map(int, re.findall(r'\d+', l)[:2]); lab = l.split()[-1]
    rows.append((len(rows) + 1, m, n, lab))
out = ['I8 round 12: lines of i2_needgood_list.txt whose ratio and partner both pass the tier-A tests (484 classes; a prime '
       '= 5 mod 8 to an odd power in m^2 + n^2). Written by an AI model; not read by a person. Experiment, not counted; tier D.']
keep = []; cnt = {}
for j, m, n, lab in rows:
    pm, pn = partner(m, n)
    e = excluded(m, n); ep = excluded(pm, pn)
    a = (in484(m, n), bad5(m, n), in484(pm, pn), bad5(pm, pn))
    c = cnt.setdefault(lab, [0, 0, 0, 0, 0]); c[0] += 1
    c[1] += a[0]; c[2] += (not a[0]) and a[1]; c[3] += (not e) and ep
    if not e and not ep: keep.append((j, m, n, lab)); c[4] += 1
out.append('label: lines; in the 484 classes; else a 5 mod 8 prime to an odd power; passes itself but its partner does not; kept')
for lab in sorted(cnt): out.append('  %s: %s' % (lab, ' '.join(map(str, cnt[lab]))))
out.append('kept: %d of %d lines' % (len(keep), len(rows)))
out += ['%d %d,%d %s' % r for r in keep]
s = '\n'.join(out) + '\n'; f = os.path.join(HERE, 'i8_tierA.txt')
if '--write' in sys.argv: open(f, 'w').write(s)
else:
    sys.stdout.write(s)
    if os.path.exists(f): print('# matches' if open(f).read() == s else '# DIFFERS')
