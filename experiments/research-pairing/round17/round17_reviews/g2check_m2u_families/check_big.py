"""Written by an AI model, not read by a person.

check_big.py (reviewer g2check): the inequalities of G2-K, G2-6, G2-9 and the range G2-5 at large and extreme
ratios (r up to 10^6): 60 random pairs with 10^3 < r <= 10^6 (seed 17), s = 1 and s = r - 1 at r = 10^3..10^6,
and the convergents of 1 + sqrt 2 up to r = 195025.  Per curve: K < 48 / 24; numerator bound; hhat >= the bound of
G2-6; alpha = hhat(sigma') - mult log k inside [0, log(2)/3 + 1e-9] (sq), [0, log 2) (tw); the criterion of G2-8
with W_p = 0 for p = 3: 9 (log e3 - Binf) > q0^2 hhat(sigma)  (it is what G2-9 asserts for r >= 24, resp. needs
|d||n|k^(1/9) > 1025 on the twice-square type).
Heights at 57 digits (ellheight inside a GP closure; a Python-level cypari2 call works at 64 bits).
Run: python3 -I check_big.py (needs cypari2; about 1 minute).  Last line # matches / # DIFFERS.
"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log
from check_common import *
pari.default('realprecision', 57)
_hgt = pari('(a,P)->ellheight(ellinit(a),P)')     # inside a GP closure: 57 digits (a Python-level call uses 64 bits)
rnd = random.Random(17)
L = []
while len(L) < 60:
    r = rnd.randint(1001, 10 ** 6); s = rnd.randint(1, r - 1)
    if is_pair(r, s): L.append((r, s))
for r in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    L += [(r, 1), (r, r - 1), (r + 1, 2), (r, 3)]
a, b = 2, 1
while a < 200000:
    L.append((a, b)); a, b = 2 * a + b, a
L = [p for p in L if is_pair(*p)]
ok = True
for typ, thr, cst, mult, q0, top in (('sq', 48, 7.896, 1, 2, log(2) / 3 + 1e-9), ('tw', 24, 20.72, 2, 4, log(2))):
    Kmin = 9e9; Kmax = 0; amin = 9e9; amax = -9e9; crit_fail = []; n = 0; gap = 9e9
    for (r, s) in L:
        d = setup(r, s, typ); k = d['k']
        B, U, j = silverman_BU(d['ainv'])
        hG = _hgt(d['ainv'], pari(list(d['Gp'])))
        al = pari('(h,k,c)->h-c*log(k)')(hG, k, mult)
        hh = float(hG); Lk = log(k)
        K = (B + U + 2 * log(d['c'])) / hh
        n += 1; Kmin = min(Kmin, K); Kmax = max(Kmax, K)
        amin = min(amin, float(al)); amax = max(amax, float(al))
        if typ == 'tw': gap = min(gap, float(pari('(a)->log(2)-a')(al)))
        if not (K < thr and B + U + 2 * log(d['c']) <= 37 * Lk + cst and hh >= mult * Lk - (2.640 + biglog(j) / 4) / 16 and
                -1e-12 <= float(al) <= top):
            ok = False; print('VIOLATION', typ, r, s, K, float(al))
        if r >= 24:
            _, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            e3, _n = e3_of(Em)
            hs = hh if typ == 'sq' else hh / 4
            if not 9 * (log(e3) - Binf(Em)) > q0 * q0 * hs:
                crit_fail.append((r, s))
    print('%s: %d curves, r up to 10^6; K in [%.3f, %.3f]; alpha in [%.3e, %.9f]%s; p = 3 criterion with W = 0 fails at %s'
          % (typ, n, Kmin, Kmax, amin, amax, '' if typ == 'sq' else ' (least log 2 - alpha\' = %.3e)' % gap, crit_fail))
    if typ == 'sq' and crit_fail: ok = False
print('# matches' if ok else '# DIFFERS')
