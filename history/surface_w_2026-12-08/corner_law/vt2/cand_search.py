# Written with Claude (an AI model). Tier D. Constructive global step for T = (p,1,1,1): candidate global level-2
# tuples of the shape u = (q*r, 1, q, q) (and variants), q, r primes = 1 mod 8, filtered against the found local images
# at 2, p and every prime l <= B (images json); the survivors are then checked at q and r by targeted l-adic sampling.
import sys, json
sys.path.insert(0, '.')
from sympy import primerange, legendre_symbol as Lg
from img_l import full_image
p = int(sys.argv[1]); B = int(sys.argv[2]); QMAX = int(sys.argv[3]); NMAX = int(sys.argv[4])
imgs = {int(k): set(v) for k, v in json.load(open(f'images_{p}_{B}.json')).items() if k[0].isdigit()}

def gcls(u, l):
    if l == 2: return str(u % 8)
    v = 0; w = u
    while w % l == 0: w //= l; v += 1
    if l % 8 in (3, 5) and l != p: return 'p' if v % 2 else '1'
    chi = Lg(w % l, l)
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'
def mul(x, y):
    v = (('p' in x) + ('p' in y)) % 2; e = (('e' in x) + ('e' in y)) % 2
    return ('p' if v else '') + ('e' if e else '') or '1'
kap = '1' if pow(2, (p-1)//8, p) == 1 else 'e'
def ok_p(u):
    a, b, d, e = [gcls(x, p) for x in u]
    if not ((('p' in b) == ('p' in d) == ('p' in e))): return False
    if p % 16 == 9: return True
    return d == mul(b, kap) and e == mul(b, kap)
def ok_small(u, skip=()):
    for l, S in imgs.items():
        if l in skip: continue
        if ','.join(gcls(x, l) for x in u) not in S: return False, l
    return True, None

Q = [q for q in primerange(17, QMAX) if q % 8 == 1 and q != p]
found = []
shapes = [lambda q, r: (q*r, 1, q, q), lambda q, r: (r, 1, q, q), lambda q, r: (q*r, r, q*r, q*r)]
for si, shape in enumerate(shapes):
    for q in Q:
        if Lg(q % p, p) != -1 and si < 2: continue
        for r in [1] + Q:
            if r == q: continue
            u = shape(q, r)
            if not ok_p(u): continue
            ok, bad = ok_small(u, skip=(q, r))
            if not ok: continue
            found.append((si, q, r, u))
            if len(found) >= NMAX: break
        if len(found) >= NMAX: break
print(f'candidates passing 2, p and all l <= {B} (except their own primes):', len(found))
for si, q, r, u in found[:NMAX]:
    tgt_q = ','.join(gcls(x, q) for x in u)
    img_q, st = full_image(q, p, 1500, seed=q, samplers='SL', stop_at=tuple(tgt_q.split(',')))
    okq = tuple(tgt_q.split(',')) in img_q
    okr = True; tgt_r = '-'
    if r != 1:
        tgt_r = ','.join(gcls(x, r) for x in u)
        img_r, st = full_image(r, p, 1500, seed=r, samplers='SL', stop_at=tuple(tgt_r.split(',')))
        okr = tuple(tgt_r.split(',')) in img_r
    print('  shape', si, 'q =', q, 'r =', r, 'u =', u, '| at q target', tgt_q, okq, '| at r target', tgt_r, okr, flush=True)
