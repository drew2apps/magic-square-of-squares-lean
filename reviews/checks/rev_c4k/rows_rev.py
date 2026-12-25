# Written with Claude (an AI model), reviewer rev_c4k. Recheck of per-fibre rows (k = 977, 5233, 67609) on a random
# subset of fibres r <= 40: own fibre generator (pi = prod of a + bi, a odd, b even > 0), own Sel^2 (rct.selmer2),
# C4 flag, PARI ellrank (e-side and f-side), own (H'_k) index check; compared with next/c4k jsonl.
import sys, json, math, random; sys.path.insert(0, '.')
from rct import pari, selmer2, fac
from math import gcd
def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def gp(p):
    for a in range(1, int(p**0.5)+1):
        b = int(round((p-a*a)**0.5))
        if b*b == p-a*a: return (a, b) if a % 2 else (b, a)
def q4(p): return 1 if pow(2, (p-1)//4, p) == 1 else -1
def core(n):
    n = abs(n); c = 1
    for p in fac(n):
        e = 0
        while n % p == 0: n //= p; e += 1
        if e % 2: c *= p
    return c
KQ = pari.nfinit('w^2+1'); W = pari('Mod(w, w^2+1)')
k = int(sys.argv[1]); nsub = int(sys.argv[2]); seed = int(sys.argv[3])
ps = fac(k); pi = (1, 0)
for p in ps: pi = gmul(pi, gp(p))
prod = 1
for p in ps: prod *= q4(p)
taus = [(r, s) for r in range(2, 41) for s in range(-r+1, r) if gcd(r, s) == 1 and (r - s) % 2]
rng = random.Random(seed); sub = rng.sample(taus, nsub)
ae = {tuple(json.loads(l)['tau']): json.loads(l) for l in open(f'../../../experiments/exceptional_locus/surface_w/twists_c4/eside_k{k}_r2-40.jsonl')}
af = {tuple(json.loads(l)['tau']): json.loads(l) for l in open(f'../../../experiments/exceptional_locus/surface_w/twists_c4/fibres_fk_k{k}_r2-40.jsonl')}
agree = {'sel': 0, 'C4': 0, 'erank': 0, 'H': 0}; dis = []
for (r, s) in sub:
    T = gmul(pi, gmul((r, s), (r, s))); g = gcd(T[0], T[1]); s1, s2 = T[0]//g, T[1]//g
    assert s1 % 2 == 1 and s2 % 4 == 0, (r, s, s1, s2)
    N = math.isqrt((s1*s1 + s2*s2)//k); assert k*N*N == s1*s1 + s2*s2
    m = s1*s2*k; sel, _ = selmer2((0, m, -m)); c4 = (len(sel) == 4 and prod == -1)
    n = core(m); E = pari.ellinit([0, 0, 0, -n*n, 0]); rk = pari.ellrank(E, 1); er = [int(rk[0]), int(rk[1])]
    a, b = s1 + s2, s1 - s2; H = False
    if a*b < 0:
        A4 = 4*(a*b*k)**2; Ef = pari.ellinit([0, 0, 0, A4, 0]); P = [2*k*b*b, 4*k*k*b*b*N]
        fr = pari.ellrank(Ef, 1)
        if int(fr[0]) == int(fr[1]) == 1:
            h = float(pari.ellheight(Ef, P)); lb = (0.25*math.log(core(a*b*k)) - 0.5*math.log(2))/2
            nmax = max(2, int(math.sqrt(h/lb)) + 1)
            sat = pari.ellsaturation(Ef, [P], nmax); ok_sat = abs(float(pari.ellheight(Ef, sat[0])) - h) < 1e-9*h
            EK = pari.ellinit([0, 0, 0, A4, 0], KQ); ok_t = int(pari.elltors(EK)[0]) == 4
            mm = 2*a*b*k; ok_d = True
            for Tt in ([0], [0, 0], [mm*W, 0], [-mm*W, 0]):
                lam = pari.elladd(EK, P, Tt)
                if len(lam) == 1: continue
                lm = pari.elladd(EK, lam, [-lam[0], -W*lam[1]])   # (1 - i) lam = lam + (-[i] lam), [i](x, y) = (-x, i y)
                if pari.ellisdivisible(EK, lm, 2): ok_d = False
            H = ok_sat and ok_t and ok_d
    A_ = ae[(r, s)]; F_ = af[(r, s)]
    for key, mine, theirs in (('sel', len(sel), A_['sel']), ('C4', c4, A_['C4']), ('erank', er, A_['rank']), ('H', H, bool(F_.get('H')))):
        if mine == theirs: agree[key] += 1
        else: dis.append(((r, s), key, mine, theirs))
print('k', k, 'subset', nsub, 'agree', agree, 'disagreements', dis[:8])
