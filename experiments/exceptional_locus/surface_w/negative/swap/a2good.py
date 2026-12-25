# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC: on sigma where A'' is NOT forced by the proved bad-prime lemmas (+ (D1)), do good primes p = 1 mod 4 < PMAX
# exclude every class (e, f) = (1, f), f != 1 in the B-kernel?  Uses the repository's goodimg.good_pair_image (read
# only, imported). Prints for each residual sigma the largest good prime needed, or 'OPEN'.
import random, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, '../../../../../history/surface_w_2026-12-08/fibre_laws')
from goodimg import good_pair_image, is_good, sqrt_tab, chi
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def pr(n):
    n = abs(int(n))
    return [] if n <= 1 else [int(q) for q in pari.factor(n)[0]]
leg = lambda a, p: pow(a % p, (p - 1)//2, p) == 1
def kbasis(unk, conds):
    # basis of {g in F2^unk : (g/p) = 1 for all p}
    n = len(unk); rows = []
    for p in conds:
        row = 0
        for j, q in enumerate(unk):
            if not leg(q, p): row |= 1 << j
        if row: rows.append(row)
    piv = {}
    for row in rows:
        for c in range(n):
            if not (row >> c) & 1: continue
            if c in piv: row ^= piv[c]
            else: piv[c] = row; break
    cols = sorted(piv)
    for c in cols:
        for c2 in cols:
            if c2 != c and (piv[c2] >> c) & 1: piv[c2] ^= piv[c]
    basis = []
    for fc in [c for c in range(n) if c not in piv]:
        v = 1 << fc
        for c in cols:
            if (piv[c] >> fc) & 1: v |= 1 << c
        basis.append(math.prod(unk[j] for j in range(n) if (v >> j) & 1))
    return basis
def residual(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; ab = abs(a*b); N = r*r + s*s
    Ps1 = pr(r - s) + pr(r + s); Ps2 = [q for q in pr(r) + pr(s) if q > 2]; PN = pr(N)
    if not all(leg(ab, p) for p in Ps1 + Ps2 + PN if p % 4 == 1 and ab % p): return None
    for q in set(Ps1):
        if q % 8 == 5 and pari.valuation(s1, q) % 2: return None
    W = s1**8 + 14*s1**4*s2**4 + s2**8
    F = pari.factor(W, 10**6); PW = []; cof = 1
    for q, e in zip(F[0], F[1]):
        q = int(q)
        if q < 10**12 or pari.ispseudoprime(q): PW.append(q)
        else: cof *= q**int(e)
    if not all(leg(ab, p) for p in PW if ab % p): return None
    if cof > 1 and pari.kronecker(ab, cof) != 1: return None
    uB = sorted({q for q in Ps1 + Ps2 if q % 8 in (1, 7)})
    B = kbasis(uB, sorted({p for p in PN + PW + pr(a) + pr(b) if p % 4 == 1}))
    if not B: return None
    return dict(ab=ab, B=B, cof=cof > 1)
random.seed(int(sys.argv[1])); X0, X1, K, PMAX = map(int, sys.argv[2:6])
found = 0; tried = 0; tabs = {}
while found < K:
    r = random.randrange(X0, X1); s = random.randrange(1, r)
    if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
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
    nf = len(fs); used = []
    gA = R['ab']
    for p in range(5, PMAX, 4):
        if not fs: break
        if not pari.isprime(p) or not is_good(r, s, p): continue
        if p not in tabs: tabs[p] = sqrt_tab(p)
        img = good_pair_image(r, s, p, tabs[p])
        kill = {f for f in fs if (chi(gA, p), chi(f, p)) not in img}
        if kill: fs -= kill; used.append(p)
    print(f"sigma = {r}+{s}i: B-kernel dim {len(R['B'])} ({nf} classes f != 1), unfactored W part {R['cof']}; "
          f"good primes used {used}; {'CLOSED' if not fs else 'OPEN, surviving f: ' + str(sorted(fs))}", flush=True)
print(f"tried {tried}, residual {found}")
