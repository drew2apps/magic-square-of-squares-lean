# Written with Claude (an AI model). Tier D. Global step of the level-2 descent on V^(T), T = (p,1,1,1):
# search global level-2 tuples u = (u_a, u_b, u_d, u_e), each a squarefree product of at most K primes from a pool of
# primes = 1 mod 4 (p allowed), whose local class tuple lies in the found local image at 2, at p and at every prime
# l <= B of images_{p}_{B}.json, and at every pool prime. (Found images are lower bounds: a tuple that passes is in the
# true local image at those places; places beyond B are checked afterwards by check_u.py.)
import sys, json, itertools
from sympy import legendre_symbol as Lg
p = int(sys.argv[1]); B = int(sys.argv[2]); pool = [int(x) for x in sys.argv[3].split(',')]; K = int(sys.argv[4])
maxsol = int(sys.argv[5]) if len(sys.argv) > 5 else 20
imgs = {int(k): set(v) for k, v in json.load(open(f'images_{p}_{B}.json')).items() if k[0].isdigit()}

def gcls(u, l):
    """class of the global positive integer u (odd, product of primes = 1 mod 4) in Q_l*/<squares, 2>."""
    if l == 2: return str(u % 8)
    v = 0; w = u
    while w % l == 0: w //= l; v += 1
    if l % 8 in (3, 5): return 'p' if v % 2 else '1'
    chi = Lg(w % l, l)
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'

def pcls(u):
    v = 0; w = u
    while w % p == 0: w //= p; v += 1
    chi = Lg(w % p, p)
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'

def mul(x, y):
    v = (('p' in x) + ('p' in y)) % 2; e = (('e' in x) + ('e' in y)) % 2
    return ('p' if v else '') + ('e' if e else '') or '1'

# image at p (Finding 1): u_a, u_b free; u_d = u_e = u_b * kappa, kappa = class of (2/p)_8 if p = 1 mod 16, free if p = 9 mod 16
o8 = pow(2, (p-1)//8, p) == 1
def ok_p(t):
    a, b, d, e = t
    if (('p' in b) != ('p' in d)) or (('p' in b) != ('p' in e)): return False
    if p % 16 == 9: return True
    kap = '1' if o8 else 'e'
    return d == mul(b, kap) and e == mul(b, kap)

places = sorted(set(list(imgs.keys()) + [q for q in pool if q != p]))
missing_img = [q for q in places if q not in imgs]
if missing_img:
    print('pool primes without a computed image (skipped as places; add them to images):', missing_img)
places = [l for l in places if l in imgs]
opts = [1]
for k in range(1, K + 1):
    for c in itertools.combinations(pool, k):
        m = 1
        for q in c: m *= q
        opts.append(m)
C = {l: {u: gcls(u, l) for u in opts} for l in places}
Cp = {u: pcls(u) for u in opts}
# order places by restrictiveness
places.sort(key=lambda l: len(imgs[l]))
proj_bde = {l: set(tuple(t.split(',')[1:]) for t in imgs[l]) for l in places}
sols = []
cnt = 0
for ub in opts:
    for ud in opts:
        for ue in opts:
            cnt += 1
            okp = False
            for ua in (1,):
                pass
            if not (('p' in Cp[ub]) == ('p' in Cp[ud]) == ('p' in Cp[ue])): continue
            if p % 16 == 1:
                kap = '1' if o8 else 'e'
                if Cp[ud] != mul(Cp[ub], kap) or Cp[ue] != mul(Cp[ub], kap): continue
            good = True
            for l in places:
                if (C[l][ub], C[l][ud], C[l][ue]) not in proj_bde[l]: good = False; break
            if not good: continue
            for ua in opts:
                if all(','.join((C[l][ua], C[l][ub], C[l][ud], C[l][ue])) in imgs[l] for l in places):
                    sols.append((ua, ub, ud, ue))
                    if len(sols) >= maxsol: break
            if len(sols) >= maxsol: break
        if len(sols) >= maxsol: break
    if len(sols) >= maxsol: break
print(f'p = {p}, places checked: 2, p and {len(places)} primes (<= {B} and the pool), pool {pool}, K = {K}: {len(opts)} options per class')
print(f'solutions found (first {maxsol}):', len(sols))
for s in sols:
    print('  u =', s, ' factored:', [sorted(q for q in pool if x % q == 0) for x in s])
