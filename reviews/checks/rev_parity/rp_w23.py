# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (PARI ellrootno(E, p), elllocalred).
# Local-only adversarial audit at p = 2 and p = 3 (no factoring needed): huge v2(rs), r or s a power of 2 or 3,
# huge v3(r s (r^2 - s^2)), plus sign changes. Claims: pairs at 2: M4a -1, M6 +1, M4c +1, M4e +1, M4b -1; at 3:
# M4a, M6, M4b pairs -1, M4c and M4e good. Also the explicit k = 1 rule (w2(M4a^{eps ab}) = eps) and, for all k,
# w2(M4a^{eps ab}) = eps (which the KD row and the Tate argument both give).
import sys, math, random, time, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); tl = float(sys.argv[3])
t0 = time.time(); cnt = 0; bad = []
def pick():
    while True:
        kind = rng.randrange(6)
        if kind == 0: k = rng.randrange(1, 200); R, S = rng.randrange(1, 10**12, 2), 2**k*rng.randrange(1, 10**6, 2)
        elif kind == 1: R, S = 2**rng.randrange(1, 300), rng.randrange(1, 10**15, 2)
        elif kind == 2: R, S = 3**rng.randrange(1, 150), rng.randrange(1, 10**15)
        elif kind == 3:
            k = rng.randrange(2, 120); S = rng.randrange(1, 10**9); R = S + 3**k*rng.choice([1, -1, 2, -2, 4])
        elif kind == 4: R, S = rng.randrange(1, 10**40), rng.randrange(1, 10**40)
        else: R, S = 2**rng.randrange(1, 60)*3**rng.randrange(0, 40), rng.randrange(1, 10**20, 2)
        if rng.random() < .5: R, S = S, R
        if rng.random() < .3: R = -R
        if R*S*(R*R - S*S) == 0 or math.gcd(R, S) != 1 or (R - S) % 2 == 0: continue
        return R, S
while cnt < n and time.time() - t0 < tl:
    R, S = pick(); cnt += 1
    C = {k: pari.ellinit(c) for k, c in coeffs(R, S).items()}
    w2 = {k: int(pari.ellrootno(E, 2)) for k, E in C.items()}
    w3 = {k: int(pari.ellrootno(E, 3)) for k, E in C.items()}
    pr2 = {nm: w2[(nm, 1)]*w2[(nm, -1)] for nm in ('M4a', 'M6', 'M4c', 'M4e', 'M4b')}
    pr3 = {nm: w3[(nm, 1)]*w3[(nm, -1)] for nm in ('M4a', 'M6', 'M4c', 'M4e', 'M4b')}
    exp2 = {'M4a': -1, 'M6': 1, 'M4c': 1, 'M4e': 1, 'M4b': -1}
    exp3 = {'M4a': -1, 'M6': -1, 'M4c': 1, 'M4e': 1, 'M4b': -1}
    if pr2 != exp2: bad.append(('2', R, S, pr2))
    if pr3 != exp3: bad.append(('3', R, S, pr3))
    if w2[('M4a', 1)] != 1 or w2[('M4a', -1)] != -1: bad.append(('w2(M4a^eps) != eps', R, S))
    for nm in ('M4c', 'M4e'):
        for e in (1, -1):
            if int(pari.elllocalred(C[(nm, e)], 3)[0]) != 0: bad.append(('not good at 3', nm, e, R, S))
def v2(x):
    x = abs(int(x)); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
cat = {}
for b_ in bad:
    if b_[0] == '2':
        k = v2(b_[1]*b_[2]); diff = tuple(nm for nm, v in b_[3].items() if v != {'M4a': -1, 'M6': 1, 'M4c': 1, 'M4e': 1, 'M4b': -1}[nm])
        bug = (('M4c',) == diff and (17 + k) % 64 in (16, 17)) or (('M4e',) == diff and (19 + 2*k) % 64 in (16, 17))
        key = ('2', diff, 'PARI-bug valuation' if bug else 'UNEXPLAINED')
    else: key = (b_[0],) + tuple(map(str, b_[1:2]))
    cat[key] = cat.get(key, 0) + 1
print('local audit at 2, 3:', cnt, 'tau; failures', len(bad), 'by category', cat, round(time.time() - t0), 's')
