# Written with Claude (an AI model). Tier D. Global step of the level-2 descent on V^(T), T = (p,1,1,1), by local search.
# Unknowns: for each pool prime q (primes = 1 mod 4, p included) a 4-bit vector: does q divide u_a, u_b, u_d, u_e.
# A global level-2 tuple passes a place l if its local class tuple is in the found local image at l (images json:
# 2 and every prime <= B; image at p from Finding 1). Cost = number of failing places; simulated annealing on the
# 4*|pool| bits. Every solution printed has cost 0 on all places checked (found images are lower bounds, so a solution
# really lies in the local image at those places).
import sys, json, random, math
from sympy import legendre_symbol as Lg, primerange
p = int(sys.argv[1]); B = int(sys.argv[2]); poolmax = int(sys.argv[3]); steps = int(sys.argv[4]); runs = int(sys.argv[5])
imgs = {int(k): v for k, v in json.load(open(f'images_{p}_{B}.json')).items() if k[0].isdigit()}
code = {'1': 0, 'p': 1, 'e': 2, 'pe': 3, '5': 2}
pool = [p] + [q for q in primerange(5, poolmax + 1) if q % 4 == 1 and q != p]
places = [2] + [l for l in imgs if l != 2] + [p]
places = sorted(set(places))
def qcode(q, l):
    if l == 2: return 2 if q % 8 == 5 else 0
    v = 1 if q == l else 0
    if l % 8 in (3, 5) and l != p: return v
    w = 1 if q == l else q
    return v | (2 if Lg(w % l, l) == -1 else 0)
C = {l: [qcode(q, l) for q in pool] for l in places}
def key(t): return t[0] | (t[1] << 2) | (t[2] << 4) | (t[3] << 6)
S = {}
for l in places:
    if l == p:
        kap = 0 if pow(2, (p-1)//8, p) == 1 else 2
        s = set()
        for a in range(4):
            for b in range(4):
                if p % 16 == 1: s.add(key((a, b, b ^ kap, b ^ kap)))
                else:
                    for d in range(4):
                        for e in range(4):
                            if (d & 1) == (b & 1) == (e & 1): s.add(key((a, b, d, e)))
        S[l] = s
    else:
        S[l] = set(key(tuple(code[c] for c in t.split(','))) for t in imgs[l])
n = len(pool)
def run(seed):
    random.seed(seed)
    bits = [[0]*4 for _ in range(n)]
    cls = {l: [0, 0, 0, 0] for l in places}
    def fails():
        return sum(1 for l in places if key(cls[l]) not in S[l])
    cost = fails(); T = 2.0
    best = cost
    for step in range(steps):
        i = random.randrange(n); k = random.randrange(4)
        for l in places: cls[l][k] ^= C[l][i]
        new = fails()
        if new <= cost or random.random() < math.exp(-(new - cost) / T):
            bits[i][k] ^= 1; cost = new
        else:
            for l in places: cls[l][k] ^= C[l][i]
        T = max(0.08, T * (1 - 3.0/steps))
        if cost < best: best = cost
        if cost == 0:
            u = [1, 1, 1, 1]
            for i2 in range(n):
                for k2 in range(4):
                    if bits[i2][k2]: u[k2] *= pool[i2]
            return 0, u
    bad = [l for l in places if key(cls[l]) not in S[l]]
    return best, bad
sols = []
for r in range(runs):
    c, u = run(r)
    if c == 0:
        print('solution: u =', tuple(u), ' factors:', [sorted(q for q in pool if x % q == 0) for x in u], flush=True)
        sols.append(u)
    else:
        print('run', r, 'best cost', c, 'final failing places', u[:12], flush=True)
print('pool', pool, 'places', len(places), 'solutions', len(sols))
