# Written with Claude (an AI model), 6 December 2026 (UTC), research round r28 (source `r28_wall/corollary/corollary.py`); copied into the repository by
# INT31 for release 0.9.1; its second argument is now the programs folder (it was <r27>, whose item2/ held the programs and which held census425.txt). Not checked by a person.
"""r28 (AI-written, unreviewed): the corollary of PROOF.md (Theorem B) to the census congruence tests.
1. Lists the census pairs (r27 census425.txt) that lie in the family F, with the Theorem B value and both pairing programs.
2. The tier-A tests on a ratio m:n, copied from the repository's gen_census1000.py `closed` (484 classes at 34 primes,
   cond8, cond32, a prime 5 mod 8 dividing m^2+n^2 exactly once) plus IsMSS.edge_norm (m^2+n^2 a square mod 7, 17,
   31, 47; every prime 5 mod 8 to an even power).
3. Finds a Gaussian prime alpha = a + bi with a = 1, b = 0 (mod 8M), M the product of the 34 primes, 0 < b < a, and
   for each seed pi0 = r0 + i s0 (census pair in F with y = 4 mod 8) lists the first exponents k with pi0*alpha^k in
   the same octant as pi0, checking that the ratio passes every tier-A test and lies in F.
Usage: python3 -I corollary.py <repo> <r27dir> KMAX [nopair]"""
import sys, os, math, random
repo, r27 = sys.argv[1], sys.argv[2]; KMAX = int(sys.argv[3]); nopair = len(sys.argv) > 4
G = os.path.join(repo, 'scripts/census/g1_full')
table = {}
for line in open(os.path.join(G, 'modp_classes.txt')):
    p, r = map(int, line.split()); table.setdefault(p, set()).add(r)
primes = sorted(table)
five = [5, 13, 29, 37, 53, 61, 109, 149, 157, 173, 181, 269, 373, 541, 557, 701, 773, 3461, 12277]
def cond8(a, b): return (a % 4 == 2 and b % 2 == 1) or (b % 4 == 2 and a % 2 == 1)
def cond32(a, b): return ((a % 8 in (1, 7)) and (b % 8 in (3, 5))) or ((a % 8 in (3, 5)) and (b % 8 in (1, 7)))
def census_closed(m, n):        # verbatim logic of gen_census1000.closed
    for p in primes:
        if n % p and (m * pow(n, p - 2, p)) % p in table[p]: return True
    if cond8(m, n) or cond32(m, n): return True
    s = m * m + n * n
    return any(s % p == 0 and s % (p * p) != 0 and n % p != 0 for p in five)
def edge_norm_ok(m, n, fac):
    s = m*m + n*n
    if not all(pow(s % p, (p - 1)//2, p) in (0, 1) for p in (7, 17, 31, 47)): return False
    return all(e % 2 == 0 for p, e in fac.items() if p % 8 == 5)
import cypari2; pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def factor_known(N, known):
    f = {}
    for q in known:
        while N % q == 0: N //= q; f[q] = f.get(q, 0) + 1
    if N > 1:
        F = pari.factor(N)
        for q, e in zip(F[0], F[1]): f[int(q)] = f.get(int(q), 0) + int(e)
    return f
def quartic2(p): return 1 if pow(2, (p - 1)//4, p) == 1 else -1
def theoremB(fac):
    v = 1
    for p, e in fac.items(): v *= quartic2(p) ** e
    return v
def in_F(r, s, fac):
    N = r*r + s*s
    return r % 2 == 1 and s % 4 == 0 and math.gcd(r, s) == 1 and math.isqrt(N)**2 != N and all(p % 8 == 1 for p in fac)
# ---- 1. census pairs in F
rows = [tuple(map(int, l.split()[:2])) for l in open(os.path.join(r27, 'census425.txt')) if l.strip()]
if not nopair:
    sys.path.insert(0, repo + '/scripts/census/g1_full'); sys.path.insert(0, r27)
    import compare as CMP
    RS = CMP.RS; RI = RS.RI
    from cassels_own import pairing as own_pairing
seeds = []; nF = n4 = n4p = 0
print('# 1. census pairs in F (m, n odd; every prime of N = (m^2+n^2)/2 is 1 mod 8; N not a square)')
for m, n in rows:
    if m % 2 == 0 or n % 2 == 0: continue
    N = (m*m + n*n)//2; fac = factor_known(N, [])
    r, s = (m + n)//2, (m - n)//2
    if r % 2 == 0: r, s = s, r
    s = abs(s)
    if not in_F(r, s, fac): continue
    nF += 1; val = theoremB(fac); n4 += val == -1
    isprime = len(fac) == 1 and list(fac.values())[0] == 1; n4p += val == -1 and isprime
    extra = ''
    if not nopair:
        b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]; cls = (1, RI.sqfree_part(2*b))
        try: rp = RS.DFull(es, cls).pairing((N, 1))[0]
        except AssertionError: rp = 'F'
        extra = 'repo %s own %s' % (rp, own_pairing(m, n, (N, 1), seed=1))
    print(m, n, 'r', r, 's', s, 's%8', s % 8, 'N', '*'.join('%d^%d' % kv for kv in sorted(fac.items())),
          'prime' if isprime else '', 'TheoremB', val, extra, 'tierA_pass', not census_closed(m, n) and edge_norm_ok(m, n, factor_known(m*m+n*n, [])))
    if val == -1 and isprime: seeds.append((r, s, N))
print('# census pairs in F:', nF, '; Theorem B value -1:', n4, '; of those with N prime:', n4p)
# ---- 2/3. alpha and the infinite families
M = 1
for p in primes: M *= p
L = 8 * M
j = 1
while True:
    a, b = 1 + L * j, L
    if pari.isprime(a*a + b*b): break
    j += 1
q = a*a + b*b
print('# alpha = a + bi with a = 1 + 8M*%d, b = 8M; q = N(alpha) prime (PARI isprime), %d digits, q mod 16 = %d' % (j, len(str(q)), q % 16))
for r0, s0, N0 in seeds:
    m0, n0 = r0 + s0, abs(r0 - s0); upper = s0 > r0
    x, y = r0, s0; found = []
    for k in range(1, KMAX + 1):
        x, y = x*a - y*b, x*b + y*a
        if x <= 0 or y <= 0 or ((y > x) != upper): continue
        m, n = x + y, abs(x - y)
        fac = {N0: 1, q: k} if N0 != q else None
        assert x*x + y*y == N0 * q**k
        ok = (math.gcd(x, y) == 1 and x % 2 == 1 and y % 8 == 4 and m % (8*M) == m0 % (8*M) and n % (8*M) == n0 % (8*M)
              and not census_closed(m, n) and edge_norm_ok(m, n, {**{2: 1}, **fac}) and in_F(x, y, fac) and theoremB(fac) == -1)
        found.append((k, ok, len(str(m))))
    print('seed', m0, n0, '(r0, s0) =', (r0, s0), 'k in the octant (k, all checks, digits of m):', found)
