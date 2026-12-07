# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Independent checks for Corollary 3: the prime q, the seeds, tier-A tests on the seeds, a few family members.
import sys, math, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
repo = sys.argv[1]
table = {}
for line in open(repo + '/scripts/census/g1_full/modp_classes.txt'):
    p, r = map(int, line.split()); table.setdefault(p, set()).add(r)
primes = sorted(table)
print('number of primes', len(primes), 'classes', sum(len(v) for v in table.values()))
five = [5, 13, 29, 37, 53, 61, 109, 149, 157, 173, 181, 269, 373, 541, 557, 701, 773, 3461, 12277]
def cond8(a, b): return (a % 4 == 2 and b % 2 == 1) or (b % 4 == 2 and a % 2 == 1)
def cond32(a, b): return ((a % 8 in (1, 7)) and (b % 8 in (3, 5))) or ((a % 8 in (3, 5)) and (b % 8 in (1, 7)))
def closed(m, n):
    for p in primes:
        if n % p and (m * pow(n, p - 2, p)) % p in table[p]: return True
    if cond8(m, n) or cond32(m, n): return True
    s = m * m + n * n
    return any(s % p == 0 and s % (p * p) != 0 and n % p != 0 for p in five)
def edge_norm(m, n):
    s = m*m + n*n
    sq = all(any((x*x - s) % p == 0 for x in range(p)) for p in (7, 17, 31, 47))
    fac = {int(p): int(e) for p, e in zip(*pari.factor(s))}
    p5 = all(e % 2 == 0 for p, e in fac.items() if p % 8 == 5)
    return sq and p5
# symmetry of the class table
for p in primes:
    T = table[p]
    assert 0 not in T
    assert all((-r) % p in T for r in T), ('not closed under -r', p)
    assert all(pow(r, p - 2, p) in T for r in T), ('not closed under 1/r', p)
print('class table: 0 in no class; closed under r -> -r and r -> 1/r: OK')
M = 1
for p in primes: M *= p
A = 1 + 187 * 8 * M; B = 8 * M
q = A*A + B*B
print('digits of q', len(str(q)), 'q mod 16', q % 16, 'q mod 8', q % 8, '0<B<A', 0 < B < A)
t0 = time.time(); print('isprime (BPSW+APRCL? flag 0):', int(pari.isprime(q)), round(time.time()-t0, 1), 's')
t0 = time.time()
cert = pari.primecert(q)
print('primecert (ECPP) produced:', len(cert) if str(cert.type()) == 't_VEC' else cert, 'steps;',
      'primecertisvalid:', int(pari.primecertisvalid(cert)), round(time.time()-t0, 1), 's')
seeds = [(377,337),(393,287),(493,123),(527,343),(557,357),(563,235),(571,381),(581,275),(581,285),(595,533),(751,359),(961,119),(971,51)]
comp = [(521,95),(675,101),(755,91),(779,301),(795,157),(805,227),(981,301)]
# census list: the 425 exceptions of closed() with m <= 1000 (recomputed here)
exc = [(m, n) for m in range(2, 1001) for n in range(1, m) if math.gcd(m, n) == 1 and not closed(m, n)]
print('census exceptions recomputed:', len(exc))
F = []
for (m, n) in exc:
    if (m - n) % 2: continue
    N = (m*m + n*n)//2
    if math.isqrt(N)**2 == N: continue
    if not all(int(p) % 8 == 1 for p in pari.factor(N)[0]): continue
    r, s = (m+n)//2, (m-n)//2
    if r % 2 == 0: r, s = s, r
    F.append((m, n, r, s, N, bool(pari.isprime(N))))
print('census pairs in F:', len(F), '; with s = 4 mod 8:', sum(1 for x in F if x[3] % 8 == 4),
      '; of those N prime:', sum(1 for x in F if x[3] % 8 == 4 and x[5]))
S4P = sorted((x[0], x[1]) for x in F if x[3] % 8 == 4 and x[5])
S4C = sorted((x[0], x[1]) for x in F if x[3] % 8 == 4 and not x[5])
print('prime seeds match PROOF list:', S4P == sorted(seeds), S4P)
print('composite list match:', S4C == sorted(comp), S4C)
for (m, n) in seeds:
    print(' seed', m, n, 'closed:', closed(m, n), 'edge_norm:', edge_norm(m, n))
# members pi0 * alpha^k, k small, in the octant: check residues mod 8M, F conditions (without factoring N_k)
def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
alpha = (A, B)
bad = 0; tot = 0
for (m0, n0) in seeds:
    r0, s0 = (m0+n0)//2, (m0-n0)//2
    if r0 % 2 == 0: r0, s0 = s0, r0
    z = (r0, s0)
    upper = r0 < s0   # octant pi/4 < arg < pi/2
    for k in range(1, 41):
        z = gmul(z, alpha)
        rk, sk = z
        if not (rk > 0 and sk > 0 and ((rk < sk) == upper)): continue
        tot += 1
        mk, nk = rk + sk, abs(rk - sk)
        ok = (mk % (8*M) == m0 % (8*M) and nk % (8*M) == n0 % (8*M) and sk % 8 == 4 and rk % 2 == 1
              and math.gcd(rk, sk) == 1 and not closed(mk, nk))
        # edge_norm without factoring: mod 7,17,31,47 by residues; P5 holds since N_k = N0 q^k (N0, q = 1 mod 8)
        sq = all(any((x*x - (mk*mk + nk*nk)) % p == 0 for x in range(p)) for p in (7, 17, 31, 47))
        ok = ok and sq and (rk*rk + sk*sk) == (r0*r0 + s0*s0) * q**k
        if not ok: bad += 1
print('members pi0*alpha^k (k <= 40, in the octant):', tot, 'failures:', bad)
