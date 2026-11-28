# Written by an AI model (z21), not read by a person.  Independent recount of the tier-A filter of I8.
# A ratio is excluded at tier A if m/n mod p (p not dividing n) is one of the listed residues at p (modp_classes.txt,
# 484 lines "p r"), or a prime = 5 mod 8 divides m^2+n^2 to an odd power.  Kept: neither the ratio nor its partner
# (m+n):(m-n) (halved if both odd) is excluded.  My own trial-division factoring for the 5 mod 8 test.
import sys, json
from collections import Counter
cls = {}
for l in open(sys.argv[1]):
    a = l.split()
    if len(a) == 2: cls.setdefault(int(a[0]), set()).add(int(a[1]))
assert sum(len(v) for v in cls.values()) == 484, sum(len(v) for v in cls.values())

def odd5(N):
    # True if some prime q = 5 mod 8 divides N to an odd power (trial division up to sqrt, N < 10^10)
    q = 2
    while q * q <= N:
        if N % q == 0:
            e = 0
            while N % q == 0: N //= q; e += 1
            if q % 8 == 5 and e % 2: return True
        q += 1 if q == 2 else 2
    return N > 1 and N % 8 == 5

def in484(m, n):
    for p, rs in cls.items():
        if n % p == 0: continue
        if (m * pow(n, p - 2, p)) % p in rs: return True
    return False

def excl(m, n): return in484(m, n) or odd5(m * m + n * n)
def partner(m, n):
    a, b = m + n, m - n
    return (a // 2, b // 2) if a % 2 == 0 else (a, b)

rows = []
for l in open(sys.argv[2]):
    if not l.strip() or l.startswith('#'): continue
    r, lab = l.split()
    m, n = map(int, r.split(','))
    rows.append((m, n, lab))
kept = []
for k, (m, n, lab) in enumerate(rows, 1):
    if not excl(m, n) and not excl(*partner(m, n)): kept.append((k, m, n, lab))
print(len(rows), 'lines;', len(kept), 'kept;', Counter(l for _, _, _, l in kept))
print('distinct ratios kept', len(set((m, n) for _, m, n, _ in kept)))
with open(sys.argv[3], 'w') as f:
    for k, m, n, lab in kept: f.write('%d %d,%d %s\n' % (k, m, n, lab))
