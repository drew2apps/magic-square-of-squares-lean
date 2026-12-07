# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/recount/sample_tierA.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r30 (AI-written, unreviewed): random tier-A both-odd survivors with LO <= m < HI (N = (m^2+n^2)/2 not a square), with
their opposite-parity partners tested by the same tier-A code; writes rows in the format of r29 density.py
(both-odd row: m n inF okE Q s%8; OP row: m n OP is_square 0 -1) so recount.py can read them.
Tier-A logic copied from r29 density.py (itself copied from gen_census1000.closed + IsMSS.edge_norm).
Usage: python3 -I sample_tierA.py <repo> LO HI COUNT SEED out.txt"""
import sys, os, math, random
repo = sys.argv[1]; LO, HI, COUNT, SEED = map(int, sys.argv[2:6])
G = os.path.join(repo, 'scripts/census/g1_full'); table = {}
for line in open(os.path.join(G, 'modp_classes.txt')):
    p, r = map(int, line.split()); table.setdefault(p, set()).add(r)
primes = sorted(table)
five = [5, 13, 29, 37, 53, 61, 109, 149, 157, 173, 181, 269, 373, 541, 557, 701, 773, 3461, 12277]
def cond8(a, b): return (a % 4 == 2 and b % 2 == 1) or (b % 4 == 2 and a % 2 == 1)
def cond32(a, b): return ((a % 8 in (1, 7)) and (b % 8 in (3, 5))) or ((a % 8 in (3, 5)) and (b % 8 in (1, 7)))
def census_closed(m, n):
    for p in primes:
        if n % p and (m * pow(n, p - 2, p)) % p in table[p]: return True
    if cond8(m, n) or cond32(m, n): return True
    s = m * m + n * n
    return any(s % p == 0 and s % (p * p) != 0 and n % p != 0 for p in five)
import cypari2; pari = cypari2.Pari()
def factor(N):
    F = pari.factor(N); return {int(q): int(e) for q, e in zip(F[0], F[1])}
def tierA(m, n):
    if math.gcd(m, n) != 1 or census_closed(m, n): return False
    b = m*m + n*n
    if not all(pow(b % p, (p - 1)//2, p) in (0, 1) for p in (7, 17, 31, 47)): return False
    fac = factor(b if (m + n) % 2 else b // 2)
    return not any(e % 2 for p, e in fac.items() if p % 8 == 5)
rng = random.Random(SEED); rows = []; tried = 0; bad_partner = 0
while len(rows) < COUNT:
    m = rng.randrange(LO, HI) | 1; n = rng.randrange(1, m, 2); tried += 1
    if not tierA(m, n): continue
    N = (m*m + n*n)//2
    if math.isqrt(N)**2 == N: continue
    R, S = (m + n)//2, (m - n)//2
    if R < S: R, S = S, R
    if not tierA(R, S): bad_partner += 1; continue
    rows.append((m, n, R, S))
with open(sys.argv[6], 'w') as f:
    for m, n, R, S in rows:
        print(m, n, 'NA', 'NA', 0, (min((m+n)//2, (m-n)//2) if ((m+n)//2) % 2 == 0 else (m-n)//2) % 8, file=f)
        print(R, S, 'OP', 'False', 0, -1, file=f)
    print('H sampled', len(rows), 'tried', tried, 'partner_failed_tierA', bad_partner, file=f)
