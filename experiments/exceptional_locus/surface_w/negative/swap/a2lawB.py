# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC deep experiment 2: Selmer sharpness of law B ("f = 1 at every point of F_tau") on larger fibres.
# Bad primes: Prop L (fibre_laws), A-kernel x B-kernel (W partially factored: conservative). Good primes p = 1 mod 4
# < PMAX: the repository's goodimg.good_pair_image (imported read-only) removes pairs (g_A, f) whose characters are
# not in the image. Law B holds at the pair-descent level iff no pair with f != 1 survives.
import random, sys, math
sys.dont_write_bytecode = True; sys.path.insert(0, '.')
from a2lib import *
def kernels(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    W = s1**8 + 14*s1**4*s2**4 + s2**8
    F = pari.factor(W, 10**6); PW = []
    for q in F[0]:
        q = int(q)
        if q < 10**12 or pari.ispseudoprime(q): PW.append(q)
    Ps1 = pr(r - s) + pr(r + s); Ps2 = [q for q in pr(r) + pr(s) if q > 2]; Pab = sorted(set(pr(a) + pr(b))); PN = pr(N)
    uB = sorted({q for q in Ps1 + Ps2 if q % 8 in (1, 7)})
    B = kbasis(uB, sorted({p for p in PN + PW + Pab if p % 4 == 1}))
    A = kbasis(Pab, sorted({p for p in Ps1 + Ps2 + PN + PW if p % 4 == 1}))
    return A, B
def span(basis):
    out = []
    for m in range(2**len(basis)):
        g = 1
        for j, x in enumerate(basis):
            if (m >> j) & 1: g *= x
        out.append(g)
    return out
random.seed(int(sys.argv[1])); X0, X1, K, PMAX = map(int, sys.argv[2:6])
tried = found = 0; tabs = {}; need = []; opens = []
while found < K:
    r = random.randrange(X0, X1); s = random.randrange(1, r)
    if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
    tried += 1
    A, B = kernels(r, s)
    if not B: continue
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
    if cand: opens.append((r, s)); need.append(None)
    else: need.append(max(used))
    print(f"tau = {r}+{s}i: dim A {len(A)}, dim B {len(B)}; good primes used {used}; {'B holds' if not cand else 'OPEN ' + str(len(cand))}", flush=True)
print(f"[{X0},{X1}): tried {tried}, B not forced by bad primes {found} ({found/tried:.3f}); max good prime per fibre {need}; open {opens}")
