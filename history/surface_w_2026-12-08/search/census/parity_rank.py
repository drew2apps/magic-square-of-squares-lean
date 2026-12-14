# Written with Claude (an AI model). Tier D. Cheap ranking of ALL survivors r, p <= 1500 by the root number of the
# class curves E_{n0}, n0 = core(e s1 s2): w = -1 iff n0 = 5, 6, 7 mod 8 (congruent-number curves), i.e. odd rank under
# the parity conjecture (positive rank expected); w = +1: rank even (0 or >= 2). Not a proof of anything; ranking only.
import json, collections
import numpy as np
import cypari2; pari = cypari2.Pari()
D = './'
def n0(r, s, g):
    s1, s2 = r*r - s*s, 2*r*s; return int(pari.core(g*s1*s2))
def w(n): return -1 if n % 8 in (5, 6, 7) else 1
C = json.load(open(D + 'surv_1500_classes.json'))
cnt = collections.Counter(); cache = {}
def W(t, g):
    k = (t[0], t[1], g)
    if k not in cache: cache[k] = w(n0(t[0], t[1], g))
    return cache[k]
for c in C:
    typ = 'c' if (c['g'] != 1 and c['g2'] != 1) else 'b'
    cnt[(typ, W(c['tau'], c['g']), W(c['sigma'], c['g2']))] += 1
S = np.load(D + 'surv_1500.npy'); A = S[(S[:, 4] == 0) & (S[:, 5] == 0)]
fibw = {}
for r, s, p, q, _, _ in A:
    for t in ((int(r), int(s)), (int(p), int(q))):
        if t not in fibw: fibw[t] = W(t, 1)
wa = np.array([fibw[(int(r), int(s))] for r, s, p, q, _, _ in A]); wb = np.array([fibw[(int(p), int(q))] for r, s, p, q, _, _ in A])
for x in (-1, 1):
    for y in (-1, 1): cnt[('a', x, y)] = int(((wa == x) & (wb == y)).sum())
res = {'%s w_tau=%+d w_sigma=%+d' % k: v for k, v in sorted(cnt.items())}
for k, v in res.items(): print(k, v)
json.dump(res, open(D + 'parity_counts.json', 'w'))
print("T' fibres", len(fibw), 'with w = -1 for class 1:', sum(1 for v in fibw.values() if v == -1))
