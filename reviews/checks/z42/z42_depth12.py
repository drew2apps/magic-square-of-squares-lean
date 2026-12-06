"""z42: is the repository's test at 2 (tuple_descent.Local(forms, 2, 12)) equal to the exact allowed set (z42's
enumeration modulo 32, every class decided) also at ratios with large 2-adic valuations of m, n, m - n, m + n?
Written by an AI model (z42), not read by a person.  Experiment.  Reads repository code (int16, unchanged)."""
import sys, os, random
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(REPO, 'scripts', 'census', 'cover_descent'))
import tuple_descent as TD
import z42_local as Z
from itertools import product

D = (1, 2, 3, 6)
L = Z.Two(5); UV = Z.primitive_pairs(2, 5)
def exact(m, n):
    obs = set(Z.disc_obs(L, m % 32, n % 32, u, v) for u, v in UV)
    out = set()
    for t in product(D, repeat=4):
        s = Z.status(obs, tuple(L.rat(d) for d in t)); assert s != '?'
        if s == 'pass': out.add(t)
    return out
def repo(m, n, K=12):
    forms = TD.magic(m, n)[0]; loc = TD.Local(forms, 2, K); al = loc.allowed()
    lab = {loc.dlabel(d): d for d in D}
    return {tuple(lab[x] for x in t) for t in al if all(x in lab for x in t)}, len(al)

rnd = random.Random(12)
cases = []
for a in range(0, 31):
    for _ in range(3):
        k = rnd.randrange(1, 10**4) | 1; n = rnd.randrange(1, 10**4) | 1
        cases += [(2**a * k, n), (n, 2**a * k)]
        # m, n odd with m - n or m + n divisible by 2^a
        if a >= 1:
            x = rnd.randrange(1, 10**4) | 1; cases += [(x + 2**a * k, x), (2**a * k - x, x) if 2**a * k > x else (x, 2**a * k + x)]
for _ in range(200): cases.append((rnd.randrange(1, 10**7), rnd.randrange(1, 10**7)))
tot = eq = 0; sup = []
for m, n in cases:
    if gcd(m, n) != 1 or m == n or m <= 0 or n <= 0: continue
    e = exact(m, n); r, nr = repo(m, n)
    tot += 1; eq += (r == e)
    if r != e: sup.append((m, n, len(e), len(r), e <= r))
print('repository depth-12 test at 2 against the exact set: %d ratios, equal %d' % (tot, eq))
for x in sup[:15]: print('  differs: m=%d n=%d exact %d tuples, repository %d, exact subset of repository: %s' % x)
print('# matches' if eq == tot else '# DIFFERS'); sys.exit(0 if eq == tot else 1)
