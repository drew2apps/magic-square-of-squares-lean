# Written with Claude (an AI model), reviewer rev_c4k. Independent test of Theorem C4 with rct.py:
# random primitive s1 + i s2 = unit * pi * gamma^2 (N(pi) = k), <(1,k,k),(k,k,1)> by Cassels' formula at ALL places
# that can contribute (inf, 2, primes of 2m, primes of the tangent coefficients, primes q < QB with (k/q) = -1),
# local factor computed at 2 different local points (consistency), compared with prod (2/p)_4; on some fibres the
# full Sel^2 CT matrix rank vs PARI ellrank.
import sys, time, random; sys.path.insert(0, '.')
from rct import *
from math import gcd
def gprime(p):
    for a in range(1, int(p**0.5)+1):
        b2 = p - a*a; b = int(round(b2**0.5))
        if b*b == b2: return (a, b)
def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def q4(p): return 1 if pow(2, (p-1)//4, p) == 1 else -1
seed = int(sys.argv[1]); nfib = int(sys.argv[2]); gmax = int(sys.argv[3]); ks = [int(t) for t in sys.argv[4].split(',')]
doSel = int(sys.argv[5]) if len(sys.argv) > 5 else 0; QB = 60
rng = random.Random(seed); stats = {}; bad = []
t0 = time.time()
for k in ks:
    ps = fac(k); assert all(p % 8 == 1 for p in ps)
    prod = 1
    for p in ps: prod *= q4(p)
    cnt = 0
    while cnt < nfib:
        pi = (1, 0)
        for p in ps:
            g = gprime(p); pi = gmul(pi, g if rng.random() < .5 else (g[0], -g[1]))
        gam = (rng.randint(-gmax, gmax), rng.randint(-gmax, gmax))
        u = rng.choice([(1, 0), (0, 1), (-1, 0), (0, -1)])
        z = gmul(u, gmul(pi, gmul(gam, gam))); s1, s2 = z
        if s1 == 0 or s2 == 0 or gcd(s1, s2) != 1: continue
        N2 = (s1*s1 + s2*s2) // k; assert N2 * k == s1*s1 + s2*s2
        cnt += 1
        m = s1*s2*k; e = (0, m, -m); A = (1, k, k); B = (k, k, 1)
        H = tangent_forms(e, A)
        coefp = set()
        for c in H:
            for t in c:
                if t: coefp |= set(fac(t))
        places = [0, 2] + sorted(set(fac(m)) - {2})
        extra = sorted(q for q in (coefp | set(int(q) for q in pari.primes(20)) ) if q > 2 and m % q and pari.kronecker(k, q) == -1 and q < 10**7)
        places += [q for q in extra if q not in places]
        val, det, _ = pairing(e, A, B, places, detail=True, seed=cnt)
        nontriv = {v: d for v, d in det.items() if d != 1}
        incons = [v for v, d in det.items() if isinstance(d, tuple)]
        offk = [v for v in nontriv if v == 0 or k % v]   # contributions away from p | k
        key = (k, 'match' if val == prod else 'MISMATCH', 'offk-nontriv' if offk else 'offk-ok', 'INCONS' if incons else 'cons')
        stats[key] = stats.get(key, 0) + 1
        if val != prod or offk or incons: bad.append((k, s1, s2, val, prod, nontriv, incons))
        if doSel and cnt <= doSel:
            sel, pl = selmer2(e)
            if len(sel) <= 8:
                pl2 = sorted(set(pl + places))
                M = [[pairing(e, a, b, pl2) for b in sel] for a in sel]
                ctr = rank_f2([[0 if x == 1 else 1 for x in row] for row in M])
                n = 1
                for p in fac(m):
                    if (m // p) % p: n *= p
                    else:
                        mm = m; c = 0
                        while mm % p == 0: mm //= p; c += 1
                        if c % 2: n *= p
                E = pari.ellinit([0, 0, 0, -n*n, 0]); rk = pari.ellrank(E, 1)
                key2 = (k, 'sel', len(sel), 'ctrank', ctr, 'bound', len(sel) - 2 - ctr, 'PARI', int(rk[0]), int(rk[1]))
                stats[key2] = stats.get(key2, 0) + 1
print('time', round(time.time() - t0))
for kk in sorted(stats, key=str): print(stats[kk], kk)
print('bad', bad[:6])
