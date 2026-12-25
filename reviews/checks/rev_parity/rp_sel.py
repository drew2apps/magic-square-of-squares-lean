# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (PARI ell2cover 2-descent).
# Root-number-table-free test of the 2-adic claims via Monsky's 2-parity theorem: (-1)^{s2(E)} = w(E/Q),
# s2 = dim Sel_2 - dim E(Q)[2]. The odd-place local signs are elementary (S1): w(M4a/K) = w2-pair * (-1)^{#p = 3 mod 4,
# p | rs(r^2-s^2)} (3 always counted), w(M6/K) likewise with the M6 2-adic pair. Test: Selmer parity of each pair
# against these predictions (i.e. M4a pair at 2 = -1, M6 pair at 2 = +1), and the R6 sum of s2 odd.
import sys, json, math, random, time, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def odd_pred(R, S):
    m = abs(R*S*(R*R - S*S)); ps = [int(p) for p in pari.factor(m)[0]]
    return (-1)**sum(1 for p in ps if p % 4 == 3)
def s2(E):
    cub = pari('x^3') + E[3]*pari('x') + E[4]          # model y^2 = x^3 + a4 x + a6
    t2 = sum(1 for f in pari.factor(cub)[0] if pari.poldegree(f) == 1)
    d2 = {0: 0, 1: 1, 3: 2}[t2]
    return len(pari.ell2cover(E)) - d2
taus = []
rng = random.Random(int(sys.argv[1]))
# cover 2-adic classes: v2(rs) = 1, 2, 3; r mod 16 varied
while len(taus) < int(sys.argv[2]):
    k = rng.choice([1, 1, 2, 3]); u = rng.randrange(1, 12, 2); w = rng.randrange(1, 40, 2)
    R, S = (w, 2**k*u) if rng.random() < .5 else (2**k*u, w)
    if rng.random() < .3: S = -S
    if math.gcd(R, S) != 1 or abs(R) == abs(S) or max(abs(R), abs(S)) > 45: continue
    if (R, S) not in taus: taus.append((R, S))
t0 = time.time(); bad = 0; done = 0
for R, S in taus:
    if time.time() - t0 > float(sys.argv[3]): break
    C = coeffs(R, S)
    try:
        sv = {k: s2(pari.ellinit(c)) for k, c in C.items() if k[0] in ('M4a', 'M6')}
    except Exception as ex:
        print('ERR', R, S, ex, flush=True); continue
    done += 1
    o = odd_pred(R, S)
    pa = (-1)**(sv[('M4a', 1)] + sv[('M4a', -1)]); p6 = (-1)**(sv[('M6', 1)] + sv[('M6', -1)])
    ok = (pa == -1*o) and (p6 == 1*o) and (pa*p6 == -1)
    if not ok: bad += 1
    print(R, S, 'v2(rs)=', (R*S & -R*S).bit_length() - 1, 's2:', sv, 'odd-part', o, 'OK' if ok else 'VIOLATION', round(time.time() - t0), flush=True)
print('done', done, 'violations', bad)
