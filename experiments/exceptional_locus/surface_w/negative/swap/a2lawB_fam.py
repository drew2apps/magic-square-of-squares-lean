# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC: law B on (i) the M4-H family tau = (s+1) + s i (under Hypothesis H law A fails there at the Selmer level),
# (ii) random fibres with B-kernel of dimension >= 3. Same method as a2lawB.py.
import random, sys, math
sys.dont_write_bytecode = True; sys.path.insert(0, '.')
from a2lawBlib import *
mode = sys.argv[1]; random.seed(int(sys.argv[2])); X0, X1, K, PMAX = map(int, sys.argv[3:7])
tried = found = 0; tabs = {}; need = []; opens = []
while found < K:
    if mode == 'm4h':
        s = random.randrange(X0, X1); r = s + 1
    else:
        r = random.randrange(X0, X1); s = random.randrange(1, r)
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
    tried += 1
    A, B = kernels(r, s)
    if not B or (mode == 'big' and len(B) < 3): continue
    found += 1
    cand = {(g, f) for g in span(A) for f in span(B) if f != 1}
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
    print(f"tau = {r}+{s}i: dim A {len(A)}, dim B {len(B)}; primes {used}; {'B holds' if not cand else 'OPEN ' + str(len(cand))}", flush=True)
print(f"{mode} [{X0},{X1}): tried {tried}, used {found}; max good prime per fibre {need}; open {opens}")
