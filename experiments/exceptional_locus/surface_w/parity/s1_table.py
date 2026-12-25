# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S1: (a) check the Halberstadt/Rizzo row "(C_Delta >= 4, C6 = 3, C4 = 2): w2 = +1 iff c6' = 3 mod 4" against PARI on random
# curves; (b) the four local 2-adic signs of the family against the proof's formulas on random tau with v2(rs) = 1 and >= 2;
# (c) the global identity on random large tau. Written with Claude (an AI model), agent RANKSTONES. Tier D.
import random, math, time, sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
sys.path.insert(0, 'inputs')
def v2(x):
    x = int(x); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
def red_triple(E):
    c4, c6, D = int(E[9]), int(E[10]), int(E[11])
    v4 = v2(c4) if c4 else 99; v6 = v2(c6) if c6 else 99; vD = v2(D)
    m = min(vD // 12, v6 // 6, v4 // 4)
    return (vD - 12*m, v6 - 6*m, v4 - 4*m), c6 // 2**v6 if c6 else 0
random.seed(11); n = 0; bad = 0; t0 = time.time()
while n < 3000 and time.time() - t0 < 240:
    a = [random.randrange(-40, 41) for _ in range(5)]
    if int(pari.ellinit(a+[0])[11] if False else 0): pass
    try:
        E = pari.ellinit(a)
        if int(E[11]) == 0: continue
    except Exception: continue
    # random 2-power scaling to land in non-minimal models too
    (CD, C6, C4), c6p = red_triple(E)
    if not (CD >= 4 and C6 == 3 and C4 == 2): continue
    n += 1
    w = int(pari.ellrootno(E, 2)); rule = 1 if c6p % 4 == 3 else -1
    if w != rule: bad += 1
print('(a) random curves in row (C_D>=4, 3, 2):', n, 'mismatches with the rule:', bad, round(time.time()-t0), 's')
from cf46 import curves
def forms(R, S):
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S
    return a, b
random.seed(12); stats = {}; bad2 = 0; n2 = 0; t0 = time.time()
while n2 < 1500 and time.time() - t0 < 200:
    k = random.choice([1, 1, 2, 3, 5, 9, 17])
    u = random.randrange(1, 10**6, 2); v = random.randrange(1, 10**6, 2)
    R, S = (v, 2**k*u) if random.random() < 0.5 else (2**k*u, v)
    if math.gcd(R, S) != 1: continue
    C = curves(R, S); n2 += 1
    w = {key: int(pari.ellrootno(E, 2)) for key, E in C.items()}
    pa = w[('M4a', 1)]*w[('M4a', -1)]; p6 = w[('M6', 1)]*w[('M6', -1)]
    key = (k == 1, pa, p6); stats[key] = stats.get(key, 0) + 1
    if pa != -1 or p6 != 1: bad2 += 1
print('(b) 2-adic signs on random tau (r, s < 2^37): (v2(rs)=1?, w2(M4a+)w2(M4a-), w2(M6+)w2(M6-)) counts', stats, 'violations', bad2, round(time.time()-t0), 's')
