"""Written by an AI model (z48), not read by a person.
Cross-check z48_local.passes against (a) z42's independent enumeration test (z42/z42_local.py, Odd + status, all
primitive (u, v) mod p^N), (b) the reviewed laws LL-3, LL-5, LL-7 (z42: hold) on random ratios."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[1])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, random, time
_Z42 = _os.environ.get('Z42_DIR', str(_REPO / 'reviews' / 'referee_z42'))   # z42's z42_local.py (not in the tree)
sys.path.insert(0, _Z42)
from math import gcd
from z48_local import passes, TAUP, TAUM
import z42_local as Z
random.seed(4801)
t0 = time.time()
# (b) laws at 3, 5, 7
bad = 0; cnt = 0
for _ in range(3000):
    m = random.randrange(-10**7, 10**7); n = random.randrange(1, 10**7)
    if gcd(m, n) != 1 or m*n*(m*m - n*n) == 0: continue
    cnt += 1
    for d in (TAUP, TAUM):
        if passes(m, n, d, 3) is not True: bad += 1
        if passes(m, n, d, 5) != ((m*m + n*n) % 25 == 0): bad += 1
        if passes(m, n, d, 7) != ((m*m - n*n) % 7 == 0): bad += 1
# force more 25 | m^2+n^2 and 5 || m^2+n^2 cases
for _ in range(1500):
    n = random.randrange(1, 10**6); r = random.choice([2, 3, 7, 18, 57, 68])  # roots of x^2+1 mod 5, 25, 125
    m = r*n + 5*random.randrange(-10**5, 10**5)
    if gcd(m, n) != 1 or m*n*(m*m - n*n) == 0: continue
    cnt += 1
    if passes(m, n, TAUP, 5) != ((m*m + n*n) % 25 == 0): bad += 1
print('laws LL-3, LL-5, LL-7 vs z48_local: %d ratios, %d disagreements' % (cnt, bad))
# (a) z42 enumeration
agree = und = dis = 0
for p, N, K in ((5, 2, 60), (13, 2, 40), (17, 2, 40), (11, 2, 40), (19, 2, 30), (29, 1, 60), (37, 1, 60)):
    L = Z.Odd(p, N); M = p**N; pairs = Z.primitive_pairs(p, N)
    for _ in range(K):
        m0 = random.randrange(M); n0 = random.randrange(M)
        if m0 % p == 0 and n0 % p == 0: continue
        obs = [Z.disc_obs(L, m0, n0, u, v) for (u, v) in pairs]
        for d in (TAUP, TAUM):
            s = Z.status(obs, tuple(L.rat(x) for x in d))
            # z48 on a lift: the z42 verdict (if decided) holds for every lift
            mine = passes(m0 + M*random.randrange(1, 1000), n0 + M*random.randrange(1, 1000), d, p)
            if s == '?': und += 1
            elif (s == 'pass') == mine: agree += 1
            else: dis += 1; print('DISAGREE', p, N, m0, n0, d, s, mine)
print('z42 enumeration vs z48_local: agree %d, z42 undecided %d, disagree %d' % (agree, und, dis))
print('time %.1f s' % (time.time() - t0))
print('# matches' if bad == 0 and dis == 0 else '# DIFFERS')
