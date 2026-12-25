# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC: adversarial law-B screen. Keep fibres whose B-kernel contains some f != 1 that is a quadratic residue at
# every prime in SMALL (the good primes that usually kill), then run good primes p = 1 mod 4 < PMAX as in a2lawB.py.
import random, sys, math
sys.dont_write_bytecode = True; sys.path.insert(0, '.')
from a2lawBlib import *
SMALL = [13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
random.seed(int(sys.argv[1])); X0, X1, K, PMAX = map(int, sys.argv[2:6])
tried = found = 0; tabs = {}; need = []; opens = []
while found < K:
    r = random.randrange(X0, X1); s = random.randrange(1, r)
    if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
    tried += 1
    A, B = kernels(r, s)
    if not B: continue
    fs = [f for f in span(B) if f != 1 and all(f % p and leg(f, p) for p in SMALL)]
    if not fs: continue
    found += 1
    cand = {(g, f) for g in span(A) for f in fs}
    used = []
    for p in range(5, PMAX, 4):
        if not cand: break
        if not pari.isprime(p) or not is_good(r, s, p): continue
        if p not in tabs: tabs[p] = sqrt_tab(p)
        img = good_pair_image(r, s, p, tabs[p])
        kill = {c for c in cand if (chi(c[0], p), chi(c[1], p)) not in img}
        if kill: cand -= kill; used.append(p)
    need.append(max(used) if not cand else None)
    if cand: opens.append((r, s))
    print(f"tau = {r}+{s}i: dim A {len(A)}, dim B {len(B)}, adversarial f {fs}; primes {used}; {'killed' if not cand else 'OPEN'}", flush=True)
print(f"adv [{X0},{X1}): tried {tried}, kept {found}; largest good prime per fibre {need}; open {opens}")
