# Written with Claude (an AI model), 6 December 2026 (UTC), research round r29 (source `r29/density/density.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r29 (AI-written, unreviewed): what share of the ratios that pass every tier-A test does Theorem B (and B') close?
Enumerates m > n > 0 coprime, m <= H (both parities; opposite-parity ratios are reported as group OP,
which Theorem B does not cover); tier-A = not gen_census1000.closed and IsMSS.edge_norm
(logic copied verbatim in r28 corollary.py, re-copied here). For each survivor: N = (m^2+n^2)/2 = r^2+s^2,
in F (every prime 1 mod 8, N not a square) and s = 4 mod 8 => closed by Theorem B; group E with (d/p)=1 for every
p = 5 mod 8 and Theorem B' sign -1 => closed by Theorem B' (needs s0 in Sel^2, observed equivalent to that test).
Usage: python3 -I density.py <repo> H NPROC out.txt"""
import sys, os, math
from multiprocessing import Pool
repo, H, NP, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
G = os.path.join(repo, 'scripts/census/g1_full')
table = {}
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
def factor(N):
    import cypari2
    global pari
    try: pari
    except NameError: pari = cypari2.Pari()
    F = pari.factor(N); return {int(q): int(e) for q, e in zip(F[0], F[1])}
def leg(a, p): a %= p; return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)
def q2(p): return 1 if pow(2, (p - 1)//4, p) == 1 else -1
def work(m):
    out = []
    for n in range(1, m):
        if math.gcd(m, n) != 1 or census_closed(m, n): continue
        b = m*m + n*n
        if not all(pow(b % p, (p - 1)//2, p) in (0, 1) for p in (7, 17, 31, 47)): continue
        if (m + n) % 2:                                                         # opposite parity
            fac = factor(b)
            if any(e % 2 for p, e in fac.items() if p % 8 == 5): continue
            sq = math.isqrt(b)**2 == b or (b % 2 == 0 and math.isqrt(b//2)**2 == b//2)
            out.append((m, n, 'OP', sq, 0, -1)); continue
        N = b // 2; fac = factor(N)
        if any(e % 2 for p, e in fac.items() if p % 8 == 5): continue          # edge_norm P5 clause
        r, s = (m + n)//2, (m - n)//2
        if r % 2 == 0: r, s = s, r
        sq = math.isqrt(N)**2 == N
        d = 1
        for p, e in fac.items():
            if e % 2: d *= p
        Q = 1
        for p, e in fac.items():
            if p % 8 == 1: Q *= q2(p) ** e
        inF = all(p % 8 == 1 for p in fac) and not sq
        okE = (not sq) and all(leg(d, p) == 1 for p in fac if p % 8 == 5)
        out.append((m, n, inF, okE, Q, s % 8))
    return out
if __name__ == '__main__':
    with Pool(NP) as P: res = [x for L in P.imap_unordered(work, range(2, H + 1), chunksize=8) for x in L]
    res.sort()
    with open(OUT, 'w') as f:
        for x in res: print(*x, file=f)
        for h in sorted({H // 8, H // 4, H // 2, H}):
            R = [x for x in res if x[0] <= h and x[2] != 'OP']; T = len(R)
            OP = [x for x in res if x[0] <= h and x[2] == 'OP']; OPns = [x for x in OP if not x[3]]
            print('H', h, 'opposite-parity survivors', len(OP), 'non-square', len(OPns), file=f)
            B = sum(1 for x in R if x[2] and x[4] == -1); Bp = sum(1 for x in R if x[3] and x[4] == -1)
            Fn = sum(1 for x in R if x[2]); En = sum(1 for x in R if x[3])
            print('H', h, 'tierA_survivors', T, 'in_F', Fn, 'closed_by_B', B, 'share %.4f' % (B / T),
                  '| s0-Selmer (F or E, criterion)', En, 'closed_by_B_or_Bprime', Bp, 'share %.4f' % (Bp / T), file=f)
