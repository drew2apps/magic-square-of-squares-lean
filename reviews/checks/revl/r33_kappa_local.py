# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1); REV-B's cas.py is now read from ../revb. Not checked by a person.
# REV-L: r33 §4 local criterion. J: y^2 = x(x + 2bm^2)(x + 2bn^2), kappa04 = (2b, 2b, 1), kappa84 = (2b, 1, 2b).
# Claim: D_kappa(Q_p) nonempty at p = N (prime) iff ((m^2 - n^2)/p) = 1. Since m^2 = -n^2 mod p this is (2/p) = 1.
# Test with REV-B's local-point search (a found point proves solubility; a failed search is only evidence).
import sys, random, math, json
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'revb'))
from cas import pari, sqf, find_X_on_cover
rng = random.Random(int(sys.argv[1])); per = int(sys.argv[2]); out = open(sys.argv[3], 'w')
def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
cnt = {1: 0, 5: 0}
cands = []
for s in range(2, 160, 2):
    for r in range(1, 160, 2):
        p = r*r + s*s
        if math.gcd(r, s) == 1 and pari.isprime(p) and p % 8 in (1, 5): cands.append((p, r, s))
rng.shuffle(cands)
stats = {}
for (p, r, s) in cands:
    if cnt[p % 8] >= per: continue
    cnt[p % 8] += 1
    for tag, (m, n) in (('odd', (r + s, abs(r - s))), ('op', (max(r, s), min(r, s)))):
        b = m*m + n*n
        th = (0, -2*b*m*m, -2*b*n*n)
        crit = leg(m*m - n*n, p)
        for name, cl in (('k04', (2*b, 2*b, 1)), ('k84', (2*b, 1, 2*b))):
            c = tuple(sqf(x) for x in cl)
            X = find_X_on_cover(th, c, p, rng, tries=60000)
            sol = X is not None
            key = (p % 8, tag, name, crit, sol); stats[key] = stats.get(key, 0) + 1
            out.write(json.dumps({'p': p, 'r': r, 's': s, 'member': tag, 'cls': name, 'crit': crit, 'found_point': sol}) + '\n')
for k, v in sorted(stats.items()): print(k, v)
