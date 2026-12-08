# Written with Claude (an AI model). A tuple T = (p, 1, q, q2) with lambda_p = -1 (2 not a quartic residue mod p),
# q, q2 = 5 mod 8, (q/p) = (q2/p) = -1: check it against the found local images at every l <= 199 (cache), at p
# (Lemma L2: needs (p, 1, e, e)), at q, q2 (patterns 0010, 0001) and at 2 (odd parts mod 8 = (1,1,5,5)).
import json, sys
from sympy import isprime, legendre_symbol as L
cache = {}
for f in ('cache_a.json', 'cache_b.json'):
    for k, v in json.load(open(f)).items(): cache[int(k)] = set(v)
small = [l for l in range(3, 200) if isprime(l) and l % 8 in (1, 7)]
def ok_small(T):
    for l in small:
        if any(t % l == 0 for t in T): return None
        key = ','.join(('e' if L(t % l, l) == -1 else '1') for t in T)
        if key not in cache[l]: return False
    return True
P = [p for p in range(17, 400000, 8) if isprime(p) and pow(2, (p-1)//4, p) != 1 and p > 199]
Q5 = [q for q in range(5, 3000, 8) if isprime(q)]
sols = []
for p in P:
    for i, q in enumerate(Q5):
        if L(q, p) != -1: continue
        for q2 in Q5[i+1:]:
            if L(q2, p) != -1: continue
            T = (p, 1, q, q2)
            if ok_small(T): sols.append(T); break
        if sols and sols[-1][0] == p: break
    if len(sols) >= 5: break
print('first tuples (p, 1, q, q2) passing at all l <= 199, at 2, p, q, q2:', sols)
