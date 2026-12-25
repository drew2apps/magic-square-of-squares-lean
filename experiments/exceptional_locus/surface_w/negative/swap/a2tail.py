# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC: adversarial residual for A''. Pre-filter sigma with (ab/p) = 1 at the small primes SMALL (so these good
# primes cannot exclude the class (1, f) through the e-coordinate alone), then the proved bad-prime residual
# (a2lib.residual), then good primes p = 1 mod 4 up to PMAX. Reports the largest good prime needed.
import random, sys, math
sys.dont_write_bytecode = True; sys.path.insert(0, '.')
from a2lib import *
SMALL = [17, 29, 37, 41, 53]
random.seed(int(sys.argv[1])); X0, X1, K, PMAX = map(int, sys.argv[2:6])
found = tried = 0; tabs = {}; worst = []
while found < K:
    r = random.randrange(X0, X1); s = random.randrange(1, r)
    if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
    s1, s2 = r*r - s*s, 2*r*s; ab = abs((s1 + s2)*(s1 - s2))
    if not all(ab % p and leg(ab, p) for p in SMALL): continue
    tried += 1
    R = residual(r, s)
    if R is None: continue
    found += 1
    fs = set()
    for m in range(1, 2**len(R['B'])):
        f = 1
        for j, g in enumerate(R['B']):
            if (m >> j) & 1: f *= g
        fs.add(f)
    used = []
    for p in range(5, PMAX, 4):
        if not fs: break
        if not pari.isprime(p) or not is_good(r, s, p): continue
        if p not in tabs: tabs[p] = sqrt_tab(p)
        img = good_pair_image(r, s, p, tabs[p])
        kill = {f for f in fs if (chi(R['ab'], p), chi(f, p)) not in img}
        if kill: fs -= kill; used.append(p)
    worst.append(max(used) if not fs else None)
    print(f"sigma = {r}+{s}i: dim B {len(R['B'])}; good primes used {used}; {'CLOSED' if not fs else 'OPEN ' + str(sorted(fs))}", flush=True)
print(f"prefiltered {tried}, residual {found}; largest prime needed per sigma: {worst}")
