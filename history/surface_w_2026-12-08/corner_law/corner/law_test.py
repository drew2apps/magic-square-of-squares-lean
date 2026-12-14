# Written with Claude (an AI model). Test of the derived reciprocity law on all tuples T supported on S (|S| <= 3, primes
# = 1 mod 4 from a pool) that lie in the FOUND local images at every prime of S and at 2 (no other place used):
#   prod_{p : v_p(kappa) odd} lambda_p  ==  prod_{q in S, q = 5 mod 8, v_q(t_b t_d) odd} (kappa'/q),   kappa = t_a t_b.
# A violation would show that a local rule used in the derivation fails on an actual local point.
import json, itertools, sys
from sympy import legendre_symbol as L
cache = {}
for f in ('cache_a.json', 'cache_b.json'):
    for k, v in json.load(open(f)).items(): cache[int(k)] = set(v)
pool = [int(x) for x in sys.argv[1].split(',')]; maxS = int(sys.argv[2])
I2 = {(1,1,1,1), (1,1,5,5), (5,5,1,5), (5,5,5,1)}
def lam(p): return 1 if pow(2, (p-1)//4, p) == 1 else -1
def cls_str(expv, S, q):
    v = expv[S.index(q)]
    u = 1
    for r, x in zip(S, expv):
        if x and r != q: u *= L(r % q, q)
    if q % 8 in (3, 5): return 'p' if v else '1'
    return ('p' if v else '') + ('e' if u == -1 else '') or '1'
npass = nodd = viol = withlamneg = 0
for k in range(1, maxS+1):
    for S in itertools.combinations(pool, k):
        S = list(S)
        for bits in itertools.product((0, 1), repeat=4*k):
            T = [bits[i*k:(i+1)*k] for i in range(4)]
            m8 = []
            for t in T:
                x = 1
                for r, e in zip(S, t):
                    if e: x = x * r % 8
                m8.append(x)
            if tuple(m8) not in I2: continue
            if not all(','.join(cls_str(t, S, q) for t in T) in cache[q] for q in S): continue
            npass += 1
            kap = [T[0][j] ^ T[1][j] for j in range(k)]
            if not any(kap): continue
            nodd += 1
            lhs = 1
            for j in range(k):
                if kap[j]: lhs *= lam(S[j])
            withlamneg += (lhs == -1)
            rhs = 1
            for j, q in enumerate(S):
                if q % 8 == 5 and (T[1][j] ^ T[2][j]):
                    for jj, r in enumerate(S):
                        if kap[jj] and r != q: rhs *= L(r % q, q)
            if lhs != rhs:
                viol += 1
                if viol <= 5: print('violation: S =', S, 'T =', T)
print('tuples locally OK at S and 2:', npass, '| with odd kappa:', nodd, '| of these with prod lambda = -1:', withlamneg, '| law violations:', viol)
