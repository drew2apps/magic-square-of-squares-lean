# Written with Claude (an AI model). Tier D. Shape of T' (tau with core|ab| satisfying the A-side conditions).
# Claimed description: tau in T'  <=>  every prime of N(tau) is 1 mod 8  and  (r s (r^2 - s^2) / p) = 1 for every
# prime p of W(tau).  (Conditions at p | s1 s2 are automatic: ab = s1^2 or -s2^2 mod p.)  Checked against the
# definition on all fibres r <= 1000 (fibre data from fibdata.load, verified against own PARI on r <= 300 + sample).
import sys
sys.path.insert(0, '.')
from fibdata import load, fac
D = load(1000)
bad = 0; cnt = {}; tot = {}
for (r, s), F in D.items():
    PN = fac(F.N)
    WP = [p for p in F.cA if F.W % p == 0]          # primes of W (all = 1 mod 4, so all in cA)
    desc = all(p % 8 == 1 for p in PN) and all(pow(r * s * (r * r - s * s) % p, (p - 1) // 2, p) == 1 for p in WP)
    if desc != F.Tp: bad += 1
    b = (r - 1) // 100
    tot[b] = tot.get(b, 0) + 1; cnt[b] = cnt.get(b, 0) + F.Tp
print('fibres', len(D), "T'", sum(F.Tp for F in D.values()), 'description mismatches', bad)
for b in sorted(tot): print('r in (%d,%d]: %d of %d = %.2f%%' % (100 * b, 100 * b + 100, cnt[b], tot[b], 100 * cnt[b] / tot[b]))
# how many fibres have all primes of N = 1 mod 8 (first condition alone)
n1 = sum(1 for F in D.values() if all(p % 8 == 1 for p in fac(F.N)))
print('fibres with every prime of N = 1 mod 8:', n1, ' of which in T\':', sum(F.Tp for F in D.values()))
