# Written with Claude (an AI model). Tier D. push3_cong step 3 (H3): is there a law linking the two sides?
# (1) pair level: joint distribution of (w1, w2) and of Selmer data vs the product of marginals;
# (2) fibre level: root number of E_{core m(tau)} on fibres occurring in the joint data vs all primitive tau, r <= 1000;
# (3) the 156 violations: (w, 2-Selmer) per side vs Proposition-L data.
import json, pickle, math, collections, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def core(n): return int(pari.core(abs(n)))
def m_of(r, s): return abs((r*r - s*s)*2*r*s)
cache = {}
for line in open('rank_cache.jsonl'):
    d = json.loads(line); cache[d['n']] = d
def sel(n):  # dim Sel_2(E_n) - 2 = R + s from ellrank output (PARI doc: R = dim Sel2 - dim E[2] - s)
    d = cache[n]; return d['hi'] + d['s']
rows, key2n = pickle.load(open('rows_key2n.pkl', 'rb'))
W = collections.Counter(); SS = collections.Counter(); m1 = collections.Counter(); m2 = collections.Counter()
for (r, s, p, q, g, g2) in rows:
    n1 = key2n[(r, s, g)]; n2 = key2n[(p, q, g2)]
    w1 = n1 % 8 in (1, 2, 3); w2 = n2 % 8 in (1, 2, 3)
    W[(w1, w2)] += 1; m1[w1] += 1; m2[w2] += 1
    SS[(min(sel(n1), 4), min(sel(n2), 4))] += 1
T = len(rows)
print('(1) pairs', T)
for k in [(True, True), (True, False), (False, True), (False, False)]:
    print('   w1=+%s w2=+%s observed %d expected-if-independent %.0f' % (k[0], k[1], W[k], m1[k[0]]*m2[k[1]]/T))
# Selmer independence (chi-square-like summary)
ms1 = collections.Counter(); ms2 = collections.Counter()
for (a, b), v in SS.items(): ms1[a] += v; ms2[b] += v
chi = sum((SS[(a, b)] - ms1[a]*ms2[b]/T)**2/(ms1[a]*ms2[b]/T) for a in ms1 for b in ms2 if ms1[a]*ms2[b] > 0)
print('   Selmer (dim Sel2 - 2, capped 4) marginals', dict(ms1), ' chi2 vs independence', round(chi, 1), 'dof', (len(ms1)-1)*(len(ms2)-1))
# fibre-weighted: distinct taus (class 1 side)
fib = {}
for (r, s, p, q, g, g2) in rows:
    if g == 1: fib[(r, s)] = key2n[(r, s, 1)]
wf = collections.Counter(n % 8 in (1, 2, 3) for n in fib.values())
print('(2) distinct tau with class 1 in the joint data:', len(fib), ' w=+1:', wf[True], ' w=-1:', wf[False])
allw = collections.Counter(); cnt = 0
for r in range(2, 1001):
    for s in range(1, r):
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
        n = core(m_of(r, s)); allw[n % 8 in (1, 2, 3)] += 1; cnt += 1
print('    all primitive tau with r <= 1000:', cnt, ' w=+1:', allw[True], ' w=-1:', allw[False],
      ' fraction w=+1: joint %.4f vs all %.4f' % (wf[True]/len(fib), allw[True]/cnt))
# among class-1 joint fibres with w=+1: fraction proved rank 0
z = sum(1 for n in fib.values() if n % 8 in (1, 2, 3) and cache[n]['hi'] == 0)
print('    class-1 joint fibres with w=+1 and rank 0 proved (Theorem 1 kills the fibre for class 1):', z, 'of', wf[True])
