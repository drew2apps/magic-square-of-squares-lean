# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Family F ratios via Gaussian integers; my pairing <c, s0> vs (-1)^{s/4} and prod (2/p)_4^e.
import sys, random, time, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import *
seed = int(sys.argv[1]); count = int(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed)
P1 = [int(p) for p in pari.primes(400) if int(p) % 8 == 1]
def gauss(p):
    for a in range(1, math.isqrt(p) + 1):
        b2 = p - a * a; b = math.isqrt(b2)
        if b * b == b2: return (a, b)
G = {p: gauss(p) for p in P1}
def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def sample():
    k = rng.choice([1, 1, 2, 2, 3])
    ps = rng.sample([p for p in P1 if p < (3000 if k == 1 else 400)], k)
    es = [rng.choice([1, 1, 1, 2, 3]) for _ in ps]
    if all(e % 2 == 0 for e in es): es[0] += 1
    z = (1, 0)
    for p, e in zip(ps, es):
        a, b = G[p]
        pi = (a, b) if rng.random() < 0.5 else (a, -b)
        for _ in range(e): z = gmul(z, pi)
    if z[0] % 2 == 0: z = (-z[1], z[0])
    r, s = abs(z[0]), abs(z[1])
    return r, s, dict(zip(ps, es))
fixed = [(1, 4, {17: 1})]
z = (1, 4)
for k in range(2, 5):
    z = gmul(z, (1, 4))
    if k % 2: fixed.append((abs(z[0]) if z[0] % 2 else abs(z[1]), abs(z[1]) if z[0] % 2 else abs(z[0]), {17: k}))
rows = []
seen = set()
f = open(out, 'w')
f.write('r\ts\tm\tn\tN\tfact\tmine\tconsistent\tgauss\tquartic\tminus_places\n')
i = 0
while len(rows) < count:
    if i < len(fixed): r, s, fac = fixed[i]
    else: r, s, fac = sample()
    i += 1
    if r % 2 == 0 or s % 4 or math.gcd(r, s) != 1: continue
    m, n = r + s, abs(r - s)
    if (m, n) in seen or m > 60000: continue
    seen.add((m, n))
    N = r*r + s*s; b = m*m + n*n; assert b == 2*N
    fct = pari.factor(N); fac = {int(p): int(e) for p, e in zip(fct[0], fct[1])}
    assert all(p % 8 == 1 for p in fac)
    if math.isqrt(N)**2 == N: continue
    d = sqf(N)
    th = Eprime(m, n)
    c = (1, d, d); s0 = (d, 1, d)
    t0 = time.time()
    e1 = els(th, c, rng); e2 = els(th, s0, rng)
    if not (e1[0] and e2[0]):
        f.write(f'{r}\t{s}\t{m}\t{n}\t{N}\t{fac}\tNOT_ELS {e1} {e2}\n'); f.flush(); continue
    val, info = pairing(th, c, s0, rng)
    g = -1 if s % 8 == 4 else 1
    q = 1
    for p, e in fac.items():
        if pow(2, (p - 1)//4, p) != 1: q *= (-1)**e
    rows.append((r, s, val, g, q))
    f.write(f'{r}\t{s}\t{m}\t{n}\t{N}\t{fac}\t{val}\t{info["consistent"] if isinstance(info, dict) else info}\t{g}\t{q}\t{info["minus"] if isinstance(info, dict) else ""}\n'); f.flush()
agree = sum(1 for x in rows if x[2] == x[3] == x[4])
print('family ratios', len(rows), 'all three agree', agree, 'minus', sum(1 for x in rows if x[2] == -1))
f.write(f'# family ratios {len(rows)} agree {agree}\n')
