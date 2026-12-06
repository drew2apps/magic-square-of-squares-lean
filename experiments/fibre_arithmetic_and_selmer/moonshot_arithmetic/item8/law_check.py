# Written by an AI model (ms), not read by a person.
# The local law L5 [I25: = Result 1b's law, IsMSS.edge_norm] (every prime q = 5 mod 8 divides m^2 + n^2 to an even power) on (a) the extended census rows,
# (b) all coprime ratios n < m <= X (exact counts), compared with C X^2 / sqrt(log X).
import sys, math, csv
from sympy import factorint
def law(m, n):
    S = m*m + n*n
    for q, e in factorint(S).items():
        if q % 8 == 5 and e % 2: return False
    return True
rows = [l.split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parents[4] / 'experiments' / 'census_extended' / 'extended_table' / 'CENSUS_EXTENDED.tsv') if l[0].isdigit()]
viol = [(int(r[0]), int(r[1]), r[2]) for r in rows if not law(int(r[0]), int(r[1]))]
print("extended census rows:", len(rows), " violating L5:", len(viol), viol[:5])
# exact proportion among coprime ratios (sieve over m^2+n^2 via factorint is slow; use a smallest-prime-factor table)
X = int(sys.argv[1])
N = 2*X*X + 1
spf = list(range(N)) if N < 3*10**7 else None
if spf:
    for p in range(2, int(N**0.5) + 1):
        if spf[p] == p:
            for k in range(p*p, N, p):
                if spf[k] == k: spf[k] = p
def law_fast(S):
    while S > 1:
        p = spf[S]; e = 0
        while S % p == 0: S //= p; e += 1
        if p % 8 == 5 and e % 2: return False
    return True
cnt = tot = 0; checkpoints = {}
for m in range(2, X + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1: continue
        tot += 1
        if law_fast(m*m + n*n): cnt += 1
    if m in (X//8, X//4, X//2, X):
        checkpoints[m] = (cnt, tot)
for m, (c, t) in sorted(checkpoints.items()):
    print("X = %6d: coprime ratios %9d, satisfying L5 %8d, proportion %.4f, proportion*sqrt(log X) %.4f" % (m, t, c, c/t, c/t*math.sqrt(math.log(m))))
