# Written by an AI model (REV09-T), not read by a person.
# Independent check of parity_barrier/tier_c_w2 Theorems 1-3: own transcription of the closed forms and of the local
# factors (PROOF.md section 1), vs PARI 2.17.4 ellrootno (global and local, at 2 and every odd bad prime) on
# ellminimalmodel(ellinit(ellfromeqn(...))) of the repository's models (quartics F0F8, FL FU; E' : y^2 = g(X)).
# Sample: all coprime opposite-parity 1 <= n < m <= 120, and 1,000 random ratios m < 10^8 (seed 6122026).
# Negative controls: flip w2(E_08); drop the (2/p) in E'.
import random, cypari2
from math import gcd
pari = cypari2.Pari(); pari.allocatemem(10**9)
def leg(a, p): return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1
def fac(n): 
    if abs(n) <= 1: return {}
    f = pari.factor(abs(n)); return {int(f[0][i]): int(f[1][i]) for i in range(len(f[0]))}
def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
def local_forms(m, n):
    a, b = m*m - n*n, m*m + n*n
    fm, fa, fb = fac(m*n), fac(a), fac(b)
    w08 = {}; wLU = {}; wE = {}
    for p in fm:
        if p == 2: continue
        w08[p] = -1; wLU[p] = -leg(-1, p); wE[p] = -leg(2, p)
    for p, e in fa.items():
        w08[p] = -leg(-1, p); wLU[p] = -1; wE[p] = leg(-1, p) if e % 2 else 1
    for p, e in fb.items():
        bp = b // p**e
        w08[p] = -1; wLU[p] = -1; wE[p] = 1 if e % 2 else -leg(bp, p)
    w08[2] = 1 if v2(m*n) == 1 else -1; wLU[2] = -1; wE[2] = 1
    return w08, wLU, wE
def glob(loc):
    w = -1
    for v in loc.values(): w *= v
    return w
def curves(m, n):
    E08 = pari.ellinit(pari.ellfromeqn(pari(f'y^2 - ({m}^2 + {n}^2*x^2)*({n}^2 + {m}^2*x^2)')))
    FL = f'(({m}+{n})^2*(x-1)^2 + ({m}-{n})^2*(x+1)^2)'; FU = f'(({m}-{n})^2*(x-1)^2 + ({m}+{n})^2*(x+1)^2)'
    ELU = pari.ellinit(pari.ellfromeqn(pari(f'y^2 - {FL}*{FU}')))
    b = m*m + n*n
    Ep = pari.ellinit(pari.ellfromeqn(pari(f'y^2 - ({m}^2 + {n}^2*x)*({n}^2 + {m}^2*x)*2*{b}*(x + 1)')))
    return [pari.ellminimalmodel(E) for E in (E08, ELU, Ep)]
random.seed(6122026)
pairs = [(m, n) for m in range(2, 121) for n in range(1, m) if gcd(m, n) == 1 and (m - n) % 2]
k0 = len(pairs)
while len(pairs) < k0 + 1000:
    m = random.randrange(10**3, 10**8); n = random.randrange(1, m)
    if gcd(m, n) == 1 and (m - n) % 2: pairs.append((m, n))
stats = {'g08': 0, 'gLU': 0, 'gE': 0, 'loc': 0, 'mis': 0, 'neg1': 0, 'neg2': 0, 'nE': 0}
for (m, n) in pairs:
    w08, wLU, wE = local_forms(m, n)
    E08, ELU, Ep = curves(m, n)
    four = (m*n) % 4 == 0
    checks = [(E08, w08, 'g08'), (ELU, wLU, 'gLU')] + ([(Ep, wE, 'gE')] if four else [])
    for E, loc, key in checks:
        g = int(pari.ellrootno(E))
        if g != glob(loc): stats['mis'] += 1; print('GLOBAL MISMATCH', key, m, n)
        stats[key] += 1
        D = int(E[11])  # discriminant of the minimal model
        for p in set(fac(D)) | {2}:
            lp = int(pari.ellrootno(E, p))
            if lp != loc.get(p, 1): stats['mis'] += 1; print('LOCAL MISMATCH', key, m, n, p, lp, loc.get(p, 1))
            stats['loc'] += 1
        # primes in loc but not bad for the minimal model must have factor 1
        for p, v in loc.items():
            if D % p and v != 1: stats['mis'] += 1; print('LOCAL (good) MISMATCH', key, m, n, p)
    # negative controls
    w08b = dict(w08); w08b[2] = -w08b[2]
    if glob(w08b) != int(pari.ellrootno(E08)): stats['neg1'] += 1
    if four:
        stats['nE'] += 1
        a, b = m*m - n*n, m*m + n*n
        wEb = dict(wE)
        for p in fac(m*n):
            if p != 2: wEb[p] = -1
        if glob(wEb) != int(pari.ellrootno(Ep)): stats['neg2'] += 1
print(f"ratios {len(pairs)}; global E_08 {stats['g08']}, E_LU {stats['gLU']}, E' (4|mn) {stats['gE']}; local factors compared {stats['loc']}; mismatches {stats['mis']}")
print(f"negative control 1 (w2(E_08) flipped) caught on {stats['neg1']}/{len(pairs)}; negative control 2 ((2/p) dropped in E') caught on {stats['neg2']}/{stats['nE']}")
print('RESULT', 'PASS' if stats['mis'] == 0 and stats['neg1'] == len(pairs) and stats['neg2'] > 0 else 'FAIL')
