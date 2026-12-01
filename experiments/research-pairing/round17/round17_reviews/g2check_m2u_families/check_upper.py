"""Written by an AI model, not read by a person.

check_upper.py (reviewer g2check): a numerical look at a PROVABLE replacement for the upper half of G2-5
(reviewer's proposal, finding 3 of REVIEW_G2.md; a sketch, not a proof).  For Q = 4 sigma' (in E0 at every prime,
on the reduced minimal model) the lower side of Silverman's archimedean bound as Cremona-Prickett-Siksek quote it
(Theorem 15: log max(1,|x|) - lambda >= -(1/6) log+|Delta| - (1/6) log+|j| - log+|b2/12| - log 2* - 2.14) gives
    16 hhat(sigma') = hhat(Q) <= h(x'(Q)) + log|Delta_min|/6 + log(j)/6 + log 2 + 2.14 =: U16.
Printed: the least U16 - 16 hhat (must be >= 0), and the largest of (U16/16)/log k and of U16/16 - c log k for the
slopes c = 1.28 (sq), 2.30 (tw), on every 3rd pair with 24 <= r <= 150 and 60 pairs up to r = 10^5.
Heights: PARI ellheight called from Python (64-bit precision).  Run: python3 -I check_upper.py.  Last line # matches / # DIFFERS.
"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log
from check_common import *
prs = [(r, s) for r in range(24, 151) for s in range(1, r) if is_pair(r, s)][::3]
rnd = random.Random(3)
while len(prs) < 1600:
    r = rnd.randint(151, 10 ** 5); s = rnd.choice([1, 2, r - 1, rnd.randint(1, r - 1)])
    if is_pair(r, s): prs.append((r, s))
ok = True
for typ, mult, slope in (('sq', 1, 1.28), ('tw', 2, 2.30)):
    least = 9e9; rat = 0; off = -9e9; n = 0
    for (r, s) in prs:
        d = setup(r, s, typ)
        E, Em, (Gm,), ch = minimal(d['ainv'], [d['Gp']])
        hh = float(pari.ellheight(Em, Gm))
        Q = pari.ellmul(Em, Gm, 4)
        j = to_fr(Em[12])
        U16 = naive_h(to_fr(Q[0])) + float(pari.log(pari.abs(Em.disc()) * pari('1.'))) / 6 + biglog(j) / 6 + log(2) + 2.14
        least = min(least, U16 - 16 * hh); n += 1
        rat = max(rat, U16 / 16 / log(d['k'])); off = max(off, U16 / 16 - slope * log(d['k']))
    print('%s: %d curves; least U16 - 16 hhat = %.3f; largest (U16/16)/log k = %.4f; largest U16/16 - %.2f log k = %.3f'
          % (typ, n, least, rat, slope, off))
    if least < 0: ok = False
print('# matches' if ok else '# DIFFERS')
