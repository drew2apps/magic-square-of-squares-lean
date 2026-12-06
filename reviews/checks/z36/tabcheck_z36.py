# Written by an AI model (z36), not read by a person.
# Broader check of the l6 tables against the repository's exact local test (exact_local.allowed_at via z16_five),
# at good residues of EVERY table prime 11..PMAX (p = 1 and p = 3 mod 4), several random lifts (m, n) per residue.
import sys, random, time
from math import gcd
from pathlib import Path   # integrator (run 15): repository root relative to this file
REPO = str(Path(__file__).resolve().parents[3])
sys.path.insert(0, REPO + '/experiments/local_laws_and_pairings/good_prime_mechanism')
sys.path.insert(0, REPO + '/reviews/checks/z16')
import good_model as GM
import z16_five as Z
X = Z.X
tabfile, taus, PMAX, PER, LIFTS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
taus = [tuple(int(x) for x in t.split(',')) for t in taus.split(';')]
T = {}
for l in open(tabfile):
    if l[0] == '#': continue
    w = [int(x) for x in l.split()]; T[w[0]] = set(w[2:])
rnd = random.Random(36)
stats = {}; bad = []
t0 = time.time()
for p in sorted(T):
    if p == 7 or p > PMAX: continue
    good = [int(r) for r in GM.good_residues(p)]
    rs = good if len(good) <= PER else rnd.sample(good, PER)
    for r in rs:
        for _ in range(LIFTS):
            while True:
                n = rnd.randrange(1, 10**6)
                if n % p == 0: continue
                m = (r * n) % p + p * rnd.randrange(1, 10**6)
                if gcd(m, n) == 1 and m != n: break
            forms = Z.TD.magic(m, n)[0]
            L, al = X.allowed_at(forms, p)
            for tau in taus:
                ex = tuple(L.dlabel(d) for d in tau) in al
                tb = r in T[p]
                key = (p % 4, ex, tb); stats[key] = stats.get(key, 0) + 1
                if ex != tb: bad.append((p, r, m, n, tau, ex, tb))
print('table', Path(tabfile).name, 'primes 11..%d, up to %d good residues per prime, %d lifts each, taus %s' % (PMAX, PER, LIFTS, taus))
for k in sorted(stats): print('  p mod 4 = %d, exact_local allows = %s, table keeps = %s: %d' % (k[0], k[1], k[2], stats[k]))
print('  disagreements: %d %s' % (len(bad), bad[:5]))
# integrator (run 15): the run time is not printed (outputs are compared byte for byte); a failing exit on a disagreement
print('# z36 tabcheck: OK' if not bad else '# z36 tabcheck: FAIL')
sys.exit(1 if bad else 0)
