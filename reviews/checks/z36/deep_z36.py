# Written by an AI model (z36), not read by a person.
# Targeted test of l6_classes' rule at deep valuations (random lifts rarely reach them):
#   at 2: tau passes the repository's test iff 4 | m;  at 5: passes iff 25 | m^2 + n^2  (n < m coprime, non-degenerate).
import sys, random
from math import gcd, isqrt
from pathlib import Path   # integrator (run 15): path relative to this file instead of the reviewer's absolute path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'experiments' / 'local_laws_and_pairings' / 'tau_els_sieve'))
import l6_exact as E
rnd = random.Random(3636)
TAUS = [(2, 1, 1, 7), (2, 1, 14, 2)]
def sqrtm1(N, p):
    r = 7 if p == 5 else None
    k = 2
    while 5 ** k < N: k += 1
    M = 5 ** (k + 2)
    for _ in range(60): r = (r - (r * r + 1) * pow(2 * r, -1, M)) % M
    return r % N
def lift(kind, j, p):
    N = p ** j
    while True:
        n = rnd.randrange(1, 10 ** 12); m = rnd.randrange(1, 10 ** 12)
        if kind == 'm0': m = N * rnd.randrange(1, 10 ** 12 // N)
        elif kind == 'n0': n = N * rnd.randrange(1, 10 ** 12 // N)
        elif kind == 'm-n': m = n + N * rnd.randrange(1, 10 ** 12 // N)
        elif kind == 'm+n': m = (-n) % N + N * rnd.randrange(1, 10 ** 12 // N)
        elif kind == 'i':
            if n % p == 0: continue
            m = (sqrtm1(N, p) * n) % N + N * rnd.randrange(1, 10 ** 12 // N)
        if m <= n or gcd(m, n) != 1 or E.degenerate(m, n): continue
        return m, n
bad = 0; tot = 0
for p, kinds, J in ((5, ['m0', 'n0', 'm-n', 'm+n', 'i'], range(1, 11)), (2, ['m0', 'n0', 'm-n', 'm+n'], range(1, 17))):
    for kind in kinds:
        row = []
        for j in J:
            res = set()
            for _ in range(3):
                m, n = lift(kind, j, p)
                forms = E.Z.TD.magic(m, n)[0]
                L, al = E.X.allowed_at(forms, p)
                for tau in TAUS:
                    got = tuple(L.dlabel(d) for d in tau) in al
                    rule = (m % 4 == 0) if p == 2 else ((m * m + n * n) % 25 == 0)
                    tot += 1; bad += got != rule
                    res.add((got, rule))
            row.append('%d:%s' % (j, ''.join(('P' if g else 'x') + ('' if g == r else '!') for g, r in sorted(res))))
        print('p=%d %-4s (valuation >= j of the named quantity): %s' % (p, kind, ' '.join(row)))
print('cases %d, disagreements with the rule %d' % (tot, bad))
# integrator (run 15): a failing exit on a disagreement (the rule is SAMPLED here, not proved)
print('# z36 deep: OK' if bad == 0 else '# z36 deep: FAIL')
sys.exit(1 if bad else 0)
