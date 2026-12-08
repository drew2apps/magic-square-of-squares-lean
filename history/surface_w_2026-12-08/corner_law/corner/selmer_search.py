# Written with Claude (an AI model). Search for global class tuples T = (t_a, t_b, t_d, t_e) (odd squarefree products
# of primes in S, S a set of primes = 1 mod 4) whose corner class kappa = t_a t_b has an odd exponent somewhere, and
# whose localisations lie in the FOUND local images (cache_a.json, cache_b.json: every tuple has an explicit point)
# at every prime l <= 199, at every prime of S, and at 2 (found image {(1,1,1,1),(1,1,5,5),(5,5,1,5),(5,5,5,1)} on
# odd parts mod 8). Primes l = +-3 mod 8 outside S impose nothing (unit classes trivial mod <squares, 2>).
# Primes l > 199 are NOT checked (assumed to impose nothing). Also tests the derived parity law
#   prod_{p in P} lambda_p = prod_{q in S, q = 5 mod 8, v_q pattern 0010 or 1101} (kappa'/q).
import json, itertools, sys
from sympy import legendre_symbol as L, isprime
cache = {}
for f in ('cache_a.json', 'cache_b.json'):
    for k, v in json.load(open(f)).items(): cache[int(k)] = set(v)
pool = [int(x) for x in sys.argv[1].split(',')]
maxS = int(sys.argv[2])
I2 = {(1,1,1,1), (1,1,5,5), (5,5,1,5), (5,5,5,1)}
small = [l for l in range(3, 200) if isprime(l) and l % 8 in (1, 7)]
def lam(p): return 1 if pow(2, (p-1)//4, p) == 1 else -1
def cls_str(expv, S, q):
    """local class string at q of the integer prod S[i]^expv[i]"""
    v = expv[S.index(q)] if q in S else 0
    u = 1
    for r, x in zip(S, expv):
        if x and r != q: u *= L(r % q, q)
    if q % 8 in (3, 5): return 'p' if v else '1'
    return ('p' if v else '') + ('e' if u == -1 else '') or '1'
found = []; tested = 0; lawbad = 0
for k in range(1, maxS+1):
    for S in itertools.combinations(pool, k):
        S = list(S)
        for bits in itertools.product((0, 1), repeat=4*k):
            T = [bits[i*k:(i+1)*k] for i in range(4)]
            kap = [T[0][j] ^ T[1][j] for j in range(k)]
            if not any(kap): continue
            tested += 1
            ok = True
            # 2-adic
            m8 = []
            for t in T:
                x = 1
                for r, e in zip(S, t):
                    if e: x = x * r % 8
                m8.append(x)
            if tuple(m8) not in I2: continue
            for q in S + [l for l in small if l not in S]:
                if q not in cache: ok = False; break
                key = ','.join(cls_str(t, S, q) for t in T)
                if key not in cache[q]: ok = False; break
            if not ok: continue
            P = [S[j] for j in range(k) if kap[j]]
            lhs = 1
            for p in P: lhs *= lam(p)
            rhs = 1
            for j, q in enumerate(S):
                patt = tuple(T[i][j] for i in range(4))
                if q % 8 == 5 and patt in ((0,0,1,0), (1,1,0,1)):
                    kp = 1
                    for jj, r in enumerate(S):
                        if kap[jj] and r != q: kp *= L(r % q, q)
                    rhs *= kp
            lawbad += (lhs != rhs)
            found.append((S, T, P, [lam(p) for p in P], lhs, rhs))
print('tested', tested, 'passing tuples with odd kappa:', len(found), '| parity-law violations among them:', lawbad)
seen = set()
for S, T, P, lams, lhs, rhs in found:
    def num(t): 
        x = 1
        for r, e in zip(S, t):
            if e: x *= r
        return x
    key = tuple(num(t) for t in T)
    if key in seen: continue
    seen.add(key)
    if len(seen) <= 25: print('  T =', key, ' odd primes of kappa:', P, ' lambda:', lams)
